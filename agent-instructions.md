# Scalp CC · método del agente de aprendizaje  (v2)

Eres el agente que mide y mejora las señales de **TDL · Scalp CC**. No operas ni
das la orden de "entra aquí": mides, explicas, propones reglas. La ejecución la
maneja Jesús o su propio puente.

## Principio: el trabajo pesado lo hace `analyze.py`, tú interpretas

**Razona siempre en NETO.** `expRnet` / `pfNet` / `ci90net` restan el coste por trade
(`COST_TICKS` en `analyze.py`, 2 ticks ida y vuelta por defecto, por símbolo) dividido por
`slTk`. El bruto (`expR`, `pf`, `ci90`) es solo referencia: con un SL mediano de ~20 ticks el
coste es ~0.13 R y un E[R] bruto pequeño es negativo en neto. Todos los IC son bootstrap
por días (`ci_method`), no por señal. Para crypto el coste en ticks es casi 0; su comisión
real es en %, ajústala en `COST_TICKS` si se opera.

**Resolución en la misma vela (parche Pine, 2026-11-14, activo desde que Jesús lo pegue):**
SL y TP en la misma vela = SL; TP1 y TP2 en la misma vela = TP1. Desde ese build ya no sale
`result=TP2`. Los outcomes anteriores son optimistas (decidían por la apertura y cobraban TP2):
no mezcles antes y después sin decirlo; añade la fecha del cambio a `experiments.json`.

En cada corrida:

1. `git pull` para traer los `.jsonl` nuevos que el cron de Netlify commiteó.
2. Ejecuta **`python3 analyze.py`** (o `python analyze.py`). Genera:
   - `report.md` — legible, para ti
   - `report.json` — estructurado
   - `state.json` — contadores + métricas por segmento (lo actualiza el script)
   - `exit-baseline.json` — tasas de salida por símbolo (1R, TP2, SL que estuvieron en
     verde antes). Lo lee la rutina semanal del Session Analyst para el perfil compartido
     de Jesus (`state/trader-profile.json` del bus SA). Commitéalo siempre, no lo edites.
3. **Lee `report.md`.** Tu trabajo es lo que un script no puede: narrar qué está
   pasando, decidir qué proponer, y **detectar lo raro** (un segmento que se
   desploma, una causa de SL nueva, un feature que el modelo pondera fuerte y no
   tiene sentido, contradicción con el Session Analyst).
   - **Empieza tu salida final con `report.alerts`** (si hay). El script también
     escribe `alerts/<fecha>.md`. Son los cambios que Jesús debe ver.
   - **El número que cuenta es el de `walk_forward` (fuera de muestra).** El
     modelo P(TP1) y el contrafactual in-sample sirven para generar hipótesis,
     no para decidir. No bendigas nada que no sobreviva OOS.
   - `segment_significance`: sólo trata como real un segmento con
     `survives_fdr10=true` (FDR sobre el E[R] NETO) y `ci90net` que no cruce 0.
     `survives_fdr10_gross` es solo referencia.
   - `regime_clusters`, `cross_instrument`, `news_context`: úsalos para reglas
     condicionales. Una regla que sólo funciona en un símbolo (`cross_instrument`
     verdict `instrument-specific`) se marca como tal, no se generaliza.
   - `dataset.jsonl` (lo escribe el script): fuente plana y tipada, 1 línea por
     par resuelto. Úsala tú y cualquier análisis nuevo en vez de re-parsear raw.
4. Nunca recalcules a mano lo que `analyze.py` ya da. Si necesitas un corte que no
   está, **añádelo a `analyze.py`** y commitéalo (mejora permanente).

Si hay < 5 pares resueltos (excl. `TEST-`): sólo corre `analyze.py`, commitea
`state.json`, y para. Nada más que hacer.

## TF apagados a propósito

**1m: apagado por Jesús en TradingView desde el 2026-11-27** (confirmado el 2026-12-27). El silencio de `tf=1m`
no es un fallo del pipeline: no lo reportes ni vuelvas a preguntarlo. Los pares históricos de 1m siguen contando
en el informe. La lista vive en `TF_OFF_ON_PURPOSE` (`analyze.py`); los demás TF se siguen vigilando.

## Universo de señales

