#!/usr/bin/env python3
"""
Scalp CC · motor de analisis.  Ejecutalo desde la raiz del repo scalp-cc-bus:

    python3 analyze.py            # analisis completo -> report.md, report.json, state.json
    python3 analyze.py --quiet    # sin stdout largo

El agente LLM lo corre y luego INTERPRETA report.md / report.json: escribe la
narrativa, decide que proponer y detecta lo raro. Todo el trabajo pesado (parseo,
features, metricas, backtest contrafactual, deteccion de decaimiento, modelo
logistico) vive aqui, en Python, no en el razonamiento del modelo.

Sin dependencias externas: solo stdlib.
"""
import json, os, sys, math, glob, re, statistics as st
from collections import defaultdict, Counter
from datetime import datetime, timezone, timedelta

# ---- trading costs (net E[R]) ----
# Round-trip cost per trade in ticks (commission + slippage), per symbol. Net R = gross R - cost/slTk.
# Edit here to change it; "default" applies to any symbol not listed.
COST_TICKS = {"default": 2.0}

def cost_r(r):
    sym = (r.get("sigId") or "").split("-")[0]
    c = COST_TICKS.get(sym, COST_TICKS["default"])
    sl = r.get("slTk")
    return c / sl if sl and sl > 0 else 0.0

def r_net(r):
    return None if r.get("rMultiple") is None else r["rMultiple"] - cost_r(r)

def _day(r):
    return r.get("recvDate") or "?"

ROOT = os.path.dirname(os.path.abspath(__file__))
QUIET = "--quiet" in sys.argv

# ----------------------------------------------------------------------------- IO
def _load_jsonl(path):
    out = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    out.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
    except FileNotFoundError:
        pass
    return out

def load_events(kind):
    rows = []
    for p in sorted(glob.glob(os.path.join(ROOT, kind, "*.jsonl"))):
        rows.extend(_load_jsonl(p))
    return rows

def file_integrity_check(prev_state):
    """Detecta si un jsonl diario de signals/outcomes ENCOGIO desde la corrida
    previa (append-only por diseno: un job externo de 'heal' ya borro datos
    reales dos veces confundiendo huerfanos con duplicados). Devuelve
    (alertas, conteos_actuales_para_guardar_en_state)."""
    prev_counts = (prev_state or {}).get("file_line_counts", {})
    cur_counts = {}
    alerts = []
    for kind in ("signals", "outcomes"):
        for p in sorted(glob.glob(os.path.join(ROOT, kind, "*.jsonl"))):
            rel = f"{kind}/{os.path.basename(p)}"
            with open(p, encoding="utf-8") as f:
                n = sum(1 for _ in f)
            cur_counts[rel] = n
            prev_n = prev_counts.get(rel)
            if prev_n is not None and n < prev_n:
                alerts.append(f"INTEGRIDAD: {rel} ENCOGIO de {prev_n} a {n} lineas desde la corrida previa "
                               f"(un job externo de 'heal' ya borro datos reales aqui antes -- restaurar desde git log "
                               f"y avisar a Jesus, no es un duplicado legitimo).")
    # nunca dejar que un conteo bajado por accidente "gane" para siempre: nos quedamos
    # con el maximo visto, asi una restauracion no dispara falsos positivos despues.
    merged = {rel: max(n, prev_counts.get(rel, 0)) for rel, n in cur_counts.items()}
    return alerts, merged