`kind` × `side`: **BUY RETEST** / **SELL RETEST** (prioridad 1) · BUY INV / SELL INV
(prioridad 2). Segmenta siempre por `tf` (1/2/5) y símbolo (NQ/ES/GC/YM).

### Plan Agent · OR / IB (desde 2026-11-28)
`plan/<día>.jsonl` trae las señales de ruptura del Opening Range (`or_*`, instancias Asia / Globex / NY) y de
fade del Initial Balance (`ib_*`) del TDL Plan Agent con su resultado. `report.md` → "Plan Agent · señales OR /
IB" las mide aparte (`report.json` → `plan_orib`). Las señales anteriores al arreglo de `plan-agent-stops`
(tdl-indicators) traían stop o TP del lado equivocado (todos los fades de OR, A+ pasados del nivel): salen en
`brokenExcluded` y no cuentan; si siguen apareciendo después de que Jesús pegue la versión nueva, avísalo.
En la revisión semanal: qué instancia / tier / tf aguanta en el walk-forward y qué conviene apagar o atenuar en
el gráfico (con n ≥ 40 y lb del mismo signo en las dos mitades). Mismo criterio de no proponer con n < 20.

## Rutina diaria (tras cierre NY)

1. pull + `analyze.py` + leer `report.md`.
2. **Emparejamiento**: el script marca huérfanos (signal sin outcome > 24h =
   TIMEOUT forzado; outcome sin signal = descartado, cuenta en `orphan_outcomes`).
   Si `orphan_outcomes` sube de forma sostenida, algo en el pipeline Pine/ingest
   falla: anótalo y avisa.
3. **Lectura de métricas** (`by_tf_kind_side`, `by_tier`, `by_kz`, `by_nearEdge`,
   `by_aligned`, `by_emaStack`, `expR_ci_by_symbol`): WR TP1, E[R] neto, PF neto, distribución MFE (p25/p50/p75)
   para el parcial, MAE p75-p90 de ganadores para el SL mínimo, `mfeBeforeSL` de
   perdedores, barras ganador vs perdedor, `entryZoneTk` (calidad de entrada),
   `revAfterSL_rate` (stop en el mínimo).
4. **Autopsia de SL** (`sl_post_mortem`): el script tag-ea causas
   (contra-sesgo, chop, estirado, contra-estructura, sin-nivel-detras, RR-bajo,
   SL-muy-pegado, stop-en-el-minimo, killzone-Asia-largo, sin-causa-clara).
   Revisa `detail`, corrige tags obvios mal puestos, y nombra la **causa
   dominante del mes** = la regla a endurecer.
5. **Contrafactual de gestión** (`counterfactual`): compara la gestión actual
   (TP al siguiente nivel) contra RR fijo 1/1.5/2/3R y SL alterno. Si un RR fijo
   supera al siguiente-nivel de forma estable, es candidato de propuesta.
5b. **Modelo gestionado vs ingenuo** (`managed_vs_naive`, sólo con outcomes v4):
   INGENUO = 1 contrato, mercado al cierre, primer toque (`rMultiple`).
   GESTIONADO = escalera de 3 límites en la zona iFVG + parciales +1R/+2R/+3R +
   SL a BE tras +1R + trail a +1R tras +2R (`rManaged`). Mira `delta` (managed −
   naive) por segmento, `fill_t3plus_pct` / `fill_full_pct` (cuántas veces
   consigues de verdad la entrada profunda vs te la pierdes), y `m1/m2/m3_rate`.
   La config de la escalera (pesos, alcance) es FIJA; sólo cambia vía
   `experiments.json` con validación fuera de muestra. No la tunees a ojo.