def data_freshness_check():
    """Momento real del ultimo commit que toco signals/ u outcomes/ (el checkout del
    contenedor pisa el mtime de los archivos con la hora del clone, asi que `git log`
    es la unica fuente fiable de 'cuando llego el ultimo dato'). Cae a la fecha del
    nombre de archivo (a medianoche UTC, mas impreciso) si git no esta disponible.
    No decide si el hueco es normal (fin de semana/feriado) o un fallo del pipeline
    Pine->Netlify->git -- eso lo narra el agente LLM con calendar.json y el bus hermano;
    esto solo mide el hueco."""
    import subprocess
    try:
        out = subprocess.run(
            ["git", "log", "-1", "--format=%aI", "--", "signals", "outcomes"],
            cwd=ROOT, capture_output=True, text=True, timeout=10,
        )
        iso = out.stdout.strip()
        if out.returncode == 0 and iso:
            last_dt = datetime.fromisoformat(iso).astimezone(timezone.utc)
            hours = round((datetime.now(timezone.utc) - last_dt).total_seconds() / 3600, 1)
            return {"latest_raw_commit_at": last_dt.isoformat(), "hours_since_latest_raw_file": hours,
                     "source": "git_log"}
    except Exception:
        pass
    latest = None
    for kind in ("signals", "outcomes"):
        for p in glob.glob(os.path.join(ROOT, kind, "*.jsonl")):
            m = re.match(r"(\d{4}-\d{2}-\d{2})\.jsonl$", os.path.basename(p))
            if m:
                d = m.group(1)
                if latest is None or d > latest:
                    latest = d
    if latest is None:
        return {"latest_raw_commit_at": None, "hours_since_latest_raw_file": None, "source": "none"}
    latest_dt = datetime.strptime(latest, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    hours = round((datetime.now(timezone.utc) - latest_dt).total_seconds() / 3600, 1)
    return {"latest_raw_commit_at": latest_dt.isoformat(), "hours_since_latest_raw_file": hours,
             "source": "filename_fallback"}

# TF que Jesus apago A PROPOSITO en TradingView: su silencio no es un fallo del
# pipeline y no genera alerta. Si vuelve a encender uno, quitarlo de aqui.
TF_OFF_ON_PURPOSE = {"1m": "2026-11-27"}  # confirmado por Jesus el 2026-12-27

def tf_silence_check(pairs):
    """Por tf, fecha del signal mas reciente (recvDt) y dias de hueco contra el
    tf mas fresco del bus. data_freshness_check() solo mira si ENTRO algo nuevo
    hoy a signals/outcomes en conjunto -- un tf completo puede apagarse (toggle
    en TradingView, o un corte del pipeline especifico de ese grafico) mientras
    el resto del bus sigue recibiendo dato todos los dias, y eso no dispara nada
    ahi. No decide si el apagado es intencional (ej. Jesus pudo desactivar tf=1m
    tras la regla EVITAR del playbook) o un fallo real -- eso lo narra el agente
    LLM; esto solo mide el hueco por tf para que no se pierda en silencio.
    2026-12-20: restaurado por segunda vez tras perderse de nuevo en una rama que
    nunca se mergeo a main (se agrego el 2026-12-06 commit 0a010a87, se restauro
    el 2026-12-13 en la rama practical-edison-cglveu que tampoco llego a main,
    y por eso habia desaparecido otra vez de este archivo)."""
    last_seen, total_n = {}, defaultdict(int)
    for r in pairs:
        tf = r.get("tf")
        d = r.get("recvDt")
        if tf is None:
            continue
        total_n[tf] += 1
        if d is not None and (tf not in last_seen or d > last_seen[tf]):
            last_seen[tf] = d
    if not last_seen:
        return {}
    newest_overall = max(last_seen.values())
    out = {}
    for tf, d in last_seen.items():
        out[f"{tf}m"] = {
            "lastSignalDate": d.date().isoformat(),
            "gapDaysVsFreshestTf": (newest_overall.date() - d.date()).days,
            "totalN": total_n[tf],
        }
    return out

def segment_n_regression_check(rep, prev_state):
    """Como file_integrity_check pero a nivel de AGREGADO, no de archivo crudo:
    vigila si el n de un segmento (by_tf_kind_side, by_kindside_aligned, o una
    semana ya cerrada de decay_weekly) BAJO respecto a la corrida previa. Los
    .jsonl crudos son append-only y file_integrity_check ya cubre eso, pero un
    agregado puede bajar igual por deduplicacion o re-pareo sin que ningun
    archivo encoja (ej.: 2026-09-11, la rama aligned=0 de RETEST/LONG bajo de
    n=11 a n=10 y la semana ya cerrada 2026-W36 bajo de n=3231 a n=3183, ambos
    detectados a mano por el agente porque este chequeo todavia no existia)."""
    prev_counts = (prev_state or {}).get("segment_n_history", {})
    # segment_n_history es un maximo ratcheted (nunca baja) para que una restauracion
    # tras un bug no parezca "todo bien" de golpe. Pero eso significa que una caida
    # legitima UNA sola vez (dedup real, sin archivo encogido) reapareceria como alerta
    # identica cada corrida para siempre. segment_n_last guarda el n crudo de la
    # corrida anterior: solo alertamos si el n de HOY es una caida nueva respecto a
    # esa ultima lectura (sigue empeorando), no si ya se estabilizo en el mismo valor
    # bajo que ya se reporto ayer (visto 2026-09-14/15: 2026-W36 y W37 quedaron
    # identicos dos corridas seguidas sin ningun archivo encogido segun
    # file_line_counts -- dedup de una vez, no una fuga continua).
    prev_last = (prev_state or {}).get("segment_n_last", {})
    cur_counts = {}
    cur_last = {}
    alerts = []
    def _track(prefix, d):
        for k, v in (d or {}).items():
            if not isinstance(v, dict) or v.get("n") is None:
                continue
            key = f"{prefix}/{k}"
            n = v["n"]
            cur_counts[key] = n
            cur_last[key] = n
            prev_n = prev_counts.get(key)
            last_n = prev_last.get(key)
            if prev_n is not None and n < prev_n and (last_n is None or n != last_n):
                alerts.append(f"MUESTRA: {key} bajo de n={prev_n} a n={n} desde la corrida previa "
                              f"(agregado, no archivo crudo -- revisar deduplicacion/re-pareo).")
    _track("by_tf_kind_side", rep.get("by_tf_kind_side"))
    _track("by_kindside_aligned", rep.get("by_kindside_aligned"))
    dw = rep.get("decay_weekly", {}) or {}
    weeks = sorted(dw)
    for w in weeks[:-1]:  # la ultima semana sigue acumulando, no se evalua
        v = dw.get(w)
        if not isinstance(v, dict) or v.get("n") is None:
            continue
        key = f"decay_weekly/{w}"
        cur_counts[key] = v["n"]
        cur_last[key] = v["n"]
        prev_n = prev_counts.get(key)
        last_n = prev_last.get(key)
        if prev_n is not None and v["n"] < prev_n and (last_n is None or v["n"] != last_n):
            alerts.append(f"MUESTRA: semana ya cerrada {w} bajo de n={prev_n} a n={v['n']} "
                          f"desde la corrida previa -- vigilar, puede ser deduplicacion.")
    merged = {k: max(n, prev_counts.get(k, 0)) for k, n in cur_counts.items()}
    return alerts, merged, cur_last

def _f(d, k):
    v = d.get(k, "")
    if v in ("", None):
        return None
    try:
        return float(v)
    except (TypeError, ValueError):
        return None

def _i(d, k):
    v = _f(d, k)
    return None if v is None else int(round(v))

def sigid_collision_report():
    """Detecta sigId NO unicos: el mismo sigId aparece en mas de un archivo
    signals/*.jsonl (o outcomes/*.jsonl) con receivedAt distinto. build_pairs()
    hace 'last wins' por sigId, asi que una colision silenciosamente descarta
    una de las dos ocurrencias y, si el receivedAt del sobreviviente es de una
    fecha mas reciente, saca ese par de su semana real y lo mete en una semana
    posterior -> esto es la causa mas probable de las alertas MUESTRA (semana
    ya cerrada que baja de n). Hallazgo 2026-10-01: 1308/20790 sigId de senales
    (~6.3%) y 1208/19819 de outcomes colisionan, el delta en dias es casi
    siempre multiplo de 7 (bar_index del Pine probablemente se reinicia en un
    ciclo semanal), y varias colisiones tienen result DISTINTO (TP1 vs SL,
    TIMEOUT vs TP1) entre ocurrencias -> no es un reenvio idempotente del mismo
    evento, son DOS señales/outcomes reales distintos fusionados en un sigId.
    Esto hay que arreglarlo en el generador de sigId del Pine (que no reuse
    bar_index periodico), aqui solo lo medimos y alertamos."""
    def _scan(kind):
        by_sid = defaultdict(list)
        for p in sorted(glob.glob(os.path.join(ROOT, kind, "*.jsonl"))):
            fname = os.path.basename(p)
            for r in _load_jsonl(p):
                sid = r.get("sigId") or r.get("raw", {}).get("sigId")
                if not sid or sid.startswith("TEST-"):
                    continue
                by_sid[sid].append((fname, r.get("receivedAt"), r.get("raw", {}).get("result")))
        collided = {sid: e for sid, e in by_sid.items() if len({f for f, _, _ in e}) > 1}
        delta_days = Counter()
        conflicting = []
        for sid, entries in collided.items():
            files = sorted({f for f, _, _ in entries})
            try:
                d1 = datetime.strptime(files[0][:10], "%Y-%m-%d")
                d2 = datetime.strptime(files[-1][:10], "%Y-%m-%d")
                delta_days[(d2 - d1).days] += 1
            except Exception:
                pass
            results = {res for _, _, res in entries if res is not None}
            if len(results) > 1:
                conflicting.append(sid)
        return {
            "total_sigIds": len(by_sid),
            "collided_sigIds": len(collided),
            "collided_pct": round(100 * len(collided) / len(by_sid), 2) if by_sid else 0.0,
            "delta_days_histogram": dict(delta_days.most_common(10)),
            "conflicting_result_n": len(conflicting),
            "conflicting_result_examples": conflicting[:8],
        }
    sig_r = _scan("signals")
    out_r = _scan("outcomes")
    return {"signals": sig_r, "outcomes": out_r,
            "note": "colision = mismo sigId en >1 archivo diario con receivedAt distinto. "
                    "'last wins' en build_pairs() descarta una ocurrencia; si conflicting_result_n>0 "
                    "confirma que son pares reales distintos, no un reenvio del mismo evento."}

# ------------------------------------------------------------------ pair & typed
def build_pairs():
    sig_raw = load_events("signals")
    out_raw = load_events("outcomes")
    # sigId is NOT unique: the Pine builds it from a bar_index that repeats, so the same
    # sigId comes back days or weeks later as a different trade (sigid_collision_report).
    # Keep every occurrence and pair each outcome with the latest earlier signal of that
    # sigId, instead of "last wins" (which dropped one trade and mis-dated the other).
    def _when(r):
        return r.get("receivedAt") or ""

    def _collect(rows):
        by, seen = defaultdict(list), set()
        for r in rows:
            sid = r.get("sigId") or r.get("raw", {}).get("sigId")
            if not sid or sid.startswith("TEST-"):
                continue
            k = (sid, r.get("raw", {}).get("ts") or _when(r))
            if k in seen:      # exact re-send of the same event
                continue
            seen.add(k)
            by[sid].append(r)
        for v in by.values():
            v.sort(key=_when)
        return by

    sig_by, out_by = _collect(sig_raw), _collect(out_raw)
    occurrences = []           # (sid, signal, outcome or None)
    matched_out = 0
    for sid, slist in sig_by.items():
        olist = out_by.get(sid, [])
        taken = {}
        for o in olist:
            idx = None
            for i, sg in enumerate(slist):
                if _when(sg) <= _when(o):
                    idx = i
                else:
                    break
            if idx is not None and idx not in taken:
                taken[idx] = o
                matched_out += 1
        for i, sg in enumerate(slist):
            occurrences.append((sid, sg, taken.get(i)))
    outs = out_by              # only used below for the orphan count

    now = datetime.now(timezone.utc)
    pairs = []
    orphan_out = 0
    for sid, sg, o in occurrences:
        raw = sg.get("raw", {})
        recv = sg.get("receivedAt", "")
        try:
            recv_dt = datetime.fromisoformat(recv.replace("Z", "+00:00"))
        except Exception:
            recv_dt = now
        oraw = o.get("raw", {}) if o else {}
        resolved = bool(o)
        forced_timeout = False
        if not resolved and (now - recv_dt) > timedelta(hours=24):
            resolved = True
            forced_timeout = True

        rec = {
            "sigId": sid,
            "tf": raw.get("tf", "?"),
            "kind": raw.get("kind", "?"),
            "side": raw.get("side", "?"),
            "tier": raw.get("tier", "?"),
            "kz": raw.get("kz", "?"),
            "ver": raw.get("ver", "v1"),
            "recvDate": recv[:10],
            "recvDt": recv_dt,
            # numeric signal context
            "entry": _f(raw, "entry"), "sl": _f(raw, "sl"), "slTk": _f(raw, "slTk"),
            "tp1": _f(raw, "tp1"), "tp1Tk": _f(raw, "tp1Tk"), "rr1": _f(raw, "rr1"),
            "entryZoneTk": _f(raw, "entryZoneTk"),
            "biasScore": _f(raw, "biasScore"),
            "aligned": _i(raw, "aligned"),
            "chopIdx": _f(raw, "chopIdx"), "chop": _i(raw, "chop"), "trend": _i(raw, "trend"),
            "nearEdge": _i(raw, "nearEdge"), "nearTk": _f(raw, "nearTk"),
            "stretchAtr": _f(raw, "stretchAtr"),
            "structDir": _i(raw, "structDir"), "emaStack": _i(raw, "emaStack"),
            "rvol": _f(raw, "rvol"), "atrPctUsed": _f(raw, "atrPctUsed"),
            "remTk": _f(raw, "remTk"), "hourNY": _i(raw, "hourNY"), "dow": _i(raw, "dow"),
            "atr1m": _f(raw, "atr1m"), "atr5m": _f(raw, "atr5m"), "adr": _f(raw, "adr"),
            "strength": raw.get("strength", ""),
            # outcome
            "resolved": resolved, "forcedTimeout": forced_timeout,
            "result": "TIMEOUT" if forced_timeout else oraw.get("result"),
            "rMultiple": _f(oraw, "rMultiple"),
            "barsToResolve": _f(oraw, "barsToResolve"),
            "mfeTk": _f(oraw, "mfeTk"), "maeTk": _f(oraw, "maeTk"),
            "mfeBeforeSLTk": _f(oraw, "mfeBeforeSLTk"), "maxRbeforeSL": _f(oraw, "maxRbeforeSL"),
            "mfeCurve": [_f(oraw, k) for k in ("mfe1", "mfe3", "mfe5", "mfe10", "mfe20")],
            "maeCurve": [_f(oraw, k) for k in ("mae1", "mae3", "mae5", "mae10", "mae20")],
            "hit1R": _i(oraw, "hit1R"), "hit15R": _i(oraw, "hit15R"),
            "hit2R": _i(oraw, "hit2R"), "hit3R": _i(oraw, "hit3R"),
            "bars15R": _i(oraw, "bars15R"), "bars2R": _i(oraw, "bars2R"),
            "revAfterSL": _i(oraw, "revAfterSL"), "revBars": _i(oraw, "revBars"),
            "ambiguous": _i(oraw, "ambiguous"),
            # modelo gestionado (v4): escalera de entrada + parciales
            "rManaged": _f(oraw, "rManaged"),
            "avgEntry": _f(oraw, "avgEntry"), "avgOffTk": _f(oraw, "avgOffTk"),
            "slAvgTk": _f(oraw, "slAvgTk"),
            "tranches": oraw.get("tranches"), "contracts": _f(oraw, "contracts"),
            "m1Hit": _i(oraw, "m1Hit"), "m2Hit": _i(oraw, "m2Hit"), "m3Hit": _i(oraw, "m3Hit"),
            "m1Bars": _i(oraw, "m1Bars"), "m2Bars": _i(oraw, "m2Bars"), "m3Bars": _i(oraw, "m3Bars"),
            "beAfterM1": _i(oraw, "beAfterM1"), "trailAfterM2": _i(oraw, "trailAfterM2"),
            "t1": _f(raw, "t1"), "t2": _f(raw, "t2"), "t3": _f(raw, "t3"),
            # SL estructural. Medicion PARALELA, mismos TP, no cambia la gestion.
            # slBasis: candle1 (INV, vela 1 del FVG) | retestBar (RETEST, mecha de la vela del retest)
            "slOrigTk": _f(raw, "slOrigTk"),
            # slBasis: candle1 (INV) | retestBar (RETEST 2m/5m) | retestBar2 (RETEST 1m SHORT,
            # mecha de la vela del retest + la anterior). Sin el campo = build viejo -> "legacy".
            "slBasis": raw.get("slBasis") or "legacy",
            "resOrig": oraw.get("resOrig"),
            "rOrig": _f(oraw, "rOrig"),
            "slOrigHit": _i(oraw, "slOrigHit"),
            "barsResolveOrig": _f(oraw, "barsResolveOrig"),
            # 3er SL paralelo en RETEST: vela 1 del FVG detras del iFVG (build 2026-11-14+)
            "slC1Tk": _f(raw, "slC1Tk") if raw.get("slC1Tk") not in (None, "") else _f(oraw, "slC1Tk"),
            "resC1": oraw.get("resC1") or None,
            "rC1": _f(oraw, "rC1"),
            "slC1Hit": _i(oraw, "slC1Hit"),
            "barsResolveC1": _f(oraw, "barsResolveC1"),
        }
        pairs.append(rec)

    n_out = sum(len(v) for v in out_by.values())
    orphan_out = n_out - matched_out   # outcomes with no earlier signal of that sigId
    return pairs, orphan_out, len(occurrences), n_out

# ------------------------------------------------------------------------ stats
def _pct(xs, q):
    xs = sorted(v for v in xs if v is not None)
    if not xs:
        return None
    k = (len(xs) - 1) * q
    lo = math.floor(k); hi = math.ceil(k)
    if lo == hi:
        return xs[int(k)]
    return xs[lo] * (hi - k) + xs[hi] * (k - lo)

def seg_metrics(rows):
    res = [r for r in rows if r["resolved"] and r["result"]]
    n = len(res)
    if n == 0:
        return {"n": 0}
    wins_tp1 = [r for r in res if r["result"] in ("TP1", "TP2")]
    losses = [r for r in res if r["result"] == "SL"]
    to = [r for r in res if r["result"] == "TIMEOUT"]
    rs = [r["rMultiple"] for r in res if r["rMultiple"] is not None]
    gains = sum(x for x in rs if x > 0)
    pain = sum(-x for x in rs if x < 0)
    rn = [r_net(r) for r in res if r["rMultiple"] is not None]
    gn = sum(x for x in rn if x > 0); pn = sum(-x for x in rn if x < 0)
    winner_mae = [r["maeTk"] for r in wins_tp1 if r["maeTk"] is not None]
    loser_mfe = [r["mfeBeforeSLTk"] for r in losses if r["mfeBeforeSLTk"] is not None]
    return {
        "n": n,
        "wrTP1": round(100 * len(wins_tp1) / n, 1),
        "nSL": len(losses), "nTO": len(to),
        "expR": round(st.mean(rs), 3) if rs else None,
        "pf": round(gains / pain, 2) if pain > 0 else (None if gains == 0 else 99.0),
        "expRnet": round(st.mean(rn), 3) if rn else None,
        "pfNet": round(gn / pn, 2) if pn > 0 else (None if gn == 0 else 99.0),
        "mfe_p25": _pct([r["mfeTk"] for r in res], .25),
        "mfe_p50": _pct([r["mfeTk"] for r in res], .50),
        "mfe_p75": _pct([r["mfeTk"] for r in res], .75),
        "winnerMAE_p75": _pct(winner_mae, .75),
        "winnerMAE_p90": _pct(winner_mae, .90),
        "loserMFEbeforeSL_p50": _pct(loser_mfe, .50),
        "bars_win_p50": _pct([r["barsToResolve"] for r in wins_tp1], .5),
        "bars_loss_p50": _pct([r["barsToResolve"] for r in losses], .5),
        "entryZoneTk_p50": _pct([r["entryZoneTk"] for r in res], .5),
        "revAfterSL_rate": round(100 * sum(1 for r in losses if r["revAfterSL"] == 1) / len(losses), 1) if losses else None,
    }

def by(rows, keyfn):
    g = defaultdict(list)
    for r in rows:
        g[keyfn(r)].append(r)
    return {k: seg_metrics(v) for k, v in sorted(g.items()) if seg_metrics(v)["n"] >= 1}

# ---------------------------------------------------------- SL post-mortem
def sl_causes(rows):
    losses = [r for r in rows if r["resolved"] and r["result"] == "SL"]
    tally = Counter()
    detail = []
    for r in losses:
        cs = []
        if r["aligned"] == 0:
            cs.append("contra-sesgo")
        if (r["chop"] == 1) or (r["chopIdx"] is not None and r["chopIdx"] > 58):
            cs.append("chop")
        if r["stretchAtr"] is not None and r["stretchAtr"] >= 2.0:
            cs.append("estirado")
        if r["structDir"] is not None and r["side"] == "LONG" and r["structDir"] == -1:
            cs.append("contra-estructura")
        if r["structDir"] is not None and r["side"] == "SHORT" and r["structDir"] == 1:
            cs.append("contra-estructura")
        if r["nearEdge"] == 0 and (r["nearTk"] or 0) > (r["slTk"] or 1e9):
            cs.append("sin-nivel-detras")
        if r["rr1"] is not None and r["rr1"] < 1.0:
            cs.append("RR-bajo")
        if r["maxRbeforeSL"] is not None and r["slTk"] and r["maxRbeforeSL"] >= 1.0:
            cs.append("SL-muy-pegado")
        if r["revAfterSL"] == 1:
            cs.append("stop-en-el-minimo")
        if r["side"] == "LONG" and r["kz"] == "Asia":
            cs.append("killzone-Asia-largo")
        if not cs:
            cs.append("sin-causa-clara")
        for c in cs:
            tally[c] += 1
        detail.append({"sigId": r["sigId"], "tf": r["tf"], "kind": r["kind"], "side": r["side"],
                       "causes": cs, "rMultiple": r["rMultiple"]})
    by_kind_side = defaultdict(Counter)
    n_by_kind_side = Counter()
    for r in losses:
        key = f"{r['kind']}/{r['side']}"
        n_by_kind_side[key] += 1
    for row in detail:
        key = f"{row['kind']}/{row['side']}"
        for c in row["causes"]:
            by_kind_side[key][c] += 1
    causes_by_kind_side = {k: {"n": n_by_kind_side[k], "causes": dict(v.most_common())}
                           for k, v in sorted(by_kind_side.items())}
    return dict(tally.most_common()), detail, causes_by_kind_side

def sl_causes_weekly_trend(rows, n_weeks=8):
    """Participacion (%) de cada causa de SL por semana ISO, ultimas n_weeks.
    Hallazgo 2026-10-30: contra-sesgo paso de ~0% (W36-W43) a 27% (W44) de
    golpe -- sin esto, un salto asi solo se ve si alguien lo busca a mano.
    Sirve tambien para separar 'la causa crecio en share' de 'el segmento que
    la dispara (ej. aligned=0) ademas rinde mejor o peor' -- ver by_aligned."""
    losses = [r for r in rows if r["resolved"] and r["result"] == "SL"]
    wk = defaultdict(list)
    for r in losses:
        try:
            iso = r["recvDt"].isocalendar()
            wk[f"{iso[0]}-W{iso[1]:02d}"].append(r)
        except Exception:
            pass
    out = {}
    for wkey in sorted(wk)[-n_weeks:]:
        tally, _, _ = sl_causes(wk[wkey])
        n = len(wk[wkey])
        out[wkey] = {"n_losses": n,
                     "causes_pct": {c: round(100 * cnt / n, 1) for c, cnt in tally.items()}}
    return out

# --------------------------------------------------- counterfactual exits
def counterfactual(rows):
    """Compara la gestion actual (TP siguiente nivel) contra RR fijos y SL alterno.
    Usa hitXR flags (SL=struct) y la curva MAE para SL alternos aproximados."""
    res = [r for r in rows if r["resolved"] and r["result"] and r["ver"] in ("v3",)]
    n = len(res)
    if n == 0:
        return {"n": 0, "note": "sin outcomes v3 todavia (curva/flags nuevos)"}

    def exp_fixed_rr(mult):
        rs = []
        for r in res:
            hit = {1.0: r["hit1R"], 1.5: r["hit15R"], 2.0: r["hit2R"], 3.0: r["hit3R"]}.get(mult)
            if hit is None:
                continue
            # si toco el multiplo antes del SL struct -> +mult; si no y resultado real fue SL -> -1;
            # si no y fue TIMEOUT/menor -> R real (aprox) o 0
            if hit == 1:
                rs.append(mult)
            elif r["result"] == "SL":
                rs.append(-1.0)
            else:
                rs.append(r["rMultiple"] if r["rMultiple"] is not None else 0.0)
        return (round(st.mean(rs), 3), len(rs)) if rs else (None, 0)

    def exp_alt_sl(sl_mult_atr5):
        """SL = sl_mult_atr5 * ATR5m desde entrada; TP1 siguiente nivel.
        Aprox con curva MAE (max adverso a barras 1/3/5/10/20) + tp1Tk."""
        rs = []
        for r in res:
            if not r["atr5m"] or not r["tp1Tk"]:
                continue
            sld_alt = sl_mult_atr5 * r["atr5m"] / (r["atr1m"] / r["atr1m"] if r["atr1m"] else 1)  # ticks approx
            sld_alt = sl_mult_atr5 * (r["atr5m"])
            # atr5m viene en precio; pásalo a ticks igual que slTk (ya en ticks). Aproxima ratio:
            # usamos slTk/ (sld_struct_precio) no disponible -> fallback: compara en unidades de R struct
            if not r["slTk"]:
                continue
            # curva MAE en ticks; SL alterno en ticks:
            sld_alt_tk = r["slTk"] * (sl_mult_atr5)  # heuristico: sl_mult_atr5 en multiplos del SL struct
            hit_sl = any((m is not None and m >= sld_alt_tk) for m in r["maeCurve"])
            hit_tp = (r["result"] in ("TP1", "TP2")) and not hit_sl
            if hit_tp:
                rs.append((r["tp1Tk"] / sld_alt_tk) if sld_alt_tk else 0.0)
            elif hit_sl:
                rs.append(-1.0)
            else:
                rs.append(0.0)
        return (round(st.mean(rs), 3), len(rs)) if rs else (None, 0)

    base_rs = [r["rMultiple"] for r in res if r["rMultiple"] is not None]
    return {
        "n": n,
        "baseline_nextLevel_expR": round(st.mean(base_rs), 3) if base_rs else None,
        "fixed_1R": exp_fixed_rr(1.0),
        "fixed_1_5R": exp_fixed_rr(1.5),
        "fixed_2R": exp_fixed_rr(2.0),
        "fixed_3R": exp_fixed_rr(3.0),
        "altSL_0_5x_struct": exp_alt_sl(0.5),
        "altSL_1_5x_struct": exp_alt_sl(1.5),
        "note": "fixed_XR: R esperado si el objetivo fuera XR fijo con SL=struct. altSL: SL a mult del SL struct.",
    }

def rr1_threshold_cut(pairs, thresholds=(1.0, 1.2, 1.3, 1.5, 2.0)):
    """Contrafactual de ENTRADA (no de gestion): que E[R]/WR/PF tendria cada
    segmento RETEST si sc_min_rr exigiera rr1 >= X desde el origen de la senal,
    en vez de tomar la senal cruda. Ataca directo la causa de SL dominante
    'RR-bajo' (ver sl_post_mortem). Compara cada corte contra el segmento
    completo (baseline, sin filtro). Solo se listan cortes con n>=20."""
    out = {}
    segs = sorted({f"{r['tf']}/{r['kind']}/{r['side']}" for r in pairs if r["kind"] == "RETEST"})
    for seg in segs:
        seg_rows = [r for r in pairs if f"{r['tf']}/{r['kind']}/{r['side']}" == seg and r["rr1"] is not None]
        cuts = {}
        for th in thresholds:
            sub = [r for r in seg_rows if r["rr1"] >= th]
            m = seg_metrics(sub)
            if m.get("n", 0) >= 20:
                m["ci90"] = bootstrap_er_ci(sub)
                cuts[str(th)] = m
        base = seg_metrics(seg_rows)
        base["ci90"] = bootstrap_er_ci(seg_rows)
        out[seg] = {"baseline": base, "cuts": cuts}
    return out

def rr1_threshold_cut_oos(pairs, test_weeks=2, thresholds=(1.2, 1.3, 1.5, 2.0)):
    """Evalua rr1_threshold_cut fuera de muestra: usa el MISMO split temporal
    que walk_forward (ultimas test_weeks semanas = test) y aplica el filtro
    rr1>=X solo dentro del test set, sin re-ajustar nada con el train. Si el
    corte sigue subiendo E[R]/PF en el test set aislado, el patron in-sample
    de rr1_threshold_cut no es sobreajuste del periodo completo. Solo se
    listan cortes con n>=20 en el test set."""
    res = sorted([r for r in pairs if r["resolved"] and r["result"]], key=lambda r: r["recvDt"])
    if len(res) < 60:
        return {"ready": False, "n": len(res), "need": 60}
    weeks = sorted({_wk(r["recvDt"]) for r in res})
    if len(weeks) < test_weeks + 2:
        return {"ready": False, "reason": "pocas semanas", "weeks": len(weeks)}
    cut_weeks = set(weeks[-test_weeks:])
    test = [r for r in res if _wk(r["recvDt"]) in cut_weeks and r["kind"] == "RETEST"]
    out = {"testWeeks": sorted(cut_weeks)}
    segs = sorted({f"{r['tf']}/{r['kind']}/{r['side']}" for r in test})
    for seg in segs:
        seg_rows = [r for r in test if f"{r['tf']}/{r['kind']}/{r['side']}" == seg and r["rr1"] is not None]
        base = seg_metrics(seg_rows)
        if base.get("n", 0) < 20:
            continue
        base["ci90"] = bootstrap_er_ci(seg_rows)
        cuts = {}
        for th in thresholds:
            sub = [r for r in seg_rows if r["rr1"] >= th]
            m = seg_metrics(sub)
            if m.get("n", 0) >= 20:
                m["ci90"] = bootstrap_er_ci(sub)
                cuts[str(th)] = m
        out[seg] = {"baseline": base, "cuts": cuts}
    return out

# --------------------------------------------------- decay (WR semanal)
def decay(rows):
    res = [r for r in rows if r["resolved"] and r["result"]]
    wk = defaultdict(list)
    for r in res:
        try:
            iso = r["recvDt"].isocalendar()
            wk[f"{iso[0]}-W{iso[1]:02d}"].append(r)
        except Exception:
            pass
    out = {}
    for k in sorted(wk):
        m = seg_metrics(wk[k])
        out[k] = {"n": m["n"], "wrTP1": m.get("wrTP1"), "expR": m.get("expR")}
    return out

def decay_weekly_by_segment(rows):
    """decay_weekly desglosado por tf/kind/side, para la tabla de la revision
    semanal (agent-instructions.md pide delta vs semana previa por segmento,
    no solo global)."""
    res = [r for r in rows if r["resolved"] and r["result"]]
    wk = defaultdict(lambda: defaultdict(list))
    for r in res:
        try:
            iso = r["recvDt"].isocalendar()
            wkey = f"{iso[0]}-W{iso[1]:02d}"
        except Exception:
            continue
        seg = f"{r['tf']}m/{r['kind']}/{r['side']}"
        wk[wkey][seg].append(r)
    out = {}
    for wkey in sorted(wk):
        segs = {}
        for seg, rs in sorted(wk[wkey].items()):
            m = seg_metrics(rs)
            if m["n"] >= 1:
                segs[seg] = {"n": m["n"], "wrTP1": m.get("wrTP1"), "expR": m.get("expR"), "pf": m.get("pf"),
                             "expRnet": m.get("expRnet"), "pfNet": m.get("pfNet")}
        out[wkey] = segs
    return out

# --------------------------------------------------- modelo logistico (P(TP1))
FEATURES = ["biasScore", "aligned", "chopIdx", "stretchAtr", "structDir", "emaStack",
            "rvol", "atrPctUsed", "nearEdge", "nearTk", "entryZoneTk", "rr1", "hourNY"]

def _stdz(rows):
    cols = {f: [r[f] for r in rows if r[f] is not None] for f in FEATURES}
    stats = {}
    for f, xs in cols.items():
        if len(xs) < 5:
            stats[f] = (0.0, 1.0)
        else:
            mu = st.mean(xs); sd = st.pstdev(xs) or 1.0
            stats[f] = (mu, sd)
    return stats

def logistic_model(rows, min_n=120):
    res = [r for r in rows if r["resolved"] and r["result"] in ("TP1", "TP2", "SL")]
    if len(res) < min_n:
        return {"fitted": False, "n": len(res), "need": min_n}
    stats = _stdz(res)
    def vec(r):
        return [((r[f] - stats[f][0]) / stats[f][1]) if r[f] is not None else 0.0 for f in FEATURES]
    X = [vec(r) for r in res]
    y = [1.0 if r["result"] in ("TP1", "TP2") else 0.0 for r in res]
    w = [0.0] * len(FEATURES); b = 0.0
    lr = 0.1; lam = 1e-3
    for _ in range(400):
        gw = [0.0] * len(FEATURES); gb = 0.0
        for xi, yi in zip(X, y):
            z = b + sum(wj * xj for wj, xj in zip(w, xi))
            p = 1.0 / (1.0 + math.exp(-max(-30, min(30, z))))
            e = p - yi
            for j in range(len(w)):
                gw[j] += e * xi[j]
            gb += e
        m = len(X)
        w = [wj - lr * (gw[j] / m + lam * wj) for j, wj in enumerate(w)]
        b = b - lr * (gb / m)
    # calibracion (Brier + deciles) in-sample
    preds = []
    for xi, yi in zip(X, y):
        z = b + sum(wj * xj for wj, xj in zip(w, xi))
        preds.append((1.0 / (1.0 + math.exp(-max(-30, min(30, z)))), yi))
    brier = st.mean((p - yi) ** 2 for p, yi in preds)
    order = sorted(preds)
    deciles = []
    for d in range(10):
        chunk = order[d * len(order) // 10:(d + 1) * len(order) // 10]
        if chunk:
            deciles.append({"bin": d, "pred": round(st.mean(p for p, _ in chunk), 3),
                            "actual": round(st.mean(yi for _, yi in chunk), 3), "n": len(chunk)})
    coefs = sorted(zip(FEATURES, w), key=lambda t: -abs(t[1]))
    return {"fitted": True, "n": len(res), "brier": round(brier, 4),
            "bias": round(b, 3),
            "coefficients": [{"feature": f, "weight": round(wj, 3)} for f, wj in coefs],
            "calibration_deciles": deciles,
            "note": "in-sample; interpretar signo/magnitud, no como verdad fuera de muestra hasta 200+"}

# --------------------------------------------------------------- experiments
def eval_experiments(pairs):
    path = os.path.join(ROOT, "experiments.json")
    try:
        with open(path) as f:
            exps = json.load(f)
    except Exception:
        return []
    out = []
    for e in exps.get("experiments", []):
        # "applied" = ya vive en TradingView (tiene changeDate real): sin esto en la
        # lista, beforeN/afterN/verdict nunca se calculan y el experimento queda
        # huerfano de medicion para siempre una vez que Jesus lo aplica.
        if e.get("status") not in ("running", "proposed", "applied"):
            out.append(e)
            continue
        cd = e.get("changeDate")
        seg = e.get("segment", {})
        def match(r):
            for k, v in seg.items():
                if str(r.get(k)) != str(v):
                    return False
            return True
        before, after = [], []
        for r in pairs:
            if not (r["resolved"] and r["result"] and match(r)):
                continue
            (after if (cd and r["recvDate"] >= cd) else before).append(r)
        e2 = dict(e)
        e2["beforeN"] = len(before); e2["afterN"] = len(after)
        e2["before"] = seg_metrics(before) if before else {"n": 0}
        e2["after"] = seg_metrics(after) if after else {"n": 0}
        if e2["afterN"] >= 40 and e2["beforeN"] >= 20:
            db = (e2["after"].get("expR") or 0) - (e2["before"].get("expR") or 0)
            e2["verdict"] = "confirmed" if db > 0.05 else "rejected" if db < -0.05 else "flat"
        out.append(e2)
    return out

# ------------------------------------------------ Session Analyst cross-feed
def sa_context():
    """Si la rutina clono tambien session-analyst-bus como fuente hermana, lee su
    veredicto del dia y la narrativa multi-dia para que el agente los cruce."""
    cands = [
        os.path.join(ROOT, "..", "session-analyst-bus"),
        os.path.join(ROOT, "..", "..", "session-analyst-bus"),
        "/home/user/session-analyst-bus",
    ]
    base = next((c for c in cands if os.path.isdir(c)), None)
    if not base:
        return {"available": False}
    out = {"available": True}
    for rel, key in (("plans/latest.json", "latest_plan"),
                     ("state/sa-state.json", "sa_state"),
                     ("live/market.json", "market")):
        p = os.path.join(base, rel)
        try:
            with open(p, encoding="utf-8") as f:
                out[key] = json.load(f)
        except Exception:
            pass
    p = os.path.join(base, "narrative.md")
    try:
        with open(p, encoding="utf-8") as f:
            out["narrative"] = f.read()[:4000]
    except Exception:
        pass
    return out

def _sa_base_dir():
    cands = [
        os.path.join(ROOT, "..", "session-analyst-bus"),
        os.path.join(ROOT, "..", "..", "session-analyst-bus"),
        "/home/user/session-analyst-bus",
    ]
    return next((c for c in cands if os.path.isdir(c)), None)

_SA_KZ_TO_RUNTYPE = {"Asia": "asia", "London": "london", "NY": "ny"}
_SA_SYMBOLS = ("NQ", "ES", "GC", "YM", "CL")
_SA_VERDICT_RE = re.compile(r"\b(GO|WAIT|AVOID)\b")

def _sa_plan_verdicts(base):
    """Lee session-analyst-bus/plans/<fecha>-pre-<sesion>.json y extrae, por
    simbolo, el veredicto GO/WAIT/AVOID: primero del campo estructurado
    instruments[SYM].verdict.signal (los planes lo traen siempre desde sep);
    si falta, de la linea 'SYM: ...' del resumen (planes viejos)."""
    out = {}
    plans_dir = os.path.join(base, "plans")
    if not os.path.isdir(plans_dir):
        return out
    for fn in os.listdir(plans_dir):
        m = re.match(r"^(\d{4}-\d{2}-\d{2})-pre-(asia|london|ny)\.json$", fn)
        if not m:
            continue
        date, session = m.group(1), m.group(2)
        try:
            with open(os.path.join(plans_dir, fn), encoding="utf-8") as f:
                plan = json.load(f)
        except Exception:
            continue
        summary = plan.get("summary") or {}
        lines = summary.get("es") if isinstance(summary, dict) else summary
        lines = lines or []
        if isinstance(lines, str):
            lines = [lines]
        insts = plan.get("instruments") or {}
        for sym in _SA_SYMBOLS:
            sig = str(((insts.get(sym) or {}).get("verdict") or {}).get("signal") or "").upper()
            if sig in ("GO", "WAIT", "AVOID"):
                out[(date, session, sym)] = sig
                continue
            for line in lines:
                if line.startswith(sym + ":"):
                    mm = _SA_VERDICT_RE.search(line)
                    if mm:
                        out[(date, session, sym)] = mm.group(1)
                    break
    return out

def session_analyst_cross(pairs, sa_base):
    """Hipotesis de agent-instructions.md #8: las senales de scalp en un
    instrumento marcado AVOID por el Session Analyst rinden peor que las de
    uno en GO/WAIT. Cruza cada par resuelto (fecha + killzone->sesion SA +
    simbolo) contra el veredicto de ese plan y compara E[R]/WR por veredicto."""
    if not sa_base:
        return {"available": False}
    verdicts = _sa_plan_verdicts(sa_base)
    if not verdicts:
        return {"available": False}
    buckets = defaultdict(list)
    matched = 0
    for r in pairs:
        if not (r["resolved"] and r["result"]):
            continue
        session = _SA_KZ_TO_RUNTYPE.get(r["kz"])
        if not session:
            continue
        sym = r["sigId"].split("-")[0]
        v = verdicts.get((r["recvDate"], session, sym))
        if not v:
            continue
        matched += 1
        buckets[v].append(r)
    if matched < 5:
        return {"available": True, "n_matched": matched,
                "note": "muestra insuficiente para cruzar veredicto SA x resultado scalp (join por fecha+killzone+simbolo)"}
    avoid = buckets.get("AVOID", [])
    rest = [r for v, rows in buckets.items() if v != "AVOID" for r in rows]
    by_kind_side = defaultdict(lambda: defaultdict(list))
    for v, rows in buckets.items():
        for r in rows:
            by_kind_side[f"{r['kind']}/{r['side']}"][v].append(r)
    return {
        "available": True,
        "n_matched": matched,
        "by_verdict": {v: seg_metrics(rows) for v, rows in sorted(buckets.items())},
        "by_verdict_ci90": {v: bootstrap_er_ci(rows) for v, rows in sorted(buckets.items())},
        "avoid_vs_rest": {"AVOID": seg_metrics(avoid), "GO_or_WAIT": seg_metrics(rest)},
        "avoid_vs_rest_ci90": {"AVOID": bootstrap_er_ci(avoid), "GO_or_WAIT": bootstrap_er_ci(rest)},
        "by_kind_side": {
            ks: {v: seg_metrics(rows) for v, rows in sorted(vd.items()) if len(rows) >= 5}
            for ks, vd in sorted(by_kind_side.items())
        },
        "by_kind_side_ci90": {
            ks: {v: bootstrap_er_ci(rows) for v, rows in sorted(vd.items()) if len(rows) >= 8}
            for ks, vd in sorted(by_kind_side.items())
        },
        "note": "join por (fecha, killzone->sesion SA asia/london/ny, simbolo); "
                "'Sin KZ' no cruza (sin sesion SA equivalente); veredicto parseado del texto "
                "libre del resumen SA (linea 'SYM: ...'), no de un campo estructurado; "
                "by_verdict_ci90/avoid_vs_rest_ci90 = bootstrap 90% CI de E[R] (null si n<8); "
                "by_kind_side = mismo cruce desglosado por kind/side (solo celdas con n>=5); "
                "by_kind_side_ci90 = bootstrap 90% CI de E[R] por celda kind/side x veredicto "
                "(solo celdas con n>=8, null si bootstrap_er_ci no puede calcular) -- agregado "
                "2026-11-08 porque los playbooks venian recalculando esto a mano cada corrida "
                "sin poder citar un CI90 propio del corte cruzado.",
    }

# ============================================================ MODO SOMBRA
# v1 (2026-09-20): primer borrador del bloque shadowRules que pide
# agent-instructions.md ("Modo sombra"). El agente decide el criterio con
# la evidencia mas robusta que hay hoy (segment_significance + el cruce con
# Session Analyst); analyze.py solo aplica ese criterio y mide. Cuando el
# agente cambie el criterio en una revision semanal, actualiza esta
# constante (no la recalcules a mano fuera de aqui).
SHADOW_RULES_V1 = {
    "version": 6,
    "definedAt": "2026-12-20",
    "criteria": {
        "kind": ["RETEST"],
        "tf_side": ["15/LONG", "15/SHORT"],
        "excludeSaVerdict": [],
    },
    "rationale": (
        "REVISION SEMANAL 2026-12-20 (v5->v6): se retira v5 por el mismo estandar que retiro "
        "v4 -- shadow_weekly.shadow_beats_raw=false 3 semanas cerradas seguidas (W49 empate/"
        "no-bate, W50 pierde, W51 pierde por el margen mas grande de las tres). Se promueve "
        "15/LONG+15/SHORT (en vez del shadow_rules_net_candidate completo de esta semana, que "
        "incluye lo mismo hoy pero SE REDEFINE SOLO cada corrida segun quien sobrevive FDR10 "
        "en ese momento -- no es una regla fija probada hacia adelante, promoverla tal cual "
        "arrastraria ese sesgo de seleccion). 15/LONG y 15/SHORT llevan semanas sobreviviendo "
        "segment_significance NETO de forma estable (ya aparecian los dos en la tabla FDR10 "
        "de reviews/2026-week-48.md: LONG E[R]neto=0.087 CI90=[0.027,0.156] n=1635, SHORT "
        "E[R]neto=0.155 CI90=[0.079,0.238] n=1386) y hoy (2026-12-20) ambos siguen "
        "survives_fdr10=true neto + cross_instrument=universal (LONG CI90net=[0.023,0.147] "
        "n=2131 spread=0.296; SHORT CI90net=[0.076,0.21] n=1756 spread=0.257) -- mismo filtro "
        "de instrument-specific que excluyo 29m/LONG y 29m/SHORT de v1-v5 (ambos siguen "
        "instrument-specific hoy, spread 0.527/0.54). Vigilar 3 semanas cerradas de "
        "shadow_weekly con esta definicion fija antes de dar a v6 por buena; si vuelve a "
        "perder 3 seguidas, no reemplazar por el candidato net completo sin antes congelarlo "
        "el mismo numero de semanas que se le exige a cualquier otro candidato. Ver "
        "reviews/2026-week-51.md para el detalle completo. "
        "Historia v5 (pre-reemplazo, mantenida para trazabilidad): "
        "REVISION SEMANAL 2026-11-22 (v4->v5): se reemplaza el criterio completo. v4 (FDR10 "
        "bruto) incluia 1/2/3 LONG+SHORT; con significancia NETA de costes (agregada desde "
        "2026-11-14) esos mismos segmentos resultaron PERDEDORES NETOS ciertos (1m/2m, "
        "p_net_le_0>=0.998) o inconcluyentes (3m) -- v4 nunca pudo batir al indicador crudo: "
        "shadow_weekly.shadow_beats_raw=false en las 8 semanas cerradas seguidas W40-W47. "
        "shadow_rules_net_candidate (mismo estandar FDR10+universal pero en NETO, viene "
        "calculandose desde 2026-11-14/15 sin sustituir v4, ver reviews/2026-week-46.md: "
        "'se vigila 2-3 lecturas mas antes de promover') bate al crudo en 7 de esas 8 semanas "
        "(unica excepcion W46) -- tras mas de una semana de lecturas sin reversion, se "
        "promueve hoy. segment_significance NETO + cross_instrument=universal da hoy: "
        "5m/SHORT (survives_fdr10=true neto, CI90net=[0.012,0.115] n=3916, universal) y "
        "15m/SHORT (CI90net=[0.076,0.259] n=1069, universal) -- los unicos dos que cumplen "
        "ambos filtros. 29m/LONG y 29m/SHORT tambien sobreviven FDR10 neto pero son "
        "instrument-specific (dominados por YM), igual que en v1-v4 no se incluyen "
        "segmentos instrument-specific. 1m/2m/3m LONG+SHORT y 5m/15m LONG quedan fuera: "
        "no sobreviven FDR10 neto (ver segment_significance y playbook buy-retest.md/"
        "sell-retest.md de hoy). Detalle completo en reviews/2026-week-47.md. "
        "Historia v4 (pre-reemplazo, mantenida para trazabilidad): "
        "REVISION SEMANAL 2026-11-01 (v3->v4): se agrega 3/LONG y 3/SHORT a tf_side. "
        "shadow_weekly venia marcando shadow_beats_raw=false de forma sostenida (W41-W44) "
        "porque desde que aparecieron TF nuevos en el bus (3m/15m/29m, ~2026-10-29) "
        "raw_indicator los incluye pero shadow (criterio v3) no, asi que shadow dejo de ser "
        "un subconjunto distinto de raw -- en las semanas donde el criterio v3 cubre todo "
        "el universo clasico (W36-W43, antes de que 3m/15m/29m tuvieran muestra) shadow_n "
        "era literalmente igual a raw_n (comparacion trivial, nunca puede batir a algo "
        "idéntico a si mismo); en W44 (con los TF nuevos ya con muestra) raw_expR=0.027 > "
        "shadow_expR=0.01 porque las senales nuevas que shadow excluye rinden bien y raw si "
        "las cuenta. De los tres TF nuevos, 3m/RETEST/LONG (n=764, survives_fdr10=true, "
        "CI90=[0.008,0.141]) y 3m/RETEST/SHORT (n=738, survives_fdr10=true, "
        "CI90=[0.04,0.177]) cumplen HOY el mismo estandar que uso la revision v1->v2 para "
        "sumar 2m LONG/5m SHORT (FDR 10% + cross_instrument verdict=universal, spread 0.323 "
        "y 0.327 respectivamente) -- se agregan. 15m (survives_fdr10=false en ambos lados) y "
        "29m (survives_fdr10=true en SHORT pero cross_instrument=instrument-specific, spread "
        "0.916, y sin una sola semana ISO cerrada de historial, todo su n vive en W44) NO "
        "cumplen el estandar todavia -- quedan fuera de v4, igual que 2m LONG/5m SHORT se "
        "quedaron fuera de v1 hasta madurar. Ver reviews/2026-week-44.md para el detalle. "
        "Historia v1/v2/v3 abajo. "
        "REVISION 2026-10-31 (v2->v3): se quita el filtro por veredicto Session Analyst. "
        "Con n=24k cruzados, AVOID rinde E[R] +0.022 (mejor que GO +0.005) y WAIT es el mejor "
        "(+0.043, CI90 limpio, estable desde 2026-09-11); excluir AVOID dejaba la sombra en "
        "+0.036 contra +0.038 del indicador crudo, o sea el filtro restaba. El veredicto SA "
        "es un plan de sesion para el trader, no un filtro de senales scalp: no volver a "
        "excluir por SA salvo que session_analyst_cross muestre AVOID con CI90 negativo "
        "durante 3 semanas. Historia v1/v2 abajo. "
        "kind=RETEST (prioridad 1; INV no tiene ningun segmento con survives_fdr10=true "
        "todavia). REVISION SEMANAL 2026-09-27 (v1->v2): v1 (2026-09-20) limitaba tf_side a "
        "4 segmentos (1/LONG, 1/SHORT, 2/SHORT, 5/LONG) porque 2m LONG y 5m SHORT todavia "
        "cruzaban/rozaban cero en ese momento. Desde entonces segment_significance certifico "
        "ambos de forma sostenida durante varias corridas seguidas (2m LONG desde 2026-09-18, "
        "5m SHORT desde antes) sin ninguna reversion, y hoy los 6 segmentos RETEST (1m/2m/5m x "
        "LONG/SHORT) tienen survives_fdr10=true con CI90 que no cruza cero -- ver "
        "segment_significance de hoy. Se amplia tf_side a los 6 segmentos certificados; la "
        "justificacion vieja de v1 (excluir 2m LONG/5m SHORT por CI90 rozando cero) ya no la "
        "sostiene el dato, quedaba pendiente de esta revision semanal desde 2026-09-24 (ver "
        "playbook buy-retest.md, historico). Se excluyen senales del dia/sesion en un "
        "instrumento con veredicto Session Analyst=AVOID: avoid_vs_rest_ci90.AVOID no es "
        "significativo (p_mean_le_0 alto) mientras GO y WAIT si lo son (session_analyst_cross). "
        "SL/objetivo = el mismo del indicador (3 capas); el SL estructural de "
        "experiments.json (sl-retest-wick) SE APLICO en TradingView el 2026-09-26 pero el feed "
        "sigue registrando el 3-capas como rMultiple (el SL real ya cambio, la medicion "
        "paralela sigue corriendo en sl_origin_vs_layer) -- no se incorpora a la sombra hasta "
        "que haya muestra post-cambio suficiente para decidir si usar rOrig en vez de rMultiple."
    ),
}

def shadow_rules_net_candidate(report):
    """Candidato de SHADOW_RULES NO activo (no sustituye SHADOW_RULES_V1): aplica el
    mismo estandar que se uso para construir v1..v4 (survives_fdr10 + cross_instrument
    universal) pero sobre significancia NETA de costes (COST_TICKS), que existe desde
    2026-11-14 y todavia no se habia usado para redefinir el universo de tf_side de la
    sombra (v1-v4 se construyeron sobre significancia bruta). Se calcula en cada corrida
    para poder comparar su shadow_weekly contra el de SHADOW_RULES_V1 sin comprometerse a
    adoptarlo -- ver reviews/2026-week-46.md: con el standard neto el universo encoge de
    8 a 1 segmento (1er dia de la metrica neta, se vigila 2-3 lecturas mas antes de
    promover a SHADOW_RULES_V1)."""
    sig = report.get("segment_significance") or {}
    ci = report.get("cross_instrument") or {}
    tf_side = []
    for seg, s in sig.items():
        parts = seg.split("/")
        if len(parts) != 3 or parts[1] != "RETEST":
            continue
        tf = parts[0].rstrip("m")
        side = parts[2]
        if s.get("survives_fdr10") and (ci.get(seg) or {}).get("verdict") == "universal":
            tf_side.append(f"{tf}/{side}")
    return {
        "version": "net-candidate",
        "definedAt": report["generatedAt"][:10],
        "criteria": {"kind": ["RETEST"], "tf_side": sorted(tf_side), "excludeSaVerdict": []},
        "rationale": (
            "Candidato NO activo (no sustituye SHADOW_RULES_V1): mismo estandar FDR10 + "
            "cross_instrument=universal que v1-v4, pero sobre significancia NETA de costes "
            "en vez de bruta. Se añade para decidir informado en revision semanal si se "
            "promueve. Ver reviews/2026-week-46.md."
        ),
    }

def _shadow_matcher(rule, sa_base):
    """Devuelve (matches_fn, kinds_ok) para el criterio shadow dado, reusado por
    shadow_rules_apply (acumulado) y shadow_weekly (por semana, gate 3-semanas)."""
    verdicts = _sa_plan_verdicts(sa_base) if sa_base else {}
    seg_ok = set(rule["criteria"]["tf_side"])
    kinds_ok = set(rule["criteria"]["kind"])
    exclude_sa = set(rule["criteria"]["excludeSaVerdict"])

    def sa_verdict(r):
        session = _SA_KZ_TO_RUNTYPE.get(r["kz"])
        if not session:
            return None
        sym = r["sigId"].split("-")[0]
        return verdicts.get((r["recvDate"], session, sym))

    def matches(r):
        if r["kind"] not in kinds_ok:
            return False
        if f"{r['tf']}/{r['side']}" not in seg_ok:
            return False
        if sa_verdict(r) in exclude_sa:
            return False
        return True

    return matches, kinds_ok

def shadow_rules_apply(pairs, sa_base, rule=None):
    rule = rule or SHADOW_RULES_V1
    matches, kinds_ok = _shadow_matcher(rule, sa_base)
    shadow_rows = [r for r in pairs if matches(r)]
    raw_rows = [r for r in pairs if r["kind"] in kinds_ok]
    tier_rows = [r for r in pairs if r["kind"] in kinds_ok and r["tier"] in ("A+", "B")]
    return {
        "rule": rule,
        "shadow": seg_metrics(shadow_rows),
        "shadow_ci90": bootstrap_er_ci(shadow_rows),
        "raw_indicator": seg_metrics(raw_rows),
        "raw_indicator_ci90": bootstrap_er_ci(raw_rows),
        "tier_ap_b_only": seg_metrics(tier_rows),
        "tier_ap_b_only_ci90": bootstrap_er_ci(tier_rows),
        "note": (
            "compara el conjunto de reglas condicionales (shadow) contra (a) el indicador crudo "
            "(todo RETEST) y (b) RETEST tier A+/B solo. Gate peldano 0->1 de execution-ladder.md: "
            "shadow debe batir a raw_indicator en E[R] durante 3 semanas seguidas, n>=60 en el "
            "segmento objetivo. bootstrap_er_ci requiere n>=8, si no devuelve null."
        ),
    }

def shadow_weekly(pairs, sa_base, rule=None):
    """Desglosa shadow vs raw_indicator por semana ISO, para poder verificar a lo
    largo del tiempo el gate de execution-ladder.md peldano 0->1 ('shadow debe batir
    a raw_indicator en E[R] durante 3 semanas seguidas, n>=60'), que shadow_rules_apply
    (acumulado histórico) no puede responder por si solo."""
    rule = rule or SHADOW_RULES_V1
    matches, kinds_ok = _shadow_matcher(rule, sa_base)
    res = [r for r in pairs if r["resolved"] and r["result"]]
    wk = defaultdict(lambda: {"shadow": [], "raw": []})
    for r in res:
        try:
            iso = r["recvDt"].isocalendar()
            wkey = f"{iso[0]}-W{iso[1]:02d}"
        except Exception:
            continue
        if r["kind"] in kinds_ok:
            wk[wkey]["raw"].append(r)
            if matches(r):
                wk[wkey]["shadow"].append(r)
    out = {}
    for wkey in sorted(wk):
        sm = seg_metrics(wk[wkey]["shadow"])
        rm = seg_metrics(wk[wkey]["raw"])
        beats = (sm.get("n", 0) >= 60 and sm.get("expR") is not None and rm.get("expR") is not None
                 and sm["expR"] > rm["expR"])
        out[wkey] = {
            "shadow_n": sm.get("n", 0), "shadow_expR": sm.get("expR"),
            "raw_n": rm.get("n", 0), "raw_expR": rm.get("expR"),
            "shadow_beats_raw": beats,
        }
    return out

# ================================================================= RIGOR
def r_has_v3(rows):
    return any(r.get("ver") in ("v3", "v4") for r in rows)

# ------------------------------------------- modelo gestionado (v4) vs ingenuo
def managed_vs_naive(pairs):
    """Compara el modelo INGENUO (1 contrato, mercado al cierre, primer toque =
    rMultiple) contra el GESTIONADO (escalera de entrada en la zona + parciales
    +1R/+2R/+3R + BE tras +1R + trail = rManaged). Por segmento tf/kind/side."""
    res = [r for r in pairs if r["resolved"] and r["result"] and r.get("rManaged") is not None]
    if len(res) < 5:
        return {"n": len(res), "note": "sin outcomes v4 con rManaged todavia"}

    def blk(rows):
        naive = [r["rMultiple"] for r in rows if r["rMultiple"] is not None]
        mgd = [r["rManaged"] for r in rows if r["rManaged"] is not None]
        off = [r["avgOffTk"] for r in rows if r.get("avgOffTk") is not None]
        full = sum(1 for r in rows if r.get("tranches") == "1111")
        t3p = sum(1 for r in rows if r.get("tranches") in ("1110", "1111"))
        return {
            "n": len(rows),
            "naive_expR": round(st.mean(naive), 3) if naive else None,
            "managed_expR": round(st.mean(mgd), 3) if mgd else None,
            "delta": round(st.mean(mgd) - st.mean(naive), 3) if (naive and mgd) else None,
            "avgEntryBetterTk_p50": _pct(off, .5),
            "fill_t3plus_pct": round(100 * t3p / len(rows), 1),
            "fill_full_pct": round(100 * full / len(rows), 1),
            "m1_rate": round(100 * sum(1 for r in rows if r.get("m1Hit") == 1) / len(rows), 1),
            "m2_rate": round(100 * sum(1 for r in rows if r.get("m2Hit") == 1) / len(rows), 1),
            "m3_rate": round(100 * sum(1 for r in rows if r.get("m3Hit") == 1) / len(rows), 1),
            "beAfterM1_rate": round(100 * sum(1 for r in rows if r.get("beAfterM1") == 1) / len(rows), 1),
        }

    out = {"overall": blk(res), "by_tf_kind_side": {}}
    g = defaultdict(list)
    for r in res:
        g[f"{r['tf']}m/{r['kind']}/{r['side']}"].append(r)
    for k, rs in sorted(g.items()):
        if len(rs) >= 3:
            out["by_tf_kind_side"][k] = blk(rs)
    return out

def sl_origin_vs_layer(pairs):
    """SL de 3 capas (actual) vs SL ESTRUCTURAL. Medicion PARALELA: misma entrada
    y mismos TP, solo cambia donde esta el stop. rMultiple = base SL de 3 capas;
    rOrig = base SL estructural. Nunca cambia la gestion, solo mide cual habria
    rendido mejor fuera de muestra.

    SL estructural (lo pone el Pine, campo `slBasis`):
      candle1    (INVERSION)      -> vela 1 (origen) del FVG: long=su minimo, short=su maximo
      retestBar  (RETEST 2m/5m)   -> mecha de la vela del retest: long=su minimo, short=su maximo
      retestBar2 (RETEST 1m SHORT)-> mecha mas extrema de la vela del retest Y la anterior
    crudo, mecha exacta, sin pad.

    Filas con slOrigTk <= MIN_SLORIG_TK se cuentan en `invalid_geometry` y se excluyen:
    con el SL estructural a 1 tick de la entrada, rOrig = R/riesgo explota (visto en
    2026-10-29: BTCUSDT/ETHUSDT y tambien NQ/GC/YM con slOrigTk=1 dando rOrig de
    cientos o miles -- no son trades reales ganando esa R, es division por un
    denominador casi cero). El SL de 3 capas no sufre esto (tiene piso/buffer); el
    estructural si, en cualquier simbolo. Antes el piso era <=0; se sube a <=1.
    Mira `by_basis`: candle1 / retestBar / retestBar2 son reglas distintas, no las mezcles."""
    MIN_SLORIG_TK = 1
    cand = [r for r in pairs if r["resolved"] and r["result"] and r.get("rOrig") is not None]
    invalid = [r for r in cand if not r.get("slOrigTk") or r["slOrigTk"] <= MIN_SLORIG_TK]
    valid = [r for r in cand if r.get("slOrigTk") and r["slOrigTk"] > MIN_SLORIG_TK]
    # 'legacy' = señales de antes del build retestBar (vela-1 / borde-iFVG). Se ven
    # en by_basis para referencia pero NO cuentan en overall / by_tf_kind_side.
    res = [r for r in valid if r.get("slBasis") != "legacy"]
    inv_by_kind = {}
    for r in invalid:
        k = f"{r['tf']}m/{r['kind']}/{r['side']}"
        inv_by_kind[k] = inv_by_kind.get(k, 0) + 1
    if len(res) < 5:
        gb0 = defaultdict(list)
        for r in valid:
            gb0[r.get("slBasis") or "?"].append(r)
        return {"n": len(res), "invalid_geometry": len(invalid), "invalid_by_seg": inv_by_kind,
                "by_basis_n": {k: len(v) for k, v in sorted(gb0.items())},
                "note": "aun sin muestra util del build retestBar (>0 ticks, no legacy)."}

    def _boot(deltas, iters=2000, seed=999):
        if len(deltas) < 8:
            return [None, None]
        import random
        rnd = random.Random(seed)
        n = len(deltas)
        ms = []
        for _ in range(iters):
            s = [deltas[rnd.randrange(n)] for _ in range(n)]
            ms.append(sum(s) / n)
        ms.sort()
        return [round(ms[int(.05 * iters)], 3), round(ms[int(.95 * iters)], 3)]

    def blk(rows):
        layer = [r["rMultiple"] for r in rows if r["rMultiple"] is not None]
        orig = [r["rOrig"] for r in rows if r["rOrig"] is not None]
        paired = [(r["rMultiple"], r["rOrig"]) for r in rows
                  if r["rMultiple"] is not None and r["rOrig"] is not None]
        deltas = [o - l for l, o in paired]
        # NET of costs: each stop pays COST_TICKS / its own stop in ticks (a 2-tick stop pays 1R)
        def _c(r, tk):
            return COST_TICKS.get(r["sigId"].split("-")[0], COST_TICKS["default"]) / tk if tk and tk > 0 else 0.0
        pn = [r for r in rows if r["rMultiple"] is not None and r["rOrig"] is not None]
        dnet = [(_day(r), (r["rOrig"] - _c(r, r.get("slOrigTk"))) - (r["rMultiple"] - _c(r, r.get("slTk")))) for r in pn]
        cinet = _day_ci(dnet) or {}
        slt = [r["slTk"] for r in rows if r.get("slTk")]
        slot = [r["slOrigTk"] for r in rows if r.get("slOrigTk")]
        wider = sum(1 for r in rows if r.get("slOrigTk") and r.get("slTk") and r["slOrigTk"] > r["slTk"])
        win_layer = sum(1 for r in rows if r["result"] in ("TP1", "TP2"))
        win_orig = sum(1 for r in rows if r.get("resOrig") in ("TP1", "TP2"))
        saved = sum(1 for r in rows if r["result"] == "SL" and r.get("resOrig") in ("TP1", "TP2"))
        caused = sum(1 for r in rows if r["result"] in ("TP1", "TP2") and r.get("resOrig") == "SL")
        ci = _boot(deltas)
        return {
            "n": len(rows),
            "layer_expR": round(st.mean(layer), 3) if layer else None,
            "orig_expR": round(st.mean(orig), 3) if orig else None,
            "delta_orig_minus_layer": round(st.mean(deltas), 3) if deltas else None,
            "delta_ci90": ci,
            "delta_beats_zero": (ci[0] is not None and ci[0] > 0),
            "delta_below_zero": (ci[1] is not None and ci[1] < 0),
            "layer_expRnet": round(st.mean(r["rMultiple"] - _c(r, r.get("slTk")) for r in pn), 3) if pn else None,
            "orig_expRnet": round(st.mean(r["rOrig"] - _c(r, r.get("slOrigTk")) for r in pn), 3) if pn else None,
            "orig_medianRnet": round(st.median(r["rOrig"] - _c(r, r.get("slOrigTk")) for r in pn), 3) if pn else None,
            "delta_net": cinet.get("mean"), "delta_net_ci90_days": cinet.get("ci90"),
            "delta_net_beats_zero": bool(cinet.get("ci90") and cinet["ci90"][0] > 0),
            "delta_net_below_zero": bool(cinet.get("ci90") and cinet["ci90"][1] < 0),
            "layer_wrTP1": round(100 * win_layer / len(rows), 1),
            "orig_wrTP1": round(100 * win_orig / len(rows), 1),
            "slTk_p50": _pct(slt, .5), "slOrigTk_p50": _pct(slot, .5),
            "orig_wider_pct": round(100 * wider / len(rows), 1),
            "orig_saved_from_SL": saved,
            "orig_caused_SL": caused,
        }

    out = {"overall": blk(res), "note": "overall/by_tf_kind_side = solo build retestBar (legacy excluido)",
           "invalid_geometry": len(invalid), "invalid_by_seg": inv_by_kind,
           "by_basis": {}, "by_tf_kind_side": {}}
    gb = defaultdict(list)
    for r in valid:
        gb[r.get("slBasis") or "?"].append(r)
    for k, rs in sorted(gb.items()):
        out["by_basis"][k] = blk(rs) if len(rs) >= 5 else {"n": len(rs)}
    # Robust version for alerts: structural stop >= MIN_STOP_ATR1M x ATR(1m). Tiny stops (1-3 ticks)
    # turn a few winners into tens of R and carry the gross mean (2026-11-21 review).
    MIN_STOP_ATR1M = 0.3
    def _stop_atr(r):
        try:
            tick = abs(r["entry"] - r["sl"]) / r["slTk"]
            return r["slOrigTk"] * tick / r["atr1m"]
        except Exception:
            return None
    out["min_stop_atr1m"] = MIN_STOP_ATR1M
    out["by_basis_min_stop"] = {}
    for k, rs in sorted(gb.items()):
        big = [r for r in rs if (_stop_atr(r) or 0) >= MIN_STOP_ATR1M]
        out["by_basis_min_stop"][k] = blk(big) if len(big) >= 5 else {"n": len(big)}
    g = defaultdict(list)
    for r in res:
        g[f"{r['tf']}m/{r['kind']}/{r['side']}"].append(r)
    for k, rs in sorted(g.items()):
        if len(rs) >= 5:
            out["by_tf_kind_side"][k] = blk(rs)

    # since_change: validacion emparejada (mismo par, rOrig vs rMultiple
    # simultaneos) restringida a recvDate >= changeDate de un experimento
    # "applied" de este mismo parametro. A diferencia de eval_experiments()/
    # prediction_scoreboard() -- que comparan expR de rMultiple antes vs
    # despues del cambio, un numero que NO puede reflejar el efecto del
    # cambio de SL porque rMultiple siempre se calcula con el stop de 3
    # capas sin importar cual input este activo en el Pine (ver appliedNote
    # del experimento) -- esto compara rOrig contra rMultiple EN LA MISMA
    # ventana post-cambio, por lo que aisla el efecto real sin mezclarlo con
    # el regimen de mercado del periodo. Es la lectura que de verdad valida
    # o refuta el experimento fuera de muestra temporal.
    try:
        with open(os.path.join(ROOT, "experiments.json")) as f:
            _exps = json.load(f).get("experiments", [])
    except Exception:
        _exps = []
    since = {}
    for e in _exps:
        if e.get("param") == "sl_basis_retest" and e.get("status") == "applied" and e.get("changeDate"):
            cd = e["changeDate"]
            rows_since = [r for r in res if r["recvDate"] >= cd]
            gS = defaultdict(list)
            for r in rows_since:
                gS[f"{r['tf']}m/{r['kind']}/{r['side']}"].append(r)
            by_seg = {k: blk(rs) for k, rs in sorted(gS.items()) if len(rs) >= 5}
            # 2026-11-22: igual que by_basis_min_stop, pero por segmento y solo ventana
            # since_change. by_tf_kind_side (arriba) no filtra stops <0.3 ATR y por eso
            # certificaba 11/12 segmentos con el metodo viejo (ver reviews/2026-11-21-
            # inv-candle1.md); este corte es el que hay que leer para decidir por segmento.
            rows_since_big = [r for r in rows_since if (_stop_atr(r) or 0) >= MIN_STOP_ATR1M]
            gSb = defaultdict(list)
            for r in rows_since_big:
                gSb[f"{r['tf']}m/{r['kind']}/{r['side']}"].append(r)
            by_seg_min_stop = {k: blk(rs) for k, rs in sorted(gSb.items()) if len(rs) >= 5}
            since = {"changeDate": cd, "n": len(rows_since), "by_tf_kind_side": by_seg,
                     "by_tf_kind_side_min_stop": by_seg_min_stop,
                     "min_stop_atr1m": MIN_STOP_ATR1M,
                     "note": "emparejado (rOrig vs rMultiple) solo con recvDate >= changeDate; "
                             "compara contra by_tf_kind_side (todo el historico) para ver si el "
                             "efecto se mantiene, se encoge (optimismo in-sample esperable) o se "
                             "invierte en la ventana nueva. NO confundir con prediction_scoreboard. "
                             "by_tf_kind_side_min_stop excluye stops estructurales <0.3 ATR(1m) y "
                             "es NETO -- es el corte de confianza, by_tf_kind_side es solo referencia "
                             "(inflado por artefactos de stop de 1-3 ticks, ver 2026-11-21/22)."}
            break
    out["since_change"] = since
    return out

def bootstrap_er_ci(rows, iters=2000, seed=12345):
    """E[R] CI90, gross and net (after COST_TICKS), with a DAY-CLUSTERED bootstrap: whole
    trading days are resampled, because signals of the same day (6 TF x 7 symbols, often the
    same move) are not independent and a per-signal bootstrap gives CIs that are too narrow."""
    import random
    res = [r for r in rows if r["resolved"] and r["rMultiple"] is not None]
    if len(res) < 8:
        return None
    days = defaultdict(lambda: [0.0, 0.0, 0])
    for r in res:
        d = days[_day(r)]; d[0] += r["rMultiple"]; d[1] += r_net(r); d[2] += 1
    blocks = list(days.values()); nb = len(blocks)
    rnd = random.Random(seed); mg, mn = [], []
    for _ in range(iters):
        sg = sn = 0.0; k = 0
        for _ in range(nb):
            b = blocks[rnd.randrange(nb)]; sg += b[0]; sn += b[1]; k += b[2]
        mg.append(sg / k); mn.append(sn / k)
    mg.sort(); mn.sort()
    q = lambda m: [round(m[int(.05 * iters)], 3), round(m[int(.95 * iters)], 3)]
    n = len(res)
    return {"expR": round(sum(b[0] for b in blocks) / n, 3), "ci90": q(mg),
            "p_mean_le_0": round(sum(1 for m in mg if m <= 0) / iters, 3),
            "expRnet": round(sum(b[1] for b in blocks) / n, 3), "ci90net": q(mn),
            "p_net_le_0": round(sum(1 for m in mn if m <= 0) / iters, 3),
            "n": n, "days": nb, "ci_method": "day-clustered bootstrap"}

def _day_ci(vals_by_row, iters=2000, seed=4242):
    """mean + day-clustered bootstrap CI90 of (day, value) pairs."""
    import random
    days = defaultdict(lambda: [0.0, 0])
    for d, v in vals_by_row:
        days[d][0] += v; days[d][1] += 1
    blocks = list(days.values()); nb = len(blocks)
    n = sum(b[1] for b in blocks)
    if n < 8:
        return None
    rnd = random.Random(seed); ms = []
    for _ in range(iters):
        sm = 0.0; k = 0
        for _ in range(nb):
            b = blocks[rnd.randrange(nb)]; sm += b[0]; k += b[1]
        ms.append(sm / k)
    ms.sort()
    return {"mean": round(sum(b[0] for b in blocks) / n, 3),
            "ci90": [round(ms[int(.05 * iters)], 3), round(ms[int(.95 * iters)], 3)], "n": n, "days": nb}

def retest_stop_compare(pairs):
    """RETEST: SL de 3 capas (rMultiple) vs mecha del retest (rOrig) vs vela 1 del FVG (rC1).
    Misma entrada y mismos TP. Todo NETO de COST_TICKS (coste / ticks de SU stop) con IC por dias.
    Comparacion pareada sobre las filas donde los tres stops tienen R; la geometria invalida de
    vela 1 (slC1Tk <= 0 o resC1 = INVALID) se cuenta aparte. Solo outcomes del build con slC1."""
    def cost(r, tk):
        sym = (r.get("sigId") or "").split("-")[0]
        return COST_TICKS.get(sym, COST_TICKS["default"]) / tk if tk and tk > 0 else None
    rows = [r for r in pairs if r["resolved"] and r["kind"] == "RETEST" and r.get("resC1")]
    groups = defaultdict(list)
    for r in rows:
        groups[f"{r['tf']}m/{r['side']}"].append(r); groups["ALL"].append(r)
    out = {}
    for k, rs in sorted(groups.items()):
        inv = [r for r in rs if r.get("resC1") == "INVALID" or (r.get("slC1Tk") is not None and r["slC1Tk"] <= 0)]
        inv_ids = {id(r) for r in inv}
        tiny = [r for r in rs if r.get("slC1Tk") is not None and 0 < r["slC1Tk"] <= 3]
        ok = [r for r in rs if id(r) not in inv_ids and r.get("rC1") is not None and r.get("rOrig") is not None
              and r.get("rMultiple") is not None and (r.get("slOrigTk") or 0) > 0 and (r.get("slTk") or 0) > 0
              and (r.get("slC1Tk") or 0) > 0]
        def net(fr, ftk):
            return _day_ci([(_day(r), r[fr] - cost(r, r[ftk])) for r in ok])
        out[k] = {"n_new_build": len(rs), "invalid_geometry": len(inv),
                  "invalid_pct": round(100 * len(inv) / len(rs), 1) if rs else None,
                  "slC1_1to3tk": len(tiny), "n_paired": len(ok),
                  "layer3_net": net("rMultiple", "slTk"), "retestWick_net": net("rOrig", "slOrigTk"),
                  "candle1_net": net("rC1", "slC1Tk"),
                  "slTk_p50": {"layer3": _pct([r["slTk"] for r in ok], .5),
                               "retestWick": _pct([r["slOrigTk"] for r in ok], .5),
                               "candle1": _pct([r["slC1Tk"] for r in ok], .5)}}
    return out

def fdr_bh(pvals, q=0.10):
    """Benjamini-Hochberg. keep[i]=True si se rechaza H0 con FDR<=q."""
    m = len(pvals)
    if m == 0:
        return []
    order = sorted(range(m), key=lambda i: pvals[i])
    thresh = 0
    for rank, i in enumerate(order, 1):
        if pvals[i] <= (rank / m) * q:
            thresh = rank
    keep = [False] * m
    for rank, i in enumerate(order, 1):
        if rank <= thresh:
            keep[i] = True
    return keep

def _wk(dt):
    try:
        y, w, _ = dt.isocalendar(); return f"{y}-W{w:02d}"
    except Exception:
        return "?"

def walk_forward(pairs, test_weeks=2):
    """Split temporal honesto: entrena con todo menos las ultimas test_weeks
    semanas, evalua en esas. El E[R] fuera de muestra es el numero que cuenta."""
    res = sorted([r for r in pairs if r["resolved"] and r["result"]], key=lambda r: r["recvDt"])
    if len(res) < 60:
        return {"ready": False, "n": len(res), "need": 60}
    weeks = sorted({_wk(r["recvDt"]) for r in res})
    if len(weeks) < test_weeks + 2:
        return {"ready": False, "reason": "pocas semanas", "weeks": len(weeks)}
    cut = set(weeks[-test_weeks:])
    train = [r for r in res if _wk(r["recvDt"]) not in cut]
    test = [r for r in res if _wk(r["recvDt"]) in cut]
    out = {"ready": True, "trainN": len(train), "testN": len(test), "testWeeks": sorted(cut)}
    mdl = logistic_model(train, min_n=80)
    if mdl.get("fitted"):
        stats = _stdz(train)
        def vec(r):
            return [((r[f] - stats[f][0]) / stats[f][1]) if r[f] is not None else 0.0 for f in FEATURES]
        w = {c["feature"]: c["weight"] for c in mdl["coefficients"]}
        wl = [w[f] for f in FEATURES]; b = mdl["bias"]; preds = []
        for r in test:
            z = b + sum(wj * xj for wj, xj in zip(wl, vec(r)))
            p = 1.0 / (1.0 + math.exp(-max(-30, min(30, z))))
            preds.append((p, 1.0 if r["result"] in ("TP1", "TP2") else 0.0))
        if preds:
            out["model_oos_brier"] = round(st.mean((p - y) ** 2 for p, y in preds), 4)
            out["model_oos_n"] = len(preds)
    if r_has_v3(train) and r_has_v3(test):
        sch = {
            "nextLevel": lambda r: r["rMultiple"],
            "fixed_1_5R": lambda r: 1.5 if r["hit15R"] == 1 else (-1.0 if r["result"] == "SL" else (r["rMultiple"] or 0.0)),
            "fixed_2R": lambda r: 2.0 if r["hit2R"] == 1 else (-1.0 if r["result"] == "SL" else (r["rMultiple"] or 0.0)),
        }
        def mer(rows, fn):
            xs = [fn(r) for r in rows if fn(r) is not None]
            return st.mean(xs) if xs else None
        trs = {k: mer(train, fn) for k, fn in sch.items()}
        cand = [k for k in trs if trs[k] is not None]
        if cand:
            best = max(cand, key=lambda k: trs[k])
            oos = mer(test, sch[best])
            out["best_scheme_in_sample"] = {"scheme": best, "trainExpR": round(trs[best], 3)}
            out["best_scheme_oos_expR"] = round(oos, 3) if oos is not None else None
    return out

def per_segment_significance(pairs):
    """Bootstrap p-value (mean R <= 0) por segmento + FDR sobre todos ellos."""
    segs = defaultdict(list)
    for r in pairs:
        if r["resolved"] and r["result"]:
            segs[f"{r['tf']}m/{r['kind']}/{r['side']}"].append(r)
    rows = []
    for k, rs in sorted(segs.items()):
        ci = bootstrap_er_ci(rs)
        if ci:
            rows.append((k, ci))
    if not rows:
        return {}
    # FDR on NET E[R] (after costs) with day-clustered p-values; gross kept for reference.
    keep = fdr_bh([c["p_net_le_0"] for _, c in rows], q=0.10)
    keep_g = fdr_bh([c["p_mean_le_0"] for _, c in rows], q=0.10)
    return {k: {**c, "survives_fdr10": bool(kp), "survives_fdr10_gross": bool(kg)}
            for (k, c), kp, kg in zip(rows, keep, keep_g)}

# ----------------------------------------------------------- regime clusters
def _kmeans(V, k, iters=60, seed=7):
    import random
    rnd = random.Random(seed)
    C = [V[i][:] for i in rnd.sample(range(len(V)), k)]
    assign = [0] * len(V)
    for _ in range(iters):
        changed = False
        for i, v in enumerate(V):
            d = [sum((a - b) ** 2 for a, b in zip(v, c)) for c in C]
            a = d.index(min(d))
            if a != assign[i]:
                assign[i] = a; changed = True
        for j in range(k):
            pts = [V[i] for i in range(len(V)) if assign[i] == j]
            if pts:
                C[j] = [sum(col) / len(col) for col in zip(*pts)]
        if not changed:
            break
    return assign, C

def regime_clusters(pairs, k=4, min_n=60):
    res = [r for r in pairs if r["resolved"] and r["result"]]
    if len(res) < min_n:
        return {"ready": False, "n": len(res), "need": min_n}
    stats = _stdz(res)
    V = [[((r[f] - stats[f][0]) / stats[f][1]) if r[f] is not None else 0.0 for f in FEATURES] for r in res]
    assign, C = _kmeans(V, k)
    out = {"ready": True, "k": k, "clusters": []}
    for j in range(k):
        members = [res[i] for i in range(len(res)) if assign[i] == j]
        if not members:
            continue
        m = seg_metrics(members)
        centroid = {FEATURES[fi]: round(C[j][fi], 2) for fi in range(len(FEATURES))}
        top = sorted(centroid.items(), key=lambda t: -abs(t[1]))[:4]
        out["clusters"].append({"id": j, "n": m["n"], "wrTP1": m.get("wrTP1"),
                                "expR": m.get("expR"), "pf": m.get("pf"),
                                "defining_features": {kk: vv for kk, vv in top}})
    out["clusters"].sort(key=lambda c: -(c["expR"] or -9))
    return out

# --------------------------------------------- consistencia entre instrumentos
def cross_instrument(pairs):
    key = lambda r: f"{r['tf']}m/{r['kind']}/{r['side']}"
    grp = defaultdict(lambda: defaultdict(list))
    for r in pairs:
        if r["resolved"] and r["result"]:
            grp[key(r)][r["sigId"].split("-")[0]].append(r)
    out = {}
    for seg, bysym in sorted(grp.items()):
        parts = {s: seg_metrics(rs) for s, rs in bysym.items() if seg_metrics(rs)["n"] >= 3}
        if len(parts) < 2:
            continue
        ers = [m["expR"] for m in parts.values() if m.get("expR") is not None]
        spread = round(max(ers) - min(ers), 3) if len(ers) >= 2 else None
        out[seg] = {"symbols": {s: {"n": m["n"], "wrTP1": m.get("wrTP1"), "expR": m.get("expR")}
                                for s, m in parts.items()},
                    "expR_spread": spread,
                    "verdict": "universal" if (spread is not None and spread < 0.4)
                               else "instrument-specific" if spread is not None else "n/d"}
    return out

# -------------------------------------------------------------- news context
def news_context(pairs, sa):
    """Marca minsToNews usando calendar.json local y/o el feed del Session Analyst.
    calendar.json: {"events":[{"ts":<ms UTC>,"impact":"high","name":"CPI"}, ...]}"""
    events = []
    try:
        with open(os.path.join(ROOT, "calendar.json"), encoding="utf-8") as f:
            events += [e for e in json.load(f).get("events", []) if e.get("impact") == "high"]
    except Exception:
        pass
    mkt = (sa or {}).get("market") or {}
    news = mkt.get("news")
    feed_events = (news.get("events") if isinstance(news, dict) else news) or mkt.get("events") or []
    for e in feed_events:
        if not isinstance(e, dict):
            continue
        ts = e.get("ts") or e.get("timestamp")
        if ts and (e.get("impact") in ("high", "High", "HIGH") or e.get("importance") == 3):
            events.append({"ts": int(ts), "name": e.get("name") or e.get("title") or "?"})
    if not events:
        return {"available": False}
    near, far = [], []
    for r in pairs:
        if not (r["resolved"] and r["result"]):
            continue
        ts = None
        try:
            ts = int(r["recvDt"].timestamp() * 1000)
        except Exception:
            pass
        if ts is None:
            continue
        dmin = min(abs(ts - e["ts"]) / 60000.0 for e in events)
        (near if dmin <= 30 else far).append(r)
    return {"available": True, "n_events": len(events),
            "near_news_30m": seg_metrics(near), "away_from_news": seg_metrics(far)}

# ------------------------------------------------------ prediction scoreboard
def prediction_scoreboard(pairs):
    """predictions.jsonl: una linea por propuesta semanal aplicada.
    {week, param, from, to, segment:{...}, appliedDate, predictedDeltaER}
    Se puntua el error |real - predicho| para las que tienen 20+ post-muestras."""
    path = os.path.join(ROOT, "predictions.jsonl")
    preds = _load_jsonl(path)
    if not preds:
        return {"n": 0, "note": "sin predictions.jsonl todavia"}
    scored = []
    for p in preds:
        seg = p.get("segment", {})
        ad = p.get("appliedDate")
        if not ad:
            scored.append({**p, "status": "pending-apply"}); continue
        def match(r):
            return all(str(r.get(k)) == str(v) for k, v in seg.items())
        before = [r for r in pairs if r["resolved"] and r["result"] and match(r) and r["recvDate"] < ad]
        after = [r for r in pairs if r["resolved"] and r["result"] and match(r) and r["recvDate"] >= ad]
        mb, ma = seg_metrics(before), seg_metrics(after)
        if ma["n"] >= 20 and mb["n"] >= 10 and mb.get("expR") is not None and ma.get("expR") is not None:
            real = round(ma["expR"] - mb["expR"], 3)
            err = round(abs(real - (p.get("predictedDeltaER") or 0)), 3)
            scored.append({**p, "status": "scored", "realDeltaER": real, "absError": err,
                           "afterN": ma["n"]})
        else:
            scored.append({**p, "status": "accruing", "afterN": ma["n"]})
    done = [s for s in scored if s["status"] == "scored"]
    return {"n": len(preds), "scored": len(done),
            "mae_deltaER": round(st.mean(s["absError"] for s in done), 3) if done else None,
            "hit_direction_rate": round(100 * sum(1 for s in done
                                        if (s["realDeltaER"] > 0) == ((s.get("predictedDeltaER") or 0) > 0))
                                        / len(done), 1) if done else None,
            "detail": scored}

# --------------------------------------------------------------- dataset + alerts
def dataset_rows(pairs):
    keep = ["sigId", "tf", "kind", "side", "tier", "kz", "ver", "recvDate", "resolved",
            "result", "rMultiple", "barsToResolve", "mfeTk", "maeTk", "mfeBeforeSLTk",
            "maxRbeforeSL", "entry", "slTk", "tp1Tk", "rr1", "entryZoneTk", "biasScore",
            "aligned", "chopIdx", "chop", "trend", "nearEdge", "nearTk", "stretchAtr",
            "structDir", "emaStack", "rvol", "atrPctUsed", "remTk", "hourNY", "dow",
            "atr1m", "atr5m", "adr", "hit1R", "hit15R", "hit2R", "hit3R", "revAfterSL",
            "slOrigTk", "resOrig", "rOrig", "slOrigHit", "barsResolveOrig"]
    return [{k: r.get(k) for k in keep} for r in pairs if r["resolved"] and r["result"]]

def material_alerts(rep, prev_state=None):
    """Cambios que merecen que Jesus se entere. El agente los pone al frente."""
    a = []
    t = rep["totals"]
    # huerfanos: solo alertar si SUBEN vs la corrida previa, o si el % es alto.
    # un stock estable de huerfanos = artefacto de recompilar el indicador
    # (señal en barra historica no dispara alert, su outcome si) -> no es fallo.
    sid = rep.get("sigid_integrity", {}) or {}
    sid_sig, sid_out = sid.get("signals", {}), sid.get("outcomes", {})
    # Since 2026-10-10 build_pairs() keeps every occurrence of a repeated sigId and pairs by
    # time, so a collision no longer loses or mis-dates a trade. Not an alert anymore; the
    # counts stay in report.sigid_integrity for reference.
    fresh = rep.get("data_freshness", {}) or {}
    hrs = fresh.get("hours_since_latest_raw_file")
    if hrs is not None and hrs > 20:
        a.append(f"INGESTA: ningun commit nuevo en signals/outcomes desde {fresh.get('latest_raw_commit_at')} "
                 f"({hrs}h, fuente={fresh.get('source')}). Puede ser fin de semana/feriado (ver calendar.json) o "
                 f"un corte real de la cadena TradingView->Netlify->git -- confirmar contra el bus hermano "
                 f"(session-analyst-bus) antes de escalar a Jesus.")
    tfs = rep.get("tf_silence", {}) or {}
    for tf_label, v in sorted(tfs.items()):
        if tf_label in TF_OFF_ON_PURPOSE:
            continue
        if v.get("totalN", 0) >= 500 and v.get("gapDaysVsFreshestTf", 0) >= 5:
            a.append(f"PIPELINE: tf={tf_label} sin ningun signal nuevo desde {v.get('lastSignalDate')} "
                     f"({v['gapDaysVsFreshestTf']} dias de hueco vs el tf mas fresco del bus; "
                     f"{v.get('totalN')} pares historicos en este tf). Confirmar con Jesus si apago este tf "
                     f"a proposito en TradingView (ej. tras una regla EVITAR del playbook) o si es un corte "
                     f"del pipeline especifico de ese grafico.")
    orph = t["orphan_outcomes"]
    prev_orph = (prev_state or {}).get("totals", {}).get("orphan_outcomes", orph)
    resolved = max(1, t.get("pairs_resolved", 0) + orph)
    if orph > prev_orph + 3:
        a.append(f"ORFANOS: subieron a {orph} (+{orph - prev_orph}). Revisar pipeline Pine/ingest si sigue subiendo sin recompilar.")
    elif orph / resolved > 0.08 and orph >= 10:
        a.append(f"ORFANOS: {orph} ({round(100*orph/resolved,1)}% de los outcomes). Suele ser recompilaciones del indicador; vigilar que no crezca.")
    dw = rep.get("decay_weekly", {})
    wk = sorted(dw)
    if len(wk) >= 4:
        recent = dw[wk[-1]].get("wrTP1")
        base = st.mean([dw[w].get("wrTP1") for w in wk[-4:-1] if dw[w].get("wrTP1") is not None] or [0])
        if recent is not None and base and recent < base - 15:
            a.append(f"DECAIMIENTO: WR TP1 semana {wk[-1]} = {recent}% vs media previa {round(base,1)}% (-{round(base-recent,1)} pts).")
    sct = rep.get("sl_post_mortem_weekly_trend", {}) or {}
    sct_wk = sorted(sct)
    if len(sct_wk) >= 4:
        cur_w = sct_wk[-1]
        cur_pct = sct[cur_w].get("causes_pct", {}) or {}
        prev_wks = sct_wk[-4:-1]
        all_causes = set(cur_pct) | {c for w in prev_wks for c in (sct[w].get("causes_pct") or {})}
        for c in all_causes:
            cur_v = cur_pct.get(c, 0.0)
            prev_vs = [sct[w].get("causes_pct", {}).get(c, 0.0) for w in prev_wks]
            base = st.mean(prev_vs) if prev_vs else 0.0
            if cur_v >= base + 15 and sct[cur_w].get("n_losses", 0) >= 20:
                a.append(f"SL CAUSA: '{c}' salta a {cur_v}% de las perdidas en {cur_w} "
                         f"vs media {round(base,1)}% de las 3 semanas previas ({', '.join(prev_wks)}). "
                         f"Ver sl_post_mortem_weekly_trend -- puede ser una causa nueva dominante, o (si el "
                         f"segmento que la dispara en realidad rinde bien, ej. aligned=0 en by_aligned) una "
                         f"etiqueta que crece de muestra sin ser el problema real.")
    for e in rep.get("experiments", []):
        if e.get("verdict") == "confirmed":
            a.append(f"EXPERIMENTO CONFIRMADO: {e.get('param')} {e.get('from')}->{e.get('to')} ({e.get('id')}).")
        if e.get("verdict") == "rejected":
            a.append(f"EXPERIMENTO RECHAZADO (revertir): {e.get('param')} {e.get('from')}->{e.get('to')} ({e.get('id')}).")
    wf = rep.get("walk_forward", {})
    if wf.get("ready") and wf.get("best_scheme_oos_expR") is not None:
        base = (rep.get("counterfactual", {}) or {}).get("baseline_nextLevel_expR")
        if base is not None and wf["best_scheme_oos_expR"] > base + 0.1:
            a.append(f"GESTION: '{wf['best_scheme_in_sample']['scheme']}' bate al siguiente-nivel fuera de muestra "
                     f"({wf['best_scheme_oos_expR']} vs {base}).")
    g = rep.get("gate", {})
    if g.get("fullyReady"):
        a.append(f"GATE: {g.get('segment')} cumple el gate de ejecucion COMPLETO (numerico + 3 semanas "
                 f"estables + SL mitigado por experimento confirmado). Revisar escalera para subir de peldano.")
    elif g.get("readyForLive"):
        a.append(f"GATE: {g.get('segment')} cumple el chequeo numerico agregado (n/PF/WR) pero NO el gate "
                 f"completo todavia -- weeklyStable3={g.get('weeklyStable3')}, "
                 f"slCauseMitigated={g.get('slCauseMitigated')}. Es un near-miss a vigilar, no subir de peldano.")
    mv = (rep.get("managed_vs_naive", {}) or {}).get("overall", {})
    if mv.get("n", 0) >= 30 and mv.get("delta") is not None and abs(mv["delta"]) >= 0.15:
        verbo = "bate a" if mv["delta"] > 0 else "pierde contra"
        a.append(f"GESTION: el modelo escalera+parciales {verbo} el ingenuo "
                 f"({mv.get('managed_expR')} vs {mv.get('naive_expR')} E[R], n {mv['n']}).")
    # nota: el Pine aun no emite slBasis="retestBar2" para 1m SHORT (no visto en
    # los datos todavia) -> "retestBar" hoy mezcla 1m/2m/5m, no solo "2m/5m".
    # revisar este label si retestBar2 empieza a aparecer en signals/*.jsonl.
    _sl_label = {"retestBar": "SL en la mecha de la vela del retest",
                 "retestBar2": "SL en la mecha del retest + vela previa (1m short)",
                 "candle1": "SL en la vela 1 del FVG (inversion)"}
    # NET of costs, day-clustered CI, structural stop >= min_stop_atr1m x ATR(1m) (by_basis_min_stop)
    _slv = rep.get("sl_origin_vs_layer", {}) or {}
    for _bk, _bv in (_slv.get("by_basis_min_stop", {}) or {}).items():
        if not isinstance(_bv, dict) or _bv.get("n", 0) < 30 or _bv.get("delta_net") is None:
            continue
        _lab = _sl_label.get(_bk, _bk)
        _tail = (f"(E[R] neto {_bv.get('orig_expRnet')} vs {_bv.get('layer_expRnet')}, mediana {_bv.get('orig_medianRnet')}, "
                 f"delta neto {_bv['delta_net']} CI90 por dias {_bv.get('delta_net_ci90_days')}, n {_bv['n']}, "
                 f"stop >= {_slv.get('min_stop_atr1m')} ATR 1m)")
        if _bv.get("delta_net_beats_zero"):
            a.append(f"SL: {_lab} BATE al de 3 capas fuera de ruido {_tail}. Candidato para experiments.json + revision semanal.")
        elif _bv.get("delta_net_below_zero"):
            a.append(f"SL: {_lab} rinde PEOR que el de 3 capas {_tail}. Mantener el actual ahi.")
    sac = rep.get("session_analyst_cross", {}) or {}
    for _v, _ci in (sac.get("by_verdict_ci90", {}) or {}).items():
        if not _ci or _ci.get("n", 0) < 30:
            continue
        lo, hi = _ci["ci90"]
        if lo > 0 or hi < 0:
            signo = "MEJOR" if lo > 0 else "PEOR"
            a.append(f"SESSION ANALYST: senales scalp con veredicto SA={_v} rinden {signo} de forma no-random "
                     f"(E[R] {_ci['expR']} CI90 {_ci['ci90']}, n {_ci['n']}). "
                     f"{'Contrario a' if (_v == 'AVOID') == (lo > 0) else 'Consistente con'} la hipotesis original de agent-instructions.md.")
    # since_change (medicion pareada rOrig-vs-rMultiple SOLO en la ventana post-cambio,
    # ver nota en sl_origin_vs_layer): si un parametro "applied" certificaba fuerte en
    # by_basis (todo el historico, mezcla pre+post cambio) pero la mayoria de sus
    # segmentos con potencia razonable (n>=100) no confirman (CI90 cruza cero) en la
    # ventana since_change, el optimismo in-sample se esta encogiendo -> avisar antes
    # de llamarlo "cambio del mes" confirmado otra vez.
    since = (rep.get("sl_origin_vs_layer", {}) or {}).get("since_change", {}) or {}
    since_segs = since.get("by_tf_kind_side", {}) or {}
    powered = {k: v for k, v in since_segs.items() if v.get("n", 0) >= 100}
    if powered:
        confirmed = [k for k, v in powered.items() if v.get("delta_beats_zero")]
        reversed_ = [k for k, v in powered.items() if v.get("delta_below_zero")]
        if len(confirmed) < len(powered) / 2:
            verbo = "sigue" if len(confirmed) == 1 else "siguen"
            a.append(f"EXPERIMENTO: el efecto de sl_basis_retest se encoge desde que se aplico "
                     f"({since.get('changeDate')}): de {len(powered)} segmentos con n>=100 post-cambio, "
                     f"solo {len(confirmed)} {verbo} confirmando (CI90 no cruza cero) y {len(reversed_)} se "
                     f"invierten -- ver since_change vs by_basis (historico completo). No revertir sin mas "
                     f"evidencia, pero no tratar como confirmado fuera del/los segmento(s) que si certifican.")
    psb = rep.get("prediction_scoreboard", {}) or {}
    if (psb.get("scored") or 0) >= 4 and psb.get("hit_direction_rate") is not None and psb["hit_direction_rate"] < 50:
        a.append(f"METODO: tus predicciones de direccion aciertan {psb['hit_direction_rate']}% "
                 f"(peor que un volado, n={psb['scored']}, MAE={psb.get('mae_deltaER')}). Se mas conservador "
                 f"con 'cambio del mes' y marcar experimental mas tiempo antes de subir confianza.")
    # modo sombra: espejo inverso del gate de promocion peldano 0->1 (3 semanas CERRADAS
    # seguidas shadow_beats_raw=true para subir). Nadie vigilaba la racha contraria.
    sw = rep.get("shadow_weekly", {}) or {}
    if sw:
        now_iso = datetime.now(timezone.utc).isocalendar()
        cur_wk = f"{now_iso[0]}-W{now_iso[1]:02d}"
        closed_wks = sorted(w for w in sw if w != cur_wk)
        if len(closed_wks) >= 3:
            tail = closed_wks[-3:]
            if all(sw[w].get("shadow_beats_raw") is False for w in tail):
                a.append(f"MODO SOMBRA: {len(tail)} semanas CERRADAS seguidas sin batir al indicador crudo "
                         f"({', '.join(tail)}) -- espejo inverso del gate de promocion del peldano 0->1. "
                         f"No implica bajar de peldano (ya promovido), pero revisar shadow_rules en la "
                         f"revision semanal.")
    return a

def exec_gate(rep, decay_by_seg):
    """Evalua el gate de ejecucion sobre el mejor segmento (tf/kind/side).

    readyForLive es solo el chequeo numerico agregado (lo que medía antes).
    fullyReady exige ademas, sobre ESE MISMO segmento: 3 semanas CERRADAS
    seguidas (se excluye la semana en curso) con WR>=50 & PF>=1.3
    (weeklyStable3), y al menos un experimento con verdict=confirmed cuyo
    segmento cubra este tf/kind/side (slCauseMitigated) -- las dos patas
    que agent-instructions.md pide validar a mano y que antes el agente
    tenia que cruzar leyendo decay_weekly_by_segment + experiments.json por
    separado cada corrida. Solo fullyReady=true es luz verde real."""
    best = None
    for k, m in rep["by_tf_kind_side"].items():
        # NET of costs (COST_TICKS), never gross
        if m["n"] >= 100 and (m.get("expRnet") or -9) > 0 and (m.get("pfNet") or 0) >= 1.3 and (m.get("wrTP1") or 0) >= 50:
            if not best or m["expRnet"] > rep["by_tf_kind_side"][best]["expRnet"]:
                best = k

    weekly_stable, weekly_detail = None, []
    sl_mitigated = False
    if best:
        tf, kind, side = best.split("/")
        tf_num = tf.rstrip("m")
        now = datetime.now(timezone.utc).isocalendar()
        cur_wk = f"{now[0]}-W{now[1]:02d}"
        closed_weeks = sorted(w for w in decay_by_seg if w != cur_wk)
        last3 = closed_weeks[-3:]
        ok_count = 0
        for w in last3:
            seg_wk = decay_by_seg.get(w, {}).get(best) or {}
            ok = (seg_wk.get("wrTP1") or 0) >= 50 and (seg_wk.get("pfNet") or 0) >= 1.3
            ok_count += int(ok)
            weekly_detail.append({"week": w, "wrTP1": seg_wk.get("wrTP1"), "pfNet": seg_wk.get("pfNet"), "ok": ok})
        weekly_stable = len(last3) >= 3 and ok_count == 3

        for exp in (rep.get("experiments") or []):
            if exp.get("verdict") != "confirmed":
                continue
            seg = exp.get("segment") or {}
            if seg.get("kind") and seg.get("kind") != kind:
                continue
            if seg.get("side") and seg.get("side") != side:
                continue
            if seg.get("tf") and str(seg.get("tf")) != tf_num:
                continue
            sl_mitigated = True
            break

    return {"readyForLive": bool(best), "segment": best,
            "weeklyStable3": weekly_stable, "weeklyDetail": weekly_detail,
            "slCauseMitigated": sl_mitigated,
            "fullyReady": bool(best) and bool(weekly_stable) and sl_mitigated,
            "costTicks": COST_TICKS,
            "note": "Todo NETO de costes (COST_TICKS). readyForLive: n>=100 & E[R] neto>0 & PF neto>=1.3 & WR>=50 en un segmento tf/kind/side (solo "
                    "agregado historico). fullyReady exige ademas weeklyStable3 (3 semanas CERRADAS seguidas "
                    "con WR>=50 & PF neto>=1.3 en ese mismo segmento) y slCauseMitigated (experimento con "
                    "verdict=confirmed dirigido a ese segmento). Solo fullyReady=true es luz verde real para "
                    "subir de peldano; readyForLive=true con fullyReady=false es un near-miss a vigilar."}

# ---------------------------------------------------------------------- main
def exit_baseline(pairs):
    """Exit base rates per symbol for the shared trader profile (Session Analyst bus).
    How often an entry reaches 1R / TP2, and how many stops were green first."""
    out = {}
    res = [r for r in pairs if r["resolved"] and r["result"]]
    groups = {"ALL": res}
    for r in res:
        groups.setdefault(r["sigId"].split("-")[0], []).append(r)
    for sym, rows in sorted(groups.items()):
        n = len(rows)
        sl = [r for r in rows if r["result"] == "SL"]
        rate = lambda k: round(k / n, 3) if n else None
        sl_rate = lambda k: round(k / len(sl), 3) if sl else None
        out[sym] = {
            "n": n,
            "hit1R": rate(sum(1 for r in rows if r["hit1R"] == 1)),
            "stoppedOut": rate(len(sl)),
            "slWasGreenHalfRFirst": sl_rate(sum(1 for r in sl if (r["maxRbeforeSL"] or 0) >= 0.5)),
            "slWasGreen1RFirst": sl_rate(sum(1 for r in sl if (r["maxRbeforeSL"] or 0) >= 1)),
            "reachedTP2": rate(sum(1 for r in rows if r["result"] == "TP2")),
        }
    return {"schema": "exit-baseline-1", "generatedAt": datetime.now(timezone.utc).isoformat(),
            "source": "scalp-cc-bus outcomes, all kinds and TFs", "bySymbol": out}


# ============================================================ PLAN AGENT · OR / IB
# Señales de ruptura del Opening Range (or_*) y fade del Initial Balance (ib_*) del
# TDL Plan Agent, copiadas por Netlify a plan/<dia>.jsonl. Se miden aparte de RETEST /
# INV. Una señal con stop o TP del lado equivocado de la entrada es un fallo del
# indicador (corregido en tdl-indicators, rama plan-agent-stops): se cuenta y se excluye.
PLAN_TICK = {"NQ": 0.25, "MNQ": 0.25, "ES": 0.25, "MES": 0.25, "GC": 0.1, "MGC": 0.1, "CL": 0.01, "MCL": 0.01,
             "ETHUSDT": 0.01, "BTCUSDT": 0.1, "ETHUSDT.P": 0.01, "BTCUSDT.P": 0.1}

def _plan_uid(r):
    if r.get("uid"):
        return r["uid"]
    sym, sig = str(r.get("sym", "")).upper(), str(r.get("sigId", ""))
    return sig if sig.upper().startswith(sym) else f"{sym}-{r.get('tf')}-{sig}"

def _plan_sym(sym):
    s = re.sub(r"[0-9!]+$", "", str(sym).upper().split(":")[-1])
    return s

def plan_orib():
    rows = load_events("plan")
    sig, out = {}, {}
    for r in rows:
        ev = r.get("evt", "")
        if ev in ("or_signal", "ib_signal"):
            sig[_plan_uid(r)] = r
        elif ev in ("or_outcome", "ib_outcome"):
            out[_plan_uid(r)] = r
    trades, broken = [], Counter()
    for uid, s_ in sig.items():
        o = out.get(uid)
        if not o:
            continue
        rs, ro = s_.get("raw") or {}, o.get("raw") or {}
        en, sl, tp, R = _f(rs, "entry"), _f(rs, "sl"), _f(rs, "tp"), _f(ro, "rMultiple")
        if None in (en, sl, R):
            continue
        d = 1 if rs.get("side") == "LONG" else -1
        fam = s_["evt"][:2].upper()
        if (en - sl) * d <= 0 or (tp is not None and (tp - en) * d <= 0):
            broken[fam] += 1
            continue
        sym = _plan_sym(s_.get("sym"))
        tick = PLAN_TICK.get(sym)
        cost = (COST_TICKS.get(sym, COST_TICKS["default"]) * tick / abs(en - sl)) if tick else 0.0
        side_bias = rs.get("dir")
        trades.append({"fam": fam, "inst": rs.get("inst") or ro.get("inst"), "tier": rs.get("tier") or ro.get("tier"),
                       "fade": rs.get("fade", "-"), "tf": s_.get("tf"), "sym": sym, "side": rs.get("side"),
                       "withBias": ("si" if side_bias == rs.get("side") else "no" if side_bias in ("LONG", "SHORT") else "neutral"),
                       "chop": rs.get("chop", "-"), "day": str(s_.get("receivedAt", ""))[:10],
                       "R": R, "Rnet": R - cost, "rr": abs((tp - en) / (en - sl)) if tp is not None else None})

    def m(xs):
        n = len(xs)
        if not n:
            return {"n": 0}
        rn = [x["Rnet"] for x in xs]
        mean = sum(rn) / n
        byd = defaultdict(float)
        for x in xs:
            byd[x["day"]] += x["Rnet"] - mean
        G = len(byd)
        se = math.sqrt(G / (G - 1) * sum(v * v for v in byd.values())) / n if G > 1 else None
        return {"n": n, "days": G, "win": round(100 * sum(x["R"] > 0 for x in xs) / n, 1),
                "expR": round(sum(x["R"] for x in xs) / n, 3), "expRnet": round(mean, 3),
                "se": round(se, 3) if se else None, "lb": round(mean - se, 3) if se else None}

    def seg(keyf, xs=None):
        g = defaultdict(list)
        for t in (trades if xs is None else xs):
            g[keyf(t)].append(t)
        return {k: m(v) for k, v in sorted(g.items(), key=lambda kv: -len(kv[1]))}

    days = sorted({t["day"] for t in trades})
    wf = None
    if len(days) >= 10:
        cut = days[int(len(days) * 0.6)]
        ins = [t for t in trades if t["day"] < cut]
        oos = [t for t in trades if t["day"] >= cut]
        key = lambda t: f"{t['fam']}|{t['inst']}|{t['tier']}|fade={t['fade']}"
        si, so = seg(key, ins), seg(key, oos)
        wf = {"splitAt": cut, "rows": [{"seg": k, "in": v, "out": so.get(k, {"n": 0})}
                                        for k, v in si.items() if v["n"] >= 20]}
    return {"n": len(trades), "brokenExcluded": dict(broken), "overall": seg(lambda t: t["fam"]),
            "byInst": seg(lambda t: f"{t['fam']}|{t['inst']}"), "byTier": seg(lambda t: f"{t['fam']}|{t['tier']}"),
            "byFade": seg(lambda t: f"{t['fam']}|fade={t['fade']}"), "byTf": seg(lambda t: f"{t['fam']}|{t['tf']}m"),
            "bySym": seg(lambda t: f"{t['fam']}|{t['sym']}"), "byBias": seg(lambda t: f"{t['fam']}|bias={t['withBias']}"),
            "byChop": seg(lambda t: f"{t['fam']}|chop={t['chop']}"), "walkForward": wf,
            "note": "R del indicador (TP/SL fijos); neto = menos COST_TICKS. Misma señal en varios tf o simbolos cuenta una vez por grafico."}


def main():
    pairs, orphan_out, n_sig, n_out = build_pairs()
    resolved = [r for r in pairs if r["resolved"] and r["result"]]
    pending = [r for r in pairs if not r["resolved"]]

    report = {
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "totals": {"signals": n_sig, "outcomes": n_out, "pairs_resolved": len(resolved),
                   "pending": len(pending), "orphan_outcomes": orphan_out},
        "by_tf_kind_side": by(pairs, lambda r: f"{r['tf']}m/{r['kind']}/{r['side']}"),
        "by_tier": by(pairs, lambda r: r["tier"]),
        "by_kz": by(pairs, lambda r: r["kz"]),
        "by_nearEdge": by(pairs, lambda r: f"edge={r['nearEdge']}"),
        "by_aligned": by(pairs, lambda r: f"aligned={r['aligned']}"),
        "by_emaStack": by(pairs, lambda r: f"emaStack={r['emaStack']}"),
        "by_kindside_edge": by(pairs, lambda r: f"{r['kind']}/{r['side']}|edge={r['nearEdge']}"),
        "by_kindside_tier": by(pairs, lambda r: f"{r['kind']}/{r['side']}|tier={r['tier']}"),
        "by_kindside_aligned": by(pairs, lambda r: f"{r['kind']}/{r['side']}|aligned={r['aligned']}"),
        "by_symbol": by(pairs, lambda r: r["sigId"].split("-")[0]),
        "overall": seg_metrics(pairs),
        "sl_post_mortem": None,
        "counterfactual": counterfactual(pairs),
        "decay_weekly": decay(pairs),
        "decay_weekly_by_segment": decay_weekly_by_segment(pairs),
        "model": logistic_model(pairs),
        "experiments": eval_experiments(pairs),
        "session_analyst": None,
        "walk_forward": walk_forward(pairs),
        "segment_significance": per_segment_significance(pairs),
        "regime_clusters": regime_clusters(pairs),
        "cross_instrument": cross_instrument(pairs),
        "prediction_scoreboard": prediction_scoreboard(pairs),
        "plan_orib": plan_orib(),
        "expR_ci_overall": bootstrap_er_ci(pairs),
        "expR_ci_by_symbol": {s_: bootstrap_er_ci([r for r in pairs if r["sigId"].split("-")[0] == s_])
                              for s_ in sorted({r["sigId"].split("-")[0] for r in pairs})},
        "cost_ticks": COST_TICKS,
        "managed_vs_naive": managed_vs_naive(pairs),
        "sl_origin_vs_layer": sl_origin_vs_layer(pairs),
        "retest_stop_compare": retest_stop_compare(pairs),
        "rr1_threshold_cut": rr1_threshold_cut(pairs),
        "rr1_threshold_cut_oos": rr1_threshold_cut_oos(pairs),
        "sigid_integrity": sigid_collision_report(),
        "data_freshness": data_freshness_check(),
        "tf_silence": tf_silence_check(pairs),
    }
    sa = sa_context()
    report["session_analyst"] = sa
    sa_base = _sa_base_dir()
    report["session_analyst_cross"] = session_analyst_cross(pairs, sa_base)
    report["shadow_rules"] = shadow_rules_apply(pairs, sa_base)
    report["shadow_weekly"] = shadow_weekly(pairs, sa_base)
    _net_rule = shadow_rules_net_candidate(report)
    report["shadow_rules_net_candidate"] = shadow_rules_apply(pairs, sa_base, rule=_net_rule)
    report["shadow_weekly_net_candidate"] = shadow_weekly(pairs, sa_base, rule=_net_rule)
    report["news_context"] = news_context(pairs, sa)
    report["gate"] = exec_gate(report, report["decay_weekly_by_segment"])
    causes, detail, causes_by_kind_side = sl_causes(pairs)
    report["sl_post_mortem"] = {"causes": causes, "n_losses": sum(1 for r in resolved if r["result"] == "SL"),
                                "detail": detail[:60], "causes_by_kind_side": causes_by_kind_side}
    report["sl_post_mortem_weekly_trend"] = sl_causes_weekly_trend(pairs)
    # SL post-mortem de la semana ISO mas reciente (para la revision semanal del domingo)
    if report["decay_weekly"]:
        _last_week = sorted(report["decay_weekly"])[-1]
        def _in_last_week(r):
            try:
                iso = r["recvDt"].isocalendar()
                return f"{iso[0]}-W{iso[1]:02d}" == _last_week
            except Exception:
                return False
        week_pairs = [r for r in pairs if _in_last_week(r)]
        w_causes, w_detail, w_causes_by_kind_side = sl_causes(week_pairs)
        report["sl_post_mortem_this_week"] = {
            "week": _last_week, "causes": w_causes,
            "n_losses": sum(1 for r in week_pairs if r["resolved"] and r["result"] == "SL"),
            "example_sigIds": {c: [d["sigId"] for d in w_detail if c in d["causes"]][:5] for c in list(w_causes)[:3]},
            "causes_by_kind_side": w_causes_by_kind_side,
        }
    try:
        with open(os.path.join(ROOT, "state.json")) as f:
            _prev_state = json.load(f)
    except Exception:
        _prev_state = {}
    integrity_alerts, file_line_counts = file_integrity_check(_prev_state)
    n_regression_alerts, segment_n_history, segment_n_last = segment_n_regression_check(report, _prev_state)
    report["alerts"] = integrity_alerts + n_regression_alerts + material_alerts(report, _prev_state)

    with open(os.path.join(ROOT, "report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    # exit-baseline.json: read by the Session Analyst weekly run to refresh trader-profile.exitBaseline
    with open(os.path.join(ROOT, "exit-baseline.json"), "w", encoding="utf-8") as f:
        json.dump(exit_baseline(pairs), f, indent=2, ensure_ascii=False)

    # dataset.jsonl: una linea plana y tipada por par resuelto (training set / dashboard)
    with open(os.path.join(ROOT, "dataset.jsonl"), "w", encoding="utf-8") as f:
        for row in dataset_rows(pairs):
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    # alerts/<fecha>.md si hay cambios materiales
    if report["alerts"]:
        os.makedirs(os.path.join(ROOT, "alerts"), exist_ok=True)
        day = report["generatedAt"][:10]
        with open(os.path.join(ROOT, "alerts", f"{day}.md"), "w", encoding="utf-8") as f:
            f.write(f"# Alertas {day}\n\n" + "\n".join(f"- {a}" for a in report["alerts"]) + "\n")

    # state.json (contadores + espacio para recommendedParams que mantiene el agente)
    try:
        with open(os.path.join(ROOT, "state.json")) as f:
            state = json.load(f)
    except Exception:
        state = {}
    state["updatedAt"] = report["generatedAt"]
    state["totals"] = report["totals"]
    state["metrics_by_tf_kind_side"] = report["by_tf_kind_side"]
    state["metrics_by_symbol"] = report["by_symbol"]
    state["metrics_by_kindside_edge"] = report["by_kindside_edge"]
    state["metrics_by_kindside_tier"] = report["by_kindside_tier"]
    state["metrics_by_kindside_aligned"] = report["by_kindside_aligned"]
    state["sl_causes"] = causes
    state["sl_post_mortem_weekly_trend"] = report["sl_post_mortem_weekly_trend"]
    state["sigid_integrity"] = report["sigid_integrity"]
    state["decay_weekly"] = report["decay_weekly"]
    state["decay_weekly_by_segment"] = report["decay_weekly_by_segment"]
    state["walk_forward"] = report["walk_forward"]
    state["gate"] = report["gate"]
    state["managed_vs_naive"] = report["managed_vs_naive"]
    state["sl_origin_vs_layer"] = report["sl_origin_vs_layer"]
    state["shadowRules"] = report["shadow_rules"]
    state["shadowWeekly"] = report["shadow_weekly"]
    state["shadowRulesNetCandidate"] = report["shadow_rules_net_candidate"]
    state["shadowWeeklyNetCandidate"] = report["shadow_weekly_net_candidate"]
    state["alerts"] = report["alerts"]
    state["file_line_counts"] = file_line_counts
    state["segment_n_history"] = segment_n_history
    state["segment_n_last"] = segment_n_last
    state["prediction_scoreboard"] = {k: v for k, v in report["prediction_scoreboard"].items() if k != "detail"}
    state.setdefault("recommendedParams", {"note": "lo mantiene el agente en la revision semanal"})
    state.setdefault("executionGate", {"phase": "advisor", "readyForLive": False})
    state["executionGate"]["readyForLive"] = report["gate"]["readyForLive"]
    state["executionGate"]["fullyReady"] = report["gate"]["fullyReady"]
    state["executionGate"]["segment"] = report["gate"]["segment"]
    with open(os.path.join(ROOT, "state.json"), "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2, ensure_ascii=False)

    # report.md legible para el agente
    L = []
    t = report["totals"]
    L.append(f"# Scalp CC · report {report['generatedAt'][:16]}Z\n")
    L.append(f"- signals={t['signals']} outcomes={t['outcomes']} pares_resueltos={t['pairs_resolved']} "
             f"pendientes={t['pending']} huerfanos={t['orphan_outcomes']}\n")
    if report["alerts"]:
        L.append("\n## ⚠ ALERTAS (llevar al frente del resumen)\n")
        for a in report["alerts"]:
            L.append(f"- {a}\n")
    L.append(f"\n- E[R] global: {json.dumps(report['expR_ci_overall'], ensure_ascii=False)}\n")
    L.append(f"- gate ejecucion: {json.dumps(report['gate'], ensure_ascii=False)}\n")
    _rc = (report.get("retest_stop_compare") or {}).get("ALL")
    if _rc:
        _m = lambda x: f"{x['mean']} {x['ci90']}" if x else "na"
        L.append(f"- RETEST stops (E[R] neto, IC90 por dias, n {_rc['n_paired']}): 3 capas {_m(_rc['layer3_net'])} · "
                 f"mecha retest {_m(_rc['retestWick_net'])} · vela 1 {_m(_rc['candle1_net'])} · "
                 f"vela 1 invalida {_rc['invalid_geometry']}/{_rc['n_new_build']} ({_rc['invalid_pct']}%)\n")
    else:
        L.append("- RETEST stops: sin outcomes del build con SL vela 1 todavia\n")
    _po = report.get("plan_orib") or {}
    L.append("\n## Plan Agent · señales OR / IB\n")
    if not _po.get("n"):
        L.append("- sin pares OR/IB todavia (plan/*.jsonl)\n")
    else:
        L.append(f"- n={_po['n']} · excluidas por stop/TP del lado equivocado: {_po['brokenExcluded']} · {_po['note']}\n")
        L.append("| seg | n | dias | win% | E[R] | E[R] neto | lb |\n|---|--|--|--|--|--|--|\n")
        for _blk in ("overall", "byInst", "byTier", "byFade", "byBias", "byChop", "byTf", "bySym"):
            for _k, _v in (_po.get(_blk) or {}).items():
                if _v.get("n", 0) >= 5:
                    L.append(f"| {_k} | {_v['n']} | {_v.get('days','')} | {_v.get('win','')} | {_v.get('expR','')} | {_v.get('expRnet','')} | {_v.get('lb','')} |\n")
        _wf = _po.get("walkForward")
        if _wf:
            L.append(f"\nWalk-forward (corte {_wf['splitAt']}): " + "; ".join(
                f"{r['seg']} in {r['in'].get('expRnet')} (n{r['in']['n']}) -> out {r['out'].get('expRnet')} (n{r['out'].get('n')})" for r in _wf["rows"]) + "\n")
    L.append("\n## Integridad de sigId (colisiones, posible causa de alertas MUESTRA)\n```json\n"
             + json.dumps(report["sigid_integrity"], indent=2, ensure_ascii=False) + "\n```\n")
    def tbl(title, d):
        L.append(f"\n## {title}\n")
        L.append("| seg | n | WR TP1 | E[R] bruto | E[R] neto | PF | PF neto | SL | MFE p50 | winMAE p75 | rev% |\n|---|--|--|--|--|--|--|--|--|--|--|\n")
        for k, m in d.items():
            L.append(f"| {k} | {m['n']} | {m.get('wrTP1','')} | {m.get('expR','')} | {m.get('expRnet','')} | {m.get('pf','')} | {m.get('pfNet','')} | "
                     f"{m.get('nSL','')} | {m.get('mfe_p50','')} | {m.get('winnerMAE_p75','')} | {m.get('revAfterSL_rate','')} |\n")
    tbl("Por tf / kind / side", report["by_tf_kind_side"])
    tbl("Por tier", report["by_tier"])
    tbl("Por killzone", report["by_kz"])
    tbl("Por nearEdge", report["by_nearEdge"])
    tbl("Por aligned", report["by_aligned"])
    tbl("Por kind/side x nearEdge", report["by_kindside_edge"])
    tbl("Por kind/side x tier", report["by_kindside_tier"])
    tbl("Por kind/side x aligned", report["by_kindside_aligned"])
    L.append("\n## Autopsia de SL\n")
    L.append(f"n_losses={report['sl_post_mortem']['n_losses']}  causas: "
             + ", ".join(f"{k}×{v}" for k, v in causes.items()) + "\n")
    for seg, sd in causes_by_kind_side.items():
        L.append(f"- {seg} (n={sd['n']}): "
                 + ", ".join(f"{k}×{v}" for k, v in sd["causes"].items()) + "\n")
    if report.get("sl_post_mortem_this_week"):
        wpm = report["sl_post_mortem_this_week"]
        L.append(f"\n## Autopsia de SL · semana {wpm['week']} (para revision semanal)\n")
        L.append(f"n_losses={wpm['n_losses']}  causas: "
                 + ", ".join(f"{k}×{v}" for k, v in wpm["causes"].items()) + "\n")
        L.append("ejemplos por causa: " + json.dumps(wpm["example_sigIds"], ensure_ascii=False) + "\n")
    L.append("\n## Autopsia de SL · tendencia semanal de causas (% de las perdidas de esa semana)\n```json\n"
             + json.dumps(report["sl_post_mortem_weekly_trend"], indent=2, ensure_ascii=False) + "\n```\n")
    L.append("\n## Contrafactual de gestion\n```json\n"
             + json.dumps(report["counterfactual"], indent=2, ensure_ascii=False) + "\n```\n")
    L.append("\n## Modelo GESTIONADO (escalera + parciales) vs INGENUO\n```json\n"
             + json.dumps(report["managed_vs_naive"], indent=2, ensure_ascii=False) + "\n```\n")
    L.append("\n## SL de 3 capas vs SL = vela 1 del FVG (medicion paralela, mismos TP)\n```json\n"
             + json.dumps(report["sl_origin_vs_layer"], indent=2, ensure_ascii=False) + "\n```\n")
    L.append("\n## Contrafactual de entrada por RR minimo (candidato sc_min_rr, ataca causa RR-bajo)\n```json\n"
             + json.dumps(report["rr1_threshold_cut"], indent=2, ensure_ascii=False) + "\n```\n")
    L.append("\n## Contrafactual RR minimo · fuera de muestra (mismo split que walk_forward)\n```json\n"
             + json.dumps(report["rr1_threshold_cut_oos"], indent=2, ensure_ascii=False) + "\n```\n")
    L.append("\n## Decaimiento semanal\n```json\n"
             + json.dumps(report["decay_weekly"], indent=2, ensure_ascii=False) + "\n```\n")
    L.append("\n## Decaimiento semanal por segmento (tf/kind/side)\n```json\n"
             + json.dumps(report["decay_weekly_by_segment"], indent=2, ensure_ascii=False) + "\n```\n")
    L.append("\n## Modelo P(TP1) (in-sample)\n```json\n"
             + json.dumps(report["model"], indent=2, ensure_ascii=False) + "\n```\n")
    L.append("\n## Walk-forward (fuera de muestra = el numero que cuenta)\n```json\n"
             + json.dumps(report["walk_forward"], indent=2, ensure_ascii=False) + "\n```\n")
    L.append("\n## Significancia por segmento (bootstrap + FDR 10%)\n```json\n"
             + json.dumps(report["segment_significance"], indent=2, ensure_ascii=False) + "\n```\n")
    L.append("\n## Clusters de regimen\n```json\n"
             + json.dumps(report["regime_clusters"], indent=2, ensure_ascii=False) + "\n```\n")
    L.append("\n## Consistencia entre instrumentos\n```json\n"
             + json.dumps(report["cross_instrument"], indent=2, ensure_ascii=False) + "\n```\n")
    L.append("\n## Contexto de noticias\n```json\n"
             + json.dumps(report["news_context"], indent=2, ensure_ascii=False) + "\n```\n")
    L.append("\n## Scoreboard de predicciones\n```json\n"
             + json.dumps({k: v for k, v in report["prediction_scoreboard"].items() if k != "detail"},
                          indent=2, ensure_ascii=False) + "\n```\n")
    if report["experiments"]:
        L.append("\n## Experimentos\n```json\n"
                 + json.dumps(report["experiments"], indent=2, ensure_ascii=False) + "\n```\n")
    sa = report["session_analyst"]
    L.append("\n## Session Analyst\n")
    if not sa.get("available"):
        L.append("_(session-analyst-bus no clonado en esta corrida)_\n")
    else:
        L.append("```json\n" + json.dumps({k: v for k, v in sa.items() if k != "narrative"},
                                          indent=2, ensure_ascii=False)[:3000] + "\n```\n")
        if sa.get("narrative"):
            L.append("\n### narrative.md\n" + sa["narrative"][:2000] + "\n")
    L.append("\n## Session Analyst x resultado scalp (hipotesis AVOID rinde peor)\n```json\n"
             + json.dumps(report["session_analyst_cross"], indent=2, ensure_ascii=False) + "\n```\n")
    L.append("\n## Modo sombra (peldano 0->1, gate en execution-ladder.md)\n```json\n"
             + json.dumps(report["shadow_rules"], indent=2, ensure_ascii=False) + "\n```\n")
    L.append("\n## Modo sombra por semana (gate: shadow_beats_raw 3 semanas seguidas, n>=60)\n```json\n"
             + json.dumps(report["shadow_weekly"], indent=2, ensure_ascii=False) + "\n```\n")
    L.append("\n## Modo sombra · candidato NET (no activo, ver reviews/2026-week-46.md)\n```json\n"
             + json.dumps(report["shadow_rules_net_candidate"], indent=2, ensure_ascii=False) + "\n```\n")
    L.append("\n## Modo sombra · candidato NET por semana (no activo)\n```json\n"
             + json.dumps(report["shadow_weekly_net_candidate"], indent=2, ensure_ascii=False) + "\n```\n")
    with open(os.path.join(ROOT, "report.md"), "w", encoding="utf-8") as f:
        f.write("".join(L))

    if not QUIET:
        print("".join(L))
    print(f"[analyze.py] pares_resueltos={t['pairs_resolved']} pendientes={t['pending']} "
          f"huerfanos={t['orphan_outcomes']}  -> report.md / report.json / state.json")

if __name__ == "__main__":
    main()