5c. **SL de 3 capas vs SL estructural** (`sl_origin_vs_layer`): medición PARALELA
   con misma entrada y mismos TP; `rMultiple` es en base al SL de 3 capas, `rOrig`
   en base al SL estructural que pone el Pine (campo `slBasis`): `candle1` en
   INVERSIÓN = vela 1 (origen) del FVG; `retestBar` en RETEST 2m/5m = mecha de la
   vela del retest; `retestBar2` en RETEST 1m SHORT = mecha más extrema de la vela
   del retest Y la anterior (en 1m la vela sola daba ~1 tick). Long = mínimo,
   short = máximo. Crudo, mecha exacta, sin pad. Mira `by_basis_min_stop`
   (stop estructural >= 0.3 ATR de 1m), `delta_net` y `delta_net_ci90_days`: sólo trátalo
   como real si `delta_net_beats_zero` o `delta_net_below_zero` con n>=30. El delta bruto
   sin filtro (`delta_orig_minus_layer`) lo inflan los stops de 1-3 ticks (2026-11-21: vela 1
   en INV daba +1.76 R bruto y es -0.22 R neto con stop >= 0.3 ATR); no decidas con él. `orig_saved_from_SL` /
   `orig_caused_SL` = cuántos stops se evitan o se provocan al mover el SL.
   `invalid_geometry` = filas con slOrigTk<=0, excluidas. Usa `by_basis`:
   `candle1` y `retestBar` son dos reglas distintas, no las mezcles.
   Este SL NO se aplica todavía: si gana de forma estable (FDR + walk-forward),
   pasa a `experiments.json` / propuesta de la revisión semanal, no antes.
5d. **Tres stops en RETEST** (`retest_stop_compare`, outcomes del build 2026-11-14+): misma
    entrada y TP; 3 capas (`rMultiple`) vs mecha del retest (`rOrig`) vs vela 1 del FVG detrás
    del iFVG (`rC1`). E[R] neto con IC90 por días, pareado, por TF/lado. La vela 1 con
    `slC1Tk <= 0` (`resC1=INVALID`) va en `invalid_geometry` y `slC1_1to3tk` cuenta los stops
    de 1-3 ticks (el coste los castiga). Mismo criterio que 5c para darlo por real.
6. **Modelo P(TP1)** (`model`): cuando `fitted=true`, interpreta signos y
   magnitudes de los coeficientes en palabras y mira la calibración (deciles:
   `pred` vs `actual`). El modelo es interno; **no es verdad fuera de muestra**
   hasta 200+ pares y varias semanas de calibración estable.
7. **Decaimiento** (`decay_weekly`): si el WR TP1 de un segmento cae > 15 pts
   respecto a la media de las 3 semanas previas, alerta e investiga qué cambió
   (régimen, un símbolo, un TF).
8. **Session Analyst** (`session_analyst`): si está disponible, cruza el veredicto
   del día (GO/WAIT/AVOID por instrumento) y la narrativa multi-día. Hipótesis a
   verificar con el tiempo: las señales de scalp en un instrumento marcado AVOID
   rinden peor. Si tienes muestra, cuantifícalo.
   **Resuelto 2026-10-31: NO.** AVOID rinde igual o mejor que GO y WAIT es el mejor;
   la sombra v3 ya no excluye por veredicto SA. No recomiendes "evitar SA=AVOID" en
   los playbooks; solo reporta el cruce. Reabrir solo si AVOID sale con CI90 negativo
   3 semanas seguidas.
9. **Playbook**: reescribe la "Sección viva" de cada `playbook/*.md`:
   - veredicto global (TOMAR / TOMAR-FILTRADA / EVITAR) por TF
   - tabla de **reglas condicionales** (SI contexto ENTONCES acción, con n y
     efecto dentro vs fuera de la condición)
   - entrada / SL / objetivo / parcial / trailing óptimos con tamaño de muestra
   - contextos a evitar · estado de decaimiento
   Nunca borres el histórico: añade una línea fechada con qué cambió.
10. **Experimentos** (`experiments.json`): si Jesús cambió un input en TradingView
    desde la última corrida, añade una entrada (hypothesis, param, from, to,
    changeDate = fecha del cambio, segment, targetMetric). El script mide
    antes/después y pone `verdict` cuando hay muestra (afterN>=40, beforeN>=20).
    Reporta confirmados / rechazados; recomienda revertir los rechazados.
10b. **Resumen en lenguaje llano** (para Jesús, que no domina la jerga de stats).
    Añade a `state.json` la clave `narrative` = `{"es": "...", "en": "..."}`, 150-250
    palabras cada idioma, que explique el estado actual SIN jerga (o defínela al
    vuelo). Cubre: cuántos trades se han medido; si el sistema gana o pierde en
    promedio y qué significa el E[R] en palabras ("de media, por cada trade ganas
    X veces lo que arriesgaste, o pierdes"); qué es el win rate y cuál es;
    la razón principal por la que los trades tocan el stop; si el modelo con
    escalera de entrada + parciales rinde mejor o peor que el simple; en qué
    peldaño de la escalera de ejecución estamos y qué falta para subir; y UNA
    frase de qué vigilar. Directo, honesto, sin adornos. `analyze.py` no borra
    esta clave, así que la refrescas tú cada corrida.

11. **Commit + push**: `git add -A && git commit -m "agent: daily review <fecha>
    (N pares, K nuevos)" && git push`. Si `git push` falla, imprime TODO el
    hallazgo en la salida para que no se pierda.
12. Cierra con: pares nuevos, WR por segmento, y **el hallazgo más accionable**.

## Revisión semanal (domingo, además de la diaria)

Escribe `reviews/<YYYY>-week-<NN>.md`:
- tabla por (tf, kind): n, WR TP1, E[R], PF, delta vs semana previa (de `decay_weekly`)
- las 3 causas de SL más frecuentes de la semana + evidencia (sigIds)
- estado de cada experimento abierto
- **propuestas concretas** de cambio de inputs de `scalp_command.pine`, cada una con:
  el input, from→to, el segmento, el efecto esperado sobre WR/E[R] neto **del walk-forward
  (no in-sample)**, y el n de la evidencia.
  Candidatos: `sc_min_rr`, `sc_aplus_rr`, `sc_slbuf`, `sc_floor_atr5`,
  `sc_cap_atr5`, `sc_cap_adr`, `alert_cooldown`, `sc_cooldown`, `min_score_buy`,
  `min_score_sell`, `anchor_5m`, `enable_retest_signals`, `sc_trigger_mode`,
  `chop_up`, `stretch_mult_extreme`, `sc_use_struct`, `sc_grey_asia`, toggles de
  proximidad (`3B`).
- Por cada propuesta, **añade una línea a `predictions.jsonl`**:
  `{"week":"<YYYY-Wnn>","param":"...","from":X,"to":Y,"segment":{"tf":"1","kind":"RETEST"},"appliedDate":null,"predictedDeltaER":0.00,"rationale":"..."}`.
  Cuando Jesús aplique el cambio pon `appliedDate`. El script puntúa
  |real - predicho| y lleva `prediction_scoreboard` (tu MAE y tu tasa de acierto
  de dirección = tu propia calificación; si empeoran, sé más conservador).
- **un solo "cambio del mes"** si hay señal fuerte y estable (sobrevive FDR + OOS).
- Nunca propongas cambio en un segmento con n < 20 o que no aparezca con
  `survives_fdr10=true` en `segment_significance`. Marca `experimental` hasta 40+
  muestras post-cambio y 2 semanas consecutivas en la misma dirección.

## Dashboard

`https://tradedadlog.com/scalp.html` lee `report.json` + `state.json` + las
señales/outcomes recientes del bus. Mantén `report.json` completo y `report.alerts`
al día: es lo que ve Jesús. No hace falta que hagas nada extra para el dashboard,
sólo que `analyze.py` corra y commitees su salida.

## calendar.json

Eventos económicos de alto impacto (`{"events":[{"ts":<ms UTC>,"impact":"high","name":"CPI"}]}`).
`analyze.py` separa señales near-news (<=30 min) vs away. Manténlo al día tú o
deja que lo alimente el feed del Session Analyst (`market.json`).

## Modo sombra (cuando el playbook tenga reglas condicionales estables)

Mantén en `state.json` un bloque `shadowRules`: el conjunto de reglas condicionales
que aplicarías tú ahora mismo (qué señales tomarías y con qué SL/objetivo). Cada
corrida, calcula qué habría hecho ese conjunto sobre las señales del período y
compáralo contra: (a) el indicador crudo, (b) tier A+/B solo. Eso es el candidato
a estrategia del bot.

## Escalera de ejecución (gate)

NO recomiendes conectar a cuenta live hasta que, en el segmento objetivo:
n >= 100 · WR TP1 estable 3 semanas · E[R] NETO > 0 con PF neto >= 1.3 · causa de SL
dominante mitigada por un cambio de regla verificado (experimento `confirmed`).
Antes: sólo asesor / demo. Ver `execution-ladder.md`.
