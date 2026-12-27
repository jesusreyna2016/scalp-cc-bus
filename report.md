# Scalp CC · report 2026-12-27T02:32Z
- signals=100765 outcomes=97478 pares_resueltos=100756 pendientes=9 huerfanos=112

## ⚠ ALERTAS (llevar al frente del resumen)
- PIPELINE: tf=1m sin ningun signal nuevo desde 2026-11-27 (30 dias de hueco vs el tf mas fresco del bus; 42527 pares historicos en este tf). Confirmar con Jesus si apago este tf a proposito en TradingView (ej. tras una regla EVITAR del playbook) o si es un corte del pipeline especifico de ese grafico.
- EXPERIMENTO RECHAZADO (revertir): SL basis en INV (hoy 3 capas; input nuevo o extender sc_sl_retest_basis a INV) 3-capas (sc_slbuf x ATR1m + piso sc_floor_atr5 + techo sc_cap_atr5 / sc_cap_adr)->vela 1 del FVG (basis candle1) (sl-inv-fvg-candle1-2026-11-21).
- GATE: 29m/RETEST/LONG cumple el chequeo numerico agregado (n/PF/WR) pero NO el gate completo todavia -- weeklyStable3=False, slCauseMitigated=False. Es un near-miss a vigilar, no subir de peldano.
- SL: SL en la vela 1 del FVG (inversion) rinde PEOR que el de 3 capas (E[R] neto -0.165 vs 0.036, mediana -1.118, delta neto -0.201 CI90 por dias [-0.298, -0.111], n 1396, stop >= 0.3 ATR 1m). Mantener el actual ahi.
- SL: SL en la mecha de la vela del retest rinde PEOR que el de 3 capas (E[R] neto -0.07 vs -0.022, mediana -1.011, delta neto -0.049 CI90 por dias [-0.063, -0.035], n 59790, stop >= 0.3 ATR 1m). Mantener el actual ahi.
- SL: SL en la mecha del retest + vela previa (1m short) rinde PEOR que el de 3 capas (E[R] neto -0.156 vs -0.067, mediana -1.056, delta neto -0.089 CI90 por dias [-0.111, -0.068], n 12687, stop >= 0.3 ATR 1m). Mantener el actual ahi.
- SESSION ANALYST: senales scalp con veredicto SA=AVOID rinden MEJOR de forma no-random (E[R] 0.103 CI90 [0.034, 0.187], n 6305). Contrario a la hipotesis original de agent-instructions.md.
- SESSION ANALYST: senales scalp con veredicto SA=WAIT rinden MEJOR de forma no-random (E[R] 0.07 CI90 [0.047, 0.092], n 47144). Consistente con la hipotesis original de agent-instructions.md.

- E[R] global: {"expR": 0.069, "ci90": [0.051, 0.085], "p_mean_le_0": 0.0, "expRnet": -0.041, "ci90net": [-0.06, -0.022], "p_net_le_0": 1.0, "n": 97366, "days": 110, "ci_method": "day-clustered bootstrap"}
- gate ejecucion: {"readyForLive": true, "segment": "29m/RETEST/LONG", "weeklyStable3": false, "weeklyDetail": [{"week": "2026-W49", "wrTP1": 44.8, "pfNet": 0.76, "ok": false}, {"week": "2026-W50", "wrTP1": 46.5, "pfNet": 0.88, "ok": false}, {"week": "2026-W51", "wrTP1": 45.0, "pfNet": 1.31, "ok": false}], "slCauseMitigated": false, "fullyReady": false, "costTicks": {"default": 2.0}, "note": "Todo NETO de costes (COST_TICKS). readyForLive: n>=100 & E[R] neto>0 & PF neto>=1.3 & WR>=50 en un segmento tf/kind/side (solo agregado historico). fullyReady exige ademas weeklyStable3 (3 semanas CERRADAS seguidas con WR>=50 & PF neto>=1.3 en ese mismo segmento) y slCauseMitigated (experimento con verdict=confirmed dirigido a ese segmento). Solo fullyReady=true es luz verde real para subir de peldano; readyForLive=true con fullyReady=false es un near-miss a vigilar."}
- RETEST stops: sin outcomes del build con SL vela 1 todavia

## Plan Agent · señales OR / IB
- n=12797 · excluidas por stop/TP del lado equivocado: {'IB': 796, 'OR': 346} · R del indicador (TP/SL fijos); neto = menos COST_TICKS. Misma señal en varios tf o simbolos cuenta una vez por grafico.
| seg | n | dias | win% | E[R] | E[R] neto | lb |
|---|--|--|--|--|--|--|
| IB | 9172 | 64 | 38.4 | 0.265 | 0.104 | 0.063 |
| OR | 3625 | 63 | 41.6 | 0.039 | 0.025 | -0.041 |
| IB|NY | 4706 | 63 | 31.9 | 0.191 | 0.047 | -0.006 |
| IB|Globex | 4466 | 64 | 45.2 | 0.344 | 0.165 | 0.102 |
| OR|Asia | 1216 | 62 | 45.7 | 0.143 | 0.128 | 0.037 |
| OR|Globex | 1178 | 62 | 41.1 | 0.027 | 0.013 | -0.079 |
| OR|NY | 1097 | 60 | 38.5 | -0.038 | -0.049 | -0.148 |
| OR|None | 134 | 5 | 33.6 | -0.16 | -0.191 | -0.455 |
| IB|A | 8531 | 64 | 38.8 | 0.25 | 0.098 | 0.058 |
| OR|A | 2287 | 63 | 41.2 | 0.03 | 0.02 | -0.051 |
| OR|A+ | 1338 | 58 | 42.2 | 0.056 | 0.033 | -0.056 |
| IB|A+ | 641 | 58 | 32.8 | 0.47 | 0.186 | 0.011 |
| IB|fade=- | 9172 | 64 | 38.4 | 0.265 | 0.104 | 0.063 |
| OR|fade=0 | 3451 | 63 | 41.6 | 0.04 | 0.028 | -0.04 |
| OR|fade=1 | 174 | 22 | 41.4 | 0.034 | -0.038 | -0.196 |
| IB|bias=neutral | 9172 | 64 | 38.4 | 0.265 | 0.104 | 0.063 |
| OR|bias=si | 3625 | 63 | 41.6 | 0.039 | 0.025 | -0.041 |
| IB|chop=- | 9172 | 64 | 38.4 | 0.265 | 0.104 | 0.063 |
| OR|chop=0 | 3475 | 63 | 41.6 | 0.04 | 0.025 | -0.04 |
| OR|chop=1 | 150 | 47 | 41.3 | 0.033 | 0.02 | -0.114 |
| IB|5m | 2856 | 63 | 40.1 | 0.22 | 0.106 | 0.059 |
| IB|3m | 1599 | 57 | 34.7 | 0.205 | 0.03 | -0.027 |
| IB|2m | 1555 | 49 | 30.2 | 0.17 | -0.058 | -0.132 |
| IB|15m | 1312 | 64 | 53.4 | 0.532 | 0.445 | 0.382 |
| IB|1m | 1242 | 30 | 25.4 | 0.121 | -0.153 | -0.227 |
| OR|5m | 1050 | 63 | 41.7 | 0.043 | 0.027 | -0.032 |
| OR|15m | 830 | 63 | 40.4 | 0.009 | -0.001 | -0.073 |
| OR|3m | 527 | 54 | 42.1 | 0.053 | 0.039 | -0.044 |
| OR|2m | 423 | 49 | 46.3 | 0.158 | 0.136 | 0.036 |
| OR|1m | 281 | 28 | 42.3 | 0.059 | 0.042 | -0.107 |
| IB|10m | 253 | 20 | 47.4 | 0.378 | 0.219 | 0.075 |
| OR|29m | 204 | 27 | 39.7 | -0.007 | -0.015 | -0.161 |
| IB|29m | 198 | 26 | 57.6 | 0.476 | 0.407 | 0.252 |
| OR|10m | 157 | 20 | 38.2 | -0.045 | -0.059 | -0.207 |
| OR|60m | 135 | 27 | 37.0 | -0.074 | -0.08 | -0.246 |
| IB|60m | 124 | 27 | 60.5 | 1.013 | 0.951 | 0.549 |
| IB|240m | 33 | 17 | 78.8 | 1.519 | 1.468 | 0.763 |
| OR|240m | 18 | 10 | 33.3 | -0.167 | -0.173 | -0.545 |
| IB|ES | 3070 | 49 | 32.9 | 0.128 | -0.23 | -0.303 |
| IB|NQ | 2637 | 49 | 35.1 | 0.322 | 0.264 | 0.165 |
| IB|ETHUSDT | 1597 | 63 | 44.7 | 0.38 | 0.361 | 0.285 |
| OR|ES | 1079 | 48 | 43.5 | 0.087 | 0.058 | -0.041 |
| OR|NQ | 1021 | 50 | 40.1 | 0.001 | -0.003 | -0.116 |
| IB|BTCUSDT | 962 | 63 | 47.0 | 0.367 | 0.36 | 0.271 |
| OR|ETHUSDT | 729 | 62 | 41.4 | 0.036 | 0.033 | -0.048 |
| IB|YM | 348 | 20 | 44.0 | 0.267 | 0.267 | 0.123 |
| OR|BTCUSDT | 328 | 62 | 42.4 | 0.059 | 0.059 | -0.051 |
| IB|GC | 314 | 19 | 45.2 | 0.216 | 0.065 | -0.042 |
| IB|CL | 244 | 19 | 50.0 | 0.3 | -0.281 | -0.409 |
| OR|GC | 164 | 21 | 37.2 | -0.07 | -0.085 | -0.231 |
| OR|YM | 159 | 19 | 51.6 | 0.289 | 0.289 | 0.136 |
| OR|CL | 145 | 18 | 31.0 | -0.224 | -0.312 | -0.499 |

Walk-forward (corte 2026-12-02): IB|NY|A|fade=- in 0.029 (n2408) -> out 0.072 (n2010); IB|Globex|A|fade=- in 0.105 (n2241) -> out 0.206 (n1872); OR|Globex|A|fade=0 in 0.032 (n341) -> out -0.102 (n431); OR|Asia|A|fade=0 in -0.019 (n338) -> out 0.192 (n447); OR|NY|A|fade=0 in 0.094 (n323) -> out -0.081 (n362); IB|Globex|A+|fade=- in 0.42 (n226) -> out 0.138 (n127); IB|NY|A+|fade=- in -0.149 (n218) -> out 0.566 (n70); OR|NY|A+|fade=0 in 0.026 (n213) -> out -0.354 (n149); OR|Asia|A+|fade=0 in 0.327 (n208) -> out 0.042 (n163); OR|Globex|A+|fade=0 in 0.341 (n146) -> out -0.013 (n196); OR|None|A+|fade=0 in -0.275 (n89) -> out None (n0); OR|None|A|fade=0 in -0.025 (n45) -> out None (n0)

## Integridad de sigId (colisiones, posible causa de alertas MUESTRA)
```json
{
  "signals": {
    "total_sigIds": 89239,
    "collided_sigIds": 10203,
    "collided_pct": 11.43,
    "delta_days_histogram": {
      "14": 1818,
      "7": 1603,
      "21": 1054,
      "28": 832,
      "42": 720,
      "35": 659,
      "49": 607,
      "56": 503,
      "63": 402,
      "70": 323
    },
    "conflicting_result_n": 0,
    "conflicting_result_examples": []
  },
  "outcomes": {
    "total_sigIds": 86655,
    "collided_sigIds": 9623,
    "collided_pct": 11.1,
    "delta_days_histogram": {
      "14": 1758,
      "7": 1495,
      "21": 1007,
      "28": 787,
      "42": 648,
      "35": 606,
      "49": 573,
      "56": 466,
      "63": 379,
      "70": 302
    },
    "conflicting_result_n": 5782,
    "conflicting_result_examples": [
      "NQ-2-22054-L",
      "GC-1-23394-S",
      "NQ-1-23427-L",
      "NQ-2-22070-L",
      "NQ-2-22078-L",
      "GC-5-21091-S",
      "GC-1-23456-S",
      "GC-1-23459-S"
    ]
  },
  "note": "colision = mismo sigId en >1 archivo diario con receivedAt distinto. 'last wins' en build_pairs() descarta una ocurrencia; si conflicting_result_n>0 confirma que son pares reales distintos, no un reenvio del mismo evento."
}
```

## Por tf / kind / side
| seg | n | WR TP1 | E[R] bruto | E[R] neto | PF | PF neto | SL | MFE p50 | winMAE p75 | rev% |
|---|--|--|--|--|--|--|--|--|--|--|
| 10m/INV/LONG | 17 | 64.7 | 0.421 | 0.389 | 2.97 | 2.8 | 3 | 60.0 | 98.5 | 33.3 |
| 10m/INV/SHORT | 7 | 14.3 | -0.771 | -0.793 | 0.1 | 0.1 | 6 | 255.0 | 125.0 | 83.3 |
| 10m/RETEST/LONG | 848 | 50.6 | 0.087 | 0.045 | 1.19 | 1.09 | 372 | 161.0 | 232.0 | 50.3 |
| 10m/RETEST/SHORT | 695 | 48.6 | 0.146 | 0.111 | 1.3 | 1.22 | 331 | 163.0 | 337.5 | 47.4 |
| 15m/INV/LONG | 17 | 70.6 | 0.231 | 0.194 | 1.78 | 1.62 | 5 | 101.0 | 248.75 | 20.0 |
| 15m/INV/SHORT | 13 | 61.5 | 0.179 | 0.145 | 1.47 | 1.36 | 5 | 97.0 | 973.0 | 20.0 |
| 15m/RETEST/LONG | 2361 | 51.0 | 0.116 | 0.073 | 1.25 | 1.15 | 1043 | 142.5 | 323.0 | 56.6 |
| 15m/RETEST/SHORT | 1924 | 51.7 | 0.184 | 0.143 | 1.41 | 1.3 | 836 | 188.0 | 351.0 | 61.4 |
| 1m/INV/LONG | 632 | 44.9 | 0.113 | -0.026 | 1.25 | 0.95 | 270 | 16.0 | 11.0 | 15.2 |
| 1m/INV/SHORT | 518 | 48.1 | 0.153 | 0.048 | 1.38 | 1.1 | 197 | 23.5 | 14.0 | 18.8 |
| 1m/RETEST/LONG | 22586 | 44.3 | 0.027 | -0.133 | 1.05 | 0.77 | 10856 | 16.0 | 11.0 | 28.6 |
| 1m/RETEST/SHORT | 18791 | 45.0 | 0.056 | -0.065 | 1.11 | 0.88 | 8769 | 21.0 | 14.0 | 28.9 |
| 240m/INV/LONG | 1 | 100.0 | 1.64 | 1.604 | 99.0 | 99.0 | 0 | 476.0 | 137.0 | None |
| 240m/INV/SHORT | 1 | 0.0 | -1.0 | -1.062 | 0.0 | 0.0 | 1 | 108.0 | None | 100.0 |
| 240m/RETEST/LONG | 79 | 32.9 | 0.33 | 0.277 | 1.7 | 1.56 | 23 | 164.0 | 460.75 | 95.7 |
| 240m/RETEST/SHORT | 28 | 32.1 | 1.052 | 1.003 | 3.0 | 2.83 | 10 | 250.0 | 415.0 | 70.0 |
| 29m/INV/LONG | 16 | 56.2 | -0.001 | -0.03 | 1.0 | 0.92 | 5 | 127.0 | 2657.0 | 20.0 |
| 29m/INV/SHORT | 9 | 88.9 | 0.558 | 0.538 | 6.02 | 5.84 | 1 | 151.0 | 132.5 | 0.0 |
| 29m/RETEST/LONG | 1095 | 51.3 | 0.216 | 0.18 | 1.49 | 1.4 | 442 | 178.5 | 347.5 | 56.6 |
| 29m/RETEST/SHORT | 1003 | 47.8 | 0.151 | 0.111 | 1.32 | 1.22 | 443 | 203.5 | 409.5 | 70.0 |
| 2m/INV/LONG | 256 | 50.8 | -0.006 | -0.1 | 0.99 | 0.79 | 107 | 19.0 | 16.0 | 15.0 |
| 2m/INV/SHORT | 193 | 53.4 | 0.193 | 0.114 | 1.53 | 1.29 | 67 | 32.0 | 22.0 | 31.3 |
| 2m/RETEST/LONG | 11275 | 47.2 | 0.043 | -0.091 | 1.09 | 0.84 | 5329 | 21.0 | 15.0 | 38.3 |
| 2m/RETEST/SHORT | 8773 | 47.2 | 0.042 | -0.061 | 1.09 | 0.89 | 4149 | 27.0 | 18.0 | 38.7 |
| 3m/INV/LONG | 112 | 60.7 | 0.173 | 0.123 | 1.53 | 1.35 | 36 | 36.0 | 49.0 | 44.4 |
| 3m/INV/SHORT | 84 | 60.7 | 0.005 | -0.041 | 1.01 | 0.9 | 31 | 48.0 | 58.5 | 22.6 |
| 3m/RETEST/LONG | 8490 | 51.1 | 0.091 | 0.001 | 1.2 | 1.0 | 3794 | 34.0 | 31.0 | 45.8 |
| 3m/RETEST/SHORT | 6527 | 51.6 | 0.107 | 0.018 | 1.23 | 1.04 | 2913 | 35.0 | 34.0 | 47.8 |
| 5m/INV/LONG | 111 | 64.0 | 0.106 | 0.059 | 1.34 | 1.18 | 33 | 51.0 | 71.5 | 54.5 |
| 5m/INV/SHORT | 91 | 47.3 | -0.104 | -0.144 | 0.79 | 0.72 | 43 | 53.0 | 63.5 | 37.2 |
| 5m/RETEST/LONG | 7822 | 51.2 | 0.112 | 0.049 | 1.24 | 1.1 | 3452 | 81.0 | 136.0 | 49.0 |
| 5m/RETEST/SHORT | 6061 | 50.7 | 0.103 | 0.049 | 1.22 | 1.1 | 2694 | 91.0 | 147.75 | 47.8 |
| 60m/INV/LONG | 2 | 50.0 | -0.005 | -0.007 | 0.99 | 0.99 | 1 | 6778.0 | 8733.0 | 0.0 |
| 60m/INV/SHORT | 1 | 100.0 | 3.91 | 3.904 | 99.0 | 99.0 | 0 | 1523.0 | 140.0 | None |
| 60m/RETEST/LONG | 183 | 43.7 | 0.144 | 0.118 | 1.3 | 1.24 | 73 | 390.0 | 1087.25 | 65.8 |
| 60m/RETEST/SHORT | 134 | 29.9 | -0.267 | -0.29 | 0.6 | 0.57 | 79 | 576.0 | 529.75 | 65.8 |

## Por tier
| seg | n | WR TP1 | E[R] bruto | E[R] neto | PF | PF neto | SL | MFE p50 | winMAE p75 | rev% |
|---|--|--|--|--|--|--|--|--|--|--|
| A+ | 6258 | 24.1 | 0.055 | -0.074 | 1.08 | 0.9 | 4062 | 35.0 | 19.0 | 21.5 |
| B | 41316 | 48.0 | 0.061 | -0.057 | 1.13 | 0.89 | 18828 | 23.0 | 18.0 | 37.9 |
| C | 53182 | 50.0 | 0.076 | -0.025 | 1.17 | 0.95 | 23529 | 32.0 | 31.5 | 41.2 |

## Por killzone
| seg | n | WR TP1 | E[R] bruto | E[R] neto | PF | PF neto | SL | MFE p50 | winMAE p75 | rev% |
|---|--|--|--|--|--|--|--|--|--|--|
| Asia | 35640 | 49.8 | 0.083 | -0.059 | 1.18 | 0.89 | 16008 | 21.0 | 19.0 | 38.8 |
| London | 14756 | 47.2 | 0.055 | -0.059 | 1.11 | 0.89 | 7039 | 25.0 | 21.0 | 39.5 |
| NY | 18985 | 45.6 | 0.068 | -0.01 | 1.14 | 0.98 | 9018 | 40.0 | 33.0 | 41.5 |
| Sin KZ | 31375 | 46.3 | 0.059 | -0.03 | 1.12 | 0.94 | 14354 | 31.0 | 26.0 | 34.7 |

## Por nearEdge
| seg | n | WR TP1 | E[R] bruto | E[R] neto | PF | PF neto | SL | MFE p50 | winMAE p75 | rev% |
|---|--|--|--|--|--|--|--|--|--|--|
| edge=-1 | 30867 | 46.4 | 0.075 | -0.018 | 1.15 | 0.97 | 14376 | 34.0 | 30.0 | 37.6 |
| edge=0 | 35961 | 49.8 | 0.071 | -0.05 | 1.15 | 0.9 | 16231 | 25.0 | 21.0 | 40.5 |
| edge=1 | 33928 | 46.2 | 0.061 | -0.052 | 1.13 | 0.9 | 15812 | 26.0 | 23.0 | 36.3 |

## Por aligned
| seg | n | WR TP1 | E[R] bruto | E[R] neto | PF | PF neto | SL | MFE p50 | winMAE p75 | rev% |
|---|--|--|--|--|--|--|--|--|--|--|
| aligned=0 | 9992 | 53.5 | 0.129 | 0.04 | 1.29 | 1.08 | 4401 | 46.0 | 78.0 | 63.0 |
| aligned=1 | 90764 | 46.9 | 0.062 | -0.05 | 1.13 | 0.91 | 42018 | 27.0 | 22.0 | 35.6 |

## Por kind/side x nearEdge
| seg | n | WR TP1 | E[R] bruto | E[R] neto | PF | PF neto | SL | MFE p50 | winMAE p75 | rev% |
|---|--|--|--|--|--|--|--|--|--|--|
| INV/LONG|edge=-1 | 69 | 49.3 | -0.057 | -0.131 | 0.88 | 0.75 | 32 | 31.5 | 69.25 | 31.2 |
| INV/LONG|edge=0 | 423 | 59.3 | 0.164 | 0.057 | 1.46 | 1.14 | 142 | 24.0 | 22.0 | 31.7 |
| INV/LONG|edge=1 | 672 | 44.9 | 0.072 | -0.039 | 1.16 | 0.92 | 286 | 19.0 | 16.0 | 13.6 |
| INV/SHORT|edge=-1 | 557 | 47.6 | 0.133 | 0.051 | 1.32 | 1.11 | 220 | 31.0 | 18.0 | 22.7 |
| INV/SHORT|edge=0 | 305 | 52.5 | 0.085 | -0.011 | 1.21 | 0.98 | 115 | 24.0 | 23.25 | 30.4 |
| INV/SHORT|edge=1 | 55 | 70.9 | 0.205 | 0.153 | 1.7 | 1.49 | 16 | 52.0 | 82.0 | 18.8 |
| RETEST/LONG|edge=-1 | 8697 | 51.5 | 0.12 | 0.023 | 1.26 | 1.04 | 3952 | 42.0 | 56.0 | 55.7 |
| RETEST/LONG|edge=0 | 20262 | 49.6 | 0.059 | -0.075 | 1.13 | 0.86 | 9230 | 23.0 | 20.0 | 40.4 |
| RETEST/LONG|edge=1 | 25780 | 44.3 | 0.043 | -0.075 | 1.09 | 0.87 | 12202 | 24.0 | 19.0 | 30.6 |
| RETEST/SHORT|edge=-1 | 21544 | 44.3 | 0.055 | -0.035 | 1.11 | 0.93 | 10172 | 31.0 | 24.0 | 30.9 |
| RETEST/SHORT|edge=0 | 14971 | 49.7 | 0.084 | -0.021 | 1.18 | 0.96 | 6744 | 28.0 | 21.0 | 40.9 |
| RETEST/SHORT|edge=1 | 7421 | 52.6 | 0.119 | 0.023 | 1.26 | 1.04 | 3308 | 39.0 | 55.0 | 59.2 |

## Por kind/side x tier
| seg | n | WR TP1 | E[R] bruto | E[R] neto | PF | PF neto | SL | MFE p50 | winMAE p75 | rev% |
|---|--|--|--|--|--|--|--|--|--|--|
| INV/LONG|tier=B | 384 | 40.4 | 0.011 | -0.11 | 1.02 | 0.81 | 183 | 19.0 | 13.5 | 10.9 |
| INV/LONG|tier=C | 780 | 55.4 | 0.14 | 0.04 | 1.38 | 1.1 | 277 | 22.0 | 22.25 | 26.7 |
| INV/SHORT|tier=B | 299 | 50.2 | 0.153 | 0.06 | 1.39 | 1.14 | 111 | 27.0 | 13.0 | 14.4 |
| INV/SHORT|tier=C | 618 | 50.8 | 0.107 | 0.026 | 1.26 | 1.06 | 240 | 31.0 | 30.0 | 30.0 |
| RETEST/LONG|tier=A+ | 3609 | 23.8 | 0.048 | -0.099 | 1.07 | 0.87 | 2375 | 29.0 | 16.0 | 19.2 |
| RETEST/LONG|tier=B | 22469 | 48.3 | 0.064 | -0.065 | 1.14 | 0.88 | 10231 | 21.0 | 16.0 | 39.2 |
| RETEST/LONG|tier=C | 28661 | 49.8 | 0.061 | -0.049 | 1.13 | 0.9 | 12778 | 29.0 | 31.0 | 40.7 |
| RETEST/SHORT|tier=A+ | 2649 | 24.6 | 0.064 | -0.04 | 1.09 | 0.95 | 1687 | 45.5 | 22.25 | 24.7 |
| RETEST/SHORT|tier=B | 18164 | 47.8 | 0.057 | -0.047 | 1.12 | 0.91 | 8303 | 26.0 | 20.0 | 37.3 |
| RETEST/SHORT|tier=C | 23123 | 50.0 | 0.092 | 0.002 | 1.2 | 1.0 | 10234 | 35.0 | 33.0 | 42.5 |

## Por kind/side x aligned
| seg | n | WR TP1 | E[R] bruto | E[R] neto | PF | PF neto | SL | MFE p50 | winMAE p75 | rev% |
|---|--|--|--|--|--|--|--|--|--|--|
| INV/LONG|aligned=0 | 33 | 66.7 | 0.15 | 0.107 | 1.5 | 1.33 | 10 | 39.0 | 330.0 | 60.0 |
| INV/LONG|aligned=1 | 1131 | 50.0 | 0.096 | -0.013 | 1.23 | 0.97 | 450 | 21.0 | 17.0 | 19.6 |
| INV/SHORT|aligned=0 | 27 | 74.1 | 0.146 | 0.109 | 1.56 | 1.4 | 7 | 53.0 | 110.0 | 28.6 |
| INV/SHORT|aligned=1 | 890 | 49.9 | 0.121 | 0.035 | 1.3 | 1.08 | 344 | 30.0 | 21.25 | 25.0 |
| RETEST/LONG|aligned=0 | 4824 | 52.5 | 0.125 | 0.042 | 1.27 | 1.08 | 2171 | 52.0 | 90.5 | 62.9 |
| RETEST/LONG|aligned=1 | 49915 | 46.9 | 0.055 | -0.069 | 1.11 | 0.87 | 23213 | 24.0 | 20.0 | 35.8 |
| RETEST/SHORT|aligned=0 | 5108 | 54.3 | 0.133 | 0.038 | 1.3 | 1.08 | 2213 | 41.0 | 64.0 | 63.1 |
| RETEST/SHORT|aligned=1 | 38828 | 46.7 | 0.068 | -0.028 | 1.14 | 0.95 | 18011 | 30.0 | 23.0 | 35.9 |

## Autopsia de SL
n_losses=46419  causas: RR-bajo×18126, stop-en-el-minimo×17709, contra-estructura×16164, killzone-Asia-largo×8949, estirado×8240, chop×6976, sin-nivel-detras×5827, SL-muy-pegado×5671, sin-causa-clara×4719, contra-sesgo×4401
- INV/LONG (n=460): killzone-Asia-largo×212, RR-bajo×200, contra-estructura×152, stop-en-el-minimo×94, estirado×90, chop×56, SL-muy-pegado×51, sin-nivel-detras×51, sin-causa-clara×31, contra-sesgo×10
- INV/SHORT (n=351): RR-bajo×163, contra-estructura×96, stop-en-el-minimo×88, sin-causa-clara×61, estirado×60, chop×49, SL-muy-pegado×45, sin-nivel-detras×31, contra-sesgo×7
- RETEST/LONG (n=25384): RR-bajo×9958, stop-en-el-minimo×9666, contra-estructura×9187, killzone-Asia-largo×8737, estirado×4469, chop×3763, sin-nivel-detras×3298, SL-muy-pegado×2933, contra-sesgo×2171, sin-causa-clara×2110
- RETEST/SHORT (n=20224): stop-en-el-minimo×7861, RR-bajo×7805, contra-estructura×6729, estirado×3621, chop×3108, SL-muy-pegado×2642, sin-causa-clara×2517, sin-nivel-detras×2447, contra-sesgo×2213

## Autopsia de SL · semana 2026-W52 (para revision semanal)
n_losses=1349  causas: stop-en-el-minimo×598, RR-bajo×520, contra-estructura×332, killzone-Asia-largo×292, estirado×260, chop×197, SL-muy-pegado×161, sin-causa-clara×142, sin-nivel-detras×15
ejemplos por causa: {"stop-en-el-minimo": ["GC-60-1797807600000-L", "GC-3-1797813900000-L", "BTCUSDT-5-1797814800000-S", "BTCUSDT-5-1797815700000-S", "CL-3-1797815880000-L"], "RR-bajo": ["GC-60-1797807600000-L", "ES-3-1797812460000-L", "ES-3-1797814260000-L", "BTCUSDT-5-1797814800000-S", "GC-3-1797814980000-L"], "contra-estructura": ["GC-60-1797807600000-L", "CL-3-1797815880000-L", "CL-10-1797817200000-L", "GC-15-1797819300000-S", "GC-3-1797824880000-S"]}

## Autopsia de SL · tendencia semanal de causas (% de las perdidas de esa semana)
```json
{
  "2026-W45": {
    "n_losses": 3612,
    "causes_pct": {
      "stop-en-el-minimo": 42.7,
      "RR-bajo": 40.6,
      "contra-estructura": 38.6,
      "contra-sesgo": 20.3,
      "estirado": 18.5,
      "chop": 15.7,
      "killzone-Asia-largo": 13.9,
      "sin-nivel-detras": 13.2,
      "SL-muy-pegado": 10.8,
      "sin-causa-clara": 9.6
    }
  },
  "2026-W46": {
    "n_losses": 3827,
    "causes_pct": {
      "stop-en-el-minimo": 42.0,
      "RR-bajo": 39.5,
      "contra-estructura": 39.2,
      "killzone-Asia-largo": 21.2,
      "contra-sesgo": 18.5,
      "estirado": 17.8,
      "chop": 14.8,
      "sin-nivel-detras": 14.7,
      "SL-muy-pegado": 11.4,
      "sin-causa-clara": 8.2
    }
  },
  "2026-W47": {
    "n_losses": 4710,
    "causes_pct": {
      "stop-en-el-minimo": 41.2,
      "RR-bajo": 40.9,
      "contra-estructura": 38.0,
      "contra-sesgo": 17.2,
      "estirado": 16.7,
      "chop": 15.9,
      "SL-muy-pegado": 12.3,
      "sin-nivel-detras": 12.2,
      "sin-causa-clara": 9.8,
      "killzone-Asia-largo": 9.5
    }
  },
  "2026-W48": {
    "n_losses": 4017,
    "causes_pct": {
      "stop-en-el-minimo": 41.8,
      "contra-estructura": 39.8,
      "RR-bajo": 39.3,
      "killzone-Asia-largo": 21.8,
      "contra-sesgo": 20.2,
      "estirado": 18.7,
      "chop": 15.4,
      "SL-muy-pegado": 10.9,
      "sin-nivel-detras": 9.6,
      "sin-causa-clara": 8.7
    }
  },
  "2026-W49": {
    "n_losses": 2012,
    "causes_pct": {
      "stop-en-el-minimo": 41.0,
      "RR-bajo": 38.0,
      "contra-estructura": 25.4,
      "estirado": 20.7,
      "killzone-Asia-largo": 20.4,
      "chop": 17.6,
      "SL-muy-pegado": 13.5,
      "sin-causa-clara": 12.0,
      "contra-sesgo": 2.3,
      "sin-nivel-detras": 1.1
    }
  },
  "2026-W50": {
    "n_losses": 1781,
    "causes_pct": {
      "stop-en-el-minimo": 38.5,
      "RR-bajo": 37.9,
      "contra-estructura": 23.1,
      "estirado": 19.7,
      "sin-causa-clara": 14.3,
      "chop": 14.0,
      "SL-muy-pegado": 13.8,
      "killzone-Asia-largo": 13.4,
      "sin-nivel-detras": 1.4
    }
  },
  "2026-W51": {
    "n_losses": 1819,
    "causes_pct": {
      "stop-en-el-minimo": 46.2,
      "RR-bajo": 37.9,
      "contra-estructura": 23.1,
      "estirado": 19.0,
      "killzone-Asia-largo": 18.0,
      "chop": 15.0,
      "SL-muy-pegado": 13.7,
      "sin-causa-clara": 9.7,
      "sin-nivel-detras": 1.4
    }
  },
  "2026-W52": {
    "n_losses": 1349,
    "causes_pct": {
      "stop-en-el-minimo": 44.3,
      "RR-bajo": 38.5,
      "contra-estructura": 24.6,
      "killzone-Asia-largo": 21.6,
      "estirado": 19.3,
      "chop": 14.6,
      "SL-muy-pegado": 11.9,
      "sin-causa-clara": 10.5,
      "sin-nivel-detras": 1.1
    }
  }
}
```

## Contrafactual de gestion
```json
{
  "n": 9,
  "baseline_nextLevel_expR": 0.276,
  "fixed_1R": [
    0.258,
    8
  ],
  "fixed_1_5R": [
    0.276,
    8
  ],
  "fixed_2R": [
    0.276,
    8
  ],
  "fixed_3R": [
    0.276,
    8
  ],
  "altSL_0_5x_struct": [
    0.281,
    9
  ],
  "altSL_1_5x_struct": [
    0.26,
    9
  ],
  "note": "fixed_XR: R esperado si el objetivo fuera XR fijo con SL=struct. altSL: SL a mult del SL struct."
}
```

## Modelo GESTIONADO (escalera + parciales) vs INGENUO
```json
{
  "overall": {
    "n": 97353,
    "naive_expR": 0.069,
    "managed_expR": 0.112,
    "delta": 0.043,
    "avgEntryBetterTk_p50": 2.8,
    "fill_t3plus_pct": 43.0,
    "fill_full_pct": 30.3,
    "m1_rate": 37.5,
    "m2_rate": 22.7,
    "m3_rate": 11.9,
    "beAfterM1_rate": 18.8
  },
  "by_tf_kind_side": {
    "10m/INV/LONG": {
      "n": 14,
      "naive_expR": 0.421,
      "managed_expR": 0.208,
      "delta": -0.214,
      "avgEntryBetterTk_p50": 0.0,
      "fill_t3plus_pct": 14.3,
      "fill_full_pct": 7.1,
      "m1_rate": 35.7,
      "m2_rate": 14.3,
      "m3_rate": 7.1,
      "beAfterM1_rate": 21.4
    },
    "10m/INV/SHORT": {
      "n": 7,
      "naive_expR": -0.771,
      "managed_expR": -0.476,
      "delta": 0.295,
      "avgEntryBetterTk_p50": 72.8,
      "fill_t3plus_pct": 71.4,
      "fill_full_pct": 57.1,
      "m1_rate": 28.6,
      "m2_rate": 14.3,
      "m3_rate": 0.0,
      "beAfterM1_rate": 14.3
    },
    "10m/RETEST/LONG": {
      "n": 806,
      "naive_expR": 0.087,
      "managed_expR": 0.018,
      "delta": -0.069,
      "avgEntryBetterTk_p50": 4.4,
      "fill_t3plus_pct": 32.0,
      "fill_full_pct": 22.5,
      "m1_rate": 36.1,
      "m2_rate": 18.1,
      "m3_rate": 11.3,
      "beAfterM1_rate": 22.7
    },
    "10m/RETEST/SHORT": {
      "n": 677,
      "naive_expR": 0.146,
      "managed_expR": 0.121,
      "delta": -0.025,
      "avgEntryBetterTk_p50": 6.1,
      "fill_t3plus_pct": 34.3,
      "fill_full_pct": 21.4,
      "m1_rate": 39.4,
      "m2_rate": 25.4,
      "m3_rate": 12.9,
      "beAfterM1_rate": 21.0
    },
    "15m/INV/LONG": {
      "n": 17,
      "naive_expR": 0.231,
      "managed_expR": 0.197,
      "delta": -0.034,
      "avgEntryBetterTk_p50": 22.0,
      "fill_t3plus_pct": 35.3,
      "fill_full_pct": 29.4,
      "m1_rate": 41.2,
      "m2_rate": 29.4,
      "m3_rate": 11.8,
      "beAfterM1_rate": 11.8
    },
    "15m/INV/SHORT": {
      "n": 13,
      "naive_expR": 0.179,
      "managed_expR": 0.068,
      "delta": -0.112,
      "avgEntryBetterTk_p50": 11.9,
      "fill_t3plus_pct": 30.8,
      "fill_full_pct": 23.1,
      "m1_rate": 38.5,
      "m2_rate": 23.1,
      "m3_rate": 0.0,
      "beAfterM1_rate": 23.1
    },
    "15m/RETEST/LONG": {
      "n": 2266,
      "naive_expR": 0.116,
      "managed_expR": -0.095,
      "delta": -0.212,
      "avgEntryBetterTk_p50": 1.4,
      "fill_t3plus_pct": 29.4,
      "fill_full_pct": 20.6,
      "m1_rate": 32.9,
      "m2_rate": 18.0,
      "m3_rate": 9.7,
      "beAfterM1_rate": 18.1
    },
    "15m/RETEST/SHORT": {
      "n": 1845,
      "naive_expR": 0.184,
      "managed_expR": 0.08,
      "delta": -0.104,
      "avgEntryBetterTk_p50": 0.0,
      "fill_t3plus_pct": 27.9,
      "fill_full_pct": 17.8,
      "m1_rate": 39.9,
      "m2_rate": 23.1,
      "m3_rate": 13.9,
      "beAfterM1_rate": 22.0
    },
    "1m/INV/LONG": {
      "n": 608,
      "naive_expR": 0.113,
      "managed_expR": 0.245,
      "delta": 0.132,
      "avgEntryBetterTk_p50": 2.7,
      "fill_t3plus_pct": 51.2,
      "fill_full_pct": 38.2,
      "m1_rate": 41.0,
      "m2_rate": 24.5,
      "m3_rate": 12.5,
      "beAfterM1_rate": 18.6
    },
    "1m/INV/SHORT": {
      "n": 494,
      "naive_expR": 0.153,
      "managed_expR": 0.301,
      "delta": 0.149,
      "avgEntryBetterTk_p50": 3.1,
      "fill_t3plus_pct": 49.2,
      "fill_full_pct": 37.7,
      "m1_rate": 40.5,
      "m2_rate": 25.7,
      "m3_rate": 13.4,
      "beAfterM1_rate": 17.2
    },
    "1m/RETEST/LONG": {
      "n": 21907,
      "naive_expR": 0.027,
      "managed_expR": 0.127,
      "delta": 0.099,
      "avgEntryBetterTk_p50": 2.4,
      "fill_t3plus_pct": 48.2,
      "fill_full_pct": 34.4,
      "m1_rate": 37.4,
      "m2_rate": 22.9,
      "m3_rate": 12.2,
      "beAfterM1_rate": 17.8
    },
    "1m/RETEST/SHORT": {
      "n": 18028,
      "naive_expR": 0.056,
      "managed_expR": 0.169,
      "delta": 0.113,
      "avgEntryBetterTk_p50": 2.9,
      "fill_t3plus_pct": 47.6,
      "fill_full_pct": 34.2,
      "m1_rate": 38.7,
      "m2_rate": 24.5,
      "m3_rate": 13.2,
      "beAfterM1_rate": 17.9
    },
    "240m/RETEST/LONG": {
      "n": 49,
      "naive_expR": 0.33,
      "managed_expR": -0.231,
      "delta": -0.561,
      "avgEntryBetterTk_p50": 0.0,
      "fill_t3plus_pct": 14.3,
      "fill_full_pct": 6.1,
      "m1_rate": 28.6,
      "m2_rate": 26.5,
      "m3_rate": 18.4,
      "beAfterM1_rate": 4.1
    },
    "240m/RETEST/SHORT": {
      "n": 19,
      "naive_expR": 1.052,
      "managed_expR": -0.456,
      "delta": -1.508,
      "avgEntryBetterTk_p50": 0.0,
      "fill_t3plus_pct": 10.5,
      "fill_full_pct": 5.3,
      "m1_rate": 21.1,
      "m2_rate": 15.8,
      "m3_rate": 15.8,
      "beAfterM1_rate": 10.5
    },
    "29m/INV/LONG": {
      "n": 14,
      "naive_expR": -0.001,
      "managed_expR": -0.121,
      "delta": -0.121,
      "avgEntryBetterTk_p50": 2.95,
      "fill_t3plus_pct": 35.7,
      "fill_full_pct": 35.7,
      "m1_rate": 28.6,
      "m2_rate": 14.3,
      "m3_rate": 7.1,
      "beAfterM1_rate": 14.3
    },
    "29m/INV/SHORT": {
      "n": 9,
      "naive_expR": 0.558,
      "managed_expR": 0.631,
      "delta": 0.074,
      "avgEntryBetterTk_p50": 14.6,
      "fill_t3plus_pct": 33.3,
      "fill_full_pct": 11.1,
      "m1_rate": 55.6,
      "m2_rate": 33.3,
      "m3_rate": 33.3,
      "beAfterM1_rate": 22.2
    },
    "29m/RETEST/LONG": {
      "n": 1008,
      "naive_expR": 0.216,
      "managed_expR": -0.017,
      "delta": -0.234,
      "avgEntryBetterTk_p50": 7.7,
      "fill_t3plus_pct": 33.1,
      "fill_full_pct": 23.2,
      "m1_rate": 37.1,
      "m2_rate": 23.3,
      "m3_rate": 13.8,
      "beAfterM1_rate": 17.0
    },
    "29m/RETEST/SHORT": {
      "n": 932,
      "naive_expR": 0.151,
      "managed_expR": -0.01,
      "delta": -0.161,
      "avgEntryBetterTk_p50": 0.0,
      "fill_t3plus_pct": 26.6,
      "fill_full_pct": 15.9,
      "m1_rate": 37.7,
      "m2_rate": 23.7,
      "m3_rate": 14.5,
      "beAfterM1_rate": 18.5
    },
    "2m/INV/LONG": {
      "n": 249,
      "naive_expR": -0.006,
      "managed_expR": 0.082,
      "delta": 0.087,
      "avgEntryBetterTk_p50": 4.8,
      "fill_t3plus_pct": 57.0,
      "fill_full_pct": 41.0,
      "m1_rate": 27.7,
      "m2_rate": 16.9,
      "m3_rate": 7.2,
      "beAfterM1_rate": 12.0
    },
    "2m/INV/SHORT": {
      "n": 188,
      "naive_expR": 0.193,
      "managed_expR": 0.347,
      "delta": 0.153,
      "avgEntryBetterTk_p50": 4.2,
      "fill_t3plus_pct": 47.9,
      "fill_full_pct": 36.2,
      "m1_rate": 39.4,
      "m2_rate": 27.1,
      "m3_rate": 14.9,
      "beAfterM1_rate": 14.4
    },
    "2m/RETEST/LONG": {
      "n": 10945,
      "naive_expR": 0.043,
      "managed_expR": 0.095,
      "delta": 0.052,
      "avgEntryBetterTk_p50": 2.9,
      "fill_t3plus_pct": 45.2,
      "fill_full_pct": 32.0,
      "m1_rate": 36.4,
      "m2_rate": 21.9,
      "m3_rate": 11.5,
      "beAfterM1_rate": 18.8
    },
    "2m/RETEST/SHORT": {
      "n": 8521,
      "naive_expR": 0.042,
      "managed_expR": 0.136,
      "delta": 0.094,
      "avgEntryBetterTk_p50": 3.5,
      "fill_t3plus_pct": 44.4,
      "fill_full_pct": 31.5,
      "m1_rate": 37.9,
      "m2_rate": 23.6,
      "m3_rate": 12.2,
      "beAfterM1_rate": 19.4
    },
    "3m/INV/LONG": {
      "n": 111,
      "naive_expR": 0.173,
      "managed_expR": 0.182,
      "delta": 0.01,
      "avgEntryBetterTk_p50": 6.8,
      "fill_t3plus_pct": 49.5,
      "fill_full_pct": 36.9,
      "m1_rate": 27.9,
      "m2_rate": 12.6,
      "m3_rate": 7.2,
      "beAfterM1_rate": 15.3
    },
    "3m/INV/SHORT": {
      "n": 83,
      "naive_expR": 0.005,
      "managed_expR": 0.215,
      "delta": 0.209,
      "avgEntryBetterTk_p50": 9.6,
      "fill_t3plus_pct": 48.2,
      "fill_full_pct": 39.8,
      "m1_rate": 21.7,
      "m2_rate": 18.1,
      "m3_rate": 8.4,
      "beAfterM1_rate": 6.0
    },
    "3m/RETEST/LONG": {
      "n": 8266,
      "naive_expR": 0.091,
      "managed_expR": 0.075,
      "delta": -0.016,
      "avgEntryBetterTk_p50": 3.5,
      "fill_t3plus_pct": 41.5,
      "fill_full_pct": 29.1,
      "m1_rate": 36.8,
      "m2_rate": 21.0,
      "m3_rate": 10.0,
      "beAfterM1_rate": 19.8
    },
    "3m/RETEST/SHORT": {
      "n": 6380,
      "naive_expR": 0.107,
      "managed_expR": 0.105,
      "delta": -0.003,
      "avgEntryBetterTk_p50": 3.5,
      "fill_t3plus_pct": 40.3,
      "fill_full_pct": 27.8,
      "m1_rate": 38.1,
      "m2_rate": 21.9,
      "m3_rate": 11.3,
      "beAfterM1_rate": 20.9
    },
    "5m/INV/LONG": {
      "n": 106,
      "naive_expR": 0.106,
      "managed_expR": 0.148,
      "delta": 0.042,
      "avgEntryBetterTk_p50": 4.2,
      "fill_t3plus_pct": 41.5,
      "fill_full_pct": 33.0,
      "m1_rate": 22.6,
      "m2_rate": 11.3,
      "m3_rate": 4.7,
      "beAfterM1_rate": 16.0
    },
    "5m/INV/SHORT": {
      "n": 88,
      "naive_expR": -0.104,
      "managed_expR": -0.027,
      "delta": 0.077,
      "avgEntryBetterTk_p50": 9.1,
      "fill_t3plus_pct": 55.7,
      "fill_full_pct": 43.2,
      "m1_rate": 21.6,
      "m2_rate": 14.8,
      "m3_rate": 9.1,
      "beAfterM1_rate": 9.1
    },
    "5m/RETEST/LONG": {
      "n": 7568,
      "naive_expR": 0.112,
      "managed_expR": 0.077,
      "delta": -0.035,
      "avgEntryBetterTk_p50": 1.9,
      "fill_t3plus_pct": 34.7,
      "fill_full_pct": 24.1,
      "m1_rate": 37.5,
      "m2_rate": 22.1,
      "m3_rate": 11.0,
      "beAfterM1_rate": 20.2
    },
    "5m/RETEST/SHORT": {
      "n": 5857,
      "naive_expR": 0.103,
      "managed_expR": 0.107,
      "delta": 0.004,
      "avgEntryBetterTk_p50": 2.5,
      "fill_t3plus_pct": 34.3,
      "fill_full_pct": 23.1,
      "m1_rate": 37.3,
      "m2_rate": 22.5,
      "m3_rate": 11.4,
      "beAfterM1_rate": 20.0
    },
    "60m/RETEST/LONG": {
      "n": 154,
      "naive_expR": 0.144,
      "managed_expR": -0.104,
      "delta": -0.249,
      "avgEntryBetterTk_p50": 0.0,
      "fill_t3plus_pct": 22.1,
      "fill_full_pct": 17.5,
      "m1_rate": 34.4,
      "m2_rate": 24.0,
      "m3_rate": 16.9,
      "beAfterM1_rate": 13.6
    },
    "60m/RETEST/SHORT": {
      "n": 119,
      "naive_expR": -0.267,
      "managed_expR": -0.32,
      "delta": -0.054,
      "avgEntryBetterTk_p50": 0.0,
      "fill_t3plus_pct": 26.1,
      "fill_full_pct": 16.8,
      "m1_rate": 26.9,
      "m2_rate": 19.3,
      "m3_rate": 14.3,
      "beAfterM1_rate": 9.2
    }
  }
}
```

## SL de 3 capas vs SL = vela 1 del FVG (medicion paralela, mismos TP)
```json
{
  "overall": {
    "n": 84440,
    "layer_expR": 0.068,
    "orig_expR": 0.263,
    "delta_orig_minus_layer": 0.195,
    "delta_ci90": [
      0.152,
      0.25
    ],
    "delta_beats_zero": true,
    "delta_below_zero": false,
    "layer_expRnet": -0.025,
    "orig_expRnet": 0.028,
    "orig_medianRnet": -1.036,
    "delta_net": 0.053,
    "delta_net_ci90_days": [
      0.003,
      0.111
    ],
    "delta_net_beats_zero": true,
    "delta_net_below_zero": false,
    "layer_wrTP1": 49.2,
    "orig_wrTP1": 37.1,
    "slTk_p50": 30.0,
    "slOrigTk_p50": 15.0,
    "orig_wider_pct": 8.0,
    "orig_saved_from_SL": 478,
    "orig_caused_SL": 10711
  },
  "note": "overall/by_tf_kind_side = solo build retestBar (legacy excluido)",
  "invalid_geometry": 5765,
  "invalid_by_seg": {
    "2m/RETEST/LONG": 690,
    "1m/RETEST/SHORT": 1114,
    "2m/RETEST/SHORT": 373,
    "1m/RETEST/LONG": 2186,
    "1m/INV/SHORT": 69,
    "5m/RETEST/LONG": 256,
    "1m/INV/LONG": 105,
    "2m/INV/LONG": 30,
    "5m/INV/LONG": 4,
    "2m/INV/SHORT": 11,
    "5m/RETEST/SHORT": 147,
    "5m/INV/SHORT": 6,
    "3m/RETEST/LONG": 410,
    "3m/RETEST/SHORT": 269,
    "15m/RETEST/LONG": 26,
    "29m/RETEST/SHORT": 11,
    "15m/RETEST/SHORT": 27,
    "29m/RETEST/LONG": 7,
    "3m/INV/LONG": 5,
    "3m/INV/SHORT": 7,
    "10m/RETEST/LONG": 9,
    "29m/INV/SHORT": 1,
    "10m/RETEST/SHORT": 1,
    "10m/INV/LONG": 1
  },
  "by_basis": {
    "candle1": {
      "n": 1755,
      "layer_expR": 0.114,
      "orig_expR": 1.354,
      "delta_orig_minus_layer": 1.239,
      "delta_ci90": [
        0.023,
        3.505
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": 0.03,
      "orig_expRnet": 0.995,
      "orig_medianRnet": -1.154,
      "delta_net": 0.966,
      "delta_net_ci90_days": [
        -0.241,
        3.097
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 53.0,
      "orig_wrTP1": 28.7,
      "slTk_p50": 30.0,
      "slOrigTk_p50": 7.0,
      "orig_wider_pct": 4.1,
      "orig_saved_from_SL": 3,
      "orig_caused_SL": 430
    },
    "legacy": {
      "n": 6,
      "layer_expR": 0.227,
      "orig_expR": 1.598,
      "delta_orig_minus_layer": 1.372,
      "delta_ci90": [
        null,
        null
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": -0.054,
      "orig_expRnet": 1.204,
      "orig_medianRnet": 0.112,
      "delta_net": null,
      "delta_net_ci90_days": null,
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 83.3,
      "orig_wrTP1": 100.0,
      "slTk_p50": 7.0,
      "slOrigTk_p50": 10.0,
      "orig_wider_pct": 50.0,
      "orig_saved_from_SL": 1,
      "orig_caused_SL": 0
    },
    "retestBar": {
      "n": 67575,
      "layer_expR": 0.071,
      "orig_expR": 0.275,
      "delta_orig_minus_layer": 0.204,
      "delta_ci90": [
        0.171,
        0.243
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": -0.019,
      "orig_expRnet": 0.052,
      "orig_medianRnet": -1.024,
      "delta_net": 0.07,
      "delta_net_ci90_days": [
        0.024,
        0.116
      ],
      "delta_net_beats_zero": true,
      "delta_net_below_zero": false,
      "layer_wrTP1": 49.8,
      "orig_wrTP1": 38.2,
      "slTk_p50": 32.0,
      "slOrigTk_p50": 17.0,
      "orig_wider_pct": 9.4,
      "orig_saved_from_SL": 465,
      "orig_caused_SL": 8311
    },
    "retestBar2": {
      "n": 15110,
      "layer_expR": 0.048,
      "orig_expR": 0.081,
      "delta_orig_minus_layer": 0.033,
      "delta_ci90": [
        0.01,
        0.057
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": -0.059,
      "orig_expRnet": -0.192,
      "orig_medianRnet": -1.08,
      "delta_net": -0.133,
      "delta_net_ci90_days": [
        -0.153,
        -0.113
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": true,
      "layer_wrTP1": 46.0,
      "orig_wrTP1": 33.0,
      "slTk_p50": 23.0,
      "slOrigTk_p50": 12.0,
      "orig_wider_pct": 2.2,
      "orig_saved_from_SL": 10,
      "orig_caused_SL": 1970
    }
  },
  "by_tf_kind_side": {
    "10m/INV/LONG": {
      "n": 13,
      "layer_expR": 0.421,
      "orig_expR": 2.712,
      "delta_orig_minus_layer": 2.291,
      "delta_ci90": [
        -0.538,
        5.909
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 0.39,
      "orig_expRnet": 2.55,
      "orig_medianRnet": 0.08,
      "delta_net": 2.159,
      "delta_net_ci90_days": [
        -0.564,
        5.199
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 76.9,
      "orig_wrTP1": 53.8,
      "slTk_p50": 106.0,
      "slOrigTk_p50": 23.0,
      "orig_wider_pct": 15.4,
      "orig_saved_from_SL": 0,
      "orig_caused_SL": 3
    },
    "10m/INV/SHORT": {
      "n": 7,
      "layer_expR": -0.771,
      "orig_expR": -1.0,
      "delta_orig_minus_layer": -0.229,
      "delta_ci90": [
        null,
        null
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": -0.793,
      "orig_expRnet": -1.109,
      "orig_medianRnet": -1.029,
      "delta_net": null,
      "delta_net_ci90_days": null,
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 14.3,
      "orig_wrTP1": 0.0,
      "slTk_p50": 239.0,
      "slOrigTk_p50": 68.0,
      "orig_wider_pct": 14.3,
      "orig_saved_from_SL": 0,
      "orig_caused_SL": 1
    },
    "10m/RETEST/LONG": {
      "n": 787,
      "layer_expR": 0.072,
      "orig_expR": 0.192,
      "delta_orig_minus_layer": 0.12,
      "delta_ci90": [
        0.058,
        0.189
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": 0.031,
      "orig_expRnet": 0.129,
      "orig_medianRnet": 0.096,
      "delta_net": 0.097,
      "delta_net_ci90_days": [
        0.019,
        0.184
      ],
      "delta_net_beats_zero": true,
      "delta_net_below_zero": false,
      "layer_wrTP1": 53.2,
      "orig_wrTP1": 50.7,
      "slTk_p50": 131.0,
      "slOrigTk_p50": 125.0,
      "orig_wider_pct": 34.6,
      "orig_saved_from_SL": 18,
      "orig_caused_SL": 38
    },
    "10m/RETEST/SHORT": {
      "n": 673,
      "layer_expR": 0.15,
      "orig_expR": 0.243,
      "delta_orig_minus_layer": 0.093,
      "delta_ci90": [
        -0.05,
        0.264
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 0.115,
      "orig_expRnet": 0.191,
      "orig_medianRnet": 0.029,
      "delta_net": 0.076,
      "delta_net_ci90_days": [
        -0.047,
        0.235
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 50.1,
      "orig_wrTP1": 47.5,
      "slTk_p50": 151.0,
      "slOrigTk_p50": 139.0,
      "orig_wider_pct": 37.4,
      "orig_saved_from_SL": 18,
      "orig_caused_SL": 35
    },
    "15m/INV/LONG": {
      "n": 17,
      "layer_expR": 0.231,
      "orig_expR": 0.769,
      "delta_orig_minus_layer": 0.539,
      "delta_ci90": [
        -0.099,
        1.205
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 0.194,
      "orig_expRnet": 0.662,
      "orig_medianRnet": 0.232,
      "delta_net": 0.468,
      "delta_net_ci90_days": [
        -0.134,
        1.136
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 70.6,
      "orig_wrTP1": 52.9,
      "slTk_p50": 59.0,
      "slOrigTk_p50": 24.0,
      "orig_wider_pct": 23.5,
      "orig_saved_from_SL": 0,
      "orig_caused_SL": 3
    },
    "15m/INV/SHORT": {
      "n": 13,
      "layer_expR": 0.179,
      "orig_expR": -0.117,
      "delta_orig_minus_layer": -0.296,
      "delta_ci90": [
        -0.942,
        0.334
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 0.145,
      "orig_expRnet": -0.253,
      "orig_medianRnet": -1.006,
      "delta_net": -0.398,
      "delta_net_ci90_days": [
        -1.164,
        0.286
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 61.5,
      "orig_wrTP1": 30.8,
      "slTk_p50": 66.0,
      "slOrigTk_p50": 93.0,
      "orig_wider_pct": 23.1,
      "orig_saved_from_SL": 0,
      "orig_caused_SL": 4
    },
    "15m/RETEST/LONG": {
      "n": 2217,
      "layer_expR": 0.112,
      "orig_expR": 1.266,
      "delta_orig_minus_layer": 1.154,
      "delta_ci90": [
        0.567,
        1.839
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": 0.07,
      "orig_expRnet": 1.193,
      "orig_medianRnet": 0.149,
      "delta_net": 1.123,
      "delta_net_ci90_days": [
        0.499,
        1.84
      ],
      "delta_net_beats_zero": true,
      "delta_net_below_zero": false,
      "layer_wrTP1": 53.3,
      "orig_wrTP1": 51.6,
      "slTk_p50": 109.0,
      "slOrigTk_p50": 101.0,
      "orig_wider_pct": 34.5,
      "orig_saved_from_SL": 68,
      "orig_caused_SL": 104
    },
    "15m/RETEST/SHORT": {
      "n": 1788,
      "layer_expR": 0.191,
      "orig_expR": 0.346,
      "delta_orig_minus_layer": 0.155,
      "delta_ci90": [
        0.068,
        0.246
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": 0.151,
      "orig_expRnet": 0.273,
      "orig_medianRnet": 0.088,
      "delta_net": 0.122,
      "delta_net_ci90_days": [
        0.034,
        0.211
      ],
      "delta_net_beats_zero": true,
      "delta_net_below_zero": false,
      "layer_wrTP1": 54.4,
      "orig_wrTP1": 49.6,
      "slTk_p50": 121.0,
      "slOrigTk_p50": 110.0,
      "orig_wider_pct": 33.7,
      "orig_saved_from_SL": 48,
      "orig_caused_SL": 134
    },
    "1m/INV/LONG": {
      "n": 503,
      "layer_expR": 0.125,
      "orig_expR": 0.223,
      "delta_orig_minus_layer": 0.099,
      "delta_ci90": [
        -0.087,
        0.302
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 0.003,
      "orig_expRnet": -0.241,
      "orig_medianRnet": -1.286,
      "delta_net": -0.244,
      "delta_net_ci90_days": [
        -0.427,
        -0.063
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": true,
      "layer_wrTP1": 47.1,
      "orig_wrTP1": 25.2,
      "slTk_p50": 19.0,
      "slOrigTk_p50": 5.0,
      "orig_wider_pct": 2.0,
      "orig_saved_from_SL": 0,
      "orig_caused_SL": 110
    },
    "1m/INV/SHORT": {
      "n": 415,
      "layer_expR": 0.148,
      "orig_expR": 0.296,
      "delta_orig_minus_layer": 0.148,
      "delta_ci90": [
        -0.091,
        0.416
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 0.056,
      "orig_expRnet": -0.098,
      "orig_medianRnet": -1.222,
      "delta_net": -0.154,
      "delta_net_ci90_days": [
        -0.38,
        0.085
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 50.6,
      "orig_wrTP1": 27.0,
      "slTk_p50": 26.0,
      "slOrigTk_p50": 6.0,
      "orig_wider_pct": 1.7,
      "orig_saved_from_SL": 2,
      "orig_caused_SL": 100
    },
    "1m/RETEST/LONG": {
      "n": 16939,
      "layer_expR": 0.022,
      "orig_expR": 0.076,
      "delta_orig_minus_layer": 0.054,
      "delta_ci90": [
        0.032,
        0.077
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": -0.109,
      "orig_expRnet": -0.282,
      "orig_medianRnet": -1.143,
      "delta_net": -0.172,
      "delta_net_ci90_days": [
        -0.204,
        -0.142
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": true,
      "layer_wrTP1": 44.8,
      "orig_wrTP1": 29.6,
      "slTk_p50": 19.0,
      "slOrigTk_p50": 8.0,
      "orig_wider_pct": 1.2,
      "orig_saved_from_SL": 5,
      "orig_caused_SL": 2573
    },
    "1m/RETEST/SHORT": {
      "n": 15233,
      "layer_expR": 0.047,
      "orig_expR": 0.082,
      "delta_orig_minus_layer": 0.034,
      "delta_ci90": [
        0.013,
        0.057
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": -0.059,
      "orig_expRnet": -0.191,
      "orig_medianRnet": -1.08,
      "delta_net": -0.132,
      "delta_net_ci90_days": [
        -0.152,
        -0.113
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": true,
      "layer_wrTP1": 46.0,
      "orig_wrTP1": 33.0,
      "slTk_p50": 23.0,
      "slOrigTk_p50": 12.0,
      "orig_wider_pct": 2.1,
      "orig_saved_from_SL": 10,
      "orig_caused_SL": 1986
    },
    "240m/RETEST/LONG": {
      "n": 49,
      "layer_expR": 0.33,
      "orig_expR": -0.1,
      "delta_orig_minus_layer": -0.429,
      "delta_ci90": [
        -0.666,
        -0.186
      ],
      "delta_beats_zero": false,
      "delta_below_zero": true,
      "layer_expRnet": 0.277,
      "orig_expRnet": -0.112,
      "orig_medianRnet": 0.144,
      "delta_net": -0.389,
      "delta_net_ci90_days": [
        -0.581,
        -0.202
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": true,
      "layer_wrTP1": 53.1,
      "orig_wrTP1": 67.3,
      "slTk_p50": 41.0,
      "slOrigTk_p50": 283.0,
      "orig_wider_pct": 100.0,
      "orig_saved_from_SL": 7,
      "orig_caused_SL": 0
    },
    "240m/RETEST/SHORT": {
      "n": 19,
      "layer_expR": 1.052,
      "orig_expR": 1.111,
      "delta_orig_minus_layer": 0.058,
      "delta_ci90": [
        -1.759,
        2.095
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 1.003,
      "orig_expRnet": 1.103,
      "orig_medianRnet": 0.18,
      "delta_net": 0.1,
      "delta_net_ci90_days": [
        -1.77,
        2.861
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 47.4,
      "orig_wrTP1": 57.9,
      "slTk_p50": 97.0,
      "slOrigTk_p50": 525.0,
      "orig_wider_pct": 100.0,
      "orig_saved_from_SL": 2,
      "orig_caused_SL": 0
    },
    "29m/INV/LONG": {
      "n": 14,
      "layer_expR": -0.001,
      "orig_expR": 0.056,
      "delta_orig_minus_layer": 0.056,
      "delta_ci90": [
        -0.356,
        0.507
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": -0.03,
      "orig_expRnet": -0.01,
      "orig_medianRnet": -0.464,
      "delta_net": 0.02,
      "delta_net_ci90_days": [
        -0.526,
        0.378
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 64.3,
      "orig_wrTP1": 50.0,
      "slTk_p50": 131.0,
      "slOrigTk_p50": 206.5,
      "orig_wider_pct": 50.0,
      "orig_saved_from_SL": 0,
      "orig_caused_SL": 2
    },
    "29m/INV/SHORT": {
      "n": 8,
      "layer_expR": 0.519,
      "orig_expR": 0.738,
      "delta_orig_minus_layer": 0.219,
      "delta_ci90": [
        -0.781,
        1.344
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 0.5,
      "orig_expRnet": 0.628,
      "orig_medianRnet": 0.217,
      "delta_net": 0.128,
      "delta_net_ci90_days": [
        -0.873,
        1.359
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 87.5,
      "orig_wrTP1": 50.0,
      "slTk_p50": 137.0,
      "slOrigTk_p50": 54.5,
      "orig_wider_pct": 12.5,
      "orig_saved_from_SL": 0,
      "orig_caused_SL": 3
    },
    "29m/RETEST/LONG": {
      "n": 997,
      "layer_expR": 0.214,
      "orig_expR": 0.552,
      "delta_orig_minus_layer": 0.339,
      "delta_ci90": [
        0.183,
        0.518
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": 0.179,
      "orig_expRnet": 0.5,
      "orig_medianRnet": 0.225,
      "delta_net": 0.322,
      "delta_net_ci90_days": [
        0.175,
        0.477
      ],
      "delta_net_beats_zero": true,
      "delta_net_below_zero": false,
      "layer_wrTP1": 55.8,
      "orig_wrTP1": 57.8,
      "slTk_p50": 109.0,
      "slOrigTk_p50": 152.0,
      "orig_wider_pct": 55.5,
      "orig_saved_from_SL": 47,
      "orig_caused_SL": 27
    },
    "29m/RETEST/SHORT": {
      "n": 914,
      "layer_expR": 0.159,
      "orig_expR": 0.329,
      "delta_orig_minus_layer": 0.17,
      "delta_ci90": [
        0.06,
        0.292
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": 0.122,
      "orig_expRnet": 0.271,
      "orig_medianRnet": 0.189,
      "delta_net": 0.149,
      "delta_net_ci90_days": [
        0.035,
        0.286
      ],
      "delta_net_beats_zero": true,
      "delta_net_below_zero": false,
      "layer_wrTP1": 51.9,
      "orig_wrTP1": 54.2,
      "slTk_p50": 117.0,
      "slOrigTk_p50": 158.5,
      "orig_wider_pct": 49.0,
      "orig_saved_from_SL": 60,
      "orig_caused_SL": 39
    },
    "2m/INV/LONG": {
      "n": 219,
      "layer_expR": 0.013,
      "orig_expR": 0.217,
      "delta_orig_minus_layer": 0.204,
      "delta_ci90": [
        -0.131,
        0.573
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": -0.073,
      "orig_expRnet": -0.129,
      "orig_medianRnet": -1.167,
      "delta_net": -0.056,
      "delta_net_ci90_days": [
        -0.394,
        0.297
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 53.0,
      "orig_wrTP1": 27.4,
      "slTk_p50": 32.0,
      "slOrigTk_p50": 9.0,
      "orig_wider_pct": 3.2,
      "orig_saved_from_SL": 0,
      "orig_caused_SL": 56
    },
    "2m/INV/SHORT": {
      "n": 176,
      "layer_expR": 0.18,
      "orig_expR": 0.061,
      "delta_orig_minus_layer": -0.12,
      "delta_ci90": [
        -0.33,
        0.094
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 0.106,
      "orig_expRnet": -0.274,
      "orig_medianRnet": -1.138,
      "delta_net": -0.379,
      "delta_net_ci90_days": [
        -0.59,
        -0.151
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": true,
      "layer_wrTP1": 55.1,
      "orig_wrTP1": 30.7,
      "slTk_p50": 33.5,
      "slOrigTk_p50": 8.0,
      "orig_wider_pct": 3.4,
      "orig_saved_from_SL": 1,
      "orig_caused_SL": 44
    },
    "2m/RETEST/LONG": {
      "n": 9484,
      "layer_expR": 0.041,
      "orig_expR": 0.122,
      "delta_orig_minus_layer": 0.081,
      "delta_ci90": [
        0.052,
        0.109
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": -0.074,
      "orig_expRnet": -0.152,
      "orig_medianRnet": -1.071,
      "delta_net": -0.078,
      "delta_net_ci90_days": [
        -0.115,
        -0.04
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": true,
      "layer_wrTP1": 48.9,
      "orig_wrTP1": 35.7,
      "slTk_p50": 24.0,
      "slOrigTk_p50": 12.0,
      "orig_wider_pct": 3.7,
      "orig_saved_from_SL": 7,
      "orig_caused_SL": 1254
    },
    "2m/RETEST/SHORT": {
      "n": 7576,
      "layer_expR": 0.043,
      "orig_expR": 0.131,
      "delta_orig_minus_layer": 0.088,
      "delta_ci90": [
        0.041,
        0.141
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": -0.049,
      "orig_expRnet": -0.106,
      "orig_medianRnet": -1.065,
      "delta_net": -0.056,
      "delta_net_ci90_days": [
        -0.098,
        -0.008
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": true,
      "layer_wrTP1": 48.8,
      "orig_wrTP1": 35.3,
      "slTk_p50": 28.0,
      "slOrigTk_p50": 14.0,
      "orig_wider_pct": 3.2,
      "orig_saved_from_SL": 14,
      "orig_caused_SL": 1039
    },
    "3m/INV/LONG": {
      "n": 106,
      "layer_expR": 0.175,
      "orig_expR": 0.063,
      "delta_orig_minus_layer": -0.112,
      "delta_ci90": [
        -0.492,
        0.304
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 0.126,
      "orig_expRnet": -0.21,
      "orig_medianRnet": -1.1,
      "delta_net": -0.337,
      "delta_net_ci90_days": [
        -0.735,
        0.126
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 60.4,
      "orig_wrTP1": 29.2,
      "slTk_p50": 45.0,
      "slOrigTk_p50": 10.0,
      "orig_wider_pct": 2.8,
      "orig_saved_from_SL": 0,
      "orig_caused_SL": 33
    },
    "3m/INV/SHORT": {
      "n": 76,
      "layer_expR": 0.022,
      "orig_expR": 0.084,
      "delta_orig_minus_layer": 0.062,
      "delta_ci90": [
        -0.413,
        0.685
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": -0.017,
      "orig_expRnet": -0.15,
      "orig_medianRnet": -1.049,
      "delta_net": -0.133,
      "delta_net_ci90_days": [
        -0.585,
        0.513
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 61.8,
      "orig_wrTP1": 26.3,
      "slTk_p50": 72.5,
      "slOrigTk_p50": 17.0,
      "orig_wider_pct": 2.6,
      "orig_saved_from_SL": 0,
      "orig_caused_SL": 27
    },
    "3m/RETEST/LONG": {
      "n": 7421,
      "layer_expR": 0.089,
      "orig_expR": 0.383,
      "delta_orig_minus_layer": 0.294,
      "delta_ci90": [
        0.174,
        0.481
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": 0.01,
      "orig_expRnet": 0.179,
      "orig_medianRnet": -1.016,
      "delta_net": 0.17,
      "delta_net_ci90_days": [
        0.049,
        0.343
      ],
      "delta_net_beats_zero": true,
      "delta_net_below_zero": false,
      "layer_wrTP1": 52.8,
      "orig_wrTP1": 39.7,
      "slTk_p50": 35.0,
      "slOrigTk_p50": 18.0,
      "orig_wider_pct": 5.6,
      "orig_saved_from_SL": 16,
      "orig_caused_SL": 991
    },
    "3m/RETEST/SHORT": {
      "n": 5791,
      "layer_expR": 0.112,
      "orig_expR": 0.311,
      "delta_orig_minus_layer": 0.199,
      "delta_ci90": [
        0.092,
        0.346
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": 0.032,
      "orig_expRnet": 0.098,
      "orig_medianRnet": -1.021,
      "delta_net": 0.065,
      "delta_net_ci90_days": [
        -0.055,
        0.242
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 53.3,
      "orig_wrTP1": 38.4,
      "slTk_p50": 34.0,
      "slOrigTk_p50": 17.0,
      "orig_wider_pct": 4.3,
      "orig_saved_from_SL": 8,
      "orig_caused_SL": 870
    },
    "5m/INV/LONG": {
      "n": 102,
      "layer_expR": 0.118,
      "orig_expR": 0.3,
      "delta_orig_minus_layer": 0.182,
      "delta_ci90": [
        -0.294,
        0.836
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 0.074,
      "orig_expRnet": 0.095,
      "orig_medianRnet": -1.003,
      "delta_net": 0.021,
      "delta_net_ci90_days": [
        -0.471,
        0.692
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 67.6,
      "orig_wrTP1": 42.2,
      "slTk_p50": 64.0,
      "slOrigTk_p50": 19.5,
      "orig_wider_pct": 8.8,
      "orig_saved_from_SL": 0,
      "orig_caused_SL": 26
    },
    "5m/INV/SHORT": {
      "n": 81,
      "layer_expR": -0.061,
      "orig_expR": 24.565,
      "delta_orig_minus_layer": 24.626,
      "delta_ci90": [
        -0.257,
        74.002
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": -0.098,
      "orig_expRnet": 24.293,
      "orig_medianRnet": -1.053,
      "delta_net": 24.391,
      "delta_net_ci90_days": [
        -0.53,
        72.029
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 50.6,
      "orig_wrTP1": 28.4,
      "slTk_p50": 72.0,
      "slOrigTk_p50": 15.0,
      "orig_wider_pct": 7.4,
      "orig_saved_from_SL": 0,
      "orig_caused_SL": 18
    },
    "5m/RETEST/LONG": {
      "n": 7016,
      "layer_expR": 0.103,
      "orig_expR": 0.51,
      "delta_orig_minus_layer": 0.407,
      "delta_ci90": [
        0.273,
        0.591
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": 0.046,
      "orig_expRnet": 0.393,
      "orig_medianRnet": -1.0,
      "delta_net": 0.347,
      "delta_net_ci90_days": [
        0.206,
        0.539
      ],
      "delta_net_beats_zero": true,
      "delta_net_below_zero": false,
      "layer_wrTP1": 52.9,
      "orig_wrTP1": 44.8,
      "slTk_p50": 77.0,
      "slOrigTk_p50": 50.0,
      "orig_wider_pct": 13.7,
      "orig_saved_from_SL": 52,
      "orig_caused_SL": 624
    },
    "5m/RETEST/SHORT": {
      "n": 5508,
      "layer_expR": 0.098,
      "orig_expR": 0.415,
      "delta_orig_minus_layer": 0.317,
      "delta_ci90": [
        0.211,
        0.441
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": 0.048,
      "orig_expRnet": 0.308,
      "orig_medianRnet": -1.0,
      "delta_net": 0.26,
      "delta_net_ci90_days": [
        0.147,
        0.392
      ],
      "delta_net_beats_zero": true,
      "delta_net_below_zero": false,
      "layer_wrTP1": 52.3,
      "orig_wrTP1": 42.8,
      "slTk_p50": 75.5,
      "slOrigTk_p50": 54.0,
      "orig_wider_pct": 13.5,
      "orig_saved_from_SL": 41,
      "orig_caused_SL": 566
    },
    "60m/RETEST/LONG": {
      "n": 154,
      "layer_expR": 0.144,
      "orig_expR": 0.13,
      "delta_orig_minus_layer": -0.014,
      "delta_ci90": [
        -0.171,
        0.151
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 0.118,
      "orig_expRnet": 0.116,
      "orig_medianRnet": 0.196,
      "delta_net": -0.002,
      "delta_net_ci90_days": [
        -0.201,
        0.204
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 51.9,
      "orig_wrTP1": 64.9,
      "slTk_p50": 344.0,
      "slOrigTk_p50": 747.0,
      "orig_wider_pct": 90.3,
      "orig_saved_from_SL": 21,
      "orig_caused_SL": 1
    },
    "60m/RETEST/SHORT": {
      "n": 119,
      "layer_expR": -0.267,
      "orig_expR": 0.167,
      "delta_orig_minus_layer": 0.434,
      "delta_ci90": [
        0.176,
        0.722
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": -0.29,
      "orig_expRnet": 0.158,
      "orig_medianRnet": 0.205,
      "delta_net": 0.448,
      "delta_net_ci90_days": [
        0.219,
        0.743
      ],
      "delta_net_beats_zero": true,
      "delta_net_below_zero": false,
      "layer_wrTP1": 33.6,
      "orig_wrTP1": 61.3,
      "slTk_p50": 300.0,
      "slOrigTk_p50": 693.0,
      "orig_wider_pct": 94.1,
      "orig_saved_from_SL": 33,
      "orig_caused_SL": 0
    }
  },
  "min_stop_atr1m": 0.3,
  "by_basis_min_stop": {
    "candle1": {
      "n": 1396,
      "layer_expR": 0.128,
      "orig_expR": 0.134,
      "delta_orig_minus_layer": 0.006,
      "delta_ci90": [
        -0.08,
        0.095
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 0.036,
      "orig_expRnet": -0.165,
      "orig_medianRnet": -1.118,
      "delta_net": -0.201,
      "delta_net_ci90_days": [
        -0.298,
        -0.111
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": true,
      "layer_wrTP1": 53.9,
      "orig_wrTP1": 32.8,
      "slTk_p50": 27.0,
      "slOrigTk_p50": 9.0,
      "orig_wider_pct": 5.2,
      "orig_saved_from_SL": 3,
      "orig_caused_SL": 297
    },
    "legacy": {
      "n": 5,
      "layer_expR": 0.164,
      "orig_expR": 0.376,
      "delta_orig_minus_layer": 0.212,
      "delta_ci90": [
        null,
        null
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": -0.159,
      "orig_expRnet": 0.103,
      "orig_medianRnet": 0.068,
      "delta_net": null,
      "delta_net_ci90_days": null,
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 80.0,
      "orig_wrTP1": 100.0,
      "slTk_p50": 6.0,
      "slOrigTk_p50": 11.0,
      "orig_wider_pct": 60.0,
      "orig_saved_from_SL": 1,
      "orig_caused_SL": 0
    },
    "retestBar": {
      "n": 59790,
      "layer_expR": 0.069,
      "orig_expR": 0.112,
      "delta_orig_minus_layer": 0.044,
      "delta_ci90": [
        0.035,
        0.052
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": -0.022,
      "orig_expRnet": -0.07,
      "orig_medianRnet": -1.011,
      "delta_net": -0.049,
      "delta_net_ci90_days": [
        -0.063,
        -0.035
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": true,
      "layer_wrTP1": 50.2,
      "orig_wrTP1": 40.6,
      "slTk_p50": 32.0,
      "slOrigTk_p50": 20.0,
      "orig_wider_pct": 10.7,
      "orig_saved_from_SL": 465,
      "orig_caused_SL": 6222
    },
    "retestBar2": {
      "n": 12687,
      "layer_expR": 0.041,
      "orig_expR": 0.053,
      "delta_orig_minus_layer": 0.012,
      "delta_ci90": [
        -0.007,
        0.029
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": -0.067,
      "orig_expRnet": -0.156,
      "orig_medianRnet": -1.056,
      "delta_net": -0.089,
      "delta_net_ci90_days": [
        -0.111,
        -0.068
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": true,
      "layer_wrTP1": 45.8,
      "orig_wrTP1": 36.2,
      "slTk_p50": 23.0,
      "slOrigTk_p50": 15.0,
      "orig_wider_pct": 2.6,
      "orig_saved_from_SL": 10,
      "orig_caused_SL": 1221
    }
  },
  "since_change": {
    "changeDate": "2026-09-26",
    "n": 70121,
    "by_tf_kind_side": {
      "10m/INV/LONG": {
        "n": 13,
        "layer_expR": 0.421,
        "orig_expR": 2.712,
        "delta_orig_minus_layer": 2.291,
        "delta_ci90": [
          -0.538,
          5.909
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.39,
        "orig_expRnet": 2.55,
        "orig_medianRnet": 0.08,
        "delta_net": 2.159,
        "delta_net_ci90_days": [
          -0.564,
          5.199
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 76.9,
        "orig_wrTP1": 53.8,
        "slTk_p50": 106.0,
        "slOrigTk_p50": 23.0,
        "orig_wider_pct": 15.4,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 3
      },
      "10m/INV/SHORT": {
        "n": 7,
        "layer_expR": -0.771,
        "orig_expR": -1.0,
        "delta_orig_minus_layer": -0.229,
        "delta_ci90": [
          null,
          null
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.793,
        "orig_expRnet": -1.109,
        "orig_medianRnet": -1.029,
        "delta_net": null,
        "delta_net_ci90_days": null,
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 14.3,
        "orig_wrTP1": 0.0,
        "slTk_p50": 239.0,
        "slOrigTk_p50": 68.0,
        "orig_wider_pct": 14.3,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 1
      },
      "10m/RETEST/LONG": {
        "n": 787,
        "layer_expR": 0.072,
        "orig_expR": 0.192,
        "delta_orig_minus_layer": 0.12,
        "delta_ci90": [
          0.058,
          0.189
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.031,
        "orig_expRnet": 0.129,
        "orig_medianRnet": 0.096,
        "delta_net": 0.097,
        "delta_net_ci90_days": [
          0.019,
          0.184
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 53.2,
        "orig_wrTP1": 50.7,
        "slTk_p50": 131.0,
        "slOrigTk_p50": 125.0,
        "orig_wider_pct": 34.6,
        "orig_saved_from_SL": 18,
        "orig_caused_SL": 38
      },
      "10m/RETEST/SHORT": {
        "n": 673,
        "layer_expR": 0.15,
        "orig_expR": 0.243,
        "delta_orig_minus_layer": 0.093,
        "delta_ci90": [
          -0.05,
          0.264
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.115,
        "orig_expRnet": 0.191,
        "orig_medianRnet": 0.029,
        "delta_net": 0.076,
        "delta_net_ci90_days": [
          -0.047,
          0.235
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 50.1,
        "orig_wrTP1": 47.5,
        "slTk_p50": 151.0,
        "slOrigTk_p50": 139.0,
        "orig_wider_pct": 37.4,
        "orig_saved_from_SL": 18,
        "orig_caused_SL": 35
      },
      "15m/INV/LONG": {
        "n": 17,
        "layer_expR": 0.231,
        "orig_expR": 0.769,
        "delta_orig_minus_layer": 0.539,
        "delta_ci90": [
          -0.099,
          1.205
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.194,
        "orig_expRnet": 0.662,
        "orig_medianRnet": 0.232,
        "delta_net": 0.468,
        "delta_net_ci90_days": [
          -0.134,
          1.136
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 70.6,
        "orig_wrTP1": 52.9,
        "slTk_p50": 59.0,
        "slOrigTk_p50": 24.0,
        "orig_wider_pct": 23.5,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 3
      },
      "15m/INV/SHORT": {
        "n": 13,
        "layer_expR": 0.179,
        "orig_expR": -0.117,
        "delta_orig_minus_layer": -0.296,
        "delta_ci90": [
          -0.942,
          0.334
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.145,
        "orig_expRnet": -0.253,
        "orig_medianRnet": -1.006,
        "delta_net": -0.398,
        "delta_net_ci90_days": [
          -1.164,
          0.286
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 61.5,
        "orig_wrTP1": 30.8,
        "slTk_p50": 66.0,
        "slOrigTk_p50": 93.0,
        "orig_wider_pct": 23.1,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 4
      },
      "15m/RETEST/LONG": {
        "n": 2217,
        "layer_expR": 0.112,
        "orig_expR": 1.266,
        "delta_orig_minus_layer": 1.154,
        "delta_ci90": [
          0.567,
          1.839
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.07,
        "orig_expRnet": 1.193,
        "orig_medianRnet": 0.149,
        "delta_net": 1.123,
        "delta_net_ci90_days": [
          0.499,
          1.84
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 53.3,
        "orig_wrTP1": 51.6,
        "slTk_p50": 109.0,
        "slOrigTk_p50": 101.0,
        "orig_wider_pct": 34.5,
        "orig_saved_from_SL": 68,
        "orig_caused_SL": 104
      },
      "15m/RETEST/SHORT": {
        "n": 1788,
        "layer_expR": 0.191,
        "orig_expR": 0.346,
        "delta_orig_minus_layer": 0.155,
        "delta_ci90": [
          0.068,
          0.246
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.151,
        "orig_expRnet": 0.273,
        "orig_medianRnet": 0.088,
        "delta_net": 0.122,
        "delta_net_ci90_days": [
          0.034,
          0.211
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 54.4,
        "orig_wrTP1": 49.6,
        "slTk_p50": 121.0,
        "slOrigTk_p50": 110.0,
        "orig_wider_pct": 33.7,
        "orig_saved_from_SL": 48,
        "orig_caused_SL": 134
      },
      "1m/INV/LONG": {
        "n": 371,
        "layer_expR": 0.115,
        "orig_expR": 0.315,
        "delta_orig_minus_layer": 0.2,
        "delta_ci90": [
          -0.031,
          0.467
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.002,
        "orig_expRnet": -0.143,
        "orig_medianRnet": -1.286,
        "delta_net": -0.14,
        "delta_net_ci90_days": [
          -0.353,
          0.077
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 47.4,
        "orig_wrTP1": 26.1,
        "slTk_p50": 20.0,
        "slOrigTk_p50": 5.0,
        "orig_wider_pct": 0.8,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 79
      },
      "1m/INV/SHORT": {
        "n": 311,
        "layer_expR": 0.186,
        "orig_expR": 0.406,
        "delta_orig_minus_layer": 0.22,
        "delta_ci90": [
          -0.066,
          0.543
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.097,
        "orig_expRnet": 0.013,
        "orig_medianRnet": -1.222,
        "delta_net": -0.084,
        "delta_net_ci90_days": [
          -0.363,
          0.218
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 50.8,
        "orig_wrTP1": 27.3,
        "slTk_p50": 28.0,
        "slOrigTk_p50": 6.0,
        "orig_wider_pct": 1.3,
        "orig_saved_from_SL": 2,
        "orig_caused_SL": 75
      },
      "1m/RETEST/LONG": {
        "n": 11758,
        "layer_expR": 0.007,
        "orig_expR": 0.043,
        "delta_orig_minus_layer": 0.036,
        "delta_ci90": [
          0.01,
          0.062
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": -0.121,
        "orig_expRnet": -0.315,
        "orig_medianRnet": -1.154,
        "delta_net": -0.194,
        "delta_net_ci90_days": [
          -0.23,
          -0.156
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 44.1,
        "orig_wrTP1": 28.9,
        "slTk_p50": 19.0,
        "slOrigTk_p50": 8.0,
        "orig_wider_pct": 1.2,
        "orig_saved_from_SL": 3,
        "orig_caused_SL": 1796
      },
      "1m/RETEST/SHORT": {
        "n": 11973,
        "layer_expR": 0.053,
        "orig_expR": 0.085,
        "delta_orig_minus_layer": 0.033,
        "delta_ci90": [
          0.008,
          0.058
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": -0.049,
        "orig_expRnet": -0.18,
        "orig_medianRnet": -1.077,
        "delta_net": -0.131,
        "delta_net_ci90_days": [
          -0.154,
          -0.108
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 46.0,
        "orig_wrTP1": 32.9,
        "slTk_p50": 24.0,
        "slOrigTk_p50": 12.0,
        "orig_wider_pct": 2.0,
        "orig_saved_from_SL": 9,
        "orig_caused_SL": 1579
      },
      "240m/RETEST/LONG": {
        "n": 49,
        "layer_expR": 0.33,
        "orig_expR": -0.1,
        "delta_orig_minus_layer": -0.429,
        "delta_ci90": [
          -0.666,
          -0.186
        ],
        "delta_beats_zero": false,
        "delta_below_zero": true,
        "layer_expRnet": 0.277,
        "orig_expRnet": -0.112,
        "orig_medianRnet": 0.144,
        "delta_net": -0.389,
        "delta_net_ci90_days": [
          -0.581,
          -0.202
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 53.1,
        "orig_wrTP1": 67.3,
        "slTk_p50": 41.0,
        "slOrigTk_p50": 283.0,
        "orig_wider_pct": 100.0,
        "orig_saved_from_SL": 7,
        "orig_caused_SL": 0
      },
      "240m/RETEST/SHORT": {
        "n": 19,
        "layer_expR": 1.052,
        "orig_expR": 1.111,
        "delta_orig_minus_layer": 0.058,
        "delta_ci90": [
          -1.759,
          2.095
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 1.003,
        "orig_expRnet": 1.103,
        "orig_medianRnet": 0.18,
        "delta_net": 0.1,
        "delta_net_ci90_days": [
          -1.77,
          2.861
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 47.4,
        "orig_wrTP1": 57.9,
        "slTk_p50": 97.0,
        "slOrigTk_p50": 525.0,
        "orig_wider_pct": 100.0,
        "orig_saved_from_SL": 2,
        "orig_caused_SL": 0
      },
      "29m/INV/LONG": {
        "n": 14,
        "layer_expR": -0.001,
        "orig_expR": 0.056,
        "delta_orig_minus_layer": 0.056,
        "delta_ci90": [
          -0.356,
          0.507
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.03,
        "orig_expRnet": -0.01,
        "orig_medianRnet": -0.464,
        "delta_net": 0.02,
        "delta_net_ci90_days": [
          -0.526,
          0.378
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 64.3,
        "orig_wrTP1": 50.0,
        "slTk_p50": 131.0,
        "slOrigTk_p50": 206.5,
        "orig_wider_pct": 50.0,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 2
      },
      "29m/INV/SHORT": {
        "n": 8,
        "layer_expR": 0.519,
        "orig_expR": 0.738,
        "delta_orig_minus_layer": 0.219,
        "delta_ci90": [
          -0.781,
          1.344
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.5,
        "orig_expRnet": 0.628,
        "orig_medianRnet": 0.217,
        "delta_net": 0.128,
        "delta_net_ci90_days": [
          -0.873,
          1.359
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 87.5,
        "orig_wrTP1": 50.0,
        "slTk_p50": 137.0,
        "slOrigTk_p50": 54.5,
        "orig_wider_pct": 12.5,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 3
      },
      "29m/RETEST/LONG": {
        "n": 997,
        "layer_expR": 0.214,
        "orig_expR": 0.552,
        "delta_orig_minus_layer": 0.339,
        "delta_ci90": [
          0.183,
          0.518
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.179,
        "orig_expRnet": 0.5,
        "orig_medianRnet": 0.225,
        "delta_net": 0.322,
        "delta_net_ci90_days": [
          0.175,
          0.477
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 55.8,
        "orig_wrTP1": 57.8,
        "slTk_p50": 109.0,
        "slOrigTk_p50": 152.0,
        "orig_wider_pct": 55.5,
        "orig_saved_from_SL": 47,
        "orig_caused_SL": 27
      },
      "29m/RETEST/SHORT": {
        "n": 914,
        "layer_expR": 0.159,
        "orig_expR": 0.329,
        "delta_orig_minus_layer": 0.17,
        "delta_ci90": [
          0.06,
          0.292
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.122,
        "orig_expRnet": 0.271,
        "orig_medianRnet": 0.189,
        "delta_net": 0.149,
        "delta_net_ci90_days": [
          0.035,
          0.286
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 51.9,
        "orig_wrTP1": 54.2,
        "slTk_p50": 117.0,
        "slOrigTk_p50": 158.5,
        "orig_wider_pct": 49.0,
        "orig_saved_from_SL": 60,
        "orig_caused_SL": 39
      },
      "2m/INV/LONG": {
        "n": 168,
        "layer_expR": 0.026,
        "orig_expR": 0.1,
        "delta_orig_minus_layer": 0.075,
        "delta_ci90": [
          -0.219,
          0.437
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.054,
        "orig_expRnet": -0.237,
        "orig_medianRnet": -1.167,
        "delta_net": -0.183,
        "delta_net_ci90_days": [
          -0.481,
          0.162
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 53.6,
        "orig_wrTP1": 27.4,
        "slTk_p50": 33.0,
        "slOrigTk_p50": 9.0,
        "orig_wider_pct": 1.8,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 44
      },
      "2m/INV/SHORT": {
        "n": 126,
        "layer_expR": 0.177,
        "orig_expR": -0.045,
        "delta_orig_minus_layer": -0.222,
        "delta_ci90": [
          -0.452,
          0.025
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.113,
        "orig_expRnet": -0.36,
        "orig_medianRnet": -1.134,
        "delta_net": -0.473,
        "delta_net_ci90_days": [
          -0.694,
          -0.22
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 59.5,
        "orig_wrTP1": 29.4,
        "slTk_p50": 38.0,
        "slOrigTk_p50": 8.0,
        "orig_wider_pct": 3.2,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 38
      },
      "2m/RETEST/LONG": {
        "n": 6993,
        "layer_expR": 0.039,
        "orig_expR": 0.11,
        "delta_orig_minus_layer": 0.071,
        "delta_ci90": [
          0.039,
          0.104
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": -0.071,
        "orig_expRnet": -0.157,
        "orig_medianRnet": -1.071,
        "delta_net": -0.086,
        "delta_net_ci90_days": [
          -0.123,
          -0.049
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 48.7,
        "orig_wrTP1": 35.1,
        "slTk_p50": 24.0,
        "slOrigTk_p50": 12.0,
        "orig_wider_pct": 3.7,
        "orig_saved_from_SL": 4,
        "orig_caused_SL": 950
      },
      "2m/RETEST/SHORT": {
        "n": 6053,
        "layer_expR": 0.036,
        "orig_expR": 0.117,
        "delta_orig_minus_layer": 0.081,
        "delta_ci90": [
          0.027,
          0.142
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": -0.052,
        "orig_expRnet": -0.112,
        "orig_medianRnet": -1.062,
        "delta_net": -0.06,
        "delta_net_ci90_days": [
          -0.112,
          -0.003
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 48.3,
        "orig_wrTP1": 34.5,
        "slTk_p50": 29.0,
        "slOrigTk_p50": 15.0,
        "orig_wider_pct": 3.0,
        "orig_saved_from_SL": 12,
        "orig_caused_SL": 845
      },
      "3m/INV/LONG": {
        "n": 106,
        "layer_expR": 0.175,
        "orig_expR": 0.063,
        "delta_orig_minus_layer": -0.112,
        "delta_ci90": [
          -0.492,
          0.304
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.126,
        "orig_expRnet": -0.21,
        "orig_medianRnet": -1.1,
        "delta_net": -0.337,
        "delta_net_ci90_days": [
          -0.735,
          0.126
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 60.4,
        "orig_wrTP1": 29.2,
        "slTk_p50": 45.0,
        "slOrigTk_p50": 10.0,
        "orig_wider_pct": 2.8,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 33
      },
      "3m/INV/SHORT": {
        "n": 76,
        "layer_expR": 0.022,
        "orig_expR": 0.084,
        "delta_orig_minus_layer": 0.062,
        "delta_ci90": [
          -0.413,
          0.685
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.017,
        "orig_expRnet": -0.15,
        "orig_medianRnet": -1.049,
        "delta_net": -0.133,
        "delta_net_ci90_days": [
          -0.585,
          0.513
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 61.8,
        "orig_wrTP1": 26.3,
        "slTk_p50": 72.5,
        "slOrigTk_p50": 17.0,
        "orig_wider_pct": 2.6,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 27
      },
      "3m/RETEST/LONG": {
        "n": 7421,
        "layer_expR": 0.089,
        "orig_expR": 0.383,
        "delta_orig_minus_layer": 0.294,
        "delta_ci90": [
          0.174,
          0.481
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.01,
        "orig_expRnet": 0.179,
        "orig_medianRnet": -1.016,
        "delta_net": 0.17,
        "delta_net_ci90_days": [
          0.049,
          0.343
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 52.8,
        "orig_wrTP1": 39.7,
        "slTk_p50": 35.0,
        "slOrigTk_p50": 18.0,
        "orig_wider_pct": 5.6,
        "orig_saved_from_SL": 16,
        "orig_caused_SL": 991
      },
      "3m/RETEST/SHORT": {
        "n": 5791,
        "layer_expR": 0.112,
        "orig_expR": 0.311,
        "delta_orig_minus_layer": 0.199,
        "delta_ci90": [
          0.092,
          0.346
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.032,
        "orig_expRnet": 0.098,
        "orig_medianRnet": -1.021,
        "delta_net": 0.065,
        "delta_net_ci90_days": [
          -0.055,
          0.242
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 53.3,
        "orig_wrTP1": 38.4,
        "slTk_p50": 34.0,
        "slOrigTk_p50": 17.0,
        "orig_wider_pct": 4.3,
        "orig_saved_from_SL": 8,
        "orig_caused_SL": 870
      },
      "5m/INV/LONG": {
        "n": 84,
        "layer_expR": 0.049,
        "orig_expR": 0.448,
        "delta_orig_minus_layer": 0.398,
        "delta_ci90": [
          -0.162,
          1.187
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.013,
        "orig_expRnet": 0.281,
        "orig_medianRnet": -1.001,
        "delta_net": 0.268,
        "delta_net_ci90_days": [
          -0.29,
          0.998
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 65.5,
        "orig_wrTP1": 42.9,
        "slTk_p50": 86.0,
        "slOrigTk_p50": 25.0,
        "orig_wider_pct": 7.1,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 19
      },
      "5m/INV/SHORT": {
        "n": 71,
        "layer_expR": -0.123,
        "orig_expR": 28.087,
        "delta_orig_minus_layer": 28.21,
        "delta_ci90": [
          -0.162,
          84.482
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.156,
        "orig_expRnet": 27.818,
        "orig_medianRnet": -1.053,
        "delta_net": 27.975,
        "delta_net_ci90_days": [
          -0.443,
          84.566
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 47.9,
        "orig_wrTP1": 26.8,
        "slTk_p50": 84.0,
        "slOrigTk_p50": 15.0,
        "orig_wider_pct": 4.2,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 15
      },
      "5m/RETEST/LONG": {
        "n": 6093,
        "layer_expR": 0.1,
        "orig_expR": 0.545,
        "delta_orig_minus_layer": 0.445,
        "delta_ci90": [
          0.289,
          0.673
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.05,
        "orig_expRnet": 0.442,
        "orig_medianRnet": -1.0,
        "delta_net": 0.392,
        "delta_net_ci90_days": [
          0.234,
          0.609
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 52.7,
        "orig_wrTP1": 44.7,
        "slTk_p50": 118.0,
        "slOrigTk_p50": 65.0,
        "orig_wider_pct": 13.2,
        "orig_saved_from_SL": 45,
        "orig_caused_SL": 535
      },
      "5m/RETEST/SHORT": {
        "n": 4932,
        "layer_expR": 0.103,
        "orig_expR": 0.442,
        "delta_orig_minus_layer": 0.338,
        "delta_ci90": [
          0.216,
          0.478
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.057,
        "orig_expRnet": 0.342,
        "orig_medianRnet": -1.0,
        "delta_net": 0.284,
        "delta_net_ci90_days": [
          0.159,
          0.435
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 52.5,
        "orig_wrTP1": 42.7,
        "slTk_p50": 107.0,
        "slOrigTk_p50": 67.0,
        "orig_wider_pct": 12.5,
        "orig_saved_from_SL": 34,
        "orig_caused_SL": 519
      },
      "60m/RETEST/LONG": {
        "n": 154,
        "layer_expR": 0.144,
        "orig_expR": 0.13,
        "delta_orig_minus_layer": -0.014,
        "delta_ci90": [
          -0.171,
          0.151
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.118,
        "orig_expRnet": 0.116,
        "orig_medianRnet": 0.196,
        "delta_net": -0.002,
        "delta_net_ci90_days": [
          -0.201,
          0.204
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 51.9,
        "orig_wrTP1": 64.9,
        "slTk_p50": 344.0,
        "slOrigTk_p50": 747.0,
        "orig_wider_pct": 90.3,
        "orig_saved_from_SL": 21,
        "orig_caused_SL": 1
      },
      "60m/RETEST/SHORT": {
        "n": 119,
        "layer_expR": -0.267,
        "orig_expR": 0.167,
        "delta_orig_minus_layer": 0.434,
        "delta_ci90": [
          0.176,
          0.722
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": -0.29,
        "orig_expRnet": 0.158,
        "orig_medianRnet": 0.205,
        "delta_net": 0.448,
        "delta_net_ci90_days": [
          0.219,
          0.743
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 33.6,
        "orig_wrTP1": 61.3,
        "slTk_p50": 300.0,
        "slOrigTk_p50": 693.0,
        "orig_wider_pct": 94.1,
        "orig_saved_from_SL": 33,
        "orig_caused_SL": 0
      }
    },
    "by_tf_kind_side_min_stop": {
      "10m/INV/LONG": {
        "n": 11,
        "layer_expR": 0.325,
        "orig_expR": -0.205,
        "delta_orig_minus_layer": -0.531,
        "delta_ci90": [
          -1.287,
          0.08
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.297,
        "orig_expRnet": -0.261,
        "orig_medianRnet": -1.001,
        "delta_net": -0.557,
        "delta_net_ci90_days": [
          -1.413,
          0.055
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 72.7,
        "orig_wrTP1": 45.5,
        "slTk_p50": 174.0,
        "slOrigTk_p50": 99.0,
        "orig_wider_pct": 18.2,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 3
      },
      "10m/INV/SHORT": {
        "n": 6,
        "layer_expR": -0.733,
        "orig_expR": -1.0,
        "delta_orig_minus_layer": -0.267,
        "delta_ci90": [
          null,
          null
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.757,
        "orig_expRnet": -1.085,
        "orig_medianRnet": -1.018,
        "delta_net": null,
        "delta_net_ci90_days": null,
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 16.7,
        "orig_wrTP1": 0.0,
        "slTk_p50": 500.5,
        "slOrigTk_p50": 183.0,
        "orig_wider_pct": 16.7,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 1
      },
      "10m/RETEST/LONG": {
        "n": 763,
        "layer_expR": 0.084,
        "orig_expR": 0.188,
        "delta_orig_minus_layer": 0.104,
        "delta_ci90": [
          0.054,
          0.158
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.044,
        "orig_expRnet": 0.132,
        "orig_medianRnet": 0.131,
        "delta_net": 0.089,
        "delta_net_ci90_days": [
          0.019,
          0.163
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 54.1,
        "orig_wrTP1": 51.9,
        "slTk_p50": 132.0,
        "slOrigTk_p50": 134.0,
        "orig_wider_pct": 35.6,
        "orig_saved_from_SL": 18,
        "orig_caused_SL": 35
      },
      "10m/RETEST/SHORT": {
        "n": 657,
        "layer_expR": 0.142,
        "orig_expR": 0.118,
        "delta_orig_minus_layer": -0.023,
        "delta_ci90": [
          -0.106,
          0.056
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.107,
        "orig_expRnet": 0.072,
        "orig_medianRnet": 0.084,
        "delta_net": -0.035,
        "delta_net_ci90_days": [
          -0.089,
          0.025
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 50.5,
        "orig_wrTP1": 48.1,
        "slTk_p50": 160.0,
        "slOrigTk_p50": 152.0,
        "orig_wider_pct": 38.4,
        "orig_saved_from_SL": 18,
        "orig_caused_SL": 34
      },
      "15m/INV/LONG": {
        "n": 16,
        "layer_expR": 0.224,
        "orig_expR": 0.88,
        "delta_orig_minus_layer": 0.656,
        "delta_ci90": [
          0.004,
          1.339
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.185,
        "orig_expRnet": 0.768,
        "orig_medianRnet": 0.355,
        "delta_net": 0.582,
        "delta_net_ci90_days": [
          -0.027,
          1.189
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 68.8,
        "orig_wrTP1": 56.2,
        "slTk_p50": 58.0,
        "slOrigTk_p50": 20.5,
        "orig_wider_pct": 25.0,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 2
      },
      "15m/INV/SHORT": {
        "n": 12,
        "layer_expR": 0.043,
        "orig_expR": -0.043,
        "delta_orig_minus_layer": -0.087,
        "delta_ci90": [
          -0.714,
          0.573
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.008,
        "orig_expRnet": -0.15,
        "orig_medianRnet": -1.004,
        "delta_net": -0.158,
        "delta_net_ci90_days": [
          -0.843,
          0.459
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 58.3,
        "orig_wrTP1": 33.3,
        "slTk_p50": 60.5,
        "slOrigTk_p50": 107.0,
        "orig_wider_pct": 25.0,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 3
      },
      "15m/RETEST/LONG": {
        "n": 2105,
        "layer_expR": 0.093,
        "orig_expR": 0.221,
        "delta_orig_minus_layer": 0.127,
        "delta_ci90": [
          0.089,
          0.166
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.052,
        "orig_expRnet": 0.16,
        "orig_medianRnet": 0.157,
        "delta_net": 0.108,
        "delta_net_ci90_days": [
          0.057,
          0.156
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 53.2,
        "orig_wrTP1": 52.1,
        "slTk_p50": 107.0,
        "slOrigTk_p50": 106.0,
        "orig_wider_pct": 36.3,
        "orig_saved_from_SL": 68,
        "orig_caused_SL": 90
      },
      "15m/RETEST/SHORT": {
        "n": 1716,
        "layer_expR": 0.178,
        "orig_expR": 0.208,
        "delta_orig_minus_layer": 0.031,
        "delta_ci90": [
          -0.011,
          0.075
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.138,
        "orig_expRnet": 0.147,
        "orig_medianRnet": 0.124,
        "delta_net": 0.01,
        "delta_net_ci90_days": [
          -0.034,
          0.05
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 54.3,
        "orig_wrTP1": 50.6,
        "slTk_p50": 122.0,
        "slOrigTk_p50": 119.5,
        "orig_wider_pct": 35.1,
        "orig_saved_from_SL": 48,
        "orig_caused_SL": 111
      },
      "1m/INV/LONG": {
        "n": 304,
        "layer_expR": 0.076,
        "orig_expR": 0.218,
        "delta_orig_minus_layer": 0.143,
        "delta_ci90": [
          -0.051,
          0.348
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.048,
        "orig_expRnet": -0.166,
        "orig_medianRnet": -1.222,
        "delta_net": -0.118,
        "delta_net_ci90_days": [
          -0.293,
          0.073
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 45.4,
        "orig_wrTP1": 27.6,
        "slTk_p50": 19.0,
        "slOrigTk_p50": 6.0,
        "orig_wider_pct": 1.0,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 54
      },
      "1m/INV/SHORT": {
        "n": 224,
        "layer_expR": 0.216,
        "orig_expR": 0.196,
        "delta_orig_minus_layer": -0.019,
        "delta_ci90": [
          -0.214,
          0.182
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.116,
        "orig_expRnet": -0.115,
        "orig_medianRnet": -1.154,
        "delta_net": -0.231,
        "delta_net_ci90_days": [
          -0.429,
          -0.031
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 52.2,
        "orig_wrTP1": 32.1,
        "slTk_p50": 26.0,
        "slOrigTk_p50": 8.0,
        "orig_wider_pct": 1.8,
        "orig_saved_from_SL": 2,
        "orig_caused_SL": 47
      },
      "1m/RETEST/LONG": {
        "n": 9812,
        "layer_expR": 0.006,
        "orig_expR": 0.022,
        "delta_orig_minus_layer": 0.015,
        "delta_ci90": [
          -0.006,
          0.037
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.127,
        "orig_expRnet": -0.278,
        "orig_medianRnet": -1.111,
        "delta_net": -0.151,
        "delta_net_ci90_days": [
          -0.184,
          -0.114
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 44.2,
        "orig_wrTP1": 31.4,
        "slTk_p50": 18.0,
        "slOrigTk_p50": 9.0,
        "orig_wider_pct": 1.4,
        "orig_saved_from_SL": 3,
        "orig_caused_SL": 1257
      },
      "1m/RETEST/SHORT": {
        "n": 9959,
        "layer_expR": 0.044,
        "orig_expR": 0.061,
        "delta_orig_minus_layer": 0.017,
        "delta_ci90": [
          -0.003,
          0.037
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.059,
        "orig_expRnet": -0.139,
        "orig_medianRnet": -1.05,
        "delta_net": -0.08,
        "delta_net_ci90_days": [
          -0.105,
          -0.057
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 45.7,
        "orig_wrTP1": 36.2,
        "slTk_p50": 24.0,
        "slOrigTk_p50": 15.0,
        "orig_wider_pct": 2.4,
        "orig_saved_from_SL": 9,
        "orig_caused_SL": 953
      },
      "240m/RETEST/LONG": {
        "n": 49,
        "layer_expR": 0.33,
        "orig_expR": -0.1,
        "delta_orig_minus_layer": -0.429,
        "delta_ci90": [
          -0.666,
          -0.186
        ],
        "delta_beats_zero": false,
        "delta_below_zero": true,
        "layer_expRnet": 0.277,
        "orig_expRnet": -0.112,
        "orig_medianRnet": 0.144,
        "delta_net": -0.389,
        "delta_net_ci90_days": [
          -0.581,
          -0.202
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 53.1,
        "orig_wrTP1": 67.3,
        "slTk_p50": 41.0,
        "slOrigTk_p50": 283.0,
        "orig_wider_pct": 100.0,
        "orig_saved_from_SL": 7,
        "orig_caused_SL": 0
      },
      "240m/RETEST/SHORT": {
        "n": 19,
        "layer_expR": 1.052,
        "orig_expR": 1.111,
        "delta_orig_minus_layer": 0.058,
        "delta_ci90": [
          -1.759,
          2.095
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 1.003,
        "orig_expRnet": 1.103,
        "orig_medianRnet": 0.18,
        "delta_net": 0.1,
        "delta_net_ci90_days": [
          -1.77,
          2.861
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 47.4,
        "orig_wrTP1": 57.9,
        "slTk_p50": 97.0,
        "slOrigTk_p50": 525.0,
        "orig_wider_pct": 100.0,
        "orig_saved_from_SL": 2,
        "orig_caused_SL": 0
      },
      "29m/INV/LONG": {
        "n": 14,
        "layer_expR": -0.001,
        "orig_expR": 0.056,
        "delta_orig_minus_layer": 0.056,
        "delta_ci90": [
          -0.356,
          0.507
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.03,
        "orig_expRnet": -0.01,
        "orig_medianRnet": -0.464,
        "delta_net": 0.02,
        "delta_net_ci90_days": [
          -0.526,
          0.378
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 64.3,
        "orig_wrTP1": 50.0,
        "slTk_p50": 131.0,
        "slOrigTk_p50": 206.5,
        "orig_wider_pct": 50.0,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 2
      },
      "29m/INV/SHORT": {
        "n": 7,
        "layer_expR": 0.55,
        "orig_expR": 0.287,
        "delta_orig_minus_layer": -0.263,
        "delta_ci90": [
          null,
          null
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.534,
        "orig_expRnet": 0.233,
        "orig_medianRnet": -1.0,
        "delta_net": null,
        "delta_net_ci90_days": null,
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 85.7,
        "orig_wrTP1": 42.9,
        "slTk_p50": 191.0,
        "slOrigTk_p50": 85.0,
        "orig_wider_pct": 14.3,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 3
      },
      "29m/RETEST/LONG": {
        "n": 963,
        "layer_expR": 0.212,
        "orig_expR": 0.278,
        "delta_orig_minus_layer": 0.066,
        "delta_ci90": [
          0.007,
          0.129
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.177,
        "orig_expRnet": 0.236,
        "orig_medianRnet": 0.228,
        "delta_net": 0.06,
        "delta_net_ci90_days": [
          -0.005,
          0.119
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 55.9,
        "orig_wrTP1": 58.4,
        "slTk_p50": 109.0,
        "slOrigTk_p50": 162.0,
        "orig_wider_pct": 57.4,
        "orig_saved_from_SL": 47,
        "orig_caused_SL": 23
      },
      "29m/RETEST/SHORT": {
        "n": 884,
        "layer_expR": 0.16,
        "orig_expR": 0.242,
        "delta_orig_minus_layer": 0.082,
        "delta_ci90": [
          0.016,
          0.15
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.123,
        "orig_expRnet": 0.195,
        "orig_medianRnet": 0.2,
        "delta_net": 0.072,
        "delta_net_ci90_days": [
          0.002,
          0.143
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 52.0,
        "orig_wrTP1": 55.1,
        "slTk_p50": 121.0,
        "slOrigTk_p50": 169.0,
        "orig_wider_pct": 50.7,
        "orig_saved_from_SL": 60,
        "orig_caused_SL": 33
      },
      "2m/INV/LONG": {
        "n": 144,
        "layer_expR": 0.036,
        "orig_expR": 0.256,
        "delta_orig_minus_layer": 0.22,
        "delta_ci90": [
          -0.12,
          0.618
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.049,
        "orig_expRnet": -0.041,
        "orig_medianRnet": -1.133,
        "delta_net": 0.008,
        "delta_net_ci90_days": [
          -0.328,
          0.371
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 54.9,
        "orig_wrTP1": 31.2,
        "slTk_p50": 31.0,
        "slOrigTk_p50": 10.0,
        "orig_wider_pct": 2.1,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 34
      },
      "2m/INV/SHORT": {
        "n": 98,
        "layer_expR": 0.152,
        "orig_expR": 0.125,
        "delta_orig_minus_layer": -0.027,
        "delta_ci90": [
          -0.261,
          0.203
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.082,
        "orig_expRnet": -0.132,
        "orig_medianRnet": -1.071,
        "delta_net": -0.214,
        "delta_net_ci90_days": [
          -0.425,
          0.005
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 60.2,
        "orig_wrTP1": 36.7,
        "slTk_p50": 34.0,
        "slOrigTk_p50": 9.0,
        "orig_wider_pct": 4.1,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 23
      },
      "2m/RETEST/LONG": {
        "n": 6216,
        "layer_expR": 0.039,
        "orig_expR": 0.042,
        "delta_orig_minus_layer": 0.004,
        "delta_ci90": [
          -0.023,
          0.027
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.074,
        "orig_expRnet": -0.184,
        "orig_medianRnet": -1.054,
        "delta_net": -0.11,
        "delta_net_ci90_days": [
          -0.136,
          -0.086
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 48.9,
        "orig_wrTP1": 36.9,
        "slTk_p50": 24.0,
        "slOrigTk_p50": 14.0,
        "orig_wider_pct": 4.2,
        "orig_saved_from_SL": 4,
        "orig_caused_SL": 750
      },
      "2m/RETEST/SHORT": {
        "n": 5317,
        "layer_expR": 0.036,
        "orig_expR": 0.046,
        "delta_orig_minus_layer": 0.01,
        "delta_ci90": [
          -0.017,
          0.037
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.052,
        "orig_expRnet": -0.136,
        "orig_medianRnet": -1.045,
        "delta_net": -0.084,
        "delta_net_ci90_days": [
          -0.116,
          -0.051
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 48.8,
        "orig_wrTP1": 36.9,
        "slTk_p50": 30.0,
        "slOrigTk_p50": 18.0,
        "orig_wider_pct": 3.4,
        "orig_saved_from_SL": 12,
        "orig_caused_SL": 643
      },
      "3m/INV/LONG": {
        "n": 78,
        "layer_expR": 0.197,
        "orig_expR": 0.029,
        "delta_orig_minus_layer": -0.168,
        "delta_ci90": [
          -0.516,
          0.152
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.139,
        "orig_expRnet": -0.199,
        "orig_medianRnet": -1.062,
        "delta_net": -0.338,
        "delta_net_ci90_days": [
          -0.706,
          0.014
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 61.5,
        "orig_wrTP1": 35.9,
        "slTk_p50": 37.5,
        "slOrigTk_p50": 11.0,
        "orig_wider_pct": 3.8,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 20
      },
      "3m/INV/SHORT": {
        "n": 55,
        "layer_expR": 0.067,
        "orig_expR": -0.003,
        "delta_orig_minus_layer": -0.07,
        "delta_ci90": [
          -0.405,
          0.293
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.021,
        "orig_expRnet": -0.19,
        "orig_medianRnet": -1.029,
        "delta_net": -0.211,
        "delta_net_ci90_days": [
          -0.545,
          0.088
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 63.6,
        "orig_wrTP1": 32.7,
        "slTk_p50": 61.0,
        "slOrigTk_p50": 22.0,
        "orig_wider_pct": 3.6,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 17
      },
      "3m/RETEST/LONG": {
        "n": 6480,
        "layer_expR": 0.079,
        "orig_expR": 0.131,
        "delta_orig_minus_layer": 0.052,
        "delta_ci90": [
          0.029,
          0.076
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": -0.002,
        "orig_expRnet": -0.031,
        "orig_medianRnet": -1.009,
        "delta_net": -0.029,
        "delta_net_ci90_days": [
          -0.049,
          -0.009
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 53.0,
        "orig_wrTP1": 41.9,
        "slTk_p50": 35.0,
        "slOrigTk_p50": 22.0,
        "orig_wider_pct": 6.4,
        "orig_saved_from_SL": 16,
        "orig_caused_SL": 740
      },
      "3m/RETEST/SHORT": {
        "n": 4985,
        "layer_expR": 0.105,
        "orig_expR": 0.145,
        "delta_orig_minus_layer": 0.04,
        "delta_ci90": [
          0.011,
          0.068
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.024,
        "orig_expRnet": -0.018,
        "orig_medianRnet": -1.008,
        "delta_net": -0.042,
        "delta_net_ci90_days": [
          -0.072,
          -0.015
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 53.7,
        "orig_wrTP1": 41.6,
        "slTk_p50": 35.0,
        "slOrigTk_p50": 21.0,
        "orig_wider_pct": 5.0,
        "orig_saved_from_SL": 8,
        "orig_caused_SL": 611
      },
      "5m/INV/LONG": {
        "n": 71,
        "layer_expR": 0.091,
        "orig_expR": 0.181,
        "delta_orig_minus_layer": 0.091,
        "delta_ci90": [
          -0.193,
          0.379
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.051,
        "orig_expRnet": 0.039,
        "orig_medianRnet": -1.0,
        "delta_net": -0.012,
        "delta_net_ci90_days": [
          -0.325,
          0.308
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 67.6,
        "orig_wrTP1": 47.9,
        "slTk_p50": 64.0,
        "slOrigTk_p50": 22.0,
        "orig_wider_pct": 8.5,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 14
      },
      "5m/INV/SHORT": {
        "n": 48,
        "layer_expR": 0.005,
        "orig_expR": 0.186,
        "delta_orig_minus_layer": 0.181,
        "delta_ci90": [
          -0.177,
          0.564
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.033,
        "orig_expRnet": 0.006,
        "orig_medianRnet": -1.002,
        "delta_net": 0.039,
        "delta_net_ci90_days": [
          -0.397,
          0.48
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 52.1,
        "orig_wrTP1": 35.4,
        "slTk_p50": 68.5,
        "slOrigTk_p50": 15.5,
        "orig_wider_pct": 6.2,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 8
      },
      "5m/RETEST/LONG": {
        "n": 5541,
        "layer_expR": 0.1,
        "orig_expR": 0.211,
        "delta_orig_minus_layer": 0.111,
        "delta_ci90": [
          0.087,
          0.136
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.048,
        "orig_expRnet": 0.121,
        "orig_medianRnet": -1.0,
        "delta_net": 0.074,
        "delta_net_ci90_days": [
          0.052,
          0.096
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 53.4,
        "orig_wrTP1": 46.7,
        "slTk_p50": 99.0,
        "slOrigTk_p50": 73.0,
        "orig_wider_pct": 14.6,
        "orig_saved_from_SL": 45,
        "orig_caused_SL": 421
      },
      "5m/RETEST/SHORT": {
        "n": 4519,
        "layer_expR": 0.093,
        "orig_expR": 0.161,
        "delta_orig_minus_layer": 0.068,
        "delta_ci90": [
          0.035,
          0.101
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.047,
        "orig_expRnet": 0.078,
        "orig_medianRnet": -1.0,
        "delta_net": 0.031,
        "delta_net_ci90_days": [
          -0.004,
          0.066
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 52.7,
        "orig_wrTP1": 44.5,
        "slTk_p50": 100.0,
        "slOrigTk_p50": 73.0,
        "orig_wider_pct": 13.6,
        "orig_saved_from_SL": 34,
        "orig_caused_SL": 406
      },
      "60m/RETEST/LONG": {
        "n": 153,
        "layer_expR": 0.139,
        "orig_expR": 0.082,
        "delta_orig_minus_layer": -0.057,
        "delta_ci90": [
          -0.208,
          0.099
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.113,
        "orig_expRnet": 0.069,
        "orig_medianRnet": 0.193,
        "delta_net": -0.044,
        "delta_net_ci90_days": [
          -0.217,
          0.128
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 51.6,
        "orig_wrTP1": 64.7,
        "slTk_p50": 364.0,
        "slOrigTk_p50": 754.0,
        "orig_wider_pct": 90.8,
        "orig_saved_from_SL": 21,
        "orig_caused_SL": 1
      },
      "60m/RETEST/SHORT": {
        "n": 119,
        "layer_expR": -0.267,
        "orig_expR": 0.167,
        "delta_orig_minus_layer": 0.434,
        "delta_ci90": [
          0.176,
          0.722
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": -0.29,
        "orig_expRnet": 0.158,
        "orig_medianRnet": 0.205,
        "delta_net": 0.448,
        "delta_net_ci90_days": [
          0.219,
          0.743
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 33.6,
        "orig_wrTP1": 61.3,
        "slTk_p50": 300.0,
        "slOrigTk_p50": 693.0,
        "orig_wider_pct": 94.1,
        "orig_saved_from_SL": 33,
        "orig_caused_SL": 0
      }
    },
    "min_stop_atr1m": 0.3,
    "note": "emparejado (rOrig vs rMultiple) solo con recvDate >= changeDate; compara contra by_tf_kind_side (todo el historico) para ver si el efecto se mantiene, se encoge (optimismo in-sample esperable) o se invierte en la ventana nueva. NO confundir con prediction_scoreboard. by_tf_kind_side_min_stop excluye stops estructurales <0.3 ATR(1m) y es NETO -- es el corte de confianza, by_tf_kind_side es solo referencia (inflado por artefactos de stop de 1-3 ticks, ver 2026-11-21/22)."
  }
}
```

## Contrafactual de entrada por RR minimo (candidato sc_min_rr, ataca causa RR-bajo)
```json
{
  "1/RETEST/LONG": {
    "baseline": {
      "n": 21741,
      "wrTP1": 46.0,
      "nSL": 10320,
      "nTO": 1415,
      "expR": 0.023,
      "pf": 1.05,
      "expRnet": -0.14,
      "pfNet": 0.76,
      "mfe_p25": 7.0,
      "mfe_p50": 15.0,
      "mfe_p75": 35.0,
      "winnerMAE_p75": 11.0,
      "winnerMAE_p90": 22.0,
      "loserMFEbeforeSL_p50": 4.0,
      "bars_win_p50": 3.0,
      "bars_loss_p50": 4.0,
      "entryZoneTk_p50": -12.0,
      "revAfterSL_rate": 30.0,
      "ci90": {
        "expR": 0.023,
        "ci90": [
          -0.003,
          0.05
        ],
        "p_mean_le_0": 0.07,
        "expRnet": -0.14,
        "ci90net": [
          -0.167,
          -0.111
        ],
        "p_net_le_0": 1.0,
        "n": 21083,
        "days": 74,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 10643,
        "wrTP1": 30.3,
        "nSL": 6369,
        "nTO": 1050,
        "expR": 0.019,
        "pf": 1.03,
        "expRnet": -0.147,
        "pfNet": 0.8,
        "mfe_p25": 9.0,
        "mfe_p50": 20.0,
        "mfe_p75": 45.0,
        "winnerMAE_p75": 11.0,
        "winnerMAE_p90": 22.0,
        "loserMFEbeforeSL_p50": 6.0,
        "bars_win_p50": 6.0,
        "bars_loss_p50": 5.0,
        "entryZoneTk_p50": -12.0,
        "revAfterSL_rate": 21.2,
        "ci90": {
          "expR": 0.019,
          "ci90": [
            -0.026,
            0.063
          ],
          "p_mean_le_0": 0.228,
          "expRnet": -0.147,
          "ci90net": [
            -0.193,
            -0.103
          ],
          "p_net_le_0": 1.0,
          "n": 10263,
          "days": 72,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 8785,
        "wrTP1": 27.3,
        "nSL": 5417,
        "nTO": 966,
        "expR": 0.025,
        "pf": 1.04,
        "expRnet": -0.143,
        "pfNet": 0.81,
        "mfe_p25": 9.0,
        "mfe_p50": 21.0,
        "mfe_p75": 46.0,
        "winnerMAE_p75": 11.0,
        "winnerMAE_p90": 21.0,
        "loserMFEbeforeSL_p50": 6.0,
        "bars_win_p50": 7.0,
        "bars_loss_p50": 5.0,
        "entryZoneTk_p50": -12.0,
        "revAfterSL_rate": 18.9,
        "ci90": {
          "expR": 0.025,
          "ci90": [
            -0.026,
            0.075
          ],
          "p_mean_le_0": 0.21,
          "expRnet": -0.143,
          "ci90net": [
            -0.193,
            -0.091
          ],
          "p_net_le_0": 1.0,
          "n": 8458,
          "days": 70,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 8002,
        "wrTP1": 25.8,
        "nSL": 5012,
        "nTO": 927,
        "expR": 0.023,
        "pf": 1.03,
        "expRnet": -0.146,
        "pfNet": 0.81,
        "mfe_p25": 9.0,
        "mfe_p50": 22.0,
        "mfe_p75": 47.0,
        "winnerMAE_p75": 11.0,
        "winnerMAE_p90": 21.0,
        "loserMFEbeforeSL_p50": 6.0,
        "bars_win_p50": 8.0,
        "bars_loss_p50": 5.0,
        "entryZoneTk_p50": -12.0,
        "revAfterSL_rate": 17.5,
        "ci90": {
          "expR": 0.023,
          "ci90": [
            -0.029,
            0.077
          ],
          "p_mean_le_0": 0.233,
          "expRnet": -0.146,
          "ci90net": [
            -0.198,
            -0.09
          ],
          "p_net_le_0": 1.0,
          "n": 7697,
          "days": 70,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 6751,
        "wrTP1": 23.0,
        "nSL": 4353,
        "nTO": 848,
        "expR": 0.013,
        "pf": 1.02,
        "expRnet": -0.156,
        "pfNet": 0.8,
        "mfe_p25": 9.0,
        "mfe_p50": 22.0,
        "mfe_p75": 47.0,
        "winnerMAE_p75": 10.0,
        "winnerMAE_p90": 20.0,
        "loserMFEbeforeSL_p50": 6.0,
        "bars_win_p50": 9.0,
        "bars_loss_p50": 5.0,
        "entryZoneTk_p50": -12.0,
        "revAfterSL_rate": 15.6,
        "ci90": {
          "expR": 0.013,
          "ci90": [
            -0.048,
            0.073
          ],
          "p_mean_le_0": 0.394,
          "expRnet": -0.156,
          "ci90net": [
            -0.218,
            -0.095
          ],
          "p_net_le_0": 1.0,
          "n": 6498,
          "days": 70,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 4452,
        "wrTP1": 17.2,
        "nSL": 3008,
        "nTO": 677,
        "expR": 0.002,
        "pf": 1.0,
        "expRnet": -0.168,
        "pfNet": 0.8,
        "mfe_p25": 9.0,
        "mfe_p50": 23.0,
        "mfe_p75": 49.0,
        "winnerMAE_p75": 9.0,
        "winnerMAE_p90": 19.0,
        "loserMFEbeforeSL_p50": 7.0,
        "bars_win_p50": 11.0,
        "bars_loss_p50": 6.0,
        "entryZoneTk_p50": -12.0,
        "revAfterSL_rate": 11.3,
        "ci90": {
          "expR": 0.002,
          "ci90": [
            -0.075,
            0.08
          ],
          "p_mean_le_0": 0.471,
          "expRnet": -0.168,
          "ci90net": [
            -0.244,
            -0.09
          ],
          "p_net_le_0": 1.0,
          "n": 4283,
          "days": 69,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "1/RETEST/SHORT": {
    "baseline": {
      "n": 17900,
      "wrTP1": 47.2,
      "nSL": 8197,
      "nTO": 1256,
      "expR": 0.05,
      "pf": 1.1,
      "expRnet": -0.073,
      "pfNet": 0.87,
      "mfe_p25": 9.0,
      "mfe_p50": 20.0,
      "mfe_p75": 45.0,
      "winnerMAE_p75": 14.0,
      "winnerMAE_p90": 29.0,
      "loserMFEbeforeSL_p50": 5.0,
      "bars_win_p50": 3.0,
      "bars_loss_p50": 4.0,
      "entryZoneTk_p50": -15.0,
      "revAfterSL_rate": 30.9,
      "ci90": {
        "expR": 0.05,
        "ci90": [
          0.023,
          0.076
        ],
        "p_mean_le_0": 0.002,
        "expRnet": -0.073,
        "ci90net": [
          -0.104,
          -0.043
        ],
        "p_net_le_0": 1.0,
        "n": 17170,
        "days": 73,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 8668,
        "wrTP1": 31.7,
        "nSL": 4983,
        "nTO": 934,
        "expR": 0.062,
        "pf": 1.1,
        "expRnet": -0.06,
        "pfNet": 0.91,
        "mfe_p25": 13.0,
        "mfe_p50": 29.0,
        "mfe_p75": 61.5,
        "winnerMAE_p75": 16.0,
        "winnerMAE_p90": 33.0,
        "loserMFEbeforeSL_p50": 8.0,
        "bars_win_p50": 7.0,
        "bars_loss_p50": 5.0,
        "entryZoneTk_p50": -15.0,
        "revAfterSL_rate": 21.9,
        "ci90": {
          "expR": 0.062,
          "ci90": [
            0.017,
            0.107
          ],
          "p_mean_le_0": 0.016,
          "expRnet": -0.06,
          "ci90net": [
            -0.108,
            -0.013
          ],
          "p_net_le_0": 0.985,
          "n": 8211,
          "days": 71,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 7094,
        "wrTP1": 28.4,
        "nSL": 4229,
        "nTO": 853,
        "expR": 0.063,
        "pf": 1.1,
        "expRnet": -0.059,
        "pfNet": 0.92,
        "mfe_p25": 13.0,
        "mfe_p50": 30.0,
        "mfe_p75": 64.0,
        "winnerMAE_p75": 16.0,
        "winnerMAE_p90": 33.0,
        "loserMFEbeforeSL_p50": 8.0,
        "bars_win_p50": 8.0,
        "bars_loss_p50": 5.0,
        "entryZoneTk_p50": -16.0,
        "revAfterSL_rate": 19.6,
        "ci90": {
          "expR": 0.063,
          "ci90": [
            0.009,
            0.116
          ],
          "p_mean_le_0": 0.025,
          "expRnet": -0.059,
          "ci90net": [
            -0.116,
            -0.004
          ],
          "p_net_le_0": 0.959,
          "n": 6696,
          "days": 70,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 6516,
        "wrTP1": 26.9,
        "nSL": 3933,
        "nTO": 829,
        "expR": 0.063,
        "pf": 1.1,
        "expRnet": -0.059,
        "pfNet": 0.92,
        "mfe_p25": 14.0,
        "mfe_p50": 31.0,
        "mfe_p75": 65.0,
        "winnerMAE_p75": 15.0,
        "winnerMAE_p90": 32.0,
        "loserMFEbeforeSL_p50": 9.0,
        "bars_win_p50": 9.0,
        "bars_loss_p50": 5.0,
        "entryZoneTk_p50": -16.0,
        "revAfterSL_rate": 18.7,
        "ci90": {
          "expR": 0.063,
          "ci90": [
            0.005,
            0.122
          ],
          "p_mean_le_0": 0.04,
          "expRnet": -0.059,
          "ci90net": [
            -0.12,
            0.0
          ],
          "p_net_le_0": 0.949,
          "n": 6138,
          "days": 70,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 5517,
        "wrTP1": 24.5,
        "nSL": 3408,
        "nTO": 756,
        "expR": 0.064,
        "pf": 1.1,
        "expRnet": -0.058,
        "pfNet": 0.92,
        "mfe_p25": 14.0,
        "mfe_p50": 32.0,
        "mfe_p75": 67.0,
        "winnerMAE_p75": 15.0,
        "winnerMAE_p90": 31.799999999999955,
        "loserMFEbeforeSL_p50": 9.0,
        "bars_win_p50": 10.0,
        "bars_loss_p50": 5.0,
        "entryZoneTk_p50": -16.0,
        "revAfterSL_rate": 16.8,
        "ci90": {
          "expR": 0.064,
          "ci90": [
            -0.002,
            0.127
          ],
          "p_mean_le_0": 0.053,
          "expRnet": -0.058,
          "ci90net": [
            -0.125,
            0.007
          ],
          "p_net_le_0": 0.932,
          "n": 5189,
          "days": 70,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 3723,
        "wrTP1": 19.3,
        "nSL": 2391,
        "nTO": 614,
        "expR": 0.063,
        "pf": 1.09,
        "expRnet": -0.059,
        "pfNet": 0.92,
        "mfe_p25": 14.0,
        "mfe_p50": 34.0,
        "mfe_p75": 71.0,
        "winnerMAE_p75": 15.0,
        "winnerMAE_p90": 32.30000000000007,
        "loserMFEbeforeSL_p50": 9.0,
        "bars_win_p50": 12.0,
        "bars_loss_p50": 5.0,
        "entryZoneTk_p50": -16.0,
        "revAfterSL_rate": 12.2,
        "ci90": {
          "expR": 0.063,
          "ci90": [
            -0.021,
            0.147
          ],
          "p_mean_le_0": 0.116,
          "expRnet": -0.059,
          "ci90net": [
            -0.145,
            0.025
          ],
          "p_net_le_0": 0.873,
          "n": 3485,
          "days": 70,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "10/RETEST/LONG": {
    "baseline": {
      "n": 800,
      "wrTP1": 53.6,
      "nSL": 340,
      "nTO": 31,
      "expR": 0.094,
      "pf": 1.21,
      "expRnet": 0.051,
      "pfNet": 1.11,
      "mfe_p25": 37.0,
      "mfe_p50": 151.0,
      "mfe_p75": 1081.25,
      "winnerMAE_p75": 232.0,
      "winnerMAE_p90": 6139.799999999993,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 2.0,
      "entryZoneTk_p50": -118.5,
      "revAfterSL_rate": 55.0,
      "ci90": {
        "expR": 0.094,
        "ci90": [
          0.005,
          0.186
        ],
        "p_mean_le_0": 0.042,
        "expRnet": 0.051,
        "ci90net": [
          -0.037,
          0.142
        ],
        "p_net_le_0": 0.171,
        "n": 770,
        "days": 27,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 333,
        "wrTP1": 32.7,
        "nSL": 205,
        "nTO": 19,
        "expR": 0.063,
        "pf": 1.1,
        "expRnet": 0.014,
        "pfNet": 1.02,
        "mfe_p25": 54.5,
        "mfe_p50": 211.0,
        "mfe_p75": 1673.5,
        "winnerMAE_p75": 194.0,
        "winnerMAE_p90": 1496.0000000000014,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -113.0,
        "revAfterSL_rate": 43.9,
        "ci90": {
          "expR": 0.063,
          "ci90": [
            -0.109,
            0.232
          ],
          "p_mean_le_0": 0.283,
          "expRnet": 0.014,
          "ci90net": [
            -0.156,
            0.185
          ],
          "p_net_le_0": 0.454,
          "n": 315,
          "days": 26,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 266,
        "wrTP1": 28.9,
        "nSL": 173,
        "nTO": 16,
        "expR": 0.044,
        "pf": 1.06,
        "expRnet": -0.001,
        "pfNet": 1.0,
        "mfe_p25": 59.5,
        "mfe_p50": 221.0,
        "mfe_p75": 1571.5,
        "winnerMAE_p75": 219.0,
        "winnerMAE_p90": 1581.0000000000023,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -117.5,
        "revAfterSL_rate": 39.9,
        "ci90": {
          "expR": 0.044,
          "ci90": [
            -0.154,
            0.25
          ],
          "p_mean_le_0": 0.365,
          "expRnet": -0.001,
          "ci90net": [
            -0.2,
            0.206
          ],
          "p_net_le_0": 0.516,
          "n": 251,
          "days": 26,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 242,
        "wrTP1": 28.1,
        "nSL": 160,
        "nTO": 14,
        "expR": 0.05,
        "pf": 1.07,
        "expRnet": 0.005,
        "pfNet": 1.01,
        "mfe_p25": 61.0,
        "mfe_p50": 221.0,
        "mfe_p75": 1745.0,
        "winnerMAE_p75": 197.5,
        "winnerMAE_p90": 2025.9000000000026,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -117.5,
        "revAfterSL_rate": 39.4,
        "ci90": {
          "expR": 0.05,
          "ci90": [
            -0.171,
            0.279
          ],
          "p_mean_le_0": 0.358,
          "expRnet": 0.005,
          "ci90net": [
            -0.216,
            0.233
          ],
          "p_net_le_0": 0.5,
          "n": 229,
          "days": 26,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 206,
        "wrTP1": 26.2,
        "nSL": 139,
        "nTO": 13,
        "expR": 0.056,
        "pf": 1.08,
        "expRnet": 0.012,
        "pfNet": 1.02,
        "mfe_p25": 73.0,
        "mfe_p50": 262.0,
        "mfe_p75": 2297.75,
        "winnerMAE_p75": 153.25,
        "winnerMAE_p90": 1708.5000000000014,
        "loserMFEbeforeSL_p50": 7.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -120.5,
        "revAfterSL_rate": 37.4,
        "ci90": {
          "expR": 0.056,
          "ci90": [
            -0.197,
            0.338
          ],
          "p_mean_le_0": 0.372,
          "expRnet": 0.012,
          "ci90net": [
            -0.241,
            0.293
          ],
          "p_net_le_0": 0.469,
          "n": 194,
          "days": 25,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 140,
        "wrTP1": 22.1,
        "nSL": 100,
        "nTO": 9,
        "expR": 0.061,
        "pf": 1.08,
        "expRnet": 0.016,
        "pfNet": 1.02,
        "mfe_p25": 80.0,
        "mfe_p50": 273.5,
        "mfe_p75": 2418.0,
        "winnerMAE_p75": 64.0,
        "winnerMAE_p90": 460.0,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -121.0,
        "revAfterSL_rate": 31.0,
        "ci90": {
          "expR": 0.061,
          "ci90": [
            -0.283,
            0.437
          ],
          "p_mean_le_0": 0.412,
          "expRnet": 0.016,
          "ci90net": [
            -0.334,
            0.392
          ],
          "p_net_le_0": 0.505,
          "n": 132,
          "days": 23,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "10/RETEST/SHORT": {
    "baseline": {
      "n": 631,
      "wrTP1": 53.6,
      "nSL": 277,
      "nTO": 16,
      "expR": 0.125,
      "pf": 1.28,
      "expRnet": 0.088,
      "pfNet": 1.19,
      "mfe_p25": 42.0,
      "mfe_p50": 154.0,
      "mfe_p75": 1265.0,
      "winnerMAE_p75": 337.5,
      "winnerMAE_p90": 6257.3,
      "loserMFEbeforeSL_p50": 4.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 2.0,
      "entryZoneTk_p50": -155.0,
      "revAfterSL_rate": 56.7,
      "ci90": {
        "expR": 0.125,
        "ci90": [
          0.006,
          0.256
        ],
        "p_mean_le_0": 0.041,
        "expRnet": 0.088,
        "ci90net": [
          -0.031,
          0.22
        ],
        "p_net_le_0": 0.131,
        "n": 617,
        "days": 24,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 270,
        "wrTP1": 33.7,
        "nSL": 171,
        "nTO": 8,
        "expR": 0.119,
        "pf": 1.18,
        "expRnet": 0.079,
        "pfNet": 1.12,
        "mfe_p25": 62.75,
        "mfe_p50": 225.0,
        "mfe_p75": 2299.75,
        "winnerMAE_p75": 379.0,
        "winnerMAE_p90": 8405.0,
        "loserMFEbeforeSL_p50": 16.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -179.0,
        "revAfterSL_rate": 50.3,
        "ci90": {
          "expR": 0.119,
          "ci90": [
            -0.168,
            0.391
          ],
          "p_mean_le_0": 0.277,
          "expRnet": 0.079,
          "ci90net": [
            -0.205,
            0.354
          ],
          "p_net_le_0": 0.36,
          "n": 264,
          "days": 23,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 229,
        "wrTP1": 30.6,
        "nSL": 152,
        "nTO": 7,
        "expR": 0.112,
        "pf": 1.17,
        "expRnet": 0.071,
        "pfNet": 1.1,
        "mfe_p25": 66.0,
        "mfe_p50": 204.5,
        "mfe_p75": 3068.5,
        "winnerMAE_p75": 314.0,
        "winnerMAE_p90": 8463.7,
        "loserMFEbeforeSL_p50": 18.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -183.0,
        "revAfterSL_rate": 48.0,
        "ci90": {
          "expR": 0.112,
          "ci90": [
            -0.188,
            0.411
          ],
          "p_mean_le_0": 0.3,
          "expRnet": 0.071,
          "ci90net": [
            -0.23,
            0.372
          ],
          "p_net_le_0": 0.384,
          "n": 224,
          "days": 23,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 213,
        "wrTP1": 28.6,
        "nSL": 145,
        "nTO": 7,
        "expR": 0.099,
        "pf": 1.14,
        "expRnet": 0.057,
        "pfNet": 1.08,
        "mfe_p25": 74.75,
        "mfe_p50": 225.0,
        "mfe_p75": 3576.5,
        "winnerMAE_p75": 442.0,
        "winnerMAE_p90": 8405.0,
        "loserMFEbeforeSL_p50": 20.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -187.0,
        "revAfterSL_rate": 48.3,
        "ci90": {
          "expR": 0.099,
          "ci90": [
            -0.235,
            0.419
          ],
          "p_mean_le_0": 0.339,
          "expRnet": 0.057,
          "ci90net": [
            -0.27,
            0.381
          ],
          "p_net_le_0": 0.42,
          "n": 208,
          "days": 23,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 179,
        "wrTP1": 27.9,
        "nSL": 122,
        "nTO": 7,
        "expR": 0.159,
        "pf": 1.23,
        "expRnet": 0.114,
        "pfNet": 1.16,
        "mfe_p25": 76.25,
        "mfe_p50": 225.0,
        "mfe_p75": 4200.5,
        "winnerMAE_p75": 303.0,
        "winnerMAE_p90": 5476.100000000001,
        "loserMFEbeforeSL_p50": 25.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -185.0,
        "revAfterSL_rate": 49.2,
        "ci90": {
          "expR": 0.159,
          "ci90": [
            -0.216,
            0.513
          ],
          "p_mean_le_0": 0.271,
          "expRnet": 0.114,
          "ci90net": [
            -0.256,
            0.466
          ],
          "p_net_le_0": 0.341,
          "n": 174,
          "days": 22,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 123,
        "wrTP1": 22.8,
        "nSL": 89,
        "nTO": 6,
        "expR": 0.178,
        "pf": 1.24,
        "expRnet": 0.14,
        "pfNet": 1.18,
        "mfe_p25": 107.5,
        "mfe_p50": 293.0,
        "mfe_p75": 6529.0,
        "winnerMAE_p75": 326.5,
        "winnerMAE_p90": 1121.9,
        "loserMFEbeforeSL_p50": 33.0,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -194.0,
        "revAfterSL_rate": 44.9,
        "ci90": {
          "expR": 0.178,
          "ci90": [
            -0.325,
            0.67
          ],
          "p_mean_le_0": 0.301,
          "expRnet": 0.14,
          "ci90net": [
            -0.361,
            0.636
          ],
          "p_net_le_0": 0.343,
          "n": 119,
          "days": 21,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "15/RETEST/LONG": {
    "baseline": {
      "n": 2217,
      "wrTP1": 54.3,
      "nSL": 939,
      "nTO": 74,
      "expR": 0.117,
      "pf": 1.27,
      "expRnet": 0.073,
      "pfNet": 1.16,
      "mfe_p25": 38.0,
      "mfe_p50": 130.0,
      "mfe_p75": 844.0,
      "winnerMAE_p75": 323.0,
      "winnerMAE_p90": 5430.800000000004,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -165.0,
      "revAfterSL_rate": 62.8,
      "ci90": {
        "expR": 0.117,
        "ci90": [
          0.071,
          0.163
        ],
        "p_mean_le_0": 0.0,
        "expRnet": 0.073,
        "ci90net": [
          0.026,
          0.121
        ],
        "p_net_le_0": 0.005,
        "n": 2143,
        "days": 60,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 802,
        "wrTP1": 35.8,
        "nSL": 480,
        "nTO": 35,
        "expR": 0.15,
        "pf": 1.24,
        "expRnet": 0.096,
        "pfNet": 1.15,
        "mfe_p25": 51.0,
        "mfe_p50": 166.0,
        "mfe_p75": 1318.0,
        "winnerMAE_p75": 443.0,
        "winnerMAE_p90": 5914.40000000004,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -122.0,
        "revAfterSL_rate": 55.8,
        "ci90": {
          "expR": 0.15,
          "ci90": [
            0.051,
            0.246
          ],
          "p_mean_le_0": 0.006,
          "expRnet": 0.096,
          "ci90net": [
            -0.002,
            0.191
          ],
          "p_net_le_0": 0.054,
          "n": 767,
          "days": 59,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 646,
        "wrTP1": 32.5,
        "nSL": 406,
        "nTO": 30,
        "expR": 0.127,
        "pf": 1.19,
        "expRnet": 0.069,
        "pfNet": 1.1,
        "mfe_p25": 51.0,
        "mfe_p50": 150.0,
        "mfe_p75": 1263.75,
        "winnerMAE_p75": 462.75,
        "winnerMAE_p90": 4482.799999999999,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -114.0,
        "revAfterSL_rate": 55.4,
        "ci90": {
          "expR": 0.127,
          "ci90": [
            0.015,
            0.242
          ],
          "p_mean_le_0": 0.037,
          "expRnet": 0.069,
          "ci90net": [
            -0.047,
            0.185
          ],
          "p_net_le_0": 0.154,
          "n": 616,
          "days": 59,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 579,
        "wrTP1": 32.0,
        "nSL": 371,
        "nTO": 23,
        "expR": 0.133,
        "pf": 1.2,
        "expRnet": 0.074,
        "pfNet": 1.1,
        "mfe_p25": 50.75,
        "mfe_p50": 152.0,
        "mfe_p75": 1314.5,
        "winnerMAE_p75": 692.0,
        "winnerMAE_p90": 4697.5999999999985,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -112.0,
        "revAfterSL_rate": 55.3,
        "ci90": {
          "expR": 0.133,
          "ci90": [
            0.007,
            0.259
          ],
          "p_mean_le_0": 0.042,
          "expRnet": 0.074,
          "ci90net": [
            -0.054,
            0.201
          ],
          "p_net_le_0": 0.174,
          "n": 556,
          "days": 59,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 463,
        "wrTP1": 29.8,
        "nSL": 307,
        "nTO": 18,
        "expR": 0.131,
        "pf": 1.19,
        "expRnet": 0.074,
        "pfNet": 1.1,
        "mfe_p25": 57.0,
        "mfe_p50": 173.0,
        "mfe_p75": 1372.0,
        "winnerMAE_p75": 774.75,
        "winnerMAE_p90": 4842.799999999997,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -103.0,
        "revAfterSL_rate": 52.1,
        "ci90": {
          "expR": 0.131,
          "ci90": [
            -0.02,
            0.285
          ],
          "p_mean_le_0": 0.077,
          "expRnet": 0.074,
          "ci90net": [
            -0.077,
            0.227
          ],
          "p_net_le_0": 0.208,
          "n": 445,
          "days": 59,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 282,
        "wrTP1": 26.2,
        "nSL": 196,
        "nTO": 12,
        "expR": 0.141,
        "pf": 1.19,
        "expRnet": 0.084,
        "pfNet": 1.11,
        "mfe_p25": 60.25,
        "mfe_p50": 199.5,
        "mfe_p75": 1894.25,
        "winnerMAE_p75": 1280.5,
        "winnerMAE_p90": 8949.2,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -96.0,
        "revAfterSL_rate": 47.4,
        "ci90": {
          "expR": 0.141,
          "ci90": [
            -0.03,
            0.312
          ],
          "p_mean_le_0": 0.087,
          "expRnet": 0.084,
          "ci90net": [
            -0.089,
            0.257
          ],
          "p_net_le_0": 0.212,
          "n": 270,
          "days": 58,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "15/RETEST/SHORT": {
    "baseline": {
      "n": 1818,
      "wrTP1": 54.7,
      "nSL": 753,
      "nTO": 71,
      "expR": 0.2,
      "pf": 1.46,
      "expRnet": 0.158,
      "pfNet": 1.35,
      "mfe_p25": 41.0,
      "mfe_p50": 181.5,
      "mfe_p75": 1148.0,
      "winnerMAE_p75": 351.0,
      "winnerMAE_p90": 5411.100000000001,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -227.0,
      "revAfterSL_rate": 68.1,
      "ci90": {
        "expR": 0.2,
        "ci90": [
          0.139,
          0.266
        ],
        "p_mean_le_0": 0.0,
        "expRnet": 0.158,
        "ci90net": [
          0.097,
          0.225
        ],
        "p_net_le_0": 0.0,
        "n": 1748,
        "days": 58,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 678,
        "wrTP1": 39.2,
        "nSL": 376,
        "nTO": 36,
        "expR": 0.32,
        "pf": 1.55,
        "expRnet": 0.271,
        "pfNet": 1.44,
        "mfe_p25": 60.0,
        "mfe_p50": 208.0,
        "mfe_p75": 1121.0,
        "winnerMAE_p75": 191.25,
        "winnerMAE_p90": 3644.5,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -224.5,
        "revAfterSL_rate": 60.6,
        "ci90": {
          "expR": 0.32,
          "ci90": [
            0.183,
            0.463
          ],
          "p_mean_le_0": 0.0,
          "expRnet": 0.271,
          "ci90net": [
            0.134,
            0.417
          ],
          "p_net_le_0": 0.0,
          "n": 643,
          "days": 57,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 544,
        "wrTP1": 36.9,
        "nSL": 314,
        "nTO": 29,
        "expR": 0.347,
        "pf": 1.57,
        "expRnet": 0.297,
        "pfNet": 1.46,
        "mfe_p25": 61.0,
        "mfe_p50": 202.5,
        "mfe_p75": 1098.75,
        "winnerMAE_p75": 231.0,
        "winnerMAE_p90": 3325.0,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -223.5,
        "revAfterSL_rate": 59.2,
        "ci90": {
          "expR": 0.347,
          "ci90": [
            0.186,
            0.518
          ],
          "p_mean_le_0": 0.0,
          "expRnet": 0.297,
          "ci90net": [
            0.135,
            0.472
          ],
          "p_net_le_0": 0.0,
          "n": 516,
          "days": 57,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 485,
        "wrTP1": 36.7,
        "nSL": 282,
        "nTO": 25,
        "expR": 0.381,
        "pf": 1.62,
        "expRnet": 0.329,
        "pfNet": 1.51,
        "mfe_p25": 61.0,
        "mfe_p50": 202.0,
        "mfe_p75": 1148.0,
        "winnerMAE_p75": 185.5,
        "winnerMAE_p90": 3095.4000000000037,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -213.0,
        "revAfterSL_rate": 56.7,
        "ci90": {
          "expR": 0.381,
          "ci90": [
            0.201,
            0.581
          ],
          "p_mean_le_0": 0.0,
          "expRnet": 0.329,
          "ci90net": [
            0.147,
            0.531
          ],
          "p_net_le_0": 0.001,
          "n": 461,
          "days": 55,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 390,
        "wrTP1": 33.3,
        "nSL": 240,
        "nTO": 20,
        "expR": 0.369,
        "pf": 1.57,
        "expRnet": 0.317,
        "pfNet": 1.47,
        "mfe_p25": 67.0,
        "mfe_p50": 191.0,
        "mfe_p75": 1116.5,
        "winnerMAE_p75": 139.75,
        "winnerMAE_p90": 2654.9000000000005,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -191.5,
        "revAfterSL_rate": 54.6,
        "ci90": {
          "expR": 0.369,
          "ci90": [
            0.151,
            0.597
          ],
          "p_mean_le_0": 0.004,
          "expRnet": 0.317,
          "ci90net": [
            0.098,
            0.55
          ],
          "p_net_le_0": 0.009,
          "n": 371,
          "days": 54,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 254,
        "wrTP1": 30.3,
        "nSL": 161,
        "nTO": 16,
        "expR": 0.472,
        "pf": 1.7,
        "expRnet": 0.423,
        "pfNet": 1.6,
        "mfe_p25": 72.5,
        "mfe_p50": 208.0,
        "mfe_p75": 1072.5,
        "winnerMAE_p75": 139.0,
        "winnerMAE_p90": 3519.800000000003,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -193.0,
        "revAfterSL_rate": 46.0,
        "ci90": {
          "expR": 0.472,
          "ci90": [
            0.158,
            0.803
          ],
          "p_mean_le_0": 0.003,
          "expRnet": 0.423,
          "ci90net": [
            0.109,
            0.757
          ],
          "p_net_le_0": 0.009,
          "n": 239,
          "days": 53,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "2/RETEST/LONG": {
    "baseline": {
      "n": 10914,
      "wrTP1": 48.7,
      "nSL": 5091,
      "nTO": 505,
      "expR": 0.036,
      "pf": 1.08,
      "expRnet": -0.1,
      "pfNet": 0.82,
      "mfe_p25": 9.0,
      "mfe_p50": 21.0,
      "mfe_p75": 48.0,
      "winnerMAE_p75": 15.0,
      "winnerMAE_p90": 35.0,
      "loserMFEbeforeSL_p50": 4.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -17.0,
      "revAfterSL_rate": 40.1,
      "ci90": {
        "expR": 0.036,
        "ci90": [
          0.004,
          0.068
        ],
        "p_mean_le_0": 0.033,
        "expRnet": -0.1,
        "ci90net": [
          -0.132,
          -0.067
        ],
        "p_net_le_0": 1.0,
        "n": 10605,
        "days": 96,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 5070,
        "wrTP1": 32.4,
        "nSL": 3070,
        "nTO": 355,
        "expR": 0.033,
        "pf": 1.05,
        "expRnet": -0.114,
        "pfNet": 0.84,
        "mfe_p25": 13.0,
        "mfe_p50": 27.0,
        "mfe_p75": 62.0,
        "winnerMAE_p75": 14.0,
        "winnerMAE_p90": 33.0,
        "loserMFEbeforeSL_p50": 6.0,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -17.0,
        "revAfterSL_rate": 32.6,
        "ci90": {
          "expR": 0.033,
          "ci90": [
            -0.024,
            0.091
          ],
          "p_mean_le_0": 0.164,
          "expRnet": -0.114,
          "ci90net": [
            -0.17,
            -0.058
          ],
          "p_net_le_0": 1.0,
          "n": 4895,
          "days": 94,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 4142,
        "wrTP1": 29.1,
        "nSL": 2615,
        "nTO": 323,
        "expR": 0.025,
        "pf": 1.04,
        "expRnet": -0.123,
        "pfNet": 0.84,
        "mfe_p25": 13.0,
        "mfe_p50": 28.0,
        "mfe_p75": 65.0,
        "winnerMAE_p75": 13.0,
        "winnerMAE_p90": 30.0,
        "loserMFEbeforeSL_p50": 6.0,
        "bars_win_p50": 5.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -17.0,
        "revAfterSL_rate": 30.1,
        "ci90": {
          "expR": 0.025,
          "ci90": [
            -0.041,
            0.094
          ],
          "p_mean_le_0": 0.256,
          "expRnet": -0.123,
          "ci90net": [
            -0.19,
            -0.055
          ],
          "p_net_le_0": 1.0,
          "n": 3989,
          "days": 91,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 3752,
        "wrTP1": 27.9,
        "nSL": 2401,
        "nTO": 305,
        "expR": 0.031,
        "pf": 1.05,
        "expRnet": -0.118,
        "pfNet": 0.85,
        "mfe_p25": 13.0,
        "mfe_p50": 29.0,
        "mfe_p75": 66.0,
        "winnerMAE_p75": 13.0,
        "winnerMAE_p90": 31.0,
        "loserMFEbeforeSL_p50": 7.0,
        "bars_win_p50": 5.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -17.0,
        "revAfterSL_rate": 29.3,
        "ci90": {
          "expR": 0.031,
          "ci90": [
            -0.038,
            0.102
          ],
          "p_mean_le_0": 0.234,
          "expRnet": -0.118,
          "ci90net": [
            -0.186,
            -0.048
          ],
          "p_net_le_0": 0.996,
          "n": 3611,
          "days": 90,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 3123,
        "wrTP1": 25.2,
        "nSL": 2055,
        "nTO": 282,
        "expR": 0.027,
        "pf": 1.04,
        "expRnet": -0.124,
        "pfNet": 0.84,
        "mfe_p25": 13.0,
        "mfe_p50": 29.0,
        "mfe_p75": 68.0,
        "winnerMAE_p75": 12.0,
        "winnerMAE_p90": 32.0,
        "loserMFEbeforeSL_p50": 7.0,
        "bars_win_p50": 6.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -17.0,
        "revAfterSL_rate": 27.0,
        "ci90": {
          "expR": 0.027,
          "ci90": [
            -0.052,
            0.112
          ],
          "p_mean_le_0": 0.299,
          "expRnet": -0.124,
          "ci90net": [
            -0.203,
            -0.041
          ],
          "p_net_le_0": 0.993,
          "n": 2997,
          "days": 89,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 1957,
        "wrTP1": 20.0,
        "nSL": 1352,
        "nTO": 214,
        "expR": 0.034,
        "pf": 1.05,
        "expRnet": -0.117,
        "pfNet": 0.86,
        "mfe_p25": 13.0,
        "mfe_p50": 31.0,
        "mfe_p75": 73.0,
        "winnerMAE_p75": 12.0,
        "winnerMAE_p90": 31.0,
        "loserMFEbeforeSL_p50": 7.0,
        "bars_win_p50": 7.0,
        "bars_loss_p50": 4.0,
        "entryZoneTk_p50": -17.0,
        "revAfterSL_rate": 21.7,
        "ci90": {
          "expR": 0.034,
          "ci90": [
            -0.068,
            0.137
          ],
          "p_mean_le_0": 0.288,
          "expRnet": -0.117,
          "ci90net": [
            -0.218,
            -0.012
          ],
          "p_net_le_0": 0.965,
          "n": 1869,
          "days": 88,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "2/RETEST/SHORT": {
    "baseline": {
      "n": 8376,
      "wrTP1": 49.5,
      "nSL": 3871,
      "nTO": 360,
      "expR": 0.052,
      "pf": 1.11,
      "expRnet": -0.053,
      "pfNet": 0.9,
      "mfe_p25": 12.0,
      "mfe_p50": 27.0,
      "mfe_p75": 59.0,
      "winnerMAE_p75": 18.0,
      "winnerMAE_p90": 40.0,
      "loserMFEbeforeSL_p50": 5.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -21.0,
      "revAfterSL_rate": 41.5,
      "ci90": {
        "expR": 0.052,
        "ci90": [
          0.021,
          0.081
        ],
        "p_mean_le_0": 0.001,
        "expRnet": -0.053,
        "ci90net": [
          -0.083,
          -0.025
        ],
        "p_net_le_0": 0.998,
        "n": 8153,
        "days": 86,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 3921,
        "wrTP1": 33.0,
        "nSL": 2377,
        "nTO": 250,
        "expR": 0.036,
        "pf": 1.06,
        "expRnet": -0.073,
        "pfNet": 0.89,
        "mfe_p25": 17.0,
        "mfe_p50": 37.0,
        "mfe_p75": 79.0,
        "winnerMAE_p75": 19.0,
        "winnerMAE_p90": 40.0,
        "loserMFEbeforeSL_p50": 9.0,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -21.0,
        "revAfterSL_rate": 33.5,
        "ci90": {
          "expR": 0.036,
          "ci90": [
            -0.017,
            0.09
          ],
          "p_mean_le_0": 0.144,
          "expRnet": -0.073,
          "ci90net": [
            -0.126,
            -0.018
          ],
          "p_net_le_0": 0.984,
          "n": 3796,
          "days": 81,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 3192,
        "wrTP1": 29.4,
        "nSL": 2030,
        "nTO": 223,
        "expR": 0.022,
        "pf": 1.03,
        "expRnet": -0.087,
        "pfNet": 0.88,
        "mfe_p25": 18.0,
        "mfe_p50": 39.0,
        "mfe_p75": 83.0,
        "winnerMAE_p75": 19.0,
        "winnerMAE_p90": 39.0,
        "loserMFEbeforeSL_p50": 9.0,
        "bars_win_p50": 5.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -21.0,
        "revAfterSL_rate": 30.9,
        "ci90": {
          "expR": 0.022,
          "ci90": [
            -0.04,
            0.085
          ],
          "p_mean_le_0": 0.294,
          "expRnet": -0.087,
          "ci90net": [
            -0.149,
            -0.022
          ],
          "p_net_le_0": 0.985,
          "n": 3088,
          "days": 80,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 2880,
        "wrTP1": 27.9,
        "nSL": 1868,
        "nTO": 208,
        "expR": 0.016,
        "pf": 1.02,
        "expRnet": -0.092,
        "pfNet": 0.88,
        "mfe_p25": 19.0,
        "mfe_p50": 40.0,
        "mfe_p75": 84.0,
        "winnerMAE_p75": 19.0,
        "winnerMAE_p90": 37.0,
        "loserMFEbeforeSL_p50": 10.0,
        "bars_win_p50": 5.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -22.0,
        "revAfterSL_rate": 29.4,
        "ci90": {
          "expR": 0.016,
          "ci90": [
            -0.054,
            0.082
          ],
          "p_mean_le_0": 0.374,
          "expRnet": -0.092,
          "ci90net": [
            -0.162,
            -0.026
          ],
          "p_net_le_0": 0.988,
          "n": 2788,
          "days": 79,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 2386,
        "wrTP1": 25.6,
        "nSL": 1592,
        "nTO": 182,
        "expR": 0.018,
        "pf": 1.03,
        "expRnet": -0.089,
        "pfNet": 0.88,
        "mfe_p25": 20.0,
        "mfe_p50": 42.0,
        "mfe_p75": 90.0,
        "winnerMAE_p75": 19.0,
        "winnerMAE_p90": 38.89999999999998,
        "loserMFEbeforeSL_p50": 10.0,
        "bars_win_p50": 6.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -22.0,
        "revAfterSL_rate": 27.1,
        "ci90": {
          "expR": 0.018,
          "ci90": [
            -0.057,
            0.096
          ],
          "p_mean_le_0": 0.335,
          "expRnet": -0.089,
          "ci90net": [
            -0.166,
            -0.009
          ],
          "p_net_le_0": 0.968,
          "n": 2312,
          "days": 76,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 1543,
        "wrTP1": 20.3,
        "nSL": 1080,
        "nTO": 149,
        "expR": 0.014,
        "pf": 1.02,
        "expRnet": -0.095,
        "pfNet": 0.88,
        "mfe_p25": 21.0,
        "mfe_p50": 44.0,
        "mfe_p75": 101.0,
        "winnerMAE_p75": 18.0,
        "winnerMAE_p90": 37.0,
        "loserMFEbeforeSL_p50": 11.0,
        "bars_win_p50": 7.0,
        "bars_loss_p50": 4.0,
        "entryZoneTk_p50": -22.0,
        "revAfterSL_rate": 22.3,
        "ci90": {
          "expR": 0.014,
          "ci90": [
            -0.095,
            0.122
          ],
          "p_mean_le_0": 0.408,
          "expRnet": -0.095,
          "ci90net": [
            -0.207,
            0.012
          ],
          "p_net_le_0": 0.93,
          "n": 1491,
          "days": 75,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "240/RETEST/LONG": {
    "baseline": {
      "n": 63,
      "wrTP1": 41.3,
      "nSL": 22,
      "nTO": 15,
      "expR": 0.357,
      "pf": 1.78,
      "expRnet": 0.305,
      "pfNet": 1.63,
      "mfe_p25": 67.0,
      "mfe_p50": 161.5,
      "mfe_p75": 1085.75,
      "winnerMAE_p75": 460.75,
      "winnerMAE_p90": 2093.5,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -583.0,
      "revAfterSL_rate": 100.0,
      "ci90": {
        "expR": 0.357,
        "ci90": [
          0.068,
          0.653
        ],
        "p_mean_le_0": 0.021,
        "expRnet": 0.305,
        "ci90net": [
          0.015,
          0.599
        ],
        "p_net_le_0": 0.042,
        "n": 48,
        "days": 19,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 24,
        "wrTP1": 37.5,
        "nSL": 5,
        "nTO": 10,
        "expR": 1.219,
        "pf": 4.41,
        "expRnet": 1.165,
        "pfNet": 4.1,
        "mfe_p25": 73.75,
        "mfe_p50": 220.0,
        "mfe_p75": 2044.75,
        "winnerMAE_p75": 543.0,
        "winnerMAE_p90": 3077.000000000002,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -525.0,
        "revAfterSL_rate": 100.0,
        "ci90": {
          "expR": 1.219,
          "ci90": [
            0.258,
            2.019
          ],
          "p_mean_le_0": 0.016,
          "expRnet": 1.165,
          "ci90net": [
            0.212,
            1.958
          ],
          "p_net_le_0": 0.023,
          "n": 14,
          "days": 12,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "240/RETEST/SHORT": {
    "baseline": {
      "n": 20,
      "wrTP1": 45.0,
      "nSL": 7,
      "nTO": 4,
      "expR": 1.437,
      "pf": 4.28,
      "expRnet": 1.379,
      "pfNet": 3.99,
      "mfe_p25": 129.0,
      "mfe_p50": 194.5,
      "mfe_p75": 742.0,
      "winnerMAE_p75": 415.0,
      "winnerMAE_p90": 51649.200000000004,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -639.0,
      "revAfterSL_rate": 100.0,
      "ci90": {
        "expR": 1.437,
        "ci90": [
          0.364,
          2.444
        ],
        "p_mean_le_0": 0.015,
        "expRnet": 1.379,
        "ci90net": [
          0.312,
          2.377
        ],
        "p_net_le_0": 0.017,
        "n": 16,
        "days": 9,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {}
  },
  "29/RETEST/LONG": {
    "baseline": {
      "n": 1000,
      "wrTP1": 56.2,
      "nSL": 382,
      "nTO": 56,
      "expR": 0.254,
      "pf": 1.63,
      "expRnet": 0.217,
      "pfNet": 1.52,
      "mfe_p25": 48.0,
      "mfe_p50": 158.0,
      "mfe_p75": 1047.0,
      "winnerMAE_p75": 347.5,
      "winnerMAE_p90": 7238.000000000022,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -184.0,
      "revAfterSL_rate": 65.4,
      "ci90": {
        "expR": 0.254,
        "ci90": [
          0.172,
          0.334
        ],
        "p_mean_le_0": 0.0,
        "expRnet": 0.217,
        "ci90net": [
          0.135,
          0.296
        ],
        "p_net_le_0": 0.0,
        "n": 944,
        "days": 58,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 365,
        "wrTP1": 40.5,
        "nSL": 185,
        "nTO": 32,
        "expR": 0.394,
        "pf": 1.71,
        "expRnet": 0.348,
        "pfNet": 1.6,
        "mfe_p25": 68.0,
        "mfe_p50": 222.0,
        "mfe_p75": 1630.0,
        "winnerMAE_p75": 367.25,
        "winnerMAE_p90": 6428.300000000017,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -172.0,
        "revAfterSL_rate": 58.9,
        "ci90": {
          "expR": 0.394,
          "ci90": [
            0.217,
            0.561
          ],
          "p_mean_le_0": 0.0,
          "expRnet": 0.348,
          "ci90net": [
            0.172,
            0.516
          ],
          "p_net_le_0": 0.001,
          "n": 333,
          "days": 56,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 294,
        "wrTP1": 35.4,
        "nSL": 162,
        "nTO": 28,
        "expR": 0.338,
        "pf": 1.56,
        "expRnet": 0.292,
        "pfNet": 1.46,
        "mfe_p25": 68.25,
        "mfe_p50": 230.0,
        "mfe_p75": 1691.0,
        "winnerMAE_p75": 392.0,
        "winnerMAE_p90": 4972.000000000004,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -168.5,
        "revAfterSL_rate": 56.2,
        "ci90": {
          "expR": 0.338,
          "ci90": [
            0.136,
            0.522
          ],
          "p_mean_le_0": 0.002,
          "expRnet": 0.292,
          "ci90net": [
            0.094,
            0.475
          ],
          "p_net_le_0": 0.007,
          "n": 266,
          "days": 54,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 267,
        "wrTP1": 34.1,
        "nSL": 151,
        "nTO": 25,
        "expR": 0.34,
        "pf": 1.54,
        "expRnet": 0.294,
        "pfNet": 1.45,
        "mfe_p25": 69.25,
        "mfe_p50": 253.0,
        "mfe_p75": 1815.0,
        "winnerMAE_p75": 417.5,
        "winnerMAE_p90": 4104.0,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -172.0,
        "revAfterSL_rate": 54.3,
        "ci90": {
          "expR": 0.34,
          "ci90": [
            0.115,
            0.568
          ],
          "p_mean_le_0": 0.004,
          "expRnet": 0.294,
          "ci90net": [
            0.072,
            0.519
          ],
          "p_net_le_0": 0.013,
          "n": 242,
          "days": 53,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 237,
        "wrTP1": 32.5,
        "nSL": 138,
        "nTO": 22,
        "expR": 0.338,
        "pf": 1.53,
        "expRnet": 0.292,
        "pfNet": 1.44,
        "mfe_p25": 70.5,
        "mfe_p50": 249.0,
        "mfe_p75": 1778.0,
        "winnerMAE_p75": 360.0,
        "winnerMAE_p90": 4854.800000000011,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -172.0,
        "revAfterSL_rate": 54.3,
        "ci90": {
          "expR": 0.338,
          "ci90": [
            0.098,
            0.557
          ],
          "p_mean_le_0": 0.011,
          "expRnet": 0.292,
          "ci90net": [
            0.057,
            0.51
          ],
          "p_net_le_0": 0.017,
          "n": 215,
          "days": 52,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 153,
        "wrTP1": 28.1,
        "nSL": 98,
        "nTO": 12,
        "expR": 0.317,
        "pf": 1.46,
        "expRnet": 0.269,
        "pfNet": 1.37,
        "mfe_p25": 87.0,
        "mfe_p50": 296.0,
        "mfe_p75": 2986.0,
        "winnerMAE_p75": 395.0,
        "winnerMAE_p90": 5605.600000000008,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -182.0,
        "revAfterSL_rate": 61.2,
        "ci90": {
          "expR": 0.317,
          "ci90": [
            0.009,
            0.614
          ],
          "p_mean_le_0": 0.046,
          "expRnet": 0.269,
          "ci90net": [
            -0.036,
            0.566
          ],
          "p_net_le_0": 0.07,
          "n": 141,
          "days": 48,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "29/RETEST/SHORT": {
    "baseline": {
      "n": 929,
      "wrTP1": 51.6,
      "nSL": 396,
      "nTO": 54,
      "expR": 0.151,
      "pf": 1.33,
      "expRnet": 0.111,
      "pfNet": 1.23,
      "mfe_p25": 50.5,
      "mfe_p50": 186.0,
      "mfe_p75": 1755.0,
      "winnerMAE_p75": 409.5,
      "winnerMAE_p90": 6835.5999999999985,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -261.0,
      "revAfterSL_rate": 78.3,
      "ci90": {
        "expR": 0.151,
        "ci90": [
          0.09,
          0.214
        ],
        "p_mean_le_0": 0.0,
        "expRnet": 0.111,
        "ci90net": [
          0.049,
          0.175
        ],
        "p_net_le_0": 0.001,
        "n": 875,
        "days": 54,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 320,
        "wrTP1": 38.4,
        "nSL": 170,
        "nTO": 27,
        "expR": 0.32,
        "pf": 1.55,
        "expRnet": 0.27,
        "pfNet": 1.44,
        "mfe_p25": 69.0,
        "mfe_p50": 207.0,
        "mfe_p75": 1695.0,
        "winnerMAE_p75": 403.0,
        "winnerMAE_p90": 3280.2,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -197.5,
        "revAfterSL_rate": 69.4,
        "ci90": {
          "expR": 0.32,
          "ci90": [
            0.177,
            0.485
          ],
          "p_mean_le_0": 0.0,
          "expRnet": 0.27,
          "ci90net": [
            0.126,
            0.437
          ],
          "p_net_le_0": 0.001,
          "n": 293,
          "days": 52,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 259,
        "wrTP1": 35.1,
        "nSL": 149,
        "nTO": 19,
        "expR": 0.3,
        "pf": 1.48,
        "expRnet": 0.249,
        "pfNet": 1.38,
        "mfe_p25": 76.0,
        "mfe_p50": 212.0,
        "mfe_p75": 2687.0,
        "winnerMAE_p75": 336.0,
        "winnerMAE_p90": 3300.0,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -252.0,
        "revAfterSL_rate": 69.8,
        "ci90": {
          "expR": 0.3,
          "ci90": [
            0.144,
            0.492
          ],
          "p_mean_le_0": 0.001,
          "expRnet": 0.249,
          "ci90net": [
            0.091,
            0.443
          ],
          "p_net_le_0": 0.003,
          "n": 240,
          "days": 52,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 237,
        "wrTP1": 33.8,
        "nSL": 140,
        "nTO": 17,
        "expR": 0.29,
        "pf": 1.46,
        "expRnet": 0.239,
        "pfNet": 1.35,
        "mfe_p25": 89.5,
        "mfe_p50": 248.5,
        "mfe_p75": 2854.75,
        "winnerMAE_p75": 329.5,
        "winnerMAE_p90": 3210.900000000001,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -260.0,
        "revAfterSL_rate": 70.0,
        "ci90": {
          "expR": 0.29,
          "ci90": [
            0.109,
            0.506
          ],
          "p_mean_le_0": 0.003,
          "expRnet": 0.239,
          "ci90net": [
            0.056,
            0.458
          ],
          "p_net_le_0": 0.017,
          "n": 220,
          "days": 49,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 195,
        "wrTP1": 32.3,
        "nSL": 119,
        "nTO": 13,
        "expR": 0.317,
        "pf": 1.48,
        "expRnet": 0.267,
        "pfNet": 1.39,
        "mfe_p25": 93.75,
        "mfe_p50": 260.5,
        "mfe_p75": 2763.0,
        "winnerMAE_p75": 305.0,
        "winnerMAE_p90": 1180.2,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -281.0,
        "revAfterSL_rate": 67.2,
        "ci90": {
          "expR": 0.317,
          "ci90": [
            0.094,
            0.548
          ],
          "p_mean_le_0": 0.01,
          "expRnet": 0.267,
          "ci90net": [
            0.041,
            0.505
          ],
          "p_net_le_0": 0.021,
          "n": 182,
          "days": 46,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 133,
        "wrTP1": 29.3,
        "nSL": 84,
        "nTO": 10,
        "expR": 0.336,
        "pf": 1.49,
        "expRnet": 0.277,
        "pfNet": 1.38,
        "mfe_p25": 78.0,
        "mfe_p50": 237.0,
        "mfe_p75": 3877.5,
        "winnerMAE_p75": 305.0,
        "winnerMAE_p90": 1588.2000000000057,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -261.0,
        "revAfterSL_rate": 66.7,
        "ci90": {
          "expR": 0.336,
          "ci90": [
            0.088,
            0.679
          ],
          "p_mean_le_0": 0.014,
          "expRnet": 0.277,
          "ci90net": [
            0.026,
            0.623
          ],
          "p_net_le_0": 0.035,
          "n": 123,
          "days": 41,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "3/RETEST/LONG": {
    "baseline": {
      "n": 8307,
      "wrTP1": 52.2,
      "nSL": 3679,
      "nTO": 290,
      "expR": 0.095,
      "pf": 1.21,
      "expRnet": 0.004,
      "pfNet": 1.01,
      "mfe_p25": 14.0,
      "mfe_p50": 33.0,
      "mfe_p75": 108.0,
      "winnerMAE_p75": 31.0,
      "winnerMAE_p90": 152.0,
      "loserMFEbeforeSL_p50": 4.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 2.0,
      "entryZoneTk_p50": -32.0,
      "revAfterSL_rate": 47.2,
      "ci90": {
        "expR": 0.095,
        "ci90": [
          0.064,
          0.126
        ],
        "p_mean_le_0": 0.0,
        "expRnet": 0.004,
        "ci90net": [
          -0.027,
          0.035
        ],
        "p_net_le_0": 0.408,
        "n": 8101,
        "days": 56,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 3400,
        "wrTP1": 36.4,
        "nSL": 1976,
        "nTO": 187,
        "expR": 0.134,
        "pf": 1.22,
        "expRnet": 0.038,
        "pfNet": 1.06,
        "mfe_p25": 21.0,
        "mfe_p50": 47.0,
        "mfe_p75": 155.0,
        "winnerMAE_p75": 34.0,
        "winnerMAE_p90": 192.40000000000055,
        "loserMFEbeforeSL_p50": 8.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -31.0,
        "revAfterSL_rate": 40.8,
        "ci90": {
          "expR": 0.134,
          "ci90": [
            0.075,
            0.19
          ],
          "p_mean_le_0": 0.0,
          "expRnet": 0.038,
          "ci90net": [
            -0.021,
            0.095
          ],
          "p_net_le_0": 0.142,
          "n": 3296,
          "days": 56,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 2719,
        "wrTP1": 33.4,
        "nSL": 1645,
        "nTO": 166,
        "expR": 0.142,
        "pf": 1.23,
        "expRnet": 0.047,
        "pfNet": 1.07,
        "mfe_p25": 22.0,
        "mfe_p50": 52.0,
        "mfe_p75": 171.75,
        "winnerMAE_p75": 33.0,
        "winnerMAE_p90": 252.10000000000048,
        "loserMFEbeforeSL_p50": 8.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -31.0,
        "revAfterSL_rate": 38.2,
        "ci90": {
          "expR": 0.142,
          "ci90": [
            0.079,
            0.211
          ],
          "p_mean_le_0": 0.0,
          "expRnet": 0.047,
          "ci90net": [
            -0.016,
            0.116
          ],
          "p_net_le_0": 0.105,
          "n": 2634,
          "days": 54,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 2416,
        "wrTP1": 32.3,
        "nSL": 1480,
        "nTO": 155,
        "expR": 0.154,
        "pf": 1.24,
        "expRnet": 0.061,
        "pfNet": 1.09,
        "mfe_p25": 23.0,
        "mfe_p50": 55.0,
        "mfe_p75": 185.0,
        "winnerMAE_p75": 37.0,
        "winnerMAE_p90": 270.0,
        "loserMFEbeforeSL_p50": 9.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -32.0,
        "revAfterSL_rate": 36.8,
        "ci90": {
          "expR": 0.154,
          "ci90": [
            0.085,
            0.226
          ],
          "p_mean_le_0": 0.0,
          "expRnet": 0.061,
          "ci90net": [
            -0.008,
            0.133
          ],
          "p_net_le_0": 0.077,
          "n": 2340,
          "days": 54,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 1921,
        "wrTP1": 29.9,
        "nSL": 1212,
        "nTO": 135,
        "expR": 0.17,
        "pf": 1.26,
        "expRnet": 0.078,
        "pfNet": 1.11,
        "mfe_p25": 24.25,
        "mfe_p50": 57.0,
        "mfe_p75": 198.5,
        "winnerMAE_p75": 41.0,
        "winnerMAE_p90": 323.00000000000045,
        "loserMFEbeforeSL_p50": 9.0,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -32.0,
        "revAfterSL_rate": 33.9,
        "ci90": {
          "expR": 0.17,
          "ci90": [
            0.079,
            0.257
          ],
          "p_mean_le_0": 0.0,
          "expRnet": 0.078,
          "ci90net": [
            -0.012,
            0.168
          ],
          "p_net_le_0": 0.076,
          "n": 1858,
          "days": 53,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 1134,
        "wrTP1": 26.2,
        "nSL": 735,
        "nTO": 102,
        "expR": 0.248,
        "pf": 1.37,
        "expRnet": 0.161,
        "pfNet": 1.22,
        "mfe_p25": 28.0,
        "mfe_p50": 71.0,
        "mfe_p75": 286.75,
        "winnerMAE_p75": 50.0,
        "winnerMAE_p90": 463.2000000000025,
        "loserMFEbeforeSL_p50": 13.0,
        "bars_win_p50": 5.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -36.0,
        "revAfterSL_rate": 27.1,
        "ci90": {
          "expR": 0.248,
          "ci90": [
            0.125,
            0.375
          ],
          "p_mean_le_0": 0.001,
          "expRnet": 0.161,
          "ci90net": [
            0.039,
            0.289
          ],
          "p_net_le_0": 0.015,
          "n": 1094,
          "days": 52,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "3/RETEST/SHORT": {
    "baseline": {
      "n": 6381,
      "wrTP1": 52.8,
      "nSL": 2822,
      "nTO": 189,
      "expR": 0.11,
      "pf": 1.24,
      "expRnet": 0.02,
      "pfNet": 1.04,
      "mfe_p25": 14.0,
      "mfe_p50": 34.0,
      "mfe_p75": 105.0,
      "winnerMAE_p75": 34.0,
      "winnerMAE_p90": 180.29999999999973,
      "loserMFEbeforeSL_p50": 3.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 2.0,
      "entryZoneTk_p50": -35.0,
      "revAfterSL_rate": 49.4,
      "ci90": {
        "expR": 0.11,
        "ci90": [
          0.075,
          0.145
        ],
        "p_mean_le_0": 0.0,
        "expRnet": 0.02,
        "ci90net": [
          -0.016,
          0.055
        ],
        "p_net_le_0": 0.181,
        "n": 6248,
        "days": 54,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 2699,
        "wrTP1": 38.5,
        "nSL": 1526,
        "nTO": 135,
        "expR": 0.168,
        "pf": 1.29,
        "expRnet": 0.075,
        "pfNet": 1.12,
        "mfe_p25": 21.0,
        "mfe_p50": 49.0,
        "mfe_p75": 164.75,
        "winnerMAE_p75": 33.0,
        "winnerMAE_p90": 261.7000000000006,
        "loserMFEbeforeSL_p50": 7.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -35.0,
        "revAfterSL_rate": 40.6,
        "ci90": {
          "expR": 0.168,
          "ci90": [
            0.101,
            0.234
          ],
          "p_mean_le_0": 0.0,
          "expRnet": 0.075,
          "ci90net": [
            0.009,
            0.139
          ],
          "p_net_le_0": 0.034,
          "n": 2618,
          "days": 53,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 2128,
        "wrTP1": 34.6,
        "nSL": 1274,
        "nTO": 118,
        "expR": 0.158,
        "pf": 1.26,
        "expRnet": 0.067,
        "pfNet": 1.1,
        "mfe_p25": 23.0,
        "mfe_p50": 54.0,
        "mfe_p75": 197.0,
        "winnerMAE_p75": 43.25,
        "winnerMAE_p90": 564.0,
        "loserMFEbeforeSL_p50": 8.0,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -37.0,
        "revAfterSL_rate": 38.8,
        "ci90": {
          "expR": 0.158,
          "ci90": [
            0.079,
            0.238
          ],
          "p_mean_le_0": 0.001,
          "expRnet": 0.067,
          "ci90net": [
            -0.011,
            0.145
          ],
          "p_net_le_0": 0.083,
          "n": 2061,
          "days": 53,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 1909,
        "wrTP1": 32.7,
        "nSL": 1171,
        "nTO": 113,
        "expR": 0.15,
        "pf": 1.24,
        "expRnet": 0.058,
        "pfNet": 1.08,
        "mfe_p25": 23.5,
        "mfe_p50": 56.0,
        "mfe_p75": 210.5,
        "winnerMAE_p75": 43.0,
        "winnerMAE_p90": 643.4000000000029,
        "loserMFEbeforeSL_p50": 8.0,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -38.0,
        "revAfterSL_rate": 36.8,
        "ci90": {
          "expR": 0.15,
          "ci90": [
            0.063,
            0.236
          ],
          "p_mean_le_0": 0.003,
          "expRnet": 0.058,
          "ci90net": [
            -0.027,
            0.146
          ],
          "p_net_le_0": 0.139,
          "n": 1847,
          "days": 53,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 1542,
        "wrTP1": 30.1,
        "nSL": 976,
        "nTO": 102,
        "expR": 0.156,
        "pf": 1.24,
        "expRnet": 0.067,
        "pfNet": 1.09,
        "mfe_p25": 26.0,
        "mfe_p50": 60.0,
        "mfe_p75": 232.0,
        "winnerMAE_p75": 49.0,
        "winnerMAE_p90": 996.6999999999997,
        "loserMFEbeforeSL_p50": 9.0,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -39.0,
        "revAfterSL_rate": 34.8,
        "ci90": {
          "expR": 0.156,
          "ci90": [
            0.056,
            0.259
          ],
          "p_mean_le_0": 0.003,
          "expRnet": 0.067,
          "ci90net": [
            -0.033,
            0.167
          ],
          "p_net_le_0": 0.134,
          "n": 1489,
          "days": 53,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 905,
        "wrTP1": 24.0,
        "nSL": 618,
        "nTO": 70,
        "expR": 0.148,
        "pf": 1.21,
        "expRnet": 0.065,
        "pfNet": 1.08,
        "mfe_p25": 29.0,
        "mfe_p50": 72.5,
        "mfe_p75": 349.25,
        "winnerMAE_p75": 52.0,
        "winnerMAE_p90": 1181.8000000000006,
        "loserMFEbeforeSL_p50": 14.0,
        "bars_win_p50": 5.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -45.0,
        "revAfterSL_rate": 27.2,
        "ci90": {
          "expR": 0.148,
          "ci90": [
            -0.003,
            0.309
          ],
          "p_mean_le_0": 0.052,
          "expRnet": 0.065,
          "ci90net": [
            -0.086,
            0.222
          ],
          "p_net_le_0": 0.25,
          "n": 878,
          "days": 51,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "5/RETEST/LONG": {
    "baseline": {
      "n": 7563,
      "wrTP1": 52.9,
      "nSL": 3277,
      "nTO": 285,
      "expR": 0.115,
      "pf": 1.26,
      "expRnet": 0.052,
      "pfNet": 1.11,
      "mfe_p25": 23.0,
      "mfe_p50": 79.0,
      "mfe_p75": 604.0,
      "winnerMAE_p75": 136.0,
      "winnerMAE_p90": 2626.0,
      "loserMFEbeforeSL_p50": 3.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 2.0,
      "entryZoneTk_p50": -83.0,
      "revAfterSL_rate": 51.6,
      "ci90": {
        "expR": 0.115,
        "ci90": [
          0.086,
          0.145
        ],
        "p_mean_le_0": 0.0,
        "expRnet": 0.052,
        "ci90net": [
          0.021,
          0.082
        ],
        "p_net_le_0": 0.002,
        "n": 7339,
        "days": 107,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 3152,
        "wrTP1": 36.1,
        "nSL": 1831,
        "nTO": 184,
        "expR": 0.149,
        "pf": 1.25,
        "expRnet": 0.074,
        "pfNet": 1.11,
        "mfe_p25": 30.0,
        "mfe_p50": 97.0,
        "mfe_p75": 684.75,
        "winnerMAE_p75": 101.0,
        "winnerMAE_p90": 1981.7999999999995,
        "loserMFEbeforeSL_p50": 6.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -63.0,
        "revAfterSL_rate": 44.8,
        "ci90": {
          "expR": 0.149,
          "ci90": [
            0.089,
            0.208
          ],
          "p_mean_le_0": 0.0,
          "expRnet": 0.074,
          "ci90net": [
            0.012,
            0.132
          ],
          "p_net_le_0": 0.025,
          "n": 3026,
          "days": 104,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 2535,
        "wrTP1": 33.3,
        "nSL": 1523,
        "nTO": 169,
        "expR": 0.16,
        "pf": 1.25,
        "expRnet": 0.082,
        "pfNet": 1.12,
        "mfe_p25": 30.0,
        "mfe_p50": 97.0,
        "mfe_p75": 685.0,
        "winnerMAE_p75": 94.0,
        "winnerMAE_p90": 1790.2000000000025,
        "loserMFEbeforeSL_p50": 7.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -57.0,
        "revAfterSL_rate": 41.8,
        "ci90": {
          "expR": 0.16,
          "ci90": [
            0.091,
            0.229
          ],
          "p_mean_le_0": 0.0,
          "expRnet": 0.082,
          "ci90net": [
            0.014,
            0.15
          ],
          "p_net_le_0": 0.025,
          "n": 2424,
          "days": 104,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 2314,
        "wrTP1": 31.9,
        "nSL": 1416,
        "nTO": 160,
        "expR": 0.162,
        "pf": 1.25,
        "expRnet": 0.084,
        "pfNet": 1.12,
        "mfe_p25": 30.0,
        "mfe_p50": 98.5,
        "mfe_p75": 704.25,
        "winnerMAE_p75": 98.75,
        "winnerMAE_p90": 2020.8000000000052,
        "loserMFEbeforeSL_p50": 7.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -58.0,
        "revAfterSL_rate": 40.3,
        "ci90": {
          "expR": 0.162,
          "ci90": [
            0.089,
            0.236
          ],
          "p_mean_le_0": 0.001,
          "expRnet": 0.084,
          "ci90net": [
            0.011,
            0.159
          ],
          "p_net_le_0": 0.032,
          "n": 2212,
          "days": 104,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 1903,
        "wrTP1": 30.1,
        "nSL": 1192,
        "nTO": 138,
        "expR": 0.174,
        "pf": 1.27,
        "expRnet": 0.095,
        "pfNet": 1.13,
        "mfe_p25": 30.0,
        "mfe_p50": 97.5,
        "mfe_p75": 690.5,
        "winnerMAE_p75": 90.0,
        "winnerMAE_p90": 1545.0000000000036,
        "loserMFEbeforeSL_p50": 7.5,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -55.0,
        "revAfterSL_rate": 38.3,
        "ci90": {
          "expR": 0.174,
          "ci90": [
            0.087,
            0.257
          ],
          "p_mean_le_0": 0.001,
          "expRnet": 0.095,
          "ci90net": [
            0.008,
            0.177
          ],
          "p_net_le_0": 0.04,
          "n": 1822,
          "days": 104,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 1206,
        "wrTP1": 23.4,
        "nSL": 816,
        "nTO": 108,
        "expR": 0.127,
        "pf": 1.18,
        "expRnet": 0.044,
        "pfNet": 1.06,
        "mfe_p25": 32.0,
        "mfe_p50": 99.0,
        "mfe_p75": 680.5,
        "winnerMAE_p75": 86.5,
        "winnerMAE_p90": 1394.8000000000002,
        "loserMFEbeforeSL_p50": 11.0,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -51.0,
        "revAfterSL_rate": 32.2,
        "ci90": {
          "expR": 0.127,
          "ci90": [
            0.014,
            0.238
          ],
          "p_mean_le_0": 0.032,
          "expRnet": 0.044,
          "ci90net": [
            -0.071,
            0.156
          ],
          "p_net_le_0": 0.252,
          "n": 1150,
          "days": 101,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "5/RETEST/SHORT": {
    "baseline": {
      "n": 5775,
      "wrTP1": 53.2,
      "nSL": 2499,
      "nTO": 206,
      "expR": 0.105,
      "pf": 1.24,
      "expRnet": 0.051,
      "pfNet": 1.11,
      "mfe_p25": 26.0,
      "mfe_p50": 87.0,
      "mfe_p75": 653.5,
      "winnerMAE_p75": 147.75,
      "winnerMAE_p90": 2967.5999999999995,
      "loserMFEbeforeSL_p50": 3.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 2.0,
      "entryZoneTk_p50": -88.0,
      "revAfterSL_rate": 51.6,
      "ci90": {
        "expR": 0.105,
        "ci90": [
          0.07,
          0.14
        ],
        "p_mean_le_0": 0.0,
        "expRnet": 0.051,
        "ci90net": [
          0.014,
          0.086
        ],
        "p_net_le_0": 0.013,
        "n": 5600,
        "days": 105,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 2429,
        "wrTP1": 35.4,
        "nSL": 1438,
        "nTO": 131,
        "expR": 0.119,
        "pf": 1.19,
        "expRnet": 0.055,
        "pfNet": 1.08,
        "mfe_p25": 34.0,
        "mfe_p50": 108.5,
        "mfe_p75": 793.25,
        "winnerMAE_p75": 134.5,
        "winnerMAE_p90": 2684.000000000001,
        "loserMFEbeforeSL_p50": 7.5,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -77.0,
        "revAfterSL_rate": 44.2,
        "ci90": {
          "expR": 0.119,
          "ci90": [
            0.048,
            0.201
          ],
          "p_mean_le_0": 0.004,
          "expRnet": 0.055,
          "ci90net": [
            -0.017,
            0.138
          ],
          "p_net_le_0": 0.107,
          "n": 2328,
          "days": 100,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 1991,
        "wrTP1": 32.2,
        "nSL": 1236,
        "nTO": 113,
        "expR": 0.113,
        "pf": 1.17,
        "expRnet": 0.048,
        "pfNet": 1.07,
        "mfe_p25": 34.0,
        "mfe_p50": 107.0,
        "mfe_p75": 774.5,
        "winnerMAE_p75": 125.0,
        "winnerMAE_p90": 2590.5999999999976,
        "loserMFEbeforeSL_p50": 8.5,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -72.0,
        "revAfterSL_rate": 41.6,
        "ci90": {
          "expR": 0.113,
          "ci90": [
            0.024,
            0.216
          ],
          "p_mean_le_0": 0.015,
          "expRnet": 0.048,
          "ci90net": [
            -0.043,
            0.15
          ],
          "p_net_le_0": 0.193,
          "n": 1907,
          "days": 99,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 1819,
        "wrTP1": 30.6,
        "nSL": 1156,
        "nTO": 106,
        "expR": 0.097,
        "pf": 1.15,
        "expRnet": 0.031,
        "pfNet": 1.04,
        "mfe_p25": 35.0,
        "mfe_p50": 111.0,
        "mfe_p75": 773.25,
        "winnerMAE_p75": 124.0,
        "winnerMAE_p90": 2509.800000000005,
        "loserMFEbeforeSL_p50": 8.5,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -72.0,
        "revAfterSL_rate": 41.2,
        "ci90": {
          "expR": 0.097,
          "ci90": [
            0.005,
            0.192
          ],
          "p_mean_le_0": 0.037,
          "expRnet": 0.031,
          "ci90net": [
            -0.061,
            0.127
          ],
          "p_net_le_0": 0.304,
          "n": 1742,
          "days": 99,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 1478,
        "wrTP1": 27.9,
        "nSL": 965,
        "nTO": 101,
        "expR": 0.093,
        "pf": 1.14,
        "expRnet": 0.024,
        "pfNet": 1.03,
        "mfe_p25": 36.0,
        "mfe_p50": 104.0,
        "mfe_p75": 631.5,
        "winnerMAE_p75": 81.5,
        "winnerMAE_p90": 2027.0000000000045,
        "loserMFEbeforeSL_p50": 10.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -64.0,
        "revAfterSL_rate": 38.0,
        "ci90": {
          "expR": 0.093,
          "ci90": [
            -0.011,
            0.207
          ],
          "p_mean_le_0": 0.074,
          "expRnet": 0.024,
          "ci90net": [
            -0.083,
            0.138
          ],
          "p_net_le_0": 0.373,
          "n": 1406,
          "days": 97,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 940,
        "wrTP1": 21.5,
        "nSL": 659,
        "nTO": 79,
        "expR": 0.055,
        "pf": 1.07,
        "expRnet": -0.015,
        "pfNet": 0.98,
        "mfe_p25": 38.0,
        "mfe_p50": 101.0,
        "mfe_p75": 613.0,
        "winnerMAE_p75": 73.0,
        "winnerMAE_p90": 1521.1000000000008,
        "loserMFEbeforeSL_p50": 13.0,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -63.0,
        "revAfterSL_rate": 34.3,
        "ci90": {
          "expR": 0.055,
          "ci90": [
            -0.084,
            0.2
          ],
          "p_mean_le_0": 0.278,
          "expRnet": -0.015,
          "ci90net": [
            -0.156,
            0.132
          ],
          "p_net_le_0": 0.575,
          "n": 889,
          "days": 97,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "60/RETEST/LONG": {
    "baseline": {
      "n": 145,
      "wrTP1": 55.2,
      "nSL": 56,
      "nTO": 9,
      "expR": 0.241,
      "pf": 1.59,
      "expRnet": 0.216,
      "pfNet": 1.51,
      "mfe_p25": 70.0,
      "mfe_p50": 386.0,
      "mfe_p75": 3793.0,
      "winnerMAE_p75": 1087.25,
      "winnerMAE_p90": 13018.000000000002,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -557.0,
      "revAfterSL_rate": 85.7,
      "ci90": {
        "expR": 0.241,
        "ci90": [
          0.029,
          0.467
        ],
        "p_mean_le_0": 0.032,
        "expRnet": 0.216,
        "ci90net": [
          0.002,
          0.44
        ],
        "p_net_le_0": 0.048,
        "n": 136,
        "days": 24,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 55,
        "wrTP1": 41.8,
        "nSL": 27,
        "nTO": 5,
        "expR": 0.437,
        "pf": 1.81,
        "expRnet": 0.411,
        "pfNet": 1.74,
        "mfe_p25": 148.25,
        "mfe_p50": 744.5,
        "mfe_p75": 3530.25,
        "winnerMAE_p75": 544.0,
        "winnerMAE_p90": 2202.8000000000006,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -626.0,
        "revAfterSL_rate": 77.8,
        "ci90": {
          "expR": 0.437,
          "ci90": [
            -0.001,
            0.96
          ],
          "p_mean_le_0": 0.051,
          "expRnet": 0.411,
          "ci90net": [
            -0.032,
            0.932
          ],
          "p_net_le_0": 0.068,
          "n": 50,
          "days": 21,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 40,
        "wrTP1": 40.0,
        "nSL": 22,
        "nTO": 2,
        "expR": 0.452,
        "pf": 1.78,
        "expRnet": 0.426,
        "pfNet": 1.71,
        "mfe_p25": 250.0,
        "mfe_p50": 1301.5,
        "mfe_p75": 4972.25,
        "winnerMAE_p75": 646.0,
        "winnerMAE_p90": 7820.5,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -1312.5,
        "revAfterSL_rate": 81.8,
        "ci90": {
          "expR": 0.452,
          "ci90": [
            -0.05,
            1.075
          ],
          "p_mean_le_0": 0.076,
          "expRnet": 0.426,
          "ci90net": [
            -0.077,
            1.054
          ],
          "p_net_le_0": 0.095,
          "n": 38,
          "days": 19,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 37,
        "wrTP1": 37.8,
        "nSL": 21,
        "nTO": 2,
        "expR": 0.447,
        "pf": 1.75,
        "expRnet": 0.42,
        "pfNet": 1.68,
        "mfe_p25": 228.5,
        "mfe_p50": 1257.0,
        "mfe_p75": 3631.5,
        "winnerMAE_p75": 565.25,
        "winnerMAE_p90": 1922.8000000000018,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -1255.0,
        "revAfterSL_rate": 81.0,
        "ci90": {
          "expR": 0.447,
          "ci90": [
            -0.083,
            1.126
          ],
          "p_mean_le_0": 0.085,
          "expRnet": 0.42,
          "ci90net": [
            -0.113,
            1.098
          ],
          "p_net_le_0": 0.105,
          "n": 35,
          "days": 18,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 33,
        "wrTP1": 39.4,
        "nSL": 19,
        "nTO": 1,
        "expR": 0.509,
        "pf": 1.86,
        "expRnet": 0.481,
        "pfNet": 1.78,
        "mfe_p25": 200.0,
        "mfe_p50": 1434.5,
        "mfe_p75": 4138.75,
        "winnerMAE_p75": 470.0,
        "winnerMAE_p90": 2084.200000000001,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -1370.0,
        "revAfterSL_rate": 78.9,
        "ci90": {
          "expR": 0.509,
          "ci90": [
            -0.052,
            1.228
          ],
          "p_mean_le_0": 0.069,
          "expRnet": 0.481,
          "ci90net": [
            -0.088,
            1.212
          ],
          "p_net_le_0": 0.081,
          "n": 32,
          "days": 17,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 21,
        "wrTP1": 28.6,
        "nSL": 14,
        "nTO": 1,
        "expR": 0.347,
        "pf": 1.49,
        "expRnet": 0.31,
        "pfNet": 1.43,
        "mfe_p25": 154.75,
        "mfe_p50": 1098.5,
        "mfe_p75": 3142.0,
        "winnerMAE_p75": 379.75,
        "winnerMAE_p90": 467.5,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -195.0,
        "revAfterSL_rate": 71.4,
        "ci90": {
          "expR": 0.347,
          "ci90": [
            -0.365,
            1.336
          ],
          "p_mean_le_0": 0.23,
          "expRnet": 0.31,
          "ci90net": [
            -0.409,
            1.297
          ],
          "p_net_le_0": 0.251,
          "n": 20,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "60/RETEST/SHORT": {
    "baseline": {
      "n": 105,
      "wrTP1": 38.1,
      "nSL": 57,
      "nTO": 8,
      "expR": -0.1,
      "pf": 0.83,
      "expRnet": -0.126,
      "pfNet": 0.79,
      "mfe_p25": 102.0,
      "mfe_p50": 452.0,
      "mfe_p75": 2627.0,
      "winnerMAE_p75": 529.75,
      "winnerMAE_p90": 14875.700000000008,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -673.0,
      "revAfterSL_rate": 91.2,
      "ci90": {
        "expR": -0.1,
        "ci90": [
          -0.284,
          0.099
        ],
        "p_mean_le_0": 0.803,
        "expRnet": -0.126,
        "ci90net": [
          -0.309,
          0.072
        ],
        "p_net_le_0": 0.847,
        "n": 97,
        "days": 20,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 43,
        "wrTP1": 16.3,
        "nSL": 30,
        "nTO": 6,
        "expR": -0.324,
        "pf": 0.6,
        "expRnet": -0.343,
        "pfNet": 0.59,
        "mfe_p25": 215.0,
        "mfe_p50": 928.0,
        "mfe_p75": 15246.0,
        "winnerMAE_p75": 659.0,
        "winnerMAE_p90": 4694.000000000004,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -869.0,
        "revAfterSL_rate": 86.7,
        "ci90": {
          "expR": -0.324,
          "ci90": [
            -0.674,
            0.129
          ],
          "p_mean_le_0": 0.894,
          "expRnet": -0.343,
          "ci90net": [
            -0.693,
            0.113
          ],
          "p_net_le_0": 0.904,
          "n": 37,
          "days": 15,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 34,
        "wrTP1": 14.7,
        "nSL": 24,
        "nTO": 5,
        "expR": -0.44,
        "pf": 0.47,
        "expRnet": -0.454,
        "pfNet": 0.46,
        "mfe_p25": 271.0,
        "mfe_p50": 1152.0,
        "mfe_p75": 20446.0,
        "winnerMAE_p75": 798.0,
        "winnerMAE_p90": 6642.000000000001,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -1044.0,
        "revAfterSL_rate": 83.3,
        "ci90": {
          "expR": -0.44,
          "ci90": [
            -0.811,
            0.047
          ],
          "p_mean_le_0": 0.935,
          "expRnet": -0.454,
          "ci90net": [
            -0.824,
            0.036
          ],
          "p_net_le_0": 0.938,
          "n": 29,
          "days": 14,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 30,
        "wrTP1": 13.3,
        "nSL": 22,
        "nTO": 4,
        "expR": -0.461,
        "pf": 0.46,
        "expRnet": -0.477,
        "pfNet": 0.45,
        "mfe_p25": 286.0,
        "mfe_p50": 1081.0,
        "mfe_p75": 19568.0,
        "winnerMAE_p75": 3024.5,
        "winnerMAE_p90": 7532.600000000002,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -1044.0,
        "revAfterSL_rate": 81.8,
        "ci90": {
          "expR": -0.461,
          "ci90": [
            -0.829,
            0.001
          ],
          "p_mean_le_0": 0.949,
          "expRnet": -0.477,
          "ci90net": [
            -0.839,
            -0.012
          ],
          "p_net_le_0": 0.955,
          "n": 26,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 27,
        "wrTP1": 14.8,
        "nSL": 20,
        "nTO": 3,
        "expR": -0.416,
        "pf": 0.5,
        "expRnet": -0.433,
        "pfNet": 0.49,
        "mfe_p25": 237.0,
        "mfe_p50": 969.0,
        "mfe_p75": 17812.0,
        "winnerMAE_p75": 3024.5,
        "winnerMAE_p90": 7532.600000000002,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -763.0,
        "revAfterSL_rate": 80.0,
        "ci90": {
          "expR": -0.416,
          "ci90": [
            -0.803,
            0.069
          ],
          "p_mean_le_0": 0.925,
          "expRnet": -0.433,
          "ci90net": [
            -0.821,
            0.054
          ],
          "p_net_le_0": 0.93,
          "n": 24,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  }
}
```

## Contrafactual RR minimo · fuera de muestra (mismo split que walk_forward)
```json
{
  "testWeeks": [
    "2026-W51",
    "2026-W52"
  ],
  "10/RETEST/LONG": {
    "baseline": {
      "n": 382,
      "wrTP1": 54.7,
      "nSL": 149,
      "nTO": 24,
      "expR": 0.183,
      "pf": 1.44,
      "expRnet": 0.13,
      "pfNet": 1.3,
      "mfe_p25": 33.0,
      "mfe_p50": 114.0,
      "mfe_p75": 855.5,
      "winnerMAE_p75": 195.0,
      "winnerMAE_p90": 7754.600000000006,
      "loserMFEbeforeSL_p50": 1.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 2.0,
      "entryZoneTk_p50": -84.0,
      "revAfterSL_rate": 57.7,
      "ci90": {
        "expR": 0.183,
        "ci90": [
          0.067,
          0.311
        ],
        "p_mean_le_0": 0.003,
        "expRnet": 0.13,
        "ci90net": [
          0.014,
          0.265
        ],
        "p_net_le_0": 0.028,
        "n": 359,
        "days": 14,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 125,
        "wrTP1": 30.4,
        "nSL": 74,
        "nTO": 13,
        "expR": 0.218,
        "pf": 1.33,
        "expRnet": 0.162,
        "pfNet": 1.23,
        "mfe_p25": 51.0,
        "mfe_p50": 211.0,
        "mfe_p75": 3250.0,
        "winnerMAE_p75": 394.0,
        "winnerMAE_p90": 2821.800000000014,
        "loserMFEbeforeSL_p50": 14.5,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -55.0,
        "revAfterSL_rate": 40.5,
        "ci90": {
          "expR": 0.218,
          "ci90": [
            -0.078,
            0.51
          ],
          "p_mean_le_0": 0.123,
          "expRnet": 0.162,
          "ci90net": [
            -0.136,
            0.46
          ],
          "p_net_le_0": 0.204,
          "n": 113,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 110,
        "wrTP1": 30.0,
        "nSL": 66,
        "nTO": 11,
        "expR": 0.251,
        "pf": 1.38,
        "expRnet": 0.195,
        "pfNet": 1.28,
        "mfe_p25": 53.5,
        "mfe_p50": 199.0,
        "mfe_p75": 3407.25,
        "winnerMAE_p75": 395.0,
        "winnerMAE_p90": 4464.800000000003,
        "loserMFEbeforeSL_p50": 4.5,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -55.5,
        "revAfterSL_rate": 39.4,
        "ci90": {
          "expR": 0.251,
          "ci90": [
            -0.098,
            0.591
          ],
          "p_mean_le_0": 0.129,
          "expRnet": 0.195,
          "ci90net": [
            -0.157,
            0.539
          ],
          "p_net_le_0": 0.2,
          "n": 100,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 98,
        "wrTP1": 29.6,
        "nSL": 58,
        "nTO": 11,
        "expR": 0.309,
        "pf": 1.47,
        "expRnet": 0.258,
        "pfNet": 1.37,
        "mfe_p25": 67.5,
        "mfe_p50": 218.0,
        "mfe_p75": 3930.75,
        "winnerMAE_p75": 460.0,
        "winnerMAE_p90": 5634.399999999999,
        "loserMFEbeforeSL_p50": 14.5,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -69.0,
        "revAfterSL_rate": 36.2,
        "ci90": {
          "expR": 0.309,
          "ci90": [
            -0.114,
            0.726
          ],
          "p_mean_le_0": 0.126,
          "expRnet": 0.258,
          "ci90net": [
            -0.166,
            0.677
          ],
          "p_net_le_0": 0.179,
          "n": 88,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 68,
        "wrTP1": 23.5,
        "nSL": 45,
        "nTO": 7,
        "expR": 0.259,
        "pf": 1.36,
        "expRnet": 0.204,
        "pfNet": 1.27,
        "mfe_p25": 71.75,
        "mfe_p50": 204.0,
        "mfe_p75": 3226.25,
        "winnerMAE_p75": 287.5,
        "winnerMAE_p90": 2821.5,
        "loserMFEbeforeSL_p50": 6.0,
        "bars_win_p50": 4.5,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -64.0,
        "revAfterSL_rate": 33.3,
        "ci90": {
          "expR": 0.259,
          "ci90": [
            -0.395,
            0.959
          ],
          "p_mean_le_0": 0.281,
          "expRnet": 0.204,
          "ci90net": [
            -0.458,
            0.91
          ],
          "p_net_le_0": 0.338,
          "n": 62,
          "days": 12,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "10/RETEST/SHORT": {
    "baseline": {
      "n": 280,
      "wrTP1": 52.9,
      "nSL": 125,
      "nTO": 7,
      "expR": 0.165,
      "pf": 1.36,
      "expRnet": 0.125,
      "pfNet": 1.26,
      "mfe_p25": 42.0,
      "mfe_p50": 144.0,
      "mfe_p75": 1303.25,
      "winnerMAE_p75": 292.0,
      "winnerMAE_p90": 5718.100000000008,
      "loserMFEbeforeSL_p50": 7.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 2.0,
      "entryZoneTk_p50": -80.5,
      "revAfterSL_rate": 60.8,
      "ci90": {
        "expR": 0.165,
        "ci90": [
          0.005,
          0.303
        ],
        "p_mean_le_0": 0.045,
        "expRnet": 0.125,
        "ci90net": [
          -0.031,
          0.257
        ],
        "p_net_le_0": 0.092,
        "n": 274,
        "days": 11,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 112,
        "wrTP1": 33.9,
        "nSL": 70,
        "nTO": 4,
        "expR": 0.28,
        "pf": 1.44,
        "expRnet": 0.237,
        "pfNet": 1.35,
        "mfe_p25": 82.0,
        "mfe_p50": 191.0,
        "mfe_p75": 2210.0,
        "winnerMAE_p75": 266.25,
        "winnerMAE_p90": 6295.2000000000135,
        "loserMFEbeforeSL_p50": 19.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -78.5,
        "revAfterSL_rate": 57.1,
        "ci90": {
          "expR": 0.28,
          "ci90": [
            -0.045,
            0.518
          ],
          "p_mean_le_0": 0.079,
          "expRnet": 0.237,
          "ci90net": [
            -0.079,
            0.465
          ],
          "p_net_le_0": 0.105,
          "n": 109,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 104,
        "wrTP1": 31.7,
        "nSL": 67,
        "nTO": 4,
        "expR": 0.271,
        "pf": 1.41,
        "expRnet": 0.228,
        "pfNet": 1.33,
        "mfe_p25": 82.0,
        "mfe_p50": 197.0,
        "mfe_p75": 2210.0,
        "winnerMAE_p75": 288.0,
        "winnerMAE_p90": 4561.400000000003,
        "loserMFEbeforeSL_p50": 20.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -78.5,
        "revAfterSL_rate": 58.2,
        "ci90": {
          "expR": 0.271,
          "ci90": [
            -0.076,
            0.526
          ],
          "p_mean_le_0": 0.092,
          "expRnet": 0.228,
          "ci90net": [
            -0.104,
            0.468
          ],
          "p_net_le_0": 0.123,
          "n": 101,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 93,
        "wrTP1": 29.0,
        "nSL": 62,
        "nTO": 4,
        "expR": 0.26,
        "pf": 1.38,
        "expRnet": 0.215,
        "pfNet": 1.3,
        "mfe_p25": 81.25,
        "mfe_p50": 194.0,
        "mfe_p75": 2035.0,
        "winnerMAE_p75": 244.5,
        "winnerMAE_p90": 2902.200000000009,
        "loserMFEbeforeSL_p50": 24.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.5,
        "entryZoneTk_p50": -75.0,
        "revAfterSL_rate": 54.8,
        "ci90": {
          "expR": 0.26,
          "ci90": [
            -0.179,
            0.59
          ],
          "p_mean_le_0": 0.15,
          "expRnet": 0.215,
          "ci90net": [
            -0.209,
            0.535
          ],
          "p_net_le_0": 0.186,
          "n": 90,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 64,
        "wrTP1": 26.6,
        "nSL": 44,
        "nTO": 3,
        "expR": 0.373,
        "pf": 1.53,
        "expRnet": 0.335,
        "pfNet": 1.46,
        "mfe_p25": 127.5,
        "mfe_p50": 357.0,
        "mfe_p75": 11230.5,
        "winnerMAE_p75": 442.0,
        "winnerMAE_p90": 2902.2000000000016,
        "loserMFEbeforeSL_p50": 51.5,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -132.0,
        "revAfterSL_rate": 50.0,
        "ci90": {
          "expR": 0.373,
          "ci90": [
            -0.142,
            0.773
          ],
          "p_mean_le_0": 0.094,
          "expRnet": 0.335,
          "ci90net": [
            -0.163,
            0.718
          ],
          "p_net_le_0": 0.107,
          "n": 62,
          "days": 10,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "15/RETEST/LONG": {
    "baseline": {
      "n": 256,
      "wrTP1": 52.7,
      "nSL": 112,
      "nTO": 9,
      "expR": 0.072,
      "pf": 1.16,
      "expRnet": 0.019,
      "pfNet": 1.04,
      "mfe_p25": 31.0,
      "mfe_p50": 117.0,
      "mfe_p75": 883.5,
      "winnerMAE_p75": 161.5,
      "winnerMAE_p90": 3391.200000000002,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -114.5,
      "revAfterSL_rate": 57.1,
      "ci90": {
        "expR": 0.072,
        "ci90": [
          -0.043,
          0.174
        ],
        "p_mean_le_0": 0.146,
        "expRnet": 0.019,
        "ci90net": [
          -0.095,
          0.122
        ],
        "p_net_le_0": 0.393,
        "n": 247,
        "days": 13,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 92,
        "wrTP1": 33.7,
        "nSL": 56,
        "nTO": 5,
        "expR": 0.095,
        "pf": 1.15,
        "expRnet": 0.037,
        "pfNet": 1.05,
        "mfe_p25": 47.5,
        "mfe_p50": 171.0,
        "mfe_p75": 1214.0,
        "winnerMAE_p75": 460.5,
        "winnerMAE_p90": 1836.0,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -103.5,
        "revAfterSL_rate": 41.1,
        "ci90": {
          "expR": 0.095,
          "ci90": [
            -0.098,
            0.249
          ],
          "p_mean_le_0": 0.211,
          "expRnet": 0.037,
          "ci90net": [
            -0.152,
            0.19
          ],
          "p_net_le_0": 0.374,
          "n": 87,
          "days": 12,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 81,
        "wrTP1": 32.1,
        "nSL": 51,
        "nTO": 4,
        "expR": 0.091,
        "pf": 1.14,
        "expRnet": 0.033,
        "pfNet": 1.05,
        "mfe_p25": 46.0,
        "mfe_p50": 171.0,
        "mfe_p75": 1056.0,
        "winnerMAE_p75": 462.75,
        "winnerMAE_p90": 3646.0,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -115.0,
        "revAfterSL_rate": 39.2,
        "ci90": {
          "expR": 0.091,
          "ci90": [
            -0.145,
            0.268
          ],
          "p_mean_le_0": 0.262,
          "expRnet": 0.033,
          "ci90net": [
            -0.203,
            0.209
          ],
          "p_net_le_0": 0.413,
          "n": 77,
          "days": 12,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 65,
        "wrTP1": 30.8,
        "nSL": 42,
        "nTO": 3,
        "expR": 0.113,
        "pf": 1.17,
        "expRnet": 0.056,
        "pfNet": 1.08,
        "mfe_p25": 57.25,
        "mfe_p50": 182.5,
        "mfe_p75": 1055.25,
        "winnerMAE_p75": 546.25,
        "winnerMAE_p90": 2198.000000000005,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -89.0,
        "revAfterSL_rate": 35.7,
        "ci90": {
          "expR": 0.113,
          "ci90": [
            -0.156,
            0.317
          ],
          "p_mean_le_0": 0.232,
          "expRnet": 0.056,
          "ci90net": [
            -0.214,
            0.256
          ],
          "p_net_le_0": 0.345,
          "n": 62,
          "days": 12,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 45,
        "wrTP1": 20.0,
        "nSL": 34,
        "nTO": 2,
        "expR": -0.129,
        "pf": 0.84,
        "expRnet": -0.196,
        "pfNet": 0.77,
        "mfe_p25": 47.5,
        "mfe_p50": 156.0,
        "mfe_p75": 614.5,
        "winnerMAE_p75": 790.0,
        "winnerMAE_p90": 2906.6000000000013,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -71.0,
        "revAfterSL_rate": 41.2,
        "ci90": {
          "expR": -0.129,
          "ci90": [
            -0.414,
            0.129
          ],
          "p_mean_le_0": 0.792,
          "expRnet": -0.196,
          "ci90net": [
            -0.478,
            0.052
          ],
          "p_net_le_0": 0.908,
          "n": 43,
          "days": 12,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "15/RETEST/SHORT": {
    "baseline": {
      "n": 168,
      "wrTP1": 48.8,
      "nSL": 74,
      "nTO": 12,
      "expR": 0.321,
      "pf": 1.68,
      "expRnet": 0.274,
      "pfNet": 1.55,
      "mfe_p25": 31.75,
      "mfe_p50": 176.0,
      "mfe_p75": 1591.5,
      "winnerMAE_p75": 272.0,
      "winnerMAE_p90": 7776.400000000016,
      "loserMFEbeforeSL_p50": 5.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 2.0,
      "entryZoneTk_p50": -100.5,
      "revAfterSL_rate": 66.2,
      "ci90": {
        "expR": 0.321,
        "ci90": [
          0.079,
          0.538
        ],
        "p_mean_le_0": 0.016,
        "expRnet": 0.274,
        "ci90net": [
          0.036,
          0.498
        ],
        "p_net_le_0": 0.03,
        "n": 156,
        "days": 11,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 72,
        "wrTP1": 37.5,
        "nSL": 37,
        "nTO": 8,
        "expR": 0.753,
        "pf": 2.3,
        "expRnet": 0.713,
        "pfNet": 2.19,
        "mfe_p25": 120.75,
        "mfe_p50": 273.0,
        "mfe_p75": 2255.0,
        "winnerMAE_p75": 236.5,
        "winnerMAE_p90": 2933.2000000000016,
        "loserMFEbeforeSL_p50": 24.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -117.0,
        "revAfterSL_rate": 56.8,
        "ci90": {
          "expR": 0.753,
          "ci90": [
            0.245,
            1.233
          ],
          "p_mean_le_0": 0.007,
          "expRnet": 0.713,
          "ci90net": [
            0.217,
            1.181
          ],
          "p_net_le_0": 0.009,
          "n": 64,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 66,
        "wrTP1": 39.4,
        "nSL": 33,
        "nTO": 7,
        "expR": 0.863,
        "pf": 2.54,
        "expRnet": 0.822,
        "pfNet": 2.42,
        "mfe_p25": 118.5,
        "mfe_p50": 258.0,
        "mfe_p75": 3968.0,
        "winnerMAE_p75": 256.75,
        "winnerMAE_p90": 2998.5,
        "loserMFEbeforeSL_p50": 24.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -117.0,
        "revAfterSL_rate": 57.6,
        "ci90": {
          "expR": 0.863,
          "ci90": [
            0.292,
            1.388
          ],
          "p_mean_le_0": 0.004,
          "expRnet": 0.822,
          "ci90net": [
            0.265,
            1.34
          ],
          "p_net_le_0": 0.005,
          "n": 59,
          "days": 10,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 58,
        "wrTP1": 36.2,
        "nSL": 31,
        "nTO": 6,
        "expR": 0.873,
        "pf": 2.46,
        "expRnet": 0.831,
        "pfNet": 2.35,
        "mfe_p25": 125.25,
        "mfe_p50": 235.0,
        "mfe_p75": 6575.25,
        "winnerMAE_p75": 288.0,
        "winnerMAE_p90": 3325.0,
        "loserMFEbeforeSL_p50": 24.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -117.0,
        "revAfterSL_rate": 54.8,
        "ci90": {
          "expR": 0.873,
          "ci90": [
            0.268,
            1.419
          ],
          "p_mean_le_0": 0.006,
          "expRnet": 0.831,
          "ci90net": [
            0.241,
            1.372
          ],
          "p_net_le_0": 0.008,
          "n": 52,
          "days": 10,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 47,
        "wrTP1": 34.0,
        "nSL": 25,
        "nTO": 6,
        "expR": 1.007,
        "pf": 2.65,
        "expRnet": 0.962,
        "pfNet": 2.52,
        "mfe_p25": 126.0,
        "mfe_p50": 258.0,
        "mfe_p75": 5827.0,
        "winnerMAE_p75": 1463.0,
        "winnerMAE_p90": 3612.0,
        "loserMFEbeforeSL_p50": 24.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -129.0,
        "revAfterSL_rate": 52.0,
        "ci90": {
          "expR": 1.007,
          "ci90": [
            0.251,
            1.743
          ],
          "p_mean_le_0": 0.015,
          "expRnet": 0.962,
          "ci90net": [
            0.224,
            1.691
          ],
          "p_net_le_0": 0.015,
          "n": 41,
          "days": 10,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "2/RETEST/LONG": {
    "baseline": {
      "n": 698,
      "wrTP1": 50.9,
      "nSL": 307,
      "nTO": 36,
      "expR": 0.127,
      "pf": 1.28,
      "expRnet": 0.011,
      "pfNet": 1.02,
      "mfe_p25": 12.0,
      "mfe_p50": 29.5,
      "mfe_p75": 91.75,
      "winnerMAE_p75": 32.0,
      "winnerMAE_p90": 73.60000000000002,
      "loserMFEbeforeSL_p50": 5.0,
      "bars_win_p50": 3.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -20.0,
      "revAfterSL_rate": 45.6,
      "ci90": {
        "expR": 0.127,
        "ci90": [
          -0.016,
          0.259
        ],
        "p_mean_le_0": 0.072,
        "expRnet": 0.011,
        "ci90net": [
          -0.137,
          0.152
        ],
        "p_net_le_0": 0.462,
        "n": 674,
        "days": 10,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 269,
        "wrTP1": 33.8,
        "nSL": 157,
        "nTO": 21,
        "expR": 0.192,
        "pf": 1.32,
        "expRnet": 0.065,
        "pfNet": 1.09,
        "mfe_p25": 16.0,
        "mfe_p50": 41.0,
        "mfe_p75": 139.25,
        "winnerMAE_p75": 27.5,
        "winnerMAE_p90": 64.0,
        "loserMFEbeforeSL_p50": 8.0,
        "bars_win_p50": 6.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -16.0,
        "revAfterSL_rate": 35.7,
        "ci90": {
          "expR": 0.192,
          "ci90": [
            -0.077,
            0.459
          ],
          "p_mean_le_0": 0.12,
          "expRnet": 0.065,
          "ci90net": [
            -0.211,
            0.339
          ],
          "p_net_le_0": 0.348,
          "n": 258,
          "days": 9,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 243,
        "wrTP1": 32.9,
        "nSL": 143,
        "nTO": 20,
        "expR": 0.212,
        "pf": 1.34,
        "expRnet": 0.083,
        "pfNet": 1.12,
        "mfe_p25": 16.0,
        "mfe_p50": 41.0,
        "mfe_p75": 142.25,
        "winnerMAE_p75": 27.5,
        "winnerMAE_p90": 64.0,
        "loserMFEbeforeSL_p50": 8.0,
        "bars_win_p50": 6.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -16.0,
        "revAfterSL_rate": 35.0,
        "ci90": {
          "expR": 0.212,
          "ci90": [
            -0.078,
            0.524
          ],
          "p_mean_le_0": 0.118,
          "expRnet": 0.083,
          "ci90net": [
            -0.217,
            0.401
          ],
          "p_net_le_0": 0.331,
          "n": 232,
          "days": 9,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 215,
        "wrTP1": 30.7,
        "nSL": 131,
        "nTO": 18,
        "expR": 0.196,
        "pf": 1.31,
        "expRnet": 0.067,
        "pfNet": 1.09,
        "mfe_p25": 16.0,
        "mfe_p50": 40.0,
        "mfe_p75": 148.0,
        "winnerMAE_p75": 25.75,
        "winnerMAE_p90": 56.0,
        "loserMFEbeforeSL_p50": 8.0,
        "bars_win_p50": 6.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -16.0,
        "revAfterSL_rate": 34.4,
        "ci90": {
          "expR": 0.196,
          "ci90": [
            -0.12,
            0.549
          ],
          "p_mean_le_0": 0.166,
          "expRnet": 0.067,
          "ci90net": [
            -0.256,
            0.425
          ],
          "p_net_le_0": 0.37,
          "n": 205,
          "days": 9,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 140,
        "wrTP1": 26.4,
        "nSL": 92,
        "nTO": 11,
        "expR": 0.191,
        "pf": 1.28,
        "expRnet": 0.066,
        "pfNet": 1.08,
        "mfe_p25": 16.0,
        "mfe_p50": 42.0,
        "mfe_p75": 158.0,
        "winnerMAE_p75": 22.0,
        "winnerMAE_p90": 51.399999999999984,
        "loserMFEbeforeSL_p50": 9.0,
        "bars_win_p50": 8.0,
        "bars_loss_p50": 3.5,
        "entryZoneTk_p50": -19.5,
        "revAfterSL_rate": 28.3,
        "ci90": {
          "expR": 0.191,
          "ci90": [
            -0.241,
            0.744
          ],
          "p_mean_le_0": 0.26,
          "expRnet": 0.066,
          "ci90net": [
            -0.387,
            0.629
          ],
          "p_net_le_0": 0.408,
          "n": 135,
          "days": 9,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "2/RETEST/SHORT": {
    "baseline": {
      "n": 218,
      "wrTP1": 48.2,
      "nSL": 107,
      "nTO": 6,
      "expR": 0.107,
      "pf": 1.21,
      "expRnet": 0.025,
      "pfNet": 1.05,
      "mfe_p25": 16.0,
      "mfe_p50": 44.0,
      "mfe_p75": 130.0,
      "winnerMAE_p75": 27.0,
      "winnerMAE_p90": 82.60000000000005,
      "loserMFEbeforeSL_p50": 9.0,
      "bars_win_p50": 3.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -27.0,
      "revAfterSL_rate": 37.4,
      "ci90": {
        "expR": 0.107,
        "ci90": [
          -0.074,
          0.251
        ],
        "p_mean_le_0": 0.177,
        "expRnet": 0.025,
        "ci90net": [
          -0.14,
          0.144
        ],
        "p_net_le_0": 0.427,
        "n": 214,
        "days": 6,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 107,
        "wrTP1": 34.6,
        "nSL": 64,
        "nTO": 6,
        "expR": 0.152,
        "pf": 1.24,
        "expRnet": 0.058,
        "pfNet": 1.08,
        "mfe_p25": 23.0,
        "mfe_p50": 55.0,
        "mfe_p75": 191.5,
        "winnerMAE_p75": 26.0,
        "winnerMAE_p90": 89.39999999999998,
        "loserMFEbeforeSL_p50": 10.5,
        "bars_win_p50": 5.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -20.0,
        "revAfterSL_rate": 32.8,
        "ci90": {
          "expR": 0.152,
          "ci90": [
            -0.252,
            0.478
          ],
          "p_mean_le_0": 0.253,
          "expRnet": 0.058,
          "ci90net": [
            -0.312,
            0.349
          ],
          "p_net_le_0": 0.37,
          "n": 103,
          "days": 5,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 93,
        "wrTP1": 35.5,
        "nSL": 54,
        "nTO": 6,
        "expR": 0.211,
        "pf": 1.34,
        "expRnet": 0.125,
        "pfNet": 1.19,
        "mfe_p25": 30.0,
        "mfe_p50": 63.0,
        "mfe_p75": 210.0,
        "winnerMAE_p75": 27.0,
        "winnerMAE_p90": 93.80000000000001,
        "loserMFEbeforeSL_p50": 12.5,
        "bars_win_p50": 7.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -23.0,
        "revAfterSL_rate": 31.5,
        "ci90": {
          "expR": 0.211,
          "ci90": [
            -0.19,
            0.482
          ],
          "p_mean_le_0": 0.167,
          "expRnet": 0.125,
          "ci90net": [
            -0.248,
            0.383
          ],
          "p_net_le_0": 0.244,
          "n": 89,
          "days": 5,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 74,
        "wrTP1": 32.4,
        "nSL": 44,
        "nTO": 6,
        "expR": 0.228,
        "pf": 1.36,
        "expRnet": 0.143,
        "pfNet": 1.21,
        "mfe_p25": 36.0,
        "mfe_p50": 66.5,
        "mfe_p75": 222.0,
        "winnerMAE_p75": 33.75,
        "winnerMAE_p90": 92.69999999999999,
        "loserMFEbeforeSL_p50": 10.5,
        "bars_win_p50": 7.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -22.0,
        "revAfterSL_rate": 31.8,
        "ci90": {
          "expR": 0.228,
          "ci90": [
            -0.207,
            0.58
          ],
          "p_mean_le_0": 0.192,
          "expRnet": 0.143,
          "ci90net": [
            -0.293,
            0.513
          ],
          "p_net_le_0": 0.334,
          "n": 70,
          "days": 5,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 53,
        "wrTP1": 26.4,
        "nSL": 33,
        "nTO": 6,
        "expR": 0.198,
        "pf": 1.29,
        "expRnet": 0.106,
        "pfNet": 1.14,
        "mfe_p25": 36.0,
        "mfe_p50": 69.0,
        "mfe_p75": 273.0,
        "winnerMAE_p75": 47.25,
        "winnerMAE_p90": 92.70000000000002,
        "loserMFEbeforeSL_p50": 10.0,
        "bars_win_p50": 7.5,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -20.0,
        "revAfterSL_rate": 33.3,
        "ci90": {
          "expR": 0.198,
          "ci90": [
            -0.486,
            0.729
          ],
          "p_mean_le_0": 0.293,
          "expRnet": 0.106,
          "ci90net": [
            -0.594,
            0.632
          ],
          "p_net_le_0": 0.381,
          "n": 49,
          "days": 5,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "240/RETEST/LONG": {
    "baseline": {
      "n": 25,
      "wrTP1": 36.0,
      "nSL": 9,
      "nTO": 7,
      "expR": 0.274,
      "pf": 1.55,
      "expRnet": 0.229,
      "pfNet": 1.44,
      "mfe_p25": 79.0,
      "mfe_p50": 322.5,
      "mfe_p75": 2536.75,
      "winnerMAE_p75": 543.0,
      "winnerMAE_p90": 1235.2000000000003,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -340.0,
      "revAfterSL_rate": 100.0,
      "ci90": {
        "expR": 0.274,
        "ci90": [
          -0.217,
          0.839
        ],
        "p_mean_le_0": 0.21,
        "expRnet": 0.229,
        "ci90net": [
          -0.258,
          0.786
        ],
        "p_net_le_0": 0.243,
        "n": 18,
        "days": 9,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {}
  },
  "29/RETEST/LONG": {
    "baseline": {
      "n": 156,
      "wrTP1": 59.6,
      "nSL": 49,
      "nTO": 14,
      "expR": 0.358,
      "pf": 2.04,
      "expRnet": 0.318,
      "pfNet": 1.88,
      "mfe_p25": 35.25,
      "mfe_p50": 124.0,
      "mfe_p75": 1247.5,
      "winnerMAE_p75": 322.0,
      "winnerMAE_p90": 2517.6,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -149.5,
      "revAfterSL_rate": 63.3,
      "ci90": {
        "expR": 0.358,
        "ci90": [
          0.19,
          0.534
        ],
        "p_mean_le_0": 0.0,
        "expRnet": 0.318,
        "ci90net": [
          0.148,
          0.497
        ],
        "p_net_le_0": 0.0,
        "n": 142,
        "days": 13,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 40,
        "wrTP1": 35.0,
        "nSL": 20,
        "nTO": 6,
        "expR": 0.529,
        "pf": 1.9,
        "expRnet": 0.489,
        "pfNet": 1.8,
        "mfe_p25": 131.0,
        "mfe_p50": 1008.0,
        "mfe_p75": 9422.25,
        "winnerMAE_p75": 677.75,
        "winnerMAE_p90": 3273.900000000003,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -399.0,
        "revAfterSL_rate": 50.0,
        "ci90": {
          "expR": 0.529,
          "ci90": [
            -0.101,
            1.119
          ],
          "p_mean_le_0": 0.083,
          "expRnet": 0.489,
          "ci90net": [
            -0.139,
            1.084
          ],
          "p_net_le_0": 0.102,
          "n": 34,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 38,
        "wrTP1": 36.8,
        "nSL": 19,
        "nTO": 5,
        "expR": 0.575,
        "pf": 2.0,
        "expRnet": 0.534,
        "pfNet": 1.89,
        "mfe_p25": 140.0,
        "mfe_p50": 1253.0,
        "mfe_p75": 10342.0,
        "winnerMAE_p75": 677.75,
        "winnerMAE_p90": 3273.900000000003,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -399.0,
        "revAfterSL_rate": 52.6,
        "ci90": {
          "expR": 0.575,
          "ci90": [
            -0.092,
            1.209
          ],
          "p_mean_le_0": 0.073,
          "expRnet": 0.534,
          "ci90net": [
            -0.13,
            1.171
          ],
          "p_net_le_0": 0.092,
          "n": 33,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 36,
        "wrTP1": 36.1,
        "nSL": 18,
        "nTO": 5,
        "expR": 0.602,
        "pf": 2.04,
        "expRnet": 0.559,
        "pfNet": 1.92,
        "mfe_p25": 134.0,
        "mfe_p50": 763.0,
        "mfe_p75": 12005.0,
        "winnerMAE_p75": 500.0,
        "winnerMAE_p90": 3550.600000000002,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -349.5,
        "revAfterSL_rate": 55.6,
        "ci90": {
          "expR": 0.602,
          "ci90": [
            -0.052,
            1.248
          ],
          "p_mean_le_0": 0.064,
          "expRnet": 0.559,
          "ci90net": [
            -0.098,
            1.2
          ],
          "p_net_le_0": 0.081,
          "n": 31,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 27,
        "wrTP1": 37.0,
        "nSL": 14,
        "nTO": 3,
        "expR": 0.746,
        "pf": 2.28,
        "expRnet": 0.704,
        "pfNet": 2.15,
        "mfe_p25": 154.0,
        "mfe_p50": 1295.5,
        "mfe_p75": 18167.25,
        "winnerMAE_p75": 1127.75,
        "winnerMAE_p90": 4474.199999999999,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.5,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -1432.0,
        "revAfterSL_rate": 57.1,
        "ci90": {
          "expR": 0.746,
          "ci90": [
            -0.111,
            1.549
          ],
          "p_mean_le_0": 0.078,
          "expRnet": 0.704,
          "ci90net": [
            -0.153,
            1.505
          ],
          "p_net_le_0": 0.096,
          "n": 24,
          "days": 12,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "29/RETEST/SHORT": {
    "baseline": {
      "n": 86,
      "wrTP1": 48.8,
      "nSL": 33,
      "nTO": 11,
      "expR": 0.089,
      "pf": 1.2,
      "expRnet": 0.052,
      "pfNet": 1.11,
      "mfe_p25": 50.0,
      "mfe_p50": 180.0,
      "mfe_p75": 3406.5,
      "winnerMAE_p75": 341.25,
      "winnerMAE_p90": 12355.199999999992,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -129.0,
      "revAfterSL_rate": 66.7,
      "ci90": {
        "expR": 0.089,
        "ci90": [
          -0.08,
          0.288
        ],
        "p_mean_le_0": 0.195,
        "expRnet": 0.052,
        "ci90net": [
          -0.113,
          0.25
        ],
        "p_net_le_0": 0.307,
        "n": 75,
        "days": 11,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 32,
        "wrTP1": 28.1,
        "nSL": 15,
        "nTO": 8,
        "expR": 0.209,
        "pf": 1.33,
        "expRnet": 0.169,
        "pfNet": 1.26,
        "mfe_p25": 95.0,
        "mfe_p50": 190.5,
        "mfe_p75": 1518.5,
        "winnerMAE_p75": 156.0,
        "winnerMAE_p90": 324.20000000000005,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -112.5,
        "revAfterSL_rate": 60.0,
        "ci90": {
          "expR": 0.209,
          "ci90": [
            -0.192,
            0.743
          ],
          "p_mean_le_0": 0.203,
          "expRnet": 0.169,
          "ci90net": [
            -0.235,
            0.711
          ],
          "p_net_le_0": 0.264,
          "n": 24,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 29,
        "wrTP1": 27.6,
        "nSL": 14,
        "nTO": 7,
        "expR": 0.215,
        "pf": 1.34,
        "expRnet": 0.181,
        "pfNet": 1.27,
        "mfe_p25": 142.0,
        "mfe_p50": 192.5,
        "mfe_p75": 1577.5,
        "winnerMAE_p75": 196.5,
        "winnerMAE_p90": 327.29999999999995,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -103.0,
        "revAfterSL_rate": 57.1,
        "ci90": {
          "expR": 0.215,
          "ci90": [
            -0.224,
            0.765
          ],
          "p_mean_le_0": 0.208,
          "expRnet": 0.181,
          "ci90net": [
            -0.261,
            0.737
          ],
          "p_net_le_0": 0.252,
          "n": 22,
          "days": 10,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 22,
        "wrTP1": 22.7,
        "nSL": 12,
        "nTO": 5,
        "expR": 0.108,
        "pf": 1.15,
        "expRnet": 0.072,
        "pfNet": 1.1,
        "mfe_p25": 151.0,
        "mfe_p50": 283.0,
        "mfe_p75": 1607.0,
        "winnerMAE_p75": 318.0,
        "winnerMAE_p90": 336.6,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -115.0,
        "revAfterSL_rate": 50.0,
        "ci90": {
          "expR": 0.108,
          "ci90": [
            -0.464,
            0.77
          ],
          "p_mean_le_0": 0.394,
          "expRnet": 0.072,
          "ci90net": [
            -0.507,
            0.748
          ],
          "p_net_le_0": 0.432,
          "n": 17,
          "days": 9,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "3/RETEST/LONG": {
    "baseline": {
      "n": 1863,
      "wrTP1": 50.2,
      "nSL": 823,
      "nTO": 104,
      "expR": 0.087,
      "pf": 1.19,
      "expRnet": 0.006,
      "pfNet": 1.01,
      "mfe_p25": 16.0,
      "mfe_p50": 59.0,
      "mfe_p75": 430.25,
      "winnerMAE_p75": 112.25,
      "winnerMAE_p90": 2223.5,
      "loserMFEbeforeSL_p50": 5.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 2.0,
      "entryZoneTk_p50": -40.0,
      "revAfterSL_rate": 43.9,
      "ci90": {
        "expR": 0.087,
        "ci90": [
          0.024,
          0.151
        ],
        "p_mean_le_0": 0.011,
        "expRnet": 0.006,
        "ci90net": [
          -0.06,
          0.074
        ],
        "p_net_le_0": 0.439,
        "n": 1778,
        "days": 14,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 671,
        "wrTP1": 28.6,
        "nSL": 422,
        "nTO": 57,
        "expR": 0.068,
        "pf": 1.1,
        "expRnet": -0.011,
        "pfNet": 0.98,
        "mfe_p25": 25.0,
        "mfe_p50": 98.5,
        "mfe_p75": 773.25,
        "winnerMAE_p75": 162.75,
        "winnerMAE_p90": 2989.100000000001,
        "loserMFEbeforeSL_p50": 12.0,
        "bars_win_p50": 5.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -43.0,
        "revAfterSL_rate": 34.4,
        "ci90": {
          "expR": 0.068,
          "ci90": [
            -0.04,
            0.182
          ],
          "p_mean_le_0": 0.151,
          "expRnet": -0.011,
          "ci90net": [
            -0.119,
            0.106
          ],
          "p_net_le_0": 0.565,
          "n": 632,
          "days": 14,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 624,
        "wrTP1": 28.7,
        "nSL": 391,
        "nTO": 54,
        "expR": 0.094,
        "pf": 1.14,
        "expRnet": 0.018,
        "pfNet": 1.02,
        "mfe_p25": 26.0,
        "mfe_p50": 112.0,
        "mfe_p75": 1066.25,
        "winnerMAE_p75": 158.0,
        "winnerMAE_p90": 2919.8000000000015,
        "loserMFEbeforeSL_p50": 14.0,
        "bars_win_p50": 5.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -44.5,
        "revAfterSL_rate": 33.2,
        "ci90": {
          "expR": 0.094,
          "ci90": [
            -0.017,
            0.211
          ],
          "p_mean_le_0": 0.08,
          "expRnet": 0.018,
          "ci90net": [
            -0.094,
            0.136
          ],
          "p_net_le_0": 0.398,
          "n": 588,
          "days": 14,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 529,
        "wrTP1": 26.7,
        "nSL": 339,
        "nTO": 49,
        "expR": 0.097,
        "pf": 1.14,
        "expRnet": 0.019,
        "pfNet": 1.03,
        "mfe_p25": 26.0,
        "mfe_p50": 114.0,
        "mfe_p75": 1137.0,
        "winnerMAE_p75": 258.0,
        "winnerMAE_p90": 2900.0,
        "loserMFEbeforeSL_p50": 12.0,
        "bars_win_p50": 6.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -43.0,
        "revAfterSL_rate": 31.9,
        "ci90": {
          "expR": 0.097,
          "ci90": [
            -0.037,
            0.247
          ],
          "p_mean_le_0": 0.12,
          "expRnet": 0.019,
          "ci90net": [
            -0.114,
            0.173
          ],
          "p_net_le_0": 0.406,
          "n": 497,
          "days": 14,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 361,
        "wrTP1": 22.2,
        "nSL": 245,
        "nTO": 36,
        "expR": 0.084,
        "pf": 1.12,
        "expRnet": 0.008,
        "pfNet": 1.01,
        "mfe_p25": 26.5,
        "mfe_p50": 125.0,
        "mfe_p75": 1342.0,
        "winnerMAE_p75": 225.0,
        "winnerMAE_p90": 2909.900000000001,
        "loserMFEbeforeSL_p50": 16.0,
        "bars_win_p50": 7.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -51.0,
        "revAfterSL_rate": 25.7,
        "ci90": {
          "expR": 0.084,
          "ci90": [
            -0.105,
            0.299
          ],
          "p_mean_le_0": 0.248,
          "expRnet": 0.008,
          "ci90net": [
            -0.183,
            0.227
          ],
          "p_net_le_0": 0.492,
          "n": 339,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "3/RETEST/SHORT": {
    "baseline": {
      "n": 978,
      "wrTP1": 51.7,
      "nSL": 441,
      "nTO": 31,
      "expR": 0.164,
      "pf": 1.36,
      "expRnet": 0.101,
      "pfNet": 1.21,
      "mfe_p25": 23.0,
      "mfe_p50": 85.0,
      "mfe_p75": 1310.0,
      "winnerMAE_p75": 256.5,
      "winnerMAE_p90": 3519.0,
      "loserMFEbeforeSL_p50": 8.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 2.0,
      "entryZoneTk_p50": -52.0,
      "revAfterSL_rate": 45.6,
      "ci90": {
        "expR": 0.164,
        "ci90": [
          0.072,
          0.242
        ],
        "p_mean_le_0": 0.004,
        "expRnet": 0.101,
        "ci90net": [
          0.01,
          0.18
        ],
        "p_net_le_0": 0.035,
        "n": 960,
        "days": 12,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 395,
        "wrTP1": 33.7,
        "nSL": 238,
        "nTO": 24,
        "expR": 0.317,
        "pf": 1.51,
        "expRnet": 0.251,
        "pfNet": 1.38,
        "mfe_p25": 43.0,
        "mfe_p50": 137.0,
        "mfe_p75": 1615.0,
        "winnerMAE_p75": 209.0,
        "winnerMAE_p90": 4237.4,
        "loserMFEbeforeSL_p50": 20.5,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -65.0,
        "revAfterSL_rate": 37.4,
        "ci90": {
          "expR": 0.317,
          "ci90": [
            0.116,
            0.506
          ],
          "p_mean_le_0": 0.004,
          "expRnet": 0.251,
          "ci90net": [
            0.056,
            0.435
          ],
          "p_net_le_0": 0.012,
          "n": 383,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 360,
        "wrTP1": 32.2,
        "nSL": 221,
        "nTO": 23,
        "expR": 0.329,
        "pf": 1.52,
        "expRnet": 0.264,
        "pfNet": 1.39,
        "mfe_p25": 44.0,
        "mfe_p50": 137.0,
        "mfe_p75": 1568.0,
        "winnerMAE_p75": 167.0,
        "winnerMAE_p90": 3133.0,
        "loserMFEbeforeSL_p50": 25.0,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -64.0,
        "revAfterSL_rate": 36.2,
        "ci90": {
          "expR": 0.329,
          "ci90": [
            0.111,
            0.532
          ],
          "p_mean_le_0": 0.005,
          "expRnet": 0.264,
          "ci90net": [
            0.05,
            0.465
          ],
          "p_net_le_0": 0.018,
          "n": 349,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 315,
        "wrTP1": 31.1,
        "nSL": 196,
        "nTO": 21,
        "expR": 0.376,
        "pf": 1.58,
        "expRnet": 0.31,
        "pfNet": 1.45,
        "mfe_p25": 47.0,
        "mfe_p50": 137.0,
        "mfe_p75": 1527.0,
        "winnerMAE_p75": 259.25,
        "winnerMAE_p90": 3765.6999999999966,
        "loserMFEbeforeSL_p50": 26.0,
        "bars_win_p50": 5.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -65.0,
        "revAfterSL_rate": 35.7,
        "ci90": {
          "expR": 0.376,
          "ci90": [
            0.143,
            0.595
          ],
          "p_mean_le_0": 0.003,
          "expRnet": 0.31,
          "ci90net": [
            0.085,
            0.524
          ],
          "p_net_le_0": 0.007,
          "n": 305,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 215,
        "wrTP1": 26.0,
        "nSL": 143,
        "nTO": 16,
        "expR": 0.445,
        "pf": 1.65,
        "expRnet": 0.382,
        "pfNet": 1.53,
        "mfe_p25": 64.0,
        "mfe_p50": 179.0,
        "mfe_p75": 1603.0,
        "winnerMAE_p75": 144.5,
        "winnerMAE_p90": 3133.0,
        "loserMFEbeforeSL_p50": 35.0,
        "bars_win_p50": 10.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -66.0,
        "revAfterSL_rate": 30.8,
        "ci90": {
          "expR": 0.445,
          "ci90": [
            0.162,
            0.728
          ],
          "p_mean_le_0": 0.004,
          "expRnet": 0.382,
          "ci90net": [
            0.105,
            0.652
          ],
          "p_net_le_0": 0.011,
          "n": 209,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "5/RETEST/LONG": {
    "baseline": {
      "n": 954,
      "wrTP1": 52.4,
      "nSL": 397,
      "nTO": 57,
      "expR": 0.187,
      "pf": 1.43,
      "expRnet": 0.123,
      "pfNet": 1.26,
      "mfe_p25": 23.0,
      "mfe_p50": 96.0,
      "mfe_p75": 584.0,
      "winnerMAE_p75": 115.0,
      "winnerMAE_p90": 1918.400000000005,
      "loserMFEbeforeSL_p50": 6.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 2.0,
      "entryZoneTk_p50": -63.0,
      "revAfterSL_rate": 45.1,
      "ci90": {
        "expR": 0.187,
        "ci90": [
          0.106,
          0.265
        ],
        "p_mean_le_0": 0.001,
        "expRnet": 0.123,
        "ci90net": [
          0.044,
          0.2
        ],
        "p_net_le_0": 0.009,
        "n": 908,
        "days": 14,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 339,
        "wrTP1": 33.0,
        "nSL": 198,
        "nTO": 29,
        "expR": 0.249,
        "pf": 1.4,
        "expRnet": 0.178,
        "pfNet": 1.27,
        "mfe_p25": 36.75,
        "mfe_p50": 179.0,
        "mfe_p75": 1261.0,
        "winnerMAE_p75": 154.5,
        "winnerMAE_p90": 3090.7000000000003,
        "loserMFEbeforeSL_p50": 11.5,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -73.0,
        "revAfterSL_rate": 32.3,
        "ci90": {
          "expR": 0.249,
          "ci90": [
            0.067,
            0.434
          ],
          "p_mean_le_0": 0.013,
          "expRnet": 0.178,
          "ci90net": [
            0.002,
            0.363
          ],
          "p_net_le_0": 0.049,
          "n": 320,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 306,
        "wrTP1": 32.7,
        "nSL": 179,
        "nTO": 27,
        "expR": 0.289,
        "pf": 1.47,
        "expRnet": 0.22,
        "pfNet": 1.33,
        "mfe_p25": 39.0,
        "mfe_p50": 184.0,
        "mfe_p75": 1516.0,
        "winnerMAE_p75": 154.5,
        "winnerMAE_p90": 3217.8000000000106,
        "loserMFEbeforeSL_p50": 14.0,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -83.0,
        "revAfterSL_rate": 30.2,
        "ci90": {
          "expR": 0.289,
          "ci90": [
            0.084,
            0.497
          ],
          "p_mean_le_0": 0.01,
          "expRnet": 0.22,
          "ci90net": [
            0.021,
            0.427
          ],
          "p_net_le_0": 0.036,
          "n": 289,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 257,
        "wrTP1": 32.7,
        "nSL": 149,
        "nTO": 24,
        "expR": 0.364,
        "pf": 1.59,
        "expRnet": 0.297,
        "pfNet": 1.45,
        "mfe_p25": 40.0,
        "mfe_p50": 180.0,
        "mfe_p75": 1500.5,
        "winnerMAE_p75": 137.5,
        "winnerMAE_p90": 2369.800000000001,
        "loserMFEbeforeSL_p50": 10.0,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -81.0,
        "revAfterSL_rate": 26.2,
        "ci90": {
          "expR": 0.364,
          "ci90": [
            0.123,
            0.625
          ],
          "p_mean_le_0": 0.007,
          "expRnet": 0.297,
          "ci90net": [
            0.056,
            0.555
          ],
          "p_net_le_0": 0.022,
          "n": 243,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 179,
        "wrTP1": 26.3,
        "nSL": 112,
        "nTO": 20,
        "expR": 0.323,
        "pf": 1.49,
        "expRnet": 0.251,
        "pfNet": 1.35,
        "mfe_p25": 39.0,
        "mfe_p50": 162.0,
        "mfe_p75": 1485.0,
        "winnerMAE_p75": 193.5,
        "winnerMAE_p90": 2281.5999999999995,
        "loserMFEbeforeSL_p50": 6.0,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -73.0,
        "revAfterSL_rate": 25.9,
        "ci90": {
          "expR": 0.323,
          "ci90": [
            0.056,
            0.622
          ],
          "p_mean_le_0": 0.024,
          "expRnet": 0.251,
          "ci90net": [
            -0.017,
            0.546
          ],
          "p_net_le_0": 0.064,
          "n": 169,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "5/RETEST/SHORT": {
    "baseline": {
      "n": 562,
      "wrTP1": 49.3,
      "nSL": 271,
      "nTO": 14,
      "expR": 0.053,
      "pf": 1.11,
      "expRnet": 0.004,
      "pfNet": 1.01,
      "mfe_p25": 29.0,
      "mfe_p50": 107.0,
      "mfe_p75": 909.5,
      "winnerMAE_p75": 206.0,
      "winnerMAE_p90": 3834.0000000000005,
      "loserMFEbeforeSL_p50": 5.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 2.0,
      "entryZoneTk_p50": -86.0,
      "revAfterSL_rate": 46.9,
      "ci90": {
        "expR": 0.053,
        "ci90": [
          -0.073,
          0.174
        ],
        "p_mean_le_0": 0.273,
        "expRnet": 0.004,
        "ci90net": [
          -0.123,
          0.122
        ],
        "p_net_le_0": 0.508,
        "n": 555,
        "days": 12,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 228,
        "wrTP1": 33.8,
        "nSL": 141,
        "nTO": 10,
        "expR": 0.223,
        "pf": 1.36,
        "expRnet": 0.167,
        "pfNet": 1.25,
        "mfe_p25": 47.0,
        "mfe_p50": 150.0,
        "mfe_p75": 1359.0,
        "winnerMAE_p75": 175.0,
        "winnerMAE_p90": 1011.4000000000037,
        "loserMFEbeforeSL_p50": 12.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -92.0,
        "revAfterSL_rate": 38.3,
        "ci90": {
          "expR": 0.223,
          "ci90": [
            -0.076,
            0.491
          ],
          "p_mean_le_0": 0.113,
          "expRnet": 0.167,
          "ci90net": [
            -0.131,
            0.431
          ],
          "p_net_le_0": 0.183,
          "n": 225,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 210,
        "wrTP1": 31.4,
        "nSL": 134,
        "nTO": 10,
        "expR": 0.21,
        "pf": 1.32,
        "expRnet": 0.153,
        "pfNet": 1.22,
        "mfe_p25": 47.5,
        "mfe_p50": 150.0,
        "mfe_p75": 1373.0,
        "winnerMAE_p75": 234.25,
        "winnerMAE_p90": 1077.0,
        "loserMFEbeforeSL_p50": 12.5,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -85.5,
        "revAfterSL_rate": 37.3,
        "ci90": {
          "expR": 0.21,
          "ci90": [
            -0.078,
            0.484
          ],
          "p_mean_le_0": 0.121,
          "expRnet": 0.153,
          "ci90net": [
            -0.139,
            0.427
          ],
          "p_net_le_0": 0.203,
          "n": 207,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 187,
        "wrTP1": 27.8,
        "nSL": 125,
        "nTO": 10,
        "expR": 0.172,
        "pf": 1.25,
        "expRnet": 0.113,
        "pfNet": 1.16,
        "mfe_p25": 47.75,
        "mfe_p50": 149.5,
        "mfe_p75": 1366.0,
        "winnerMAE_p75": 179.75,
        "winnerMAE_p90": 1332.899999999999,
        "loserMFEbeforeSL_p50": 13.0,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -92.0,
        "revAfterSL_rate": 36.8,
        "ci90": {
          "expR": 0.172,
          "ci90": [
            -0.164,
            0.485
          ],
          "p_mean_le_0": 0.214,
          "expRnet": 0.113,
          "ci90net": [
            -0.227,
            0.421
          ],
          "p_net_le_0": 0.318,
          "n": 184,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 124,
        "wrTP1": 17.7,
        "nSL": 93,
        "nTO": 9,
        "expR": 0.073,
        "pf": 1.1,
        "expRnet": 0.019,
        "pfNet": 1.02,
        "mfe_p25": 47.0,
        "mfe_p50": 165.0,
        "mfe_p75": 1606.75,
        "winnerMAE_p75": 126.75,
        "winnerMAE_p90": 665.8000000000004,
        "loserMFEbeforeSL_p50": 8.0,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -93.5,
        "revAfterSL_rate": 31.2,
        "ci90": {
          "expR": 0.073,
          "ci90": [
            -0.299,
            0.478
          ],
          "p_mean_le_0": 0.435,
          "expRnet": 0.019,
          "ci90net": [
            -0.347,
            0.423
          ],
          "p_net_le_0": 0.526,
          "n": 122,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "60/RETEST/LONG": {
    "baseline": {
      "n": 74,
      "wrTP1": 58.1,
      "nSL": 24,
      "nTO": 7,
      "expR": 0.352,
      "pf": 1.98,
      "expRnet": 0.325,
      "pfNet": 1.89,
      "mfe_p25": 93.0,
      "mfe_p50": 727.0,
      "mfe_p75": 7845.5,
      "winnerMAE_p75": 564.5,
      "winnerMAE_p90": 11218.400000000038,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -1156.0,
      "revAfterSL_rate": 91.7,
      "ci90": {
        "expR": 0.352,
        "ci90": [
          0.075,
          0.579
        ],
        "p_mean_le_0": 0.018,
        "expRnet": 0.325,
        "ci90net": [
          0.048,
          0.554
        ],
        "p_net_le_0": 0.028,
        "n": 67,
        "days": 13,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 24,
        "wrTP1": 37.5,
        "nSL": 13,
        "nTO": 2,
        "expR": 0.349,
        "pf": 1.59,
        "expRnet": 0.33,
        "pfNet": 1.55,
        "mfe_p25": 415.75,
        "mfe_p50": 1479.0,
        "mfe_p75": 3530.25,
        "winnerMAE_p75": 597.0,
        "winnerMAE_p90": 4572.400000000002,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -1484.5,
        "revAfterSL_rate": 84.6,
        "ci90": {
          "expR": 0.349,
          "ci90": [
            -0.207,
            0.994
          ],
          "p_mean_le_0": 0.157,
          "expRnet": 0.33,
          "ci90net": [
            -0.229,
            0.978
          ],
          "p_net_le_0": 0.168,
          "n": 22,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 23,
        "wrTP1": 34.8,
        "nSL": 13,
        "nTO": 2,
        "expR": 0.304,
        "pf": 1.49,
        "expRnet": 0.284,
        "pfNet": 1.45,
        "mfe_p25": 312.0,
        "mfe_p50": 1346.0,
        "mfe_p75": 3498.0,
        "winnerMAE_p75": 501.75,
        "winnerMAE_p90": 1139.9999999999995,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -1370.0,
        "revAfterSL_rate": 84.6,
        "ci90": {
          "expR": 0.304,
          "ci90": [
            -0.279,
            0.982
          ],
          "p_mean_le_0": 0.202,
          "expRnet": 0.284,
          "ci90net": [
            -0.305,
            0.969
          ],
          "p_net_le_0": 0.213,
          "n": 21,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 20,
        "wrTP1": 35.0,
        "nSL": 12,
        "nTO": 1,
        "expR": 0.317,
        "pf": 1.5,
        "expRnet": 0.296,
        "pfNet": 1.46,
        "mfe_p25": 263.0,
        "mfe_p50": 1612.0,
        "mfe_p75": 3519.5,
        "winnerMAE_p75": 467.5,
        "winnerMAE_p90": 1244.8000000000006,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -1484.5,
        "revAfterSL_rate": 83.3,
        "ci90": {
          "expR": 0.317,
          "ci90": [
            -0.312,
            1.113
          ],
          "p_mean_le_0": 0.214,
          "expRnet": 0.296,
          "ci90net": [
            -0.344,
            1.103
          ],
          "p_net_le_0": 0.234,
          "n": 19,
          "days": 10,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "60/RETEST/SHORT": {
    "baseline": {
      "n": 36,
      "wrTP1": 38.9,
      "nSL": 20,
      "nTO": 2,
      "expR": 0.076,
      "pf": 1.13,
      "expRnet": 0.047,
      "pfNet": 1.08,
      "mfe_p25": 94.0,
      "mfe_p50": 353.5,
      "mfe_p75": 1418.25,
      "winnerMAE_p75": 643.75,
      "winnerMAE_p90": 7784.90000000001,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -529.5,
      "revAfterSL_rate": 85.0,
      "ci90": {
        "expR": 0.076,
        "ci90": [
          -0.267,
          0.398
        ],
        "p_mean_le_0": 0.345,
        "expRnet": 0.047,
        "ci90net": [
          -0.291,
          0.372
        ],
        "p_net_le_0": 0.4,
        "n": 34,
        "days": 9,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {}
  }
}
```

## Decaimiento semanal
```json
{
  "2026-W36": {
    "n": 3231,
    "wrTP1": 44.5,
    "expR": -0.022
  },
  "2026-W37": {
    "n": 5390,
    "wrTP1": 46.8,
    "expR": 0.072
  },
  "2026-W38": {
    "n": 4916,
    "wrTP1": 46.2,
    "expR": 0.086
  },
  "2026-W39": {
    "n": 5356,
    "wrTP1": 45.4,
    "expR": 0.058
  },
  "2026-W40": {
    "n": 5358,
    "wrTP1": 45.2,
    "expR": 0.018
  },
  "2026-W41": {
    "n": 5225,
    "wrTP1": 46.5,
    "expR": 0.056
  },
  "2026-W42": {
    "n": 5126,
    "wrTP1": 48.1,
    "expR": 0.049
  },
  "2026-W43": {
    "n": 4711,
    "wrTP1": 44.1,
    "expR": -0.0
  },
  "2026-W44": {
    "n": 10496,
    "wrTP1": 49.4,
    "expR": 0.028
  },
  "2026-W45": {
    "n": 8043,
    "wrTP1": 47.7,
    "expR": 0.121
  },
  "2026-W46": {
    "n": 8516,
    "wrTP1": 48.0,
    "expR": 0.094
  },
  "2026-W47": {
    "n": 10239,
    "wrTP1": 48.0,
    "expR": 0.099
  },
  "2026-W48": {
    "n": 8976,
    "wrTP1": 49.6,
    "expR": 0.09
  },
  "2026-W49": {
    "n": 4260,
    "wrTP1": 49.8,
    "expR": 0.108
  },
  "2026-W50": {
    "n": 3696,
    "wrTP1": 46.2,
    "expR": -0.027
  },
  "2026-W51": {
    "n": 4070,
    "wrTP1": 46.4,
    "expR": 0.1
  },
  "2026-W52": {
    "n": 3147,
    "wrTP1": 52.3,
    "expR": 0.188
  }
}
```

## Decaimiento semanal por segmento (tf/kind/side)
```json
{
  "2026-W36": {
    "1m/INV/LONG": {
      "n": 42,
      "wrTP1": 47.6,
      "expR": 0.276,
      "pf": 1.64,
      "expRnet": 0.057,
      "pfNet": 1.11
    },
    "1m/INV/SHORT": {
      "n": 19,
      "wrTP1": 68.4,
      "expR": 0.264,
      "pf": 1.95,
      "expRnet": 0.129,
      "pfNet": 1.38
    },
    "1m/RETEST/LONG": {
      "n": 1402,
      "wrTP1": 42.7,
      "expR": -0.017,
      "pf": 0.97,
      "expRnet": -0.237,
      "pfNet": 0.63
    },
    "1m/RETEST/SHORT": {
      "n": 471,
      "wrTP1": 43.1,
      "expR": -0.009,
      "pf": 0.98,
      "expRnet": -0.177,
      "pfNet": 0.7
    },
    "2m/INV/LONG": {
      "n": 18,
      "wrTP1": 38.9,
      "expR": -0.271,
      "pf": 0.56,
      "expRnet": -0.481,
      "pfNet": 0.37
    },
    "2m/INV/SHORT": {
      "n": 6,
      "wrTP1": 50.0,
      "expR": -0.267,
      "pf": 0.47,
      "expRnet": -0.372,
      "pfNet": 0.32
    },
    "2m/RETEST/LONG": {
      "n": 705,
      "wrTP1": 45.5,
      "expR": -0.071,
      "pf": 0.87,
      "expRnet": -0.269,
      "pfNet": 0.58
    },
    "2m/RETEST/SHORT": {
      "n": 217,
      "wrTP1": 41.0,
      "expR": -0.115,
      "pf": 0.79,
      "expRnet": -0.256,
      "pfNet": 0.59
    },
    "5m/INV/LONG": {
      "n": 6,
      "wrTP1": 100.0,
      "expR": 0.712,
      "pf": 99.0,
      "expRnet": 0.605,
      "pfNet": 99.0
    },
    "5m/INV/SHORT": {
      "n": 4,
      "wrTP1": 75.0,
      "expR": 0.018,
      "pf": 1.07,
      "expRnet": -0.021,
      "pfNet": 0.92
    },
    "5m/RETEST/LONG": {
      "n": 245,
      "wrTP1": 52.7,
      "expR": 0.083,
      "pf": 1.19,
      "expRnet": -0.061,
      "pfNet": 0.88
    },
    "5m/RETEST/SHORT": {
      "n": 96,
      "wrTP1": 47.9,
      "expR": -0.018,
      "pf": 0.96,
      "expRnet": -0.108,
      "pfNet": 0.79
    }
  },
  "2026-W37": {
    "1m/INV/LONG": {
      "n": 37,
      "wrTP1": 43.2,
      "expR": -0.008,
      "pf": 0.98,
      "expRnet": -0.127,
      "pfNet": 0.76
    },
    "1m/INV/SHORT": {
      "n": 57,
      "wrTP1": 42.1,
      "expR": 0.091,
      "pf": 1.18,
      "expRnet": -0.027,
      "pfNet": 0.95
    },
    "1m/RETEST/LONG": {
      "n": 1608,
      "wrTP1": 45.1,
      "expR": 0.045,
      "pf": 1.09,
      "expRnet": -0.111,
      "pfNet": 0.81
    },
    "1m/RETEST/SHORT": {
      "n": 1718,
      "wrTP1": 45.0,
      "expR": 0.045,
      "pf": 1.09,
      "expRnet": -0.121,
      "pfNet": 0.8
    },
    "2m/INV/LONG": {
      "n": 9,
      "wrTP1": 55.6,
      "expR": -0.009,
      "pf": 0.98,
      "expRnet": -0.092,
      "pfNet": 0.77
    },
    "2m/INV/SHORT": {
      "n": 31,
      "wrTP1": 35.5,
      "expR": 0.137,
      "pf": 1.27,
      "expRnet": 0.007,
      "pfNet": 1.01
    },
    "2m/RETEST/LONG": {
      "n": 694,
      "wrTP1": 47.6,
      "expR": 0.037,
      "pf": 1.08,
      "expRnet": -0.104,
      "pfNet": 0.81
    },
    "2m/RETEST/SHORT": {
      "n": 762,
      "wrTP1": 51.3,
      "expR": 0.151,
      "pf": 1.33,
      "expRnet": 0.006,
      "pfNet": 1.01
    },
    "5m/INV/LONG": {
      "n": 4,
      "wrTP1": 75.0,
      "expR": 1.055,
      "pf": 99.0,
      "expRnet": 1.002,
      "pfNet": 99.0
    },
    "5m/INV/SHORT": {
      "n": 4,
      "wrTP1": 75.0,
      "expR": 1.212,
      "pf": 5.85,
      "expRnet": 1.146,
      "pfNet": 5.31
    },
    "5m/RETEST/LONG": {
      "n": 245,
      "wrTP1": 52.7,
      "expR": 0.209,
      "pf": 1.47,
      "expRnet": 0.09,
      "pfNet": 1.18
    },
    "5m/RETEST/SHORT": {
      "n": 221,
      "wrTP1": 51.6,
      "expR": 0.118,
      "pf": 1.26,
      "expRnet": 0.007,
      "pfNet": 1.01
    }
  },
  "2026-W38": {
    "1m/INV/LONG": {
      "n": 59,
      "wrTP1": 40.7,
      "expR": -0.102,
      "pf": 0.81,
      "expRnet": -0.241,
      "pfNet": 0.6
    },
    "1m/INV/SHORT": {
      "n": 22,
      "wrTP1": 45.5,
      "expR": -0.098,
      "pf": 0.8,
      "expRnet": -0.197,
      "pfNet": 0.65
    },
    "1m/RETEST/LONG": {
      "n": 2038,
      "wrTP1": 48.2,
      "expR": 0.112,
      "pf": 1.25,
      "expRnet": -0.049,
      "pfNet": 0.91
    },
    "1m/RETEST/SHORT": {
      "n": 984,
      "wrTP1": 42.1,
      "expR": 0.094,
      "pf": 1.2,
      "expRnet": -0.029,
      "pfNet": 0.95
    },
    "2m/INV/LONG": {
      "n": 16,
      "wrTP1": 56.2,
      "expR": -0.059,
      "pf": 0.79,
      "expRnet": -0.143,
      "pfNet": 0.55
    },
    "2m/INV/SHORT": {
      "n": 4,
      "wrTP1": 0.0,
      "expR": -1.0,
      "pf": 0.0,
      "expRnet": -1.071,
      "pfNet": 0.0
    },
    "2m/RETEST/LONG": {
      "n": 907,
      "wrTP1": 46.9,
      "expR": 0.045,
      "pf": 1.1,
      "expRnet": -0.098,
      "pfNet": 0.82
    },
    "2m/RETEST/SHORT": {
      "n": 378,
      "wrTP1": 43.9,
      "expR": 0.007,
      "pf": 1.01,
      "expRnet": -0.1,
      "pfNet": 0.82
    },
    "5m/INV/LONG": {
      "n": 7,
      "wrTP1": 28.6,
      "expR": -0.478,
      "pf": 0.2,
      "expRnet": -0.522,
      "pfNet": 0.15
    },
    "5m/INV/SHORT": {
      "n": 1,
      "wrTP1": 0.0,
      "expR": -1.0,
      "pf": 0.0,
      "expRnet": -1.118,
      "pfNet": 0.0
    },
    "5m/RETEST/LONG": {
      "n": 323,
      "wrTP1": 50.8,
      "expR": 0.18,
      "pf": 1.45,
      "expRnet": 0.093,
      "pfNet": 1.21
    },
    "5m/RETEST/SHORT": {
      "n": 177,
      "wrTP1": 41.8,
      "expR": 0.093,
      "pf": 1.19,
      "expRnet": 0.021,
      "pfNet": 1.04
    }
  },
  "2026-W39": {
    "1m/INV/LONG": {
      "n": 37,
      "wrTP1": 48.6,
      "expR": 0.702,
      "pf": 3.36,
      "expRnet": 0.523,
      "pfNet": 2.5
    },
    "1m/INV/SHORT": {
      "n": 43,
      "wrTP1": 48.8,
      "expR": 0.047,
      "pf": 1.12,
      "expRnet": -0.063,
      "pfNet": 0.85
    },
    "1m/RETEST/LONG": {
      "n": 2035,
      "wrTP1": 44.5,
      "expR": 0.057,
      "pf": 1.12,
      "expRnet": -0.135,
      "pfNet": 0.77
    },
    "1m/RETEST/SHORT": {
      "n": 1361,
      "wrTP1": 44.5,
      "expR": -0.007,
      "pf": 0.99,
      "expRnet": -0.134,
      "pfNet": 0.76
    },
    "2m/INV/LONG": {
      "n": 25,
      "wrTP1": 48.0,
      "expR": 0.267,
      "pf": 1.68,
      "expRnet": 0.175,
      "pfNet": 1.42
    },
    "2m/INV/SHORT": {
      "n": 17,
      "wrTP1": 52.9,
      "expR": 0.511,
      "pf": 3.38,
      "expRnet": 0.419,
      "pfNet": 2.81
    },
    "2m/RETEST/LONG": {
      "n": 783,
      "wrTP1": 45.7,
      "expR": 0.125,
      "pf": 1.26,
      "expRnet": -0.025,
      "pfNet": 0.95
    },
    "2m/RETEST/SHORT": {
      "n": 571,
      "wrTP1": 49.0,
      "expR": 0.036,
      "pf": 1.08,
      "expRnet": -0.075,
      "pfNet": 0.85
    },
    "5m/INV/LONG": {
      "n": 4,
      "wrTP1": 100.0,
      "expR": 0.632,
      "pf": 99.0,
      "expRnet": 0.523,
      "pfNet": 210.19
    },
    "5m/INV/SHORT": {
      "n": 3,
      "wrTP1": 66.7,
      "expR": 0.195,
      "pf": 99.0,
      "expRnet": 0.136,
      "pfNet": 99.0
    },
    "5m/RETEST/LONG": {
      "n": 271,
      "wrTP1": 45.0,
      "expR": 0.091,
      "pf": 1.19,
      "expRnet": -0.02,
      "pfNet": 0.96
    },
    "5m/RETEST/SHORT": {
      "n": 206,
      "wrTP1": 46.1,
      "expR": 0.069,
      "pf": 1.14,
      "expRnet": -0.017,
      "pfNet": 0.97
    }
  },
  "2026-W40": {
    "1m/INV/LONG": {
      "n": 45,
      "wrTP1": 53.3,
      "expR": 0.285,
      "pf": 1.74,
      "expRnet": 0.159,
      "pfNet": 1.36
    },
    "1m/INV/SHORT": {
      "n": 49,
      "wrTP1": 38.8,
      "expR": -0.08,
      "pf": 0.84,
      "expRnet": -0.204,
      "pfNet": 0.64
    },
    "1m/RETEST/LONG": {
      "n": 1811,
      "wrTP1": 42.6,
      "expR": -0.031,
      "pf": 0.94,
      "expRnet": -0.17,
      "pfNet": 0.72
    },
    "1m/RETEST/SHORT": {
      "n": 1399,
      "wrTP1": 45.9,
      "expR": 0.027,
      "pf": 1.06,
      "expRnet": -0.102,
      "pfNet": 0.82
    },
    "2m/INV/LONG": {
      "n": 13,
      "wrTP1": 69.2,
      "expR": 0.156,
      "pf": 1.51,
      "expRnet": 0.087,
      "pfNet": 1.27
    },
    "2m/INV/SHORT": {
      "n": 20,
      "wrTP1": 55.0,
      "expR": -0.07,
      "pf": 0.81,
      "expRnet": -0.157,
      "pfNet": 0.6
    },
    "2m/RETEST/LONG": {
      "n": 855,
      "wrTP1": 46.3,
      "expR": -0.001,
      "pf": 1.0,
      "expRnet": -0.114,
      "pfNet": 0.8
    },
    "2m/RETEST/SHORT": {
      "n": 631,
      "wrTP1": 45.6,
      "expR": 0.113,
      "pf": 1.23,
      "expRnet": -0.003,
      "pfNet": 0.99
    },
    "5m/INV/LONG": {
      "n": 5,
      "wrTP1": 100.0,
      "expR": 0.374,
      "pf": 99.0,
      "expRnet": 0.301,
      "pfNet": 99.0
    },
    "5m/INV/SHORT": {
      "n": 3,
      "wrTP1": 33.3,
      "expR": -0.36,
      "pf": 0.28,
      "expRnet": -0.475,
      "pfNet": 0.13
    },
    "5m/RETEST/LONG": {
      "n": 294,
      "wrTP1": 53.4,
      "expR": 0.1,
      "pf": 1.22,
      "expRnet": 0.012,
      "pfNet": 1.02
    },
    "5m/RETEST/SHORT": {
      "n": 233,
      "wrTP1": 43.3,
      "expR": 0.022,
      "pf": 1.04,
      "expRnet": -0.061,
      "pfNet": 0.89
    }
  },
  "2026-W41": {
    "1m/INV/LONG": {
      "n": 55,
      "wrTP1": 47.3,
      "expR": 0.035,
      "pf": 1.08,
      "expRnet": -0.114,
      "pfNet": 0.79
    },
    "1m/INV/SHORT": {
      "n": 39,
      "wrTP1": 41.0,
      "expR": 0.165,
      "pf": 1.39,
      "expRnet": 0.022,
      "pfNet": 1.04
    },
    "1m/RETEST/LONG": {
      "n": 2054,
      "wrTP1": 45.7,
      "expR": 0.02,
      "pf": 1.04,
      "expRnet": -0.17,
      "pfNet": 0.71
    },
    "1m/RETEST/SHORT": {
      "n": 1081,
      "wrTP1": 41.4,
      "expR": 0.047,
      "pf": 1.09,
      "expRnet": -0.099,
      "pfNet": 0.83
    },
    "2m/INV/LONG": {
      "n": 27,
      "wrTP1": 44.4,
      "expR": -0.181,
      "pf": 0.65,
      "expRnet": -0.284,
      "pfNet": 0.51
    },
    "2m/INV/SHORT": {
      "n": 9,
      "wrTP1": 33.3,
      "expR": 0.377,
      "pf": 1.68,
      "expRnet": 0.291,
      "pfNet": 1.5
    },
    "2m/RETEST/LONG": {
      "n": 944,
      "wrTP1": 52.2,
      "expR": 0.107,
      "pf": 1.25,
      "expRnet": -0.051,
      "pfNet": 0.9
    },
    "2m/RETEST/SHORT": {
      "n": 481,
      "wrTP1": 45.1,
      "expR": 0.06,
      "pf": 1.12,
      "expRnet": -0.063,
      "pfNet": 0.89
    },
    "5m/INV/LONG": {
      "n": 8,
      "wrTP1": 50.0,
      "expR": -0.167,
      "pf": 0.61,
      "expRnet": -0.272,
      "pfNet": 0.44
    },
    "5m/INV/SHORT": {
      "n": 3,
      "wrTP1": 33.3,
      "expR": -0.513,
      "pf": 0.23,
      "expRnet": -0.589,
      "pfNet": 0.17
    },
    "5m/RETEST/LONG": {
      "n": 352,
      "wrTP1": 53.4,
      "expR": 0.16,
      "pf": 1.37,
      "expRnet": 0.034,
      "pfNet": 1.07
    },
    "5m/RETEST/SHORT": {
      "n": 172,
      "wrTP1": 50.6,
      "expR": 0.075,
      "pf": 1.17,
      "expRnet": -0.035,
      "pfNet": 0.93
    }
  },
  "2026-W42": {
    "1m/INV/LONG": {
      "n": 76,
      "wrTP1": 34.2,
      "expR": -0.201,
      "pf": 0.64,
      "expRnet": -0.354,
      "pfNet": 0.45
    },
    "1m/INV/SHORT": {
      "n": 24,
      "wrTP1": 58.3,
      "expR": 0.133,
      "pf": 1.39,
      "expRnet": 0.032,
      "pfNet": 1.08
    },
    "1m/RETEST/LONG": {
      "n": 2224,
      "wrTP1": 46.5,
      "expR": 0.047,
      "pf": 1.1,
      "expRnet": -0.144,
      "pfNet": 0.76
    },
    "1m/RETEST/SHORT": {
      "n": 1009,
      "wrTP1": 48.8,
      "expR": 0.045,
      "pf": 1.1,
      "expRnet": -0.059,
      "pfNet": 0.89
    },
    "2m/INV/LONG": {
      "n": 23,
      "wrTP1": 52.2,
      "expR": 0.25,
      "pf": 1.64,
      "expRnet": 0.132,
      "pfNet": 1.29
    },
    "2m/INV/SHORT": {
      "n": 6,
      "wrTP1": 83.3,
      "expR": 0.845,
      "pf": 99.0,
      "expRnet": 0.781,
      "pfNet": 99.0
    },
    "2m/RETEST/LONG": {
      "n": 857,
      "wrTP1": 49.6,
      "expR": 0.084,
      "pf": 1.18,
      "expRnet": -0.084,
      "pfNet": 0.85
    },
    "2m/RETEST/SHORT": {
      "n": 401,
      "wrTP1": 47.9,
      "expR": -0.053,
      "pf": 0.89,
      "expRnet": -0.14,
      "pfNet": 0.75
    },
    "5m/INV/LONG": {
      "n": 3,
      "wrTP1": 66.7,
      "expR": 0.017,
      "pf": 1.05,
      "expRnet": -0.064,
      "pfNet": 0.81
    },
    "5m/INV/SHORT": {
      "n": 1,
      "wrTP1": 0.0,
      "expR": -1.0,
      "pf": 0.0,
      "expRnet": -1.009,
      "pfNet": 0.0
    },
    "5m/RETEST/LONG": {
      "n": 321,
      "wrTP1": 53.3,
      "expR": 0.086,
      "pf": 1.19,
      "expRnet": -0.036,
      "pfNet": 0.93
    },
    "5m/RETEST/SHORT": {
      "n": 181,
      "wrTP1": 50.8,
      "expR": 0.124,
      "pf": 1.27,
      "expRnet": 0.06,
      "pfNet": 1.12
    }
  },
  "2026-W43": {
    "1m/INV/LONG": {
      "n": 48,
      "wrTP1": 60.4,
      "expR": 0.321,
      "pf": 1.91,
      "expRnet": 0.156,
      "pfNet": 1.38
    },
    "1m/INV/SHORT": {
      "n": 25,
      "wrTP1": 56.0,
      "expR": 0.29,
      "pf": 1.9,
      "expRnet": 0.207,
      "pfNet": 1.6
    },
    "1m/RETEST/LONG": {
      "n": 1595,
      "wrTP1": 40.8,
      "expR": -0.029,
      "pf": 0.95,
      "expRnet": -0.201,
      "pfNet": 0.68
    },
    "1m/RETEST/SHORT": {
      "n": 1205,
      "wrTP1": 43.5,
      "expR": -0.001,
      "pf": 1.0,
      "expRnet": -0.109,
      "pfNet": 0.81
    },
    "2m/INV/LONG": {
      "n": 15,
      "wrTP1": 53.3,
      "expR": 0.035,
      "pf": 1.08,
      "expRnet": -0.091,
      "pfNet": 0.81
    },
    "2m/INV/SHORT": {
      "n": 8,
      "wrTP1": 50.0,
      "expR": -0.217,
      "pf": 0.56,
      "expRnet": -0.28,
      "pfNet": 0.47
    },
    "2m/RETEST/LONG": {
      "n": 741,
      "wrTP1": 43.7,
      "expR": 0.01,
      "pf": 1.02,
      "expRnet": -0.136,
      "pfNet": 0.77
    },
    "2m/RETEST/SHORT": {
      "n": 545,
      "wrTP1": 51.0,
      "expR": 0.07,
      "pf": 1.15,
      "expRnet": -0.02,
      "pfNet": 0.96
    },
    "5m/INV/LONG": {
      "n": 2,
      "wrTP1": 50.0,
      "expR": -0.395,
      "pf": 0.21,
      "expRnet": -0.505,
      "pfNet": 0.11
    },
    "5m/INV/SHORT": {
      "n": 4,
      "wrTP1": 75.0,
      "expR": 0.318,
      "pf": 2.27,
      "expRnet": 0.286,
      "pfNet": 2.13
    },
    "5m/RETEST/LONG": {
      "n": 289,
      "wrTP1": 46.4,
      "expR": -0.075,
      "pf": 0.85,
      "expRnet": -0.174,
      "pfNet": 0.69
    },
    "5m/RETEST/SHORT": {
      "n": 234,
      "wrTP1": 45.7,
      "expR": -0.001,
      "pf": 1.0,
      "expRnet": -0.086,
      "pfNet": 0.84
    }
  },
  "2026-W44": {
    "15m/INV/LONG": {
      "n": 4,
      "wrTP1": 50.0,
      "expR": -0.115,
      "pf": 0.77,
      "expRnet": -0.152,
      "pfNet": 0.71
    },
    "15m/INV/SHORT": {
      "n": 1,
      "wrTP1": 100.0,
      "expR": 1.35,
      "pf": 99.0,
      "expRnet": 1.27,
      "pfNet": 99.0
    },
    "15m/RETEST/LONG": {
      "n": 286,
      "wrTP1": 50.0,
      "expR": 0.036,
      "pf": 1.07,
      "expRnet": -0.018,
      "pfNet": 0.97
    },
    "15m/RETEST/SHORT": {
      "n": 303,
      "wrTP1": 51.5,
      "expR": 0.037,
      "pf": 1.08,
      "expRnet": -0.009,
      "pfNet": 0.98
    },
    "1m/INV/LONG": {
      "n": 53,
      "wrTP1": 50.9,
      "expR": 0.073,
      "pf": 1.17,
      "expRnet": -0.047,
      "pfNet": 0.9
    },
    "1m/INV/SHORT": {
      "n": 51,
      "wrTP1": 43.1,
      "expR": 0.084,
      "pf": 1.2,
      "expRnet": -0.021,
      "pfNet": 0.96
    },
    "1m/RETEST/LONG": {
      "n": 2330,
      "wrTP1": 46.9,
      "expR": 0.003,
      "pf": 1.01,
      "expRnet": -0.15,
      "pfNet": 0.74
    },
    "1m/RETEST/SHORT": {
      "n": 2137,
      "wrTP1": 47.1,
      "expR": 0.022,
      "pf": 1.04,
      "expRnet": -0.12,
      "pfNet": 0.79
    },
    "29m/INV/SHORT": {
      "n": 1,
      "wrTP1": 100.0,
      "expR": 0.14,
      "pf": 99.0,
      "expRnet": 0.134,
      "pfNet": 99.0
    },
    "29m/RETEST/LONG": {
      "n": 121,
      "wrTP1": 54.5,
      "expR": 0.133,
      "pf": 1.29,
      "expRnet": 0.088,
      "pfNet": 1.19
    },
    "29m/RETEST/SHORT": {
      "n": 179,
      "wrTP1": 54.2,
      "expR": 0.11,
      "pf": 1.24,
      "expRnet": 0.061,
      "pfNet": 1.13
    },
    "2m/INV/LONG": {
      "n": 16,
      "wrTP1": 75.0,
      "expR": 0.192,
      "pf": 1.77,
      "expRnet": 0.116,
      "pfNet": 1.41
    },
    "2m/INV/SHORT": {
      "n": 19,
      "wrTP1": 68.4,
      "expR": 0.169,
      "pf": 1.6,
      "expRnet": 0.122,
      "pfNet": 1.42
    },
    "2m/RETEST/LONG": {
      "n": 992,
      "wrTP1": 48.1,
      "expR": -0.069,
      "pf": 0.86,
      "expRnet": -0.212,
      "pfNet": 0.64
    },
    "2m/RETEST/SHORT": {
      "n": 949,
      "wrTP1": 45.8,
      "expR": -0.022,
      "pf": 0.96,
      "expRnet": -0.146,
      "pfNet": 0.75
    },
    "3m/INV/LONG": {
      "n": 8,
      "wrTP1": 62.5,
      "expR": 0.02,
      "pf": 1.05,
      "expRnet": -0.05,
      "pfNet": 0.87
    },
    "3m/INV/SHORT": {
      "n": 5,
      "wrTP1": 100.0,
      "expR": 0.48,
      "pf": 99.0,
      "expRnet": 0.435,
      "pfNet": 99.0
    },
    "3m/RETEST/LONG": {
      "n": 789,
      "wrTP1": 53.1,
      "expR": 0.069,
      "pf": 1.15,
      "expRnet": -0.055,
      "pfNet": 0.89
    },
    "3m/RETEST/SHORT": {
      "n": 755,
      "wrTP1": 53.9,
      "expR": 0.109,
      "pf": 1.25,
      "expRnet": -0.016,
      "pfNet": 0.97
    },
    "5m/INV/LONG": {
      "n": 16,
      "wrTP1": 68.8,
      "expR": -0.087,
      "pf": 0.72,
      "expRnet": -0.125,
      "pfNet": 0.62
    },
    "5m/INV/SHORT": {
      "n": 10,
      "wrTP1": 20.0,
      "expR": 0.272,
      "pf": 1.45,
      "expRnet": 0.24,
      "pfNet": 1.39
    },
    "5m/RETEST/LONG": {
      "n": 796,
      "wrTP1": 53.1,
      "expR": 0.075,
      "pf": 1.17,
      "expRnet": 0.026,
      "pfNet": 1.06
    },
    "5m/RETEST/SHORT": {
      "n": 675,
      "wrTP1": 53.5,
      "expR": 0.089,
      "pf": 1.2,
      "expRnet": 0.023,
      "pfNet": 1.05
    }
  },
  "2026-W45": {
    "15m/INV/SHORT": {
      "n": 1,
      "wrTP1": 100.0,
      "expR": 0.51,
      "pf": 99.0,
      "expRnet": 0.51,
      "pfNet": 99.0
    },
    "15m/RETEST/LONG": {
      "n": 336,
      "wrTP1": 46.1,
      "expR": 0.137,
      "pf": 1.28,
      "expRnet": 0.097,
      "pfNet": 1.19
    },
    "15m/RETEST/SHORT": {
      "n": 285,
      "wrTP1": 53.3,
      "expR": 0.36,
      "pf": 1.83,
      "expRnet": 0.328,
      "pfNet": 1.73
    },
    "1m/INV/LONG": {
      "n": 32,
      "wrTP1": 43.8,
      "expR": 0.149,
      "pf": 1.35,
      "expRnet": 0.061,
      "pfNet": 1.13
    },
    "1m/INV/SHORT": {
      "n": 44,
      "wrTP1": 47.7,
      "expR": 0.438,
      "pf": 2.28,
      "expRnet": 0.348,
      "pfNet": 1.95
    },
    "1m/RETEST/LONG": {
      "n": 1035,
      "wrTP1": 40.4,
      "expR": 0.071,
      "pf": 1.14,
      "expRnet": -0.029,
      "pfNet": 0.95
    },
    "1m/RETEST/SHORT": {
      "n": 1754,
      "wrTP1": 44.0,
      "expR": 0.046,
      "pf": 1.09,
      "expRnet": -0.059,
      "pfNet": 0.89
    },
    "29m/INV/LONG": {
      "n": 4,
      "wrTP1": 75.0,
      "expR": 0.365,
      "pf": 2.46,
      "expRnet": 0.362,
      "pfNet": 2.44
    },
    "29m/INV/SHORT": {
      "n": 1,
      "wrTP1": 100.0,
      "expR": 0.92,
      "pf": 99.0,
      "expRnet": 0.91,
      "pfNet": 99.0
    },
    "29m/RETEST/LONG": {
      "n": 168,
      "wrTP1": 51.8,
      "expR": 0.44,
      "pf": 2.04,
      "expRnet": 0.402,
      "pfNet": 1.91
    },
    "29m/RETEST/SHORT": {
      "n": 151,
      "wrTP1": 51.7,
      "expR": 0.313,
      "pf": 1.73,
      "expRnet": 0.288,
      "pfNet": 1.65
    },
    "2m/INV/LONG": {
      "n": 12,
      "wrTP1": 50.0,
      "expR": -0.033,
      "pf": 0.93,
      "expRnet": -0.109,
      "pfNet": 0.8
    },
    "2m/INV/SHORT": {
      "n": 16,
      "wrTP1": 43.8,
      "expR": -0.105,
      "pf": 0.77,
      "expRnet": -0.169,
      "pfNet": 0.65
    },
    "2m/RETEST/LONG": {
      "n": 502,
      "wrTP1": 43.0,
      "expR": 0.051,
      "pf": 1.1,
      "expRnet": -0.042,
      "pfNet": 0.92
    },
    "2m/RETEST/SHORT": {
      "n": 694,
      "wrTP1": 46.5,
      "expR": 0.097,
      "pf": 1.2,
      "expRnet": 0.009,
      "pfNet": 1.02
    },
    "3m/INV/LONG": {
      "n": 11,
      "wrTP1": 36.4,
      "expR": -0.293,
      "pf": 0.46,
      "expRnet": -0.343,
      "pfNet": 0.41
    },
    "3m/INV/SHORT": {
      "n": 11,
      "wrTP1": 72.7,
      "expR": 0.054,
      "pf": 1.2,
      "expRnet": 0.01,
      "pfNet": 1.03
    },
    "3m/RETEST/LONG": {
      "n": 1011,
      "wrTP1": 52.1,
      "expR": 0.105,
      "pf": 1.23,
      "expRnet": 0.015,
      "pfNet": 1.03
    },
    "3m/RETEST/SHORT": {
      "n": 831,
      "wrTP1": 55.4,
      "expR": 0.204,
      "pf": 1.49,
      "expRnet": 0.105,
      "pfNet": 1.23
    },
    "5m/INV/LONG": {
      "n": 2,
      "wrTP1": 0.0,
      "expR": -1.0,
      "pf": 0.0,
      "expRnet": -1.001,
      "pfNet": 0.0
    },
    "5m/INV/SHORT": {
      "n": 10,
      "wrTP1": 60.0,
      "expR": -0.067,
      "pf": 0.83,
      "expRnet": -0.091,
      "pfNet": 0.77
    },
    "5m/RETEST/LONG": {
      "n": 563,
      "wrTP1": 49.6,
      "expR": 0.087,
      "pf": 1.18,
      "expRnet": 0.069,
      "pfNet": 1.14
    },
    "5m/RETEST/SHORT": {
      "n": 569,
      "wrTP1": 53.1,
      "expR": 0.207,
      "pf": 1.47,
      "expRnet": 0.177,
      "pfNet": 1.39
    }
  },
  "2026-W46": {
    "15m/INV/SHORT": {
      "n": 2,
      "wrTP1": 50.0,
      "expR": 0.405,
      "pf": 1.81,
      "expRnet": 0.346,
      "pfNet": 1.64
    },
    "15m/RETEST/LONG": {
      "n": 295,
      "wrTP1": 55.3,
      "expR": 0.25,
      "pf": 1.6,
      "expRnet": 0.208,
      "pfNet": 1.48
    },
    "15m/RETEST/SHORT": {
      "n": 281,
      "wrTP1": 49.1,
      "expR": 0.089,
      "pf": 1.19,
      "expRnet": 0.029,
      "pfNet": 1.06
    },
    "1m/INV/LONG": {
      "n": 55,
      "wrTP1": 47.3,
      "expR": 0.266,
      "pf": 1.66,
      "expRnet": 0.144,
      "pfNet": 1.31
    },
    "1m/INV/SHORT": {
      "n": 41,
      "wrTP1": 51.2,
      "expR": 0.41,
      "pf": 2.14,
      "expRnet": 0.304,
      "pfNet": 1.74
    },
    "1m/RETEST/LONG": {
      "n": 1820,
      "wrTP1": 44.3,
      "expR": 0.103,
      "pf": 1.21,
      "expRnet": -0.021,
      "pfNet": 0.96
    },
    "1m/RETEST/SHORT": {
      "n": 1120,
      "wrTP1": 42.1,
      "expR": 0.018,
      "pf": 1.04,
      "expRnet": -0.104,
      "pfNet": 0.82
    },
    "29m/INV/SHORT": {
      "n": 1,
      "wrTP1": 0.0,
      "expR": -1.0,
      "pf": 0.0,
      "expRnet": -1.0,
      "pfNet": 0.0
    },
    "29m/RETEST/LONG": {
      "n": 162,
      "wrTP1": 53.7,
      "expR": 0.36,
      "pf": 1.91,
      "expRnet": 0.318,
      "pfNet": 1.77
    },
    "29m/RETEST/SHORT": {
      "n": 159,
      "wrTP1": 45.9,
      "expR": 0.151,
      "pf": 1.31,
      "expRnet": 0.079,
      "pfNet": 1.15
    },
    "2m/INV/LONG": {
      "n": 25,
      "wrTP1": 44.0,
      "expR": -0.179,
      "pf": 0.68,
      "expRnet": -0.238,
      "pfNet": 0.6
    },
    "2m/INV/SHORT": {
      "n": 11,
      "wrTP1": 63.6,
      "expR": 0.485,
      "pf": 2.62,
      "expRnet": 0.386,
      "pfNet": 2.14
    },
    "2m/RETEST/LONG": {
      "n": 858,
      "wrTP1": 49.4,
      "expR": 0.105,
      "pf": 1.22,
      "expRnet": -0.011,
      "pfNet": 0.98
    },
    "2m/RETEST/SHORT": {
      "n": 513,
      "wrTP1": 44.1,
      "expR": -0.079,
      "pf": 0.85,
      "expRnet": -0.183,
      "pfNet": 0.69
    },
    "3m/INV/LONG": {
      "n": 17,
      "wrTP1": 58.8,
      "expR": -0.022,
      "pf": 0.94,
      "expRnet": -0.079,
      "pfNet": 0.8
    },
    "3m/INV/SHORT": {
      "n": 4,
      "wrTP1": 75.0,
      "expR": 0.533,
      "pf": 99.0,
      "expRnet": 0.485,
      "pfNet": 99.0
    },
    "3m/RETEST/LONG": {
      "n": 1033,
      "wrTP1": 54.1,
      "expR": 0.117,
      "pf": 1.27,
      "expRnet": 0.013,
      "pfNet": 1.03
    },
    "3m/RETEST/SHORT": {
      "n": 811,
      "wrTP1": 48.1,
      "expR": 0.033,
      "pf": 1.07,
      "expRnet": -0.084,
      "pfNet": 0.84
    },
    "5m/INV/LONG": {
      "n": 11,
      "wrTP1": 54.5,
      "expR": -0.028,
      "pf": 0.94,
      "expRnet": -0.064,
      "pfNet": 0.86
    },
    "5m/INV/SHORT": {
      "n": 4,
      "wrTP1": 100.0,
      "expR": 0.477,
      "pf": 99.0,
      "expRnet": 0.477,
      "pfNet": 99.0
    },
    "5m/RETEST/LONG": {
      "n": 789,
      "wrTP1": 52.9,
      "expR": 0.169,
      "pf": 1.38,
      "expRnet": 0.126,
      "pfNet": 1.27
    },
    "5m/RETEST/SHORT": {
      "n": 504,
      "wrTP1": 49.0,
      "expR": 0.093,
      "pf": 1.2,
      "expRnet": 0.058,
      "pfNet": 1.12
    }
  },
  "2026-W47": {
    "15m/INV/LONG": {
      "n": 6,
      "wrTP1": 83.3,
      "expR": 0.523,
      "pf": 4.14,
      "expRnet": 0.491,
      "pfNet": 3.87
    },
    "15m/INV/SHORT": {
      "n": 1,
      "wrTP1": 100.0,
      "expR": 1.17,
      "pf": 99.0,
      "expRnet": 1.17,
      "pfNet": 99.0
    },
    "15m/RETEST/LONG": {
      "n": 381,
      "wrTP1": 53.0,
      "expR": 0.095,
      "pf": 1.21,
      "expRnet": 0.05,
      "pfNet": 1.1
    },
    "15m/RETEST/SHORT": {
      "n": 255,
      "wrTP1": 58.0,
      "expR": 0.357,
      "pf": 1.97,
      "expRnet": 0.308,
      "pfNet": 1.8
    },
    "1m/INV/LONG": {
      "n": 21,
      "wrTP1": 28.6,
      "expR": 0.031,
      "pf": 1.06,
      "expRnet": -0.057,
      "pfNet": 0.9
    },
    "1m/INV/SHORT": {
      "n": 77,
      "wrTP1": 49.4,
      "expR": 0.193,
      "pf": 1.51,
      "expRnet": 0.105,
      "pfNet": 1.25
    },
    "1m/RETEST/LONG": {
      "n": 487,
      "wrTP1": 36.8,
      "expR": -0.078,
      "pf": 0.86,
      "expRnet": -0.184,
      "pfNet": 0.7
    },
    "1m/RETEST/SHORT": {
      "n": 3512,
      "wrTP1": 45.2,
      "expR": 0.131,
      "pf": 1.27,
      "expRnet": 0.038,
      "pfNet": 1.07
    },
    "29m/INV/LONG": {
      "n": 3,
      "wrTP1": 33.3,
      "expR": -0.33,
      "pf": 0.34,
      "expRnet": -0.343,
      "pfNet": 0.33
    },
    "29m/INV/SHORT": {
      "n": 3,
      "wrTP1": 100.0,
      "expR": 0.903,
      "pf": 99.0,
      "expRnet": 0.885,
      "pfNet": 99.0
    },
    "29m/RETEST/LONG": {
      "n": 104,
      "wrTP1": 47.1,
      "expR": 0.059,
      "pf": 1.11,
      "expRnet": 0.027,
      "pfNet": 1.05
    },
    "29m/RETEST/SHORT": {
      "n": 127,
      "wrTP1": 44.1,
      "expR": 0.207,
      "pf": 1.43,
      "expRnet": 0.172,
      "pfNet": 1.34
    },
    "2m/INV/LONG": {
      "n": 7,
      "wrTP1": 42.9,
      "expR": 0.066,
      "pf": 1.17,
      "expRnet": -0.006,
      "pfNet": 0.99
    },
    "2m/INV/SHORT": {
      "n": 27,
      "wrTP1": 66.7,
      "expR": 0.554,
      "pf": 3.49,
      "expRnet": 0.498,
      "pfNet": 3.05
    },
    "2m/RETEST/LONG": {
      "n": 210,
      "wrTP1": 38.1,
      "expR": -0.2,
      "pf": 0.66,
      "expRnet": -0.297,
      "pfNet": 0.54
    },
    "2m/RETEST/SHORT": {
      "n": 1589,
      "wrTP1": 48.4,
      "expR": 0.072,
      "pf": 1.15,
      "expRnet": -0.012,
      "pfNet": 0.98
    },
    "3m/INV/LONG": {
      "n": 6,
      "wrTP1": 66.7,
      "expR": 0.54,
      "pf": 99.0,
      "expRnet": 0.472,
      "pfNet": 99.0
    },
    "3m/INV/SHORT": {
      "n": 13,
      "wrTP1": 76.9,
      "expR": 0.231,
      "pf": 2.0,
      "expRnet": 0.192,
      "pfNet": 1.8
    },
    "3m/RETEST/LONG": {
      "n": 1036,
      "wrTP1": 45.9,
      "expR": -0.021,
      "pf": 0.96,
      "expRnet": -0.125,
      "pfNet": 0.78
    },
    "3m/RETEST/SHORT": {
      "n": 1041,
      "wrTP1": 55.4,
      "expR": 0.137,
      "pf": 1.33,
      "expRnet": 0.047,
      "pfNet": 1.1
    },
    "5m/INV/LONG": {
      "n": 6,
      "wrTP1": 83.3,
      "expR": 0.58,
      "pf": 99.0,
      "expRnet": 0.578,
      "pfNet": 99.0
    },
    "5m/INV/SHORT": {
      "n": 9,
      "wrTP1": 44.4,
      "expR": -0.349,
      "pf": 0.37,
      "expRnet": -0.41,
      "pfNet": 0.31
    },
    "5m/RETEST/LONG": {
      "n": 457,
      "wrTP1": 49.0,
      "expR": 0.08,
      "pf": 1.16,
      "expRnet": 0.064,
      "pfNet": 1.13
    },
    "5m/RETEST/SHORT": {
      "n": 861,
      "wrTP1": 54.8,
      "expR": 0.189,
      "pf": 1.45,
      "expRnet": 0.153,
      "pfNet": 1.35
    }
  },
  "2026-W48": {
    "15m/INV/LONG": {
      "n": 2,
      "wrTP1": 100.0,
      "expR": 0.45,
      "pf": 99.0,
      "expRnet": 0.414,
      "pfNet": 99.0
    },
    "15m/INV/SHORT": {
      "n": 3,
      "wrTP1": 33.3,
      "expR": -0.353,
      "pf": 0.47,
      "expRnet": -0.378,
      "pfNet": 0.44
    },
    "15m/RETEST/LONG": {
      "n": 435,
      "wrTP1": 55.4,
      "expR": 0.177,
      "pf": 1.42,
      "expRnet": 0.137,
      "pfNet": 1.31
    },
    "15m/RETEST/SHORT": {
      "n": 332,
      "wrTP1": 52.1,
      "expR": 0.176,
      "pf": 1.4,
      "expRnet": 0.147,
      "pfNet": 1.32
    },
    "1m/INV/LONG": {
      "n": 72,
      "wrTP1": 38.9,
      "expR": -0.007,
      "pf": 0.98,
      "expRnet": -0.116,
      "pfNet": 0.78
    },
    "1m/INV/SHORT": {
      "n": 27,
      "wrTP1": 59.3,
      "expR": 0.007,
      "pf": 1.02,
      "expRnet": -0.063,
      "pfNet": 0.85
    },
    "1m/RETEST/LONG": {
      "n": 2147,
      "wrTP1": 42.1,
      "expR": -0.019,
      "pf": 0.96,
      "expRnet": -0.147,
      "pfNet": 0.74
    },
    "1m/RETEST/SHORT": {
      "n": 1040,
      "wrTP1": 49.1,
      "expR": 0.145,
      "pf": 1.33,
      "expRnet": 0.053,
      "pfNet": 1.11
    },
    "29m/INV/LONG": {
      "n": 2,
      "wrTP1": 100.0,
      "expR": 0.66,
      "pf": 99.0,
      "expRnet": 0.652,
      "pfNet": 99.0
    },
    "29m/RETEST/LONG": {
      "n": 197,
      "wrTP1": 54.8,
      "expR": 0.269,
      "pf": 1.68,
      "expRnet": 0.235,
      "pfNet": 1.57
    },
    "29m/RETEST/SHORT": {
      "n": 147,
      "wrTP1": 51.7,
      "expR": 0.082,
      "pf": 1.18,
      "expRnet": 0.056,
      "pfNet": 1.12
    },
    "2m/INV/LONG": {
      "n": 25,
      "wrTP1": 48.0,
      "expR": 0.014,
      "pf": 1.03,
      "expRnet": -0.061,
      "pfNet": 0.86
    },
    "2m/INV/SHORT": {
      "n": 10,
      "wrTP1": 60.0,
      "expR": 0.114,
      "pf": 1.28,
      "expRnet": 0.046,
      "pfNet": 1.11
    },
    "2m/RETEST/LONG": {
      "n": 845,
      "wrTP1": 44.4,
      "expR": 0.042,
      "pf": 1.08,
      "expRnet": -0.066,
      "pfNet": 0.88
    },
    "2m/RETEST/SHORT": {
      "n": 445,
      "wrTP1": 49.9,
      "expR": 0.033,
      "pf": 1.07,
      "expRnet": -0.048,
      "pfNet": 0.91
    },
    "3m/INV/LONG": {
      "n": 12,
      "wrTP1": 58.3,
      "expR": -0.215,
      "pf": 0.48,
      "expRnet": -0.268,
      "pfNet": 0.38
    },
    "3m/INV/SHORT": {
      "n": 5,
      "wrTP1": 80.0,
      "expR": 0.154,
      "pf": 1.77,
      "expRnet": 0.118,
      "pfNet": 1.55
    },
    "3m/RETEST/LONG": {
      "n": 964,
      "wrTP1": 56.4,
      "expR": 0.179,
      "pf": 1.44,
      "expRnet": 0.075,
      "pfNet": 1.16
    },
    "3m/RETEST/SHORT": {
      "n": 831,
      "wrTP1": 52.5,
      "expR": 0.092,
      "pf": 1.2,
      "expRnet": -0.01,
      "pfNet": 0.98
    },
    "5m/INV/LONG": {
      "n": 7,
      "wrTP1": 85.7,
      "expR": 0.429,
      "pf": 4.0,
      "expRnet": 0.399,
      "pfNet": 3.79
    },
    "5m/INV/SHORT": {
      "n": 4,
      "wrTP1": 25.0,
      "expR": -0.713,
      "pf": 0.05,
      "expRnet": -0.749,
      "pfNet": 0.03
    },
    "5m/RETEST/LONG": {
      "n": 872,
      "wrTP1": 52.4,
      "expR": 0.102,
      "pf": 1.23,
      "expRnet": 0.075,
      "pfNet": 1.16
    },
    "5m/RETEST/SHORT": {
      "n": 552,
      "wrTP1": 57.8,
      "expR": 0.189,
      "pf": 1.47,
      "expRnet": 0.162,
      "pfNet": 1.39
    }
  },
  "2026-W49": {
    "10m/INV/LONG": {
      "n": 3,
      "wrTP1": 100.0,
      "expR": 1.533,
      "pf": 99.0,
      "expRnet": 1.504,
      "pfNet": 99.0
    },
    "10m/INV/SHORT": {
      "n": 1,
      "wrTP1": 0.0,
      "expR": -1.0,
      "pf": 0.0,
      "expRnet": -1.002,
      "pfNet": 0.0
    },
    "10m/RETEST/LONG": {
      "n": 200,
      "wrTP1": 51.0,
      "expR": 0.064,
      "pf": 1.13,
      "expRnet": 0.031,
      "pfNet": 1.06
    },
    "10m/RETEST/SHORT": {
      "n": 189,
      "wrTP1": 51.3,
      "expR": 0.449,
      "pf": 1.96,
      "expRnet": 0.426,
      "pfNet": 1.89
    },
    "15m/INV/LONG": {
      "n": 2,
      "wrTP1": 100.0,
      "expR": 1.005,
      "pf": 99.0,
      "expRnet": 0.978,
      "pfNet": 99.0
    },
    "15m/INV/SHORT": {
      "n": 2,
      "wrTP1": 50.0,
      "expR": -0.425,
      "pf": 0.15,
      "expRnet": -0.464,
      "pfNet": 0.07
    },
    "15m/RETEST/LONG": {
      "n": 186,
      "wrTP1": 46.2,
      "expR": -0.032,
      "pf": 0.94,
      "expRnet": -0.066,
      "pfNet": 0.88
    },
    "15m/RETEST/SHORT": {
      "n": 159,
      "wrTP1": 50.3,
      "expR": 0.078,
      "pf": 1.16,
      "expRnet": 0.048,
      "pfNet": 1.1
    },
    "240m/INV/LONG": {
      "n": 1,
      "wrTP1": 100.0,
      "expR": 1.64,
      "pf": 99.0,
      "expRnet": 1.604,
      "pfNet": 99.0
    },
    "240m/INV/SHORT": {
      "n": 1,
      "wrTP1": 0.0,
      "expR": -1.0,
      "pf": 0.0,
      "expRnet": -1.062,
      "pfNet": 0.0
    },
    "240m/RETEST/LONG": {
      "n": 22,
      "wrTP1": 45.5,
      "expR": 0.569,
      "pf": 2.38,
      "expRnet": 0.503,
      "pfNet": 2.14
    },
    "240m/RETEST/SHORT": {
      "n": 6,
      "wrTP1": 50.0,
      "expR": 0.6,
      "pf": 2.2,
      "expRnet": 0.567,
      "pfNet": 2.13
    },
    "29m/INV/SHORT": {
      "n": 1,
      "wrTP1": 100.0,
      "expR": 0.3,
      "pf": 99.0,
      "expRnet": 0.261,
      "pfNet": 99.0
    },
    "29m/RETEST/LONG": {
      "n": 87,
      "wrTP1": 44.8,
      "expR": -0.105,
      "pf": 0.8,
      "expRnet": -0.133,
      "pfNet": 0.76
    },
    "29m/RETEST/SHORT": {
      "n": 92,
      "wrTP1": 38.0,
      "expR": 0.034,
      "pf": 1.06,
      "expRnet": 0.003,
      "pfNet": 1.0
    },
    "2m/INV/LONG": {
      "n": 6,
      "wrTP1": 33.3,
      "expR": -0.37,
      "pf": 0.44,
      "expRnet": -0.429,
      "pfNet": 0.38
    },
    "2m/RETEST/LONG": {
      "n": 432,
      "wrTP1": 48.6,
      "expR": 0.009,
      "pf": 1.02,
      "expRnet": -0.072,
      "pfNet": 0.86
    },
    "2m/RETEST/SHORT": {
      "n": 137,
      "wrTP1": 42.3,
      "expR": -0.076,
      "pf": 0.86,
      "expRnet": -0.153,
      "pfNet": 0.75
    },
    "3m/INV/LONG": {
      "n": 15,
      "wrTP1": 53.3,
      "expR": 0.019,
      "pf": 1.05,
      "expRnet": -0.031,
      "pfNet": 0.93
    },
    "3m/INV/SHORT": {
      "n": 12,
      "wrTP1": 50.0,
      "expR": -0.209,
      "pf": 0.58,
      "expRnet": -0.239,
      "pfNet": 0.53
    },
    "3m/RETEST/LONG": {
      "n": 1035,
      "wrTP1": 52.9,
      "expR": 0.144,
      "pf": 1.33,
      "expRnet": 0.074,
      "pfNet": 1.16
    },
    "3m/RETEST/SHORT": {
      "n": 571,
      "wrTP1": 48.9,
      "expR": 0.121,
      "pf": 1.24,
      "expRnet": 0.073,
      "pfNet": 1.14
    },
    "5m/INV/LONG": {
      "n": 8,
      "wrTP1": 50.0,
      "expR": -0.127,
      "pf": 0.74,
      "expRnet": -0.157,
      "pfNet": 0.7
    },
    "5m/INV/SHORT": {
      "n": 6,
      "wrTP1": 33.3,
      "expR": -0.433,
      "pf": 0.35,
      "expRnet": -0.458,
      "pfNet": 0.34
    },
    "5m/RETEST/LONG": {
      "n": 583,
      "wrTP1": 51.6,
      "expR": 0.145,
      "pf": 1.32,
      "expRnet": 0.085,
      "pfNet": 1.18
    },
    "5m/RETEST/SHORT": {
      "n": 411,
      "wrTP1": 50.6,
      "expR": 0.123,
      "pf": 1.25,
      "expRnet": 0.075,
      "pfNet": 1.15
    },
    "60m/INV/LONG": {
      "n": 2,
      "wrTP1": 50.0,
      "expR": -0.005,
      "pf": 0.99,
      "expRnet": -0.007,
      "pfNet": 0.99
    },
    "60m/RETEST/LONG": {
      "n": 41,
      "wrTP1": 53.7,
      "expR": 0.457,
      "pf": 2.04,
      "expRnet": 0.423,
      "pfNet": 1.93
    },
    "60m/RETEST/SHORT": {
      "n": 49,
      "wrTP1": 28.6,
      "expR": -0.346,
      "pf": 0.5,
      "expRnet": -0.371,
      "pfNet": 0.47
    }
  },
  "2026-W50": {
    "10m/INV/LONG": {
      "n": 5,
      "wrTP1": 60.0,
      "expR": 0.014,
      "pf": 1.03,
      "expRnet": -0.032,
      "pfNet": 0.92
    },
    "10m/INV/SHORT": {
      "n": 5,
      "wrTP1": 20.0,
      "expR": -0.68,
      "pf": 0.15,
      "expRnet": -0.71,
      "pfNet": 0.14
    },
    "10m/RETEST/LONG": {
      "n": 241,
      "wrTP1": 49.0,
      "expR": -0.094,
      "pf": 0.81,
      "expRnet": -0.128,
      "pfNet": 0.75
    },
    "10m/RETEST/SHORT": {
      "n": 205,
      "wrTP1": 45.4,
      "expR": -0.074,
      "pf": 0.86,
      "expRnet": -0.116,
      "pfNet": 0.78
    },
    "15m/INV/SHORT": {
      "n": 2,
      "wrTP1": 100.0,
      "expR": 0.7,
      "pf": 99.0,
      "expRnet": 0.669,
      "pfNet": 99.0
    },
    "15m/RETEST/LONG": {
      "n": 151,
      "wrTP1": 52.3,
      "expR": -0.033,
      "pf": 0.93,
      "expRnet": -0.065,
      "pfNet": 0.86
    },
    "15m/RETEST/SHORT": {
      "n": 127,
      "wrTP1": 51.2,
      "expR": 0.11,
      "pf": 1.24,
      "expRnet": 0.078,
      "pfNet": 1.17
    },
    "240m/RETEST/LONG": {
      "n": 23,
      "wrTP1": 30.4,
      "expR": 0.111,
      "pf": 1.22,
      "expRnet": 0.063,
      "pfNet": 1.12
    },
    "240m/RETEST/SHORT": {
      "n": 9,
      "wrTP1": 0.0,
      "expR": -1.0,
      "pf": 0.0,
      "expRnet": -1.061,
      "pfNet": 0.0
    },
    "29m/INV/LONG": {
      "n": 3,
      "wrTP1": 33.3,
      "expR": -0.593,
      "pf": 0.11,
      "expRnet": -0.651,
      "pfNet": 0.05
    },
    "29m/INV/SHORT": {
      "n": 1,
      "wrTP1": 100.0,
      "expR": 1.08,
      "pf": 99.0,
      "expRnet": 1.043,
      "pfNet": 99.0
    },
    "29m/RETEST/LONG": {
      "n": 71,
      "wrTP1": 46.5,
      "expR": -0.041,
      "pf": 0.92,
      "expRnet": -0.063,
      "pfNet": 0.88
    },
    "29m/RETEST/SHORT": {
      "n": 49,
      "wrTP1": 44.9,
      "expR": 0.209,
      "pf": 1.47,
      "expRnet": 0.184,
      "pfNet": 1.4
    },
    "2m/INV/LONG": {
      "n": 3,
      "wrTP1": 33.3,
      "expR": -0.58,
      "pf": 0.13,
      "expRnet": -0.612,
      "pfNet": 0.12
    },
    "2m/INV/SHORT": {
      "n": 6,
      "wrTP1": 66.7,
      "expR": 0.067,
      "pf": 1.53,
      "expRnet": 0.034,
      "pfNet": 1.25
    },
    "2m/RETEST/LONG": {
      "n": 228,
      "wrTP1": 47.8,
      "expR": 0.103,
      "pf": 1.22,
      "expRnet": 0.042,
      "pfNet": 1.09
    },
    "2m/RETEST/SHORT": {
      "n": 234,
      "wrTP1": 45.3,
      "expR": -0.051,
      "pf": 0.9,
      "expRnet": -0.123,
      "pfNet": 0.76
    },
    "3m/INV/LONG": {
      "n": 8,
      "wrTP1": 75.0,
      "expR": -0.024,
      "pf": 0.91,
      "expRnet": -0.037,
      "pfNet": 0.85
    },
    "3m/INV/SHORT": {
      "n": 12,
      "wrTP1": 33.3,
      "expR": -0.352,
      "pf": 0.47,
      "expRnet": -0.43,
      "pfNet": 0.38
    },
    "3m/RETEST/LONG": {
      "n": 715,
      "wrTP1": 46.2,
      "expR": 0.007,
      "pf": 1.01,
      "expRnet": -0.039,
      "pfNet": 0.93
    },
    "3m/RETEST/SHORT": {
      "n": 681,
      "wrTP1": 46.3,
      "expR": -0.037,
      "pf": 0.93,
      "expRnet": -0.105,
      "pfNet": 0.8
    },
    "5m/INV/LONG": {
      "n": 6,
      "wrTP1": 50.0,
      "expR": 0.015,
      "pf": 1.03,
      "expRnet": -0.011,
      "pfNet": 0.98
    },
    "5m/INV/SHORT": {
      "n": 10,
      "wrTP1": 30.0,
      "expR": -0.47,
      "pf": 0.29,
      "expRnet": -0.523,
      "pfNet": 0.25
    },
    "5m/RETEST/LONG": {
      "n": 437,
      "wrTP1": 47.1,
      "expR": -0.009,
      "pf": 0.98,
      "expRnet": -0.055,
      "pfNet": 0.89
    },
    "5m/RETEST/SHORT": {
      "n": 383,
      "wrTP1": 43.9,
      "expR": -0.074,
      "pf": 0.86,
      "expRnet": -0.132,
      "pfNet": 0.77
    },
    "60m/RETEST/LONG": {
      "n": 45,
      "wrTP1": 33.3,
      "expR": -0.317,
      "pf": 0.48,
      "expRnet": -0.336,
      "pfNet": 0.46
    },
    "60m/RETEST/SHORT": {
      "n": 36,
      "wrTP1": 33.3,
      "expR": -0.291,
      "pf": 0.51,
      "expRnet": -0.31,
      "pfNet": 0.49
    }
  },
  "2026-W51": {
    "10m/INV/LONG": {
      "n": 5,
      "wrTP1": 40.0,
      "expR": -0.033,
      "pf": 0.9,
      "expRnet": -0.058,
      "pfNet": 0.83
    },
    "10m/INV/SHORT": {
      "n": 1,
      "wrTP1": 0.0,
      "expR": -1.0,
      "pf": 0.0,
      "expRnet": -1.0,
      "pfNet": 0.0
    },
    "10m/RETEST/LONG": {
      "n": 233,
      "wrTP1": 46.4,
      "expR": 0.222,
      "pf": 1.47,
      "expRnet": 0.171,
      "pfNet": 1.34
    },
    "10m/RETEST/SHORT": {
      "n": 182,
      "wrTP1": 46.7,
      "expR": 0.031,
      "pf": 1.06,
      "expRnet": 0.001,
      "pfNet": 1.0
    },
    "15m/INV/LONG": {
      "n": 3,
      "wrTP1": 33.3,
      "expR": -0.557,
      "pf": 0.17,
      "expRnet": -0.609,
      "pfNet": 0.15
    },
    "15m/RETEST/LONG": {
      "n": 156,
      "wrTP1": 42.9,
      "expR": 0.314,
      "pf": 1.65,
      "expRnet": 0.266,
      "pfNet": 1.53
    },
    "15m/RETEST/SHORT": {
      "n": 100,
      "wrTP1": 42.0,
      "expR": 0.14,
      "pf": 1.26,
      "expRnet": 0.1,
      "pfNet": 1.18
    },
    "240m/RETEST/LONG": {
      "n": 14,
      "wrTP1": 21.4,
      "expR": 0.288,
      "pf": 1.72,
      "expRnet": 0.244,
      "pfNet": 1.58
    },
    "240m/RETEST/SHORT": {
      "n": 6,
      "wrTP1": 33.3,
      "expR": 1.186,
      "pf": 2.98,
      "expRnet": 1.151,
      "pfNet": 2.89
    },
    "29m/INV/SHORT": {
      "n": 1,
      "wrTP1": 100.0,
      "expR": 0.87,
      "pf": 99.0,
      "expRnet": 0.838,
      "pfNet": 99.0
    },
    "29m/RETEST/LONG": {
      "n": 109,
      "wrTP1": 45.0,
      "expR": 0.17,
      "pf": 1.42,
      "expRnet": 0.132,
      "pfNet": 1.31
    },
    "29m/RETEST/SHORT": {
      "n": 56,
      "wrTP1": 37.5,
      "expR": 0.101,
      "pf": 1.19,
      "expRnet": 0.073,
      "pfNet": 1.13
    },
    "2m/INV/LONG": {
      "n": 14,
      "wrTP1": 50.0,
      "expR": -0.052,
      "pf": 0.88,
      "expRnet": -0.121,
      "pfNet": 0.73
    },
    "2m/INV/SHORT": {
      "n": 1,
      "wrTP1": 100.0,
      "expR": 0.4,
      "pf": 99.0,
      "expRnet": 0.369,
      "pfNet": 99.0
    },
    "2m/RETEST/LONG": {
      "n": 417,
      "wrTP1": 45.8,
      "expR": 0.104,
      "pf": 1.22,
      "expRnet": 0.015,
      "pfNet": 1.03
    },
    "2m/RETEST/SHORT": {
      "n": 134,
      "wrTP1": 44.8,
      "expR": 0.02,
      "pf": 1.04,
      "expRnet": -0.039,
      "pfNet": 0.93
    },
    "3m/INV/LONG": {
      "n": 19,
      "wrTP1": 73.7,
      "expR": 0.333,
      "pf": 2.26,
      "expRnet": 0.29,
      "pfNet": 2.06
    },
    "3m/INV/SHORT": {
      "n": 16,
      "wrTP1": 56.2,
      "expR": -0.056,
      "pf": 0.87,
      "expRnet": -0.089,
      "pfNet": 0.8
    },
    "3m/RETEST/LONG": {
      "n": 1031,
      "wrTP1": 46.8,
      "expR": 0.098,
      "pf": 1.2,
      "expRnet": 0.021,
      "pfNet": 1.04
    },
    "3m/RETEST/SHORT": {
      "n": 621,
      "wrTP1": 49.0,
      "expR": 0.091,
      "pf": 1.19,
      "expRnet": 0.036,
      "pfNet": 1.07
    },
    "5m/INV/LONG": {
      "n": 5,
      "wrTP1": 60.0,
      "expR": 0.14,
      "pf": 1.56,
      "expRnet": 0.126,
      "pfNet": 1.5
    },
    "5m/INV/SHORT": {
      "n": 6,
      "wrTP1": 83.3,
      "expR": 0.277,
      "pf": 2.66,
      "expRnet": 0.248,
      "pfNet": 2.43
    },
    "5m/RETEST/LONG": {
      "n": 515,
      "wrTP1": 46.8,
      "expR": 0.109,
      "pf": 1.23,
      "expRnet": 0.052,
      "pfNet": 1.1
    },
    "5m/RETEST/SHORT": {
      "n": 338,
      "wrTP1": 46.2,
      "expR": -0.072,
      "pf": 0.86,
      "expRnet": -0.111,
      "pfNet": 0.8
    },
    "60m/INV/SHORT": {
      "n": 1,
      "wrTP1": 100.0,
      "expR": 3.91,
      "pf": 99.0,
      "expRnet": 3.904,
      "pfNet": 99.0
    },
    "60m/RETEST/LONG": {
      "n": 60,
      "wrTP1": 41.7,
      "expR": 0.321,
      "pf": 1.82,
      "expRnet": 0.291,
      "pfNet": 1.74
    },
    "60m/RETEST/SHORT": {
      "n": 26,
      "wrTP1": 26.9,
      "expR": -0.028,
      "pf": 0.96,
      "expRnet": -0.051,
      "pfNet": 0.93
    }
  },
  "2026-W52": {
    "10m/INV/LONG": {
      "n": 4,
      "wrTP1": 75.0,
      "expR": 0.443,
      "pf": 99.0,
      "expRnet": 0.422,
      "pfNet": 99.0
    },
    "10m/RETEST/LONG": {
      "n": 174,
      "wrTP1": 58.0,
      "expR": 0.2,
      "pf": 1.54,
      "expRnet": 0.145,
      "pfNet": 1.37
    },
    "10m/RETEST/SHORT": {
      "n": 119,
      "wrTP1": 52.9,
      "expR": 0.198,
      "pf": 1.44,
      "expRnet": 0.149,
      "pfNet": 1.31
    },
    "15m/INV/SHORT": {
      "n": 1,
      "wrTP1": 0.0,
      "expR": -1.0,
      "pf": 0.0,
      "expRnet": -1.038,
      "pfNet": 0.0
    },
    "15m/RETEST/LONG": {
      "n": 135,
      "wrTP1": 50.4,
      "expR": -0.029,
      "pf": 0.94,
      "expRnet": -0.083,
      "pfNet": 0.83
    },
    "15m/RETEST/SHORT": {
      "n": 82,
      "wrTP1": 48.8,
      "expR": 0.325,
      "pf": 1.66,
      "expRnet": 0.275,
      "pfNet": 1.53
    },
    "240m/RETEST/LONG": {
      "n": 20,
      "wrTP1": 30.0,
      "expR": 0.268,
      "pf": 1.5,
      "expRnet": 0.223,
      "pfNet": 1.39
    },
    "240m/RETEST/SHORT": {
      "n": 7,
      "wrTP1": 57.1,
      "expR": 2.692,
      "pf": 14.46,
      "expRnet": 2.616,
      "pfNet": 12.34
    },
    "29m/INV/LONG": {
      "n": 4,
      "wrTP1": 50.0,
      "expR": -0.117,
      "pf": 0.65,
      "expRnet": -0.178,
      "pfNet": 0.49
    },
    "29m/RETEST/LONG": {
      "n": 76,
      "wrTP1": 57.9,
      "expR": 0.347,
      "pf": 1.91,
      "expRnet": 0.31,
      "pfNet": 1.79
    },
    "29m/RETEST/SHORT": {
      "n": 43,
      "wrTP1": 48.8,
      "expR": 0.098,
      "pf": 1.23,
      "expRnet": 0.056,
      "pfNet": 1.12
    },
    "2m/INV/LONG": {
      "n": 2,
      "wrTP1": 100.0,
      "expR": 0.235,
      "pf": 99.0,
      "expRnet": 0.079,
      "pfNet": 99.0
    },
    "2m/INV/SHORT": {
      "n": 2,
      "wrTP1": 50.0,
      "expR": 0.94,
      "pf": 99.0,
      "expRnet": 0.896,
      "pfNet": 99.0
    },
    "2m/RETEST/LONG": {
      "n": 305,
      "wrTP1": 53.8,
      "expR": 0.283,
      "pf": 1.67,
      "expRnet": 0.137,
      "pfNet": 1.28
    },
    "2m/RETEST/SHORT": {
      "n": 92,
      "wrTP1": 48.9,
      "expR": 0.232,
      "pf": 1.48,
      "expRnet": 0.121,
      "pfNet": 1.23
    },
    "3m/INV/LONG": {
      "n": 16,
      "wrTP1": 62.5,
      "expR": 1.002,
      "pf": 6.35,
      "expRnet": 0.951,
      "pfNet": 5.53
    },
    "3m/INV/SHORT": {
      "n": 6,
      "wrTP1": 33.3,
      "expR": -0.048,
      "pf": 0.9,
      "expRnet": -0.124,
      "pfNet": 0.78
    },
    "3m/RETEST/LONG": {
      "n": 876,
      "wrTP1": 51.8,
      "expR": 0.095,
      "pf": 1.21,
      "expRnet": 0.009,
      "pfNet": 1.02
    },
    "3m/RETEST/SHORT": {
      "n": 385,
      "wrTP1": 52.5,
      "expR": 0.266,
      "pf": 1.6,
      "expRnet": 0.192,
      "pfNet": 1.41
    },
    "5m/INV/LONG": {
      "n": 11,
      "wrTP1": 54.5,
      "expR": 0.073,
      "pf": 1.2,
      "expRnet": 0.048,
      "pfNet": 1.13
    },
    "5m/INV/SHORT": {
      "n": 9,
      "wrTP1": 33.3,
      "expR": -0.477,
      "pf": 0.28,
      "expRnet": -0.5,
      "pfNet": 0.26
    },
    "5m/RETEST/LONG": {
      "n": 470,
      "wrTP1": 55.1,
      "expR": 0.264,
      "pf": 1.63,
      "expRnet": 0.195,
      "pfNet": 1.43
    },
    "5m/RETEST/SHORT": {
      "n": 248,
      "wrTP1": 48.8,
      "expR": 0.136,
      "pf": 1.28,
      "expRnet": 0.077,
      "pfNet": 1.15
    },
    "60m/RETEST/LONG": {
      "n": 37,
      "wrTP1": 48.6,
      "expR": 0.07,
      "pf": 1.15,
      "expRnet": 0.051,
      "pfNet": 1.11
    },
    "60m/RETEST/SHORT": {
      "n": 23,
      "wrTP1": 30.4,
      "expR": -0.309,
      "pf": 0.55,
      "expRnet": -0.336,
      "pfNet": 0.52
    }
  }
}
```

## Modelo P(TP1) (in-sample)
```json
{
  "fitted": true,
  "n": 94326,
  "brier": 0.2221,
  "bias": -0.054,
  "coefficients": [
    {
      "feature": "rr1",
      "weight": -1.189
    },
    {
      "feature": "stretchAtr",
      "weight": -0.081
    },
    {
      "feature": "atrPctUsed",
      "weight": -0.045
    },
    {
      "feature": "nearTk",
      "weight": -0.031
    },
    {
      "feature": "hourNY",
      "weight": 0.031
    },
    {
      "feature": "aligned",
      "weight": -0.021
    },
    {
      "feature": "rvol",
      "weight": 0.011
    },
    {
      "feature": "chopIdx",
      "weight": -0.011
    },
    {
      "feature": "biasScore",
      "weight": -0.009
    },
    {
      "feature": "entryZoneTk",
      "weight": -0.008
    },
    {
      "feature": "structDir",
      "weight": 0.005
    },
    {
      "feature": "nearEdge",
      "weight": -0.002
    },
    {
      "feature": "emaStack",
      "weight": -0.001
    }
  ],
  "calibration_deciles": [
    {
      "bin": 0,
      "pred": 0.168,
      "actual": 0.186,
      "n": 9432
    },
    {
      "bin": 1,
      "pred": 0.369,
      "actual": 0.326,
      "n": 9433
    },
    {
      "bin": 2,
      "pred": 0.451,
      "actual": 0.336,
      "n": 9432
    },
    {
      "bin": 3,
      "pred": 0.499,
      "actual": 0.421,
      "n": 9433
    },
    {
      "bin": 4,
      "pred": 0.538,
      "actual": 0.519,
      "n": 9433
    },
    {
      "bin": 5,
      "pred": 0.568,
      "actual": 0.574,
      "n": 9432
    },
    {
      "bin": 6,
      "pred": 0.592,
      "actual": 0.609,
      "n": 9433
    },
    {
      "bin": 7,
      "pred": 0.613,
      "actual": 0.655,
      "n": 9432
    },
    {
      "bin": 8,
      "pred": 0.633,
      "actual": 0.696,
      "n": 9433
    },
    {
      "bin": 9,
      "pred": 0.661,
      "actual": 0.757,
      "n": 9433
    }
  ],
  "note": "in-sample; interpretar signo/magnitud, no como verdad fuera de muestra hasta 200+"
}
```

## Walk-forward (fuera de muestra = el numero que cuenta)
```json
{
  "ready": true,
  "trainN": 93539,
  "testN": 7217,
  "testWeeks": [
    "2026-W51",
    "2026-W52"
  ],
  "model_oos_brier": 0.2216,
  "model_oos_n": 7217,
  "best_scheme_in_sample": {
    "scheme": "fixed_2R",
    "trainExpR": 0.069
  },
  "best_scheme_oos_expR": 0.128
}
```

## Significancia por segmento (bootstrap + FDR 10%)
```json
{
  "10m/INV/LONG": {
    "expR": 0.421,
    "ci90": [
      0.037,
      0.935
    ],
    "p_mean_le_0": 0.037,
    "expRnet": 0.389,
    "ci90net": [
      0.002,
      0.903
    ],
    "p_net_le_0": 0.049,
    "n": 14,
    "days": 11,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": true
  },
  "10m/RETEST/LONG": {
    "expR": 0.087,
    "ci90": [
      -0.015,
      0.206
    ],
    "p_mean_le_0": 0.092,
    "expRnet": 0.045,
    "ci90net": [
      -0.056,
      0.163
    ],
    "p_net_le_0": 0.264,
    "n": 806,
    "days": 27,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": false
  },
  "10m/RETEST/SHORT": {
    "expR": 0.146,
    "ci90": [
      -0.004,
      0.315
    ],
    "p_mean_le_0": 0.054,
    "expRnet": 0.111,
    "ci90net": [
      -0.039,
      0.283
    ],
    "p_net_le_0": 0.118,
    "n": 677,
    "days": 24,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": true
  },
  "15m/INV/LONG": {
    "expR": 0.231,
    "ci90": [
      -0.15,
      0.62
    ],
    "p_mean_le_0": 0.18,
    "expRnet": 0.194,
    "ci90net": [
      -0.191,
      0.586
    ],
    "p_net_le_0": 0.221,
    "n": 17,
    "days": 11,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": false
  },
  "15m/INV/SHORT": {
    "expR": 0.179,
    "ci90": [
      -0.238,
      0.613
    ],
    "p_mean_le_0": 0.239,
    "expRnet": 0.145,
    "ci90net": [
      -0.276,
      0.578
    ],
    "p_net_le_0": 0.279,
    "n": 13,
    "days": 12,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": false
  },
  "15m/RETEST/LONG": {
    "expR": 0.116,
    "ci90": [
      0.059,
      0.178
    ],
    "p_mean_le_0": 0.0,
    "expRnet": 0.073,
    "ci90net": [
      0.014,
      0.137
    ],
    "p_net_le_0": 0.02,
    "n": 2266,
    "days": 60,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": true
  },
  "15m/RETEST/SHORT": {
    "expR": 0.184,
    "ci90": [
      0.123,
      0.251
    ],
    "p_mean_le_0": 0.0,
    "expRnet": 0.143,
    "ci90net": [
      0.082,
      0.21
    ],
    "p_net_le_0": 0.0,
    "n": 1845,
    "days": 59,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": true,
    "survives_fdr10_gross": true
  },
  "1m/INV/LONG": {
    "expR": 0.113,
    "ci90": [
      0.016,
      0.213
    ],
    "p_mean_le_0": 0.025,
    "expRnet": -0.026,
    "ci90net": [
      -0.121,
      0.07
    ],
    "p_net_le_0": 0.684,
    "n": 608,
    "days": 65,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": true
  },
  "1m/INV/SHORT": {
    "expR": 0.153,
    "ci90": [
      0.068,
      0.237
    ],
    "p_mean_le_0": 0.002,
    "expRnet": 0.048,
    "ci90net": [
      -0.039,
      0.134
    ],
    "p_net_le_0": 0.185,
    "n": 494,
    "days": 63,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": true
  },
  "1m/RETEST/LONG": {
    "expR": 0.027,
    "ci90": [
      0.001,
      0.053
    ],
    "p_mean_le_0": 0.038,
    "expRnet": -0.133,
    "ci90net": [
      -0.161,
      -0.105
    ],
    "p_net_le_0": 1.0,
    "n": 21910,
    "days": 74,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": true
  },
  "1m/RETEST/SHORT": {
    "expR": 0.056,
    "ci90": [
      0.027,
      0.085
    ],
    "p_mean_le_0": 0.0,
    "expRnet": -0.065,
    "ci90net": [
      -0.098,
      -0.033
    ],
    "p_net_le_0": 1.0,
    "n": 18034,
    "days": 73,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": true
  },
  "240m/RETEST/LONG": {
    "expR": 0.33,
    "ci90": [
      0.043,
      0.628
    ],
    "p_mean_le_0": 0.028,
    "expRnet": 0.277,
    "ci90net": [
      -0.009,
      0.571
    ],
    "p_net_le_0": 0.056,
    "n": 49,
    "days": 19,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": true
  },
  "240m/RETEST/SHORT": {
    "expR": 1.052,
    "ci90": [
      0.041,
      2.004
    ],
    "p_mean_le_0": 0.045,
    "expRnet": 1.003,
    "ci90net": [
      0.003,
      1.942
    ],
    "p_net_le_0": 0.05,
    "n": 19,
    "days": 11,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": true
  },
  "29m/INV/LONG": {
    "expR": -0.001,
    "ci90": [
      -0.34,
      0.266
    ],
    "p_mean_le_0": 0.517,
    "expRnet": -0.03,
    "ci90net": [
      -0.385,
      0.248
    ],
    "p_net_le_0": 0.579,
    "n": 14,
    "days": 9,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": false
  },
  "29m/INV/SHORT": {
    "expR": 0.558,
    "ci90": [
      0.138,
      0.864
    ],
    "p_mean_le_0": 0.018,
    "expRnet": 0.538,
    "ci90net": [
      0.121,
      0.843
    ],
    "p_net_le_0": 0.021,
    "n": 9,
    "days": 8,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": true
  },
  "29m/RETEST/LONG": {
    "expR": 0.216,
    "ci90": [
      0.13,
      0.308
    ],
    "p_mean_le_0": 0.0,
    "expRnet": 0.18,
    "ci90net": [
      0.093,
      0.272
    ],
    "p_net_le_0": 0.0,
    "n": 1008,
    "days": 59,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": true,
    "survives_fdr10_gross": true
  },
  "29m/RETEST/SHORT": {
    "expR": 0.151,
    "ci90": [
      0.085,
      0.223
    ],
    "p_mean_le_0": 0.0,
    "expRnet": 0.111,
    "ci90net": [
      0.044,
      0.184
    ],
    "p_net_le_0": 0.003,
    "n": 932,
    "days": 54,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": true,
    "survives_fdr10_gross": true
  },
  "2m/INV/LONG": {
    "expR": -0.006,
    "ci90": [
      -0.11,
      0.105
    ],
    "p_mean_le_0": 0.528,
    "expRnet": -0.1,
    "ci90net": [
      -0.205,
      0.011
    ],
    "p_net_le_0": 0.929,
    "n": 249,
    "days": 71,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": false
  },
  "2m/INV/SHORT": {
    "expR": 0.193,
    "ci90": [
      0.048,
      0.343
    ],
    "p_mean_le_0": 0.012,
    "expRnet": 0.114,
    "ci90net": [
      -0.033,
      0.262
    ],
    "p_net_le_0": 0.098,
    "n": 188,
    "days": 58,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": true
  },
  "2m/RETEST/LONG": {
    "expR": 0.043,
    "ci90": [
      0.006,
      0.082
    ],
    "p_mean_le_0": 0.032,
    "expRnet": -0.091,
    "ci90net": [
      -0.129,
      -0.052
    ],
    "p_net_le_0": 1.0,
    "n": 10948,
    "days": 96,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": true
  },
  "2m/RETEST/SHORT": {
    "expR": 0.042,
    "ci90": [
      0.012,
      0.071
    ],
    "p_mean_le_0": 0.011,
    "expRnet": -0.061,
    "ci90net": [
      -0.093,
      -0.032
    ],
    "p_net_le_0": 0.999,
    "n": 8521,
    "days": 86,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": true
  },
  "3m/INV/LONG": {
    "expR": 0.173,
    "ci90": [
      -0.022,
      0.389
    ],
    "p_mean_le_0": 0.081,
    "expRnet": 0.123,
    "ci90net": [
      -0.073,
      0.34
    ],
    "p_net_le_0": 0.187,
    "n": 111,
    "days": 43,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": false
  },
  "3m/INV/SHORT": {
    "expR": 0.005,
    "ci90": [
      -0.15,
      0.158
    ],
    "p_mean_le_0": 0.467,
    "expRnet": -0.041,
    "ci90net": [
      -0.201,
      0.114
    ],
    "p_net_le_0": 0.649,
    "n": 83,
    "days": 30,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": false
  },
  "3m/RETEST/LONG": {
    "expR": 0.091,
    "ci90": [
      0.058,
      0.123
    ],
    "p_mean_le_0": 0.0,
    "expRnet": 0.001,
    "ci90net": [
      -0.032,
      0.033
    ],
    "p_net_le_0": 0.48,
    "n": 8266,
    "days": 56,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": true
  },
  "3m/RETEST/SHORT": {
    "expR": 0.107,
    "ci90": [
      0.072,
      0.141
    ],
    "p_mean_le_0": 0.0,
    "expRnet": 0.018,
    "ci90net": [
      -0.018,
      0.053
    ],
    "p_net_le_0": 0.205,
    "n": 6380,
    "days": 54,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": true
  },
  "5m/INV/LONG": {
    "expR": 0.106,
    "ci90": [
      -0.037,
      0.253
    ],
    "p_mean_le_0": 0.117,
    "expRnet": 0.059,
    "ci90net": [
      -0.085,
      0.204
    ],
    "p_net_le_0": 0.249,
    "n": 106,
    "days": 56,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": false
  },
  "5m/INV/SHORT": {
    "expR": -0.104,
    "ci90": [
      -0.349,
      0.143
    ],
    "p_mean_le_0": 0.781,
    "expRnet": -0.144,
    "ci90net": [
      -0.388,
      0.104
    ],
    "p_net_le_0": 0.84,
    "n": 88,
    "days": 48,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": false
  },
  "5m/RETEST/LONG": {
    "expR": 0.112,
    "ci90": [
      0.08,
      0.145
    ],
    "p_mean_le_0": 0.0,
    "expRnet": 0.049,
    "ci90net": [
      0.017,
      0.083
    ],
    "p_net_le_0": 0.009,
    "n": 7568,
    "days": 108,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": true,
    "survives_fdr10_gross": true
  },
  "5m/RETEST/SHORT": {
    "expR": 0.103,
    "ci90": [
      0.064,
      0.142
    ],
    "p_mean_le_0": 0.0,
    "expRnet": 0.049,
    "ci90net": [
      0.009,
      0.09
    ],
    "p_net_le_0": 0.024,
    "n": 5858,
    "days": 105,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": true
  },
  "60m/RETEST/LONG": {
    "expR": 0.144,
    "ci90": [
      -0.022,
      0.33
    ],
    "p_mean_le_0": 0.075,
    "expRnet": 0.118,
    "ci90net": [
      -0.047,
      0.303
    ],
    "p_net_le_0": 0.123,
    "n": 154,
    "days": 25,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": false
  },
  "60m/RETEST/SHORT": {
    "expR": -0.267,
    "ci90": [
      -0.401,
      -0.124
    ],
    "p_mean_le_0": 1.0,
    "expRnet": -0.29,
    "ci90net": [
      -0.425,
      -0.148
    ],
    "p_net_le_0": 1.0,
    "n": 119,
    "days": 20,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": false
  }
}
```

## Clusters de regimen
```json
{
  "ready": true,
  "k": 4,
  "clusters": [
    {
      "id": 2,
      "n": 39524,
      "wrTP1": 48.1,
      "expR": 0.075,
      "pf": 1.16,
      "defining_features": {
        "biasScore": -1.01,
        "emaStack": -0.9,
        "nearEdge": -0.74,
        "structDir": -0.45
      }
    },
    {
      "id": 1,
      "n": 13107,
      "wrTP1": 42.0,
      "expR": 0.066,
      "pf": 1.13,
      "defining_features": {
        "stretchAtr": 1.71,
        "chopIdx": -1.34,
        "rvol": 1.31,
        "rr1": 0.14
      }
    },
    {
      "id": 0,
      "n": 46971,
      "wrTP1": 48.7,
      "expR": 0.065,
      "pf": 1.14,
      "defining_features": {
        "biasScore": 0.82,
        "emaStack": 0.74,
        "nearEdge": 0.59,
        "structDir": 0.35
      }
    },
    {
      "id": 3,
      "n": 1154,
      "wrTP1": 46.7,
      "expR": 0.041,
      "pf": 1.08,
      "defining_features": {
        "entryZoneTk": -6.93,
        "nearTk": 4.66,
        "atrPctUsed": 0.56,
        "aligned": -0.4
      }
    }
  ]
}
```

## Consistencia entre instrumentos
```json
{
  "10m/INV/LONG": {
    "symbols": {
      "NQ": {
        "n": 4,
        "wrTP1": 50.0,
        "expR": -0.38
      },
      "YM": {
        "n": 4,
        "wrTP1": 75.0,
        "expR": 0.62
      },
      "GC": {
        "n": 3,
        "wrTP1": 66.7,
        "expR": 0.94
      }
    },
    "expR_spread": 1.32,
    "verdict": "instrument-specific"
  },
  "10m/RETEST/LONG": {
    "symbols": {
      "CL": {
        "n": 99,
        "wrTP1": 52.5,
        "expR": 0.112
      },
      "ES": {
        "n": 82,
        "wrTP1": 52.4,
        "expR": 0.206
      },
      "NQ": {
        "n": 106,
        "wrTP1": 50.0,
        "expR": 0.107
      },
      "BTCUSDT": {
        "n": 180,
        "wrTP1": 46.7,
        "expR": -0.149
      },
      "YM": {
        "n": 126,
        "wrTP1": 50.8,
        "expR": 0.07
      },
      "ETHUSDT": {
        "n": 163,
        "wrTP1": 51.5,
        "expR": 0.237
      },
      "GC": {
        "n": 92,
        "wrTP1": 53.3,
        "expR": 0.169
      }
    },
    "expR_spread": 0.386,
    "verdict": "universal"
  },
  "10m/RETEST/SHORT": {
    "symbols": {
      "ETHUSDT": {
        "n": 143,
        "wrTP1": 55.2,
        "expR": 0.15
      },
      "GC": {
        "n": 88,
        "wrTP1": 59.1,
        "expR": 0.247
      },
      "BTCUSDT": {
        "n": 149,
        "wrTP1": 43.0,
        "expR": 0.272
      },
      "CL": {
        "n": 91,
        "wrTP1": 46.2,
        "expR": 0.183
      },
      "YM": {
        "n": 84,
        "wrTP1": 29.8,
        "expR": -0.324
      },
      "NQ": {
        "n": 67,
        "wrTP1": 52.2,
        "expR": 0.199
      },
      "ES": {
        "n": 73,
        "wrTP1": 56.2,
        "expR": 0.194
      }
    },
    "expR_spread": 0.596,
    "verdict": "instrument-specific"
  },
  "15m/INV/LONG": {
    "symbols": {
      "YM": {
        "n": 6,
        "wrTP1": 66.7,
        "expR": 0.298
      },
      "ETHUSDT": {
        "n": 5,
        "wrTP1": 80.0,
        "expR": 0.196
      },
      "ES": {
        "n": 3,
        "wrTP1": 66.7,
        "expR": 0.36
      }
    },
    "expR_spread": 0.164,
    "verdict": "universal"
  },
  "15m/INV/SHORT": {
    "symbols": {
      "ES": {
        "n": 4,
        "wrTP1": 75.0,
        "expR": 0.775
      },
      "YM": {
        "n": 3,
        "wrTP1": 33.3,
        "expR": -0.617
      }
    },
    "expR_spread": 1.392,
    "verdict": "instrument-specific"
  },
  "15m/RETEST/LONG": {
    "symbols": {
      "ES": {
        "n": 232,
        "wrTP1": 47.0,
        "expR": 0.145
      },
      "NQ": {
        "n": 292,
        "wrTP1": 44.5,
        "expR": -0.059
      },
      "GC": {
        "n": 276,
        "wrTP1": 50.4,
        "expR": 0.204
      },
      "CL": {
        "n": 326,
        "wrTP1": 52.5,
        "expR": 0.053
      },
      "YM": {
        "n": 335,
        "wrTP1": 48.4,
        "expR": 0.244
      },
      "ETHUSDT": {
        "n": 444,
        "wrTP1": 57.4,
        "expR": 0.17
      },
      "BTCUSDT": {
        "n": 456,
        "wrTP1": 52.2,
        "expR": 0.062
      }
    },
    "expR_spread": 0.303,
    "verdict": "universal"
  },
  "15m/RETEST/SHORT": {
    "symbols": {
      "BTCUSDT": {
        "n": 432,
        "wrTP1": 53.5,
        "expR": 0.107
      },
      "ETHUSDT": {
        "n": 364,
        "wrTP1": 50.3,
        "expR": 0.019
      },
      "YM": {
        "n": 188,
        "wrTP1": 53.7,
        "expR": 0.26
      },
      "ES": {
        "n": 228,
        "wrTP1": 49.1,
        "expR": 0.254
      },
      "GC": {
        "n": 245,
        "wrTP1": 49.8,
        "expR": 0.218
      },
      "NQ": {
        "n": 235,
        "wrTP1": 48.5,
        "expR": 0.278
      },
      "CL": {
        "n": 232,
        "wrTP1": 56.5,
        "expR": 0.333
      }
    },
    "expR_spread": 0.314,
    "verdict": "universal"
  },
  "1m/INV/LONG": {
    "symbols": {
      "CL": {
        "n": 126,
        "wrTP1": 46.8,
        "expR": 0.193
      },
      "GC": {
        "n": 84,
        "wrTP1": 44.0,
        "expR": 0.003
      },
      "YM": {
        "n": 284,
        "wrTP1": 44.0,
        "expR": 0.122
      },
      "ES": {
        "n": 79,
        "wrTP1": 39.2,
        "expR": -0.048
      },
      "NQ": {
        "n": 59,
        "wrTP1": 54.2,
        "expR": 0.259
      }
    },
    "expR_spread": 0.307,
    "verdict": "universal"
  },
  "1m/INV/SHORT": {
    "symbols": {
      "GC": {
        "n": 120,
        "wrTP1": 51.7,
        "expR": 0.198
      },
      "YM": {
        "n": 216,
        "wrTP1": 44.0,
        "expR": 0.085
      },
      "NQ": {
        "n": 63,
        "wrTP1": 58.7,
        "expR": 0.165
      },
      "ES": {
        "n": 40,
        "wrTP1": 55.0,
        "expR": 0.378
      },
      "CL": {
        "n": 79,
        "wrTP1": 41.8,
        "expR": 0.142
      }
    },
    "expR_spread": 0.293,
    "verdict": "universal"
  },
  "1m/RETEST/LONG": {
    "symbols": {
      "GC": {
        "n": 3517,
        "wrTP1": 43.2,
        "expR": 0.02
      },
      "NQ": {
        "n": 3985,
        "wrTP1": 44.4,
        "expR": 0.011
      },
      "ES": {
        "n": 4877,
        "wrTP1": 44.4,
        "expR": 0.001
      },
      "CL": {
        "n": 4615,
        "wrTP1": 44.7,
        "expR": 0.034
      },
      "YM": {
        "n": 5592,
        "wrTP1": 44.5,
        "expR": 0.062
      }
    },
    "expR_spread": 0.061,
    "verdict": "universal"
  },
  "1m/RETEST/SHORT": {
    "symbols": {
      "NQ": {
        "n": 3049,
        "wrTP1": 41.7,
        "expR": 0.063
      },
      "GC": {
        "n": 4962,
        "wrTP1": 45.2,
        "expR": 0.061
      },
      "YM": {
        "n": 4196,
        "wrTP1": 45.2,
        "expR": 0.071
      },
      "ES": {
        "n": 3403,
        "wrTP1": 45.9,
        "expR": 0.043
      },
      "CL": {
        "n": 3181,
        "wrTP1": 46.3,
        "expR": 0.035
      }
    },
    "expR_spread": 0.036,
    "verdict": "universal"
  },
  "240m/RETEST/LONG": {
    "symbols": {
      "CL": {
        "n": 21,
        "wrTP1": 28.6,
        "expR": 0.034
      },
      "GC": {
        "n": 11,
        "wrTP1": 45.5,
        "expR": 0.806
      },
      "ES": {
        "n": 12,
        "wrTP1": 41.7,
        "expR": 0.965
      },
      "YM": {
        "n": 12,
        "wrTP1": 16.7,
        "expR": -0.214
      },
      "NQ": {
        "n": 8,
        "wrTP1": 12.5,
        "expR": -0.34
      },
      "BTCUSDT": {
        "n": 8,
        "wrTP1": 37.5,
        "expR": 0.217
      },
      "ETHUSDT": {
        "n": 7,
        "wrTP1": 57.1,
        "expR": 0.396
      }
    },
    "expR_spread": 1.305,
    "verdict": "instrument-specific"
  },
  "240m/RETEST/SHORT": {
    "symbols": {
      "BTCUSDT": {
        "n": 3,
        "wrTP1": 66.7,
        "expR": 1.48
      },
      "ETHUSDT": {
        "n": 3,
        "wrTP1": 0.0,
        "expR": -1.0
      },
      "CL": {
        "n": 4,
        "wrTP1": 50.0,
        "expR": 2.478
      },
      "GC": {
        "n": 6,
        "wrTP1": 33.3,
        "expR": 0.5
      },
      "YM": {
        "n": 5,
        "wrTP1": 40.0,
        "expR": 2.033
      },
      "NQ": {
        "n": 5,
        "wrTP1": 20.0,
        "expR": 0.27
      }
    },
    "expR_spread": 3.478,
    "verdict": "instrument-specific"
  },
  "29m/INV/LONG": {
    "symbols": {
      "BTCUSDT": {
        "n": 3,
        "wrTP1": 100.0,
        "expR": 0.717
      },
      "NQ": {
        "n": 3,
        "wrTP1": 0.0,
        "expR": -1.0
      },
      "ES": {
        "n": 4,
        "wrTP1": 50.0,
        "expR": -0.117
      }
    },
    "expR_spread": 1.717,
    "verdict": "instrument-specific"
  },
  "29m/RETEST/LONG": {
    "symbols": {
      "YM": {
        "n": 162,
        "wrTP1": 54.3,
        "expR": 0.513
      },
      "NQ": {
        "n": 142,
        "wrTP1": 41.5,
        "expR": -0.035
      },
      "ES": {
        "n": 108,
        "wrTP1": 49.1,
        "expR": 0.208
      },
      "CL": {
        "n": 152,
        "wrTP1": 50.7,
        "expR": 0.145
      },
      "BTCUSDT": {
        "n": 189,
        "wrTP1": 53.4,
        "expR": 0.173
      },
      "GC": {
        "n": 143,
        "wrTP1": 50.3,
        "expR": 0.268
      },
      "ETHUSDT": {
        "n": 199,
        "wrTP1": 56.3,
        "expR": 0.225
      }
    },
    "expR_spread": 0.548,
    "verdict": "instrument-specific"
  },
  "29m/RETEST/SHORT": {
    "symbols": {
      "ES": {
        "n": 147,
        "wrTP1": 41.5,
        "expR": 0.106
      },
      "CL": {
        "n": 121,
        "wrTP1": 39.7,
        "expR": -0.056
      },
      "YM": {
        "n": 118,
        "wrTP1": 48.3,
        "expR": 0.473
      },
      "NQ": {
        "n": 139,
        "wrTP1": 54.0,
        "expR": 0.275
      },
      "ETHUSDT": {
        "n": 149,
        "wrTP1": 52.3,
        "expR": 0.098
      },
      "GC": {
        "n": 109,
        "wrTP1": 47.7,
        "expR": 0.178
      },
      "BTCUSDT": {
        "n": 220,
        "wrTP1": 49.1,
        "expR": 0.07
      }
    },
    "expR_spread": 0.529,
    "verdict": "instrument-specific"
  },
  "2m/INV/LONG": {
    "symbols": {
      "GC": {
        "n": 33,
        "wrTP1": 45.5,
        "expR": -0.184
      },
      "CL": {
        "n": 29,
        "wrTP1": 62.1,
        "expR": 0.287
      },
      "YM": {
        "n": 91,
        "wrTP1": 45.1,
        "expR": -0.075
      },
      "ES": {
        "n": 55,
        "wrTP1": 56.4,
        "expR": -0.033
      },
      "NQ": {
        "n": 48,
        "wrTP1": 52.1,
        "expR": 0.103
      }
    },
    "expR_spread": 0.471,
    "verdict": "instrument-specific"
  },
  "2m/INV/SHORT": {
    "symbols": {
      "YM": {
        "n": 76,
        "wrTP1": 56.6,
        "expR": 0.387
      },
      "NQ": {
        "n": 29,
        "wrTP1": 51.7,
        "expR": 0.112
      },
      "ES": {
        "n": 28,
        "wrTP1": 46.4,
        "expR": -0.027
      },
      "CL": {
        "n": 28,
        "wrTP1": 53.6,
        "expR": 0.123
      },
      "GC": {
        "n": 32,
        "wrTP1": 53.1,
        "expR": 0.061
      }
    },
    "expR_spread": 0.414,
    "verdict": "instrument-specific"
  },
  "2m/RETEST/LONG": {
    "symbols": {
      "NQ": {
        "n": 2598,
        "wrTP1": 47.3,
        "expR": 0.059
      },
      "GC": {
        "n": 1486,
        "wrTP1": 44.0,
        "expR": 0.004
      },
      "CL": {
        "n": 1976,
        "wrTP1": 48.6,
        "expR": 0.074
      },
      "ES": {
        "n": 2877,
        "wrTP1": 46.7,
        "expR": 0.008
      },
      "YM": {
        "n": 2338,
        "wrTP1": 48.4,
        "expR": 0.066
      }
    },
    "expR_spread": 0.07,
    "verdict": "universal"
  },
  "2m/RETEST/SHORT": {
    "symbols": {
      "ES": {
        "n": 1882,
        "wrTP1": 47.1,
        "expR": 0.019
      },
      "YM": {
        "n": 1740,
        "wrTP1": 47.8,
        "expR": 0.065
      },
      "GC": {
        "n": 2073,
        "wrTP1": 47.4,
        "expR": 0.048
      },
      "NQ": {
        "n": 1706,
        "wrTP1": 44.4,
        "expR": 0.037
      },
      "CL": {
        "n": 1372,
        "wrTP1": 50.1,
        "expR": 0.044
      }
    },
    "expR_spread": 0.046,
    "verdict": "universal"
  },
  "3m/INV/LONG": {
    "symbols": {
      "CL": {
        "n": 13,
        "wrTP1": 46.2,
        "expR": -0.221
      },
      "YM": {
        "n": 37,
        "wrTP1": 59.5,
        "expR": 0.034
      },
      "NQ": {
        "n": 17,
        "wrTP1": 76.5,
        "expR": 0.298
      },
      "ES": {
        "n": 19,
        "wrTP1": 63.2,
        "expR": 0.599
      },
      "GC": {
        "n": 9,
        "wrTP1": 44.4,
        "expR": -0.354
      },
      "ETHUSDT": {
        "n": 7,
        "wrTP1": 42.9,
        "expR": 0.3
      },
      "BTCUSDT": {
        "n": 10,
        "wrTP1": 80.0,
        "expR": 0.542
      }
    },
    "expR_spread": 0.953,
    "verdict": "instrument-specific"
  },
  "3m/INV/SHORT": {
    "symbols": {
      "GC": {
        "n": 12,
        "wrTP1": 50.0,
        "expR": -0.241
      },
      "YM": {
        "n": 20,
        "wrTP1": 75.0,
        "expR": 0.155
      },
      "ES": {
        "n": 11,
        "wrTP1": 72.7,
        "expR": 0.122
      },
      "CL": {
        "n": 11,
        "wrTP1": 72.7,
        "expR": 0.323
      },
      "NQ": {
        "n": 12,
        "wrTP1": 66.7,
        "expR": 0.14
      },
      "ETHUSDT": {
        "n": 10,
        "wrTP1": 30.0,
        "expR": -0.595
      },
      "BTCUSDT": {
        "n": 8,
        "wrTP1": 37.5,
        "expR": -0.03
      }
    },
    "expR_spread": 0.918,
    "verdict": "instrument-specific"
  },
  "3m/RETEST/LONG": {
    "symbols": {
      "YM": {
        "n": 1462,
        "wrTP1": 50.7,
        "expR": 0.055
      },
      "ES": {
        "n": 1404,
        "wrTP1": 51.4,
        "expR": 0.06
      },
      "NQ": {
        "n": 1398,
        "wrTP1": 49.9,
        "expR": 0.05
      },
      "CL": {
        "n": 1495,
        "wrTP1": 52.6,
        "expR": 0.117
      },
      "GC": {
        "n": 1424,
        "wrTP1": 50.2,
        "expR": 0.118
      },
      "ETHUSDT": {
        "n": 693,
        "wrTP1": 52.1,
        "expR": 0.179
      },
      "BTCUSDT": {
        "n": 614,
        "wrTP1": 51.5,
        "expR": 0.111
      }
    },
    "expR_spread": 0.129,
    "verdict": "universal"
  },
  "3m/RETEST/SHORT": {
    "symbols": {
      "NQ": {
        "n": 1012,
        "wrTP1": 54.2,
        "expR": 0.129
      },
      "ES": {
        "n": 1085,
        "wrTP1": 51.5,
        "expR": 0.086
      },
      "GC": {
        "n": 1172,
        "wrTP1": 51.5,
        "expR": 0.086
      },
      "CL": {
        "n": 1250,
        "wrTP1": 51.5,
        "expR": 0.109
      },
      "YM": {
        "n": 1115,
        "wrTP1": 51.6,
        "expR": 0.138
      },
      "BTCUSDT": {
        "n": 542,
        "wrTP1": 51.1,
        "expR": 0.122
      },
      "ETHUSDT": {
        "n": 351,
        "wrTP1": 46.7,
        "expR": 0.057
      }
    },
    "expR_spread": 0.081,
    "verdict": "universal"
  },
  "5m/INV/LONG": {
    "symbols": {
      "NQ": {
        "n": 19,
        "wrTP1": 68.4,
        "expR": 0.247
      },
      "YM": {
        "n": 21,
        "wrTP1": 66.7,
        "expR": 0.07
      },
      "ES": {
        "n": 16,
        "wrTP1": 62.5,
        "expR": 0.076
      },
      "CL": {
        "n": 12,
        "wrTP1": 66.7,
        "expR": 0.354
      },
      "GC": {
        "n": 13,
        "wrTP1": 69.2,
        "expR": 0.089
      },
      "BTCUSDT": {
        "n": 16,
        "wrTP1": 56.2,
        "expR": 0.011
      },
      "ETHUSDT": {
        "n": 14,
        "wrTP1": 57.1,
        "expR": -0.074
      }
    },
    "expR_spread": 0.428,
    "verdict": "instrument-specific"
  },
  "5m/INV/SHORT": {
    "symbols": {
      "NQ": {
        "n": 12,
        "wrTP1": 58.3,
        "expR": 0.475
      },
      "YM": {
        "n": 17,
        "wrTP1": 23.5,
        "expR": -0.668
      },
      "ES": {
        "n": 10,
        "wrTP1": 60.0,
        "expR": 0.463
      },
      "GC": {
        "n": 16,
        "wrTP1": 56.2,
        "expR": -0.016
      },
      "CL": {
        "n": 12,
        "wrTP1": 41.7,
        "expR": -0.288
      },
      "BTCUSDT": {
        "n": 15,
        "wrTP1": 53.3,
        "expR": -0.189
      },
      "ETHUSDT": {
        "n": 9,
        "wrTP1": 44.4,
        "expR": -0.243
      }
    },
    "expR_spread": 1.143,
    "verdict": "instrument-specific"
  },
  "5m/RETEST/LONG": {
    "symbols": {
      "GC": {
        "n": 747,
        "wrTP1": 49.9,
        "expR": 0.146
      },
      "ES": {
        "n": 972,
        "wrTP1": 50.0,
        "expR": 0.103
      },
      "YM": {
        "n": 1092,
        "wrTP1": 49.5,
        "expR": 0.088
      },
      "CL": {
        "n": 953,
        "wrTP1": 52.5,
        "expR": 0.154
      },
      "NQ": {
        "n": 1021,
        "wrTP1": 49.2,
        "expR": 0.131
      },
      "BTCUSDT": {
        "n": 1500,
        "wrTP1": 53.4,
        "expR": 0.106
      },
      "ETHUSDT": {
        "n": 1537,
        "wrTP1": 51.9,
        "expR": 0.084
      }
    },
    "expR_spread": 0.07,
    "verdict": "universal"
  },
  "5m/RETEST/SHORT": {
    "symbols": {
      "NQ": {
        "n": 600,
        "wrTP1": 45.5,
        "expR": 0.052
      },
      "ES": {
        "n": 664,
        "wrTP1": 49.4,
        "expR": 0.178
      },
      "GC": {
        "n": 985,
        "wrTP1": 48.1,
        "expR": 0.055
      },
      "YM": {
        "n": 773,
        "wrTP1": 48.5,
        "expR": 0.113
      },
      "CL": {
        "n": 751,
        "wrTP1": 48.5,
        "expR": 0.073
      },
      "ETHUSDT": {
        "n": 1092,
        "wrTP1": 56.4,
        "expR": 0.165
      },
      "BTCUSDT": {
        "n": 1196,
        "wrTP1": 53.5,
        "expR": 0.081
      }
    },
    "expR_spread": 0.126,
    "verdict": "universal"
  },
  "60m/RETEST/LONG": {
    "symbols": {
      "ETHUSDT": {
        "n": 40,
        "wrTP1": 55.0,
        "expR": 0.299
      },
      "GC": {
        "n": 19,
        "wrTP1": 42.1,
        "expR": 0.535
      },
      "YM": {
        "n": 29,
        "wrTP1": 44.8,
        "expR": 0.015
      },
      "CL": {
        "n": 17,
        "wrTP1": 23.5,
        "expR": 0.477
      },
      "BTCUSDT": {
        "n": 42,
        "wrTP1": 40.5,
        "expR": -0.176
      },
      "ES": {
        "n": 20,
        "wrTP1": 45.0,
        "expR": 0.064
      },
      "NQ": {
        "n": 16,
        "wrTP1": 43.8,
        "expR": 0.228
      }
    },
    "expR_spread": 0.711,
    "verdict": "instrument-specific"
  },
  "60m/RETEST/SHORT": {
    "symbols": {
      "BTCUSDT": {
        "n": 25,
        "wrTP1": 28.0,
        "expR": -0.483
      },
      "CL": {
        "n": 17,
        "wrTP1": 41.2,
        "expR": 0.167
      },
      "GC": {
        "n": 17,
        "wrTP1": 17.6,
        "expR": -0.403
      },
      "ETHUSDT": {
        "n": 30,
        "wrTP1": 40.0,
        "expR": -0.103
      },
      "ES": {
        "n": 11,
        "wrTP1": 9.1,
        "expR": -0.832
      },
      "NQ": {
        "n": 23,
        "wrTP1": 30.4,
        "expR": -0.275
      },
      "YM": {
        "n": 11,
        "wrTP1": 27.3,
        "expR": 0.184
      }
    },
    "expR_spread": 1.016,
    "verdict": "instrument-specific"
  }
}
```

## Contexto de noticias
```json
{
  "available": true,
  "n_events": 6,
  "near_news_30m": {
    "n": 127,
    "wrTP1": 52.0,
    "nSL": 53,
    "nTO": 8,
    "expR": 0.209,
    "pf": 1.48,
    "expRnet": 0.129,
    "pfNet": 1.28,
    "mfe_p25": 20.0,
    "mfe_p50": 43.0,
    "mfe_p75": 122.75,
    "winnerMAE_p75": 19.5,
    "winnerMAE_p90": 51.0,
    "loserMFEbeforeSL_p50": 3.0,
    "bars_win_p50": 2.0,
    "bars_loss_p50": 2.0,
    "entryZoneTk_p50": -24.0,
    "revAfterSL_rate": 56.6
  },
  "away_from_news": {
    "n": 100629,
    "wrTP1": 47.5,
    "nSL": 46366,
    "nTO": 6422,
    "expR": 0.069,
    "pf": 1.14,
    "expRnet": -0.041,
    "pfNet": 0.92,
    "mfe_p25": 11.0,
    "mfe_p50": 28.0,
    "mfe_p75": 80.0,
    "winnerMAE_p75": 24.0,
    "winnerMAE_p90": 111.0,
    "loserMFEbeforeSL_p50": 4.0,
    "bars_win_p50": 2.0,
    "bars_loss_p50": 3.0,
    "entryZoneTk_p50": -22.0,
    "revAfterSL_rate": 38.1
  }
}
```

## Scoreboard de predicciones
```json
{
  "n": 22,
  "scored": 6,
  "mae_deltaER": 0.242,
  "hit_direction_rate": 50.0
}
```

## Experimentos
```json
[
  {
    "id": "example-0000",
    "status": "template",
    "hypothesis": "Ejemplo. Subir sc_min_rr de 1.0 a 1.3 sube E[R] en 1m/RETEST porque elimina las señales con TP1 mas cerca que el SL.",
    "param": "sc_min_rr",
    "from": 1.0,
    "to": 1.3,
    "changeDate": null,
    "segment": {
      "tf": "1",
      "kind": "RETEST"
    },
    "targetMetric": "expR",
    "minAfterN": 40
  },
  {
    "id": "sl-retest-wick-2026-09-03",
    "status": "applied",
    "hypothesis": "En RETEST, poner el SL en la mecha exacta de la vela del retest (crudo, sin piso ni techo) en vez del stop de 3 capas sube el E[R]. Baja el win rate (stop mas pegado, salta mas) pero los ganadores que sobreviven pagan mucha mas R, y el neto mejora. HASTA 2026-09-04 esto solo certificaba en SHORT (\"no aplica a largos\"); con la muestra de 2026-09-05 TAMBIEN certifica en 1m LONG, asi que se retira la exclusion dura de BUY RETEST y se deja como 'certifica por tf/side, no generalizar sin mirar la tabla'. 2026-09-06: mismas cifras exactas que 2026-09-05 (n identico) porque no llego dato nuevo. 2026-09-07 (lunes, primer dia con trades GENUINAMENTE nuevos post-restauracion, sin repeticion del bug de heal): retest_1m_long paso de n=1087 a n=1135 (+48 pares nuevos, no restaurados) y el delta se mantiene practicamente igual (0.181->0.183) con el CI90 todavia sin cruzar cero -- esta es la primera confirmacion independiente real que pedia el next_steps anterior. retest_1m_short tambien crecio con dato nuevo (n=219->229) y sigue certificando. 2026-09-08 (martes, primer dia habil COMPLETO post-feriado, salto grande de muestra real): retest_1m_long n=1135->1432 (delta 0.183->0.18, estable, segunda confirmacion independiente); retest_1m_short n=229->514 (delta 0.283->0.417, se hizo MAS fuerte); retest_2m_short CERTIFICA POR PRIMERA VEZ (n=129->260, CI90 dejo de cruzar cero); retest_5m_long CERTIFICA POR PRIMERA VEZ pero al filo (n=224->274, CI90=[0.005,0.36], limite inferior casi cero, vigilar que no se revierta con mas muestra); retest_2m_long sigue sin certificar y el delta bajo a casi cero (0.028->0.01, n=596->742). 2026-10-20: hito nuevo -- `since_change` certifica limpio ahora en los 6 de 6 segmentos RETEST del bus (el que faltaba, 5m SHORT, cruzo hoy su CI90 a positivo: [-0.005,0.299] -> [0.004,0.286], n=541->586, limite inferior apenas sobre cero pero real). Documentado en detalle en playbook/buy-retest.md y playbook/sell-retest.md (seccion Gestion). El verdict agregado formal de este experimento sigue en 'flat' por la limitacion de metrica ya conocida (mide con rMultiple, no con rOrig) -- no es evidencia de que el cambio no funcione, es la evidencia real viviendo fuera de ese campo. A evaluar en la revision semanal del domingo (2026-week-43): si corresponde subir la confianza documentada de 'aplicado, parcial' a 'aplicado, 6/6 certifican' y si shadow_rules deberia empezar a razonar sobre rOrig en el segmento del gate (5m LONG). No se decide hoy. 2026-10-31: muestra mucho mayor y delta estable -- retestBar (RETEST 2m/5m) E[R] 0.131 vs 0.036 de 3-capas, delta 0.095 CI90 [0.077,0.114] n=29603; retestBar2 (RETEST 1m SHORT) E[R] 0.063 vs 0.022, delta 0.041 CI90 [0.012,0.069] n=8744. Ambos CI90 siguen sin cruzar cero con n mucho mas grande que en octubre. candle1 (INVERSION) sigue sin certificar (CI90 cruza cero, n=936, bajo volumen). El verdict agregado formal sigue 'flat' por el mismo mismatch de metrica ya documentado (mide rMultiple, no rOrig); la evidencia real sigue viviendo en sl_origin_vs_layer. 2026-11-02: lunes, dato nuevo chico y parejo en todo el bus (+282 pares). retestBar (RETEST 2m/5m/15m/29m) sube a n=29983 (de 29603), E[R] 0.138 vs 0.037 de 3-capas, delta 0.101 CI90=[0.083,0.12] -- delta un poco mas fuerte que el 31-oct (0.095), CI90 sin cruzar cero con una confirmacion mas. retestBar2 (RETEST 1m SHORT) n=8758 (de 8744), E[R] 0.061 vs 0.021, delta 0.041 CI90=[0.012,0.07], practicamente igual a ayer. candle1 (INVERSION) sigue sin certificar (CI90 cruza cero, n=942). Nada cambia la conclusion: sigue siendo el candidato mas fuerte del bus, aun sin aplicarse en Pine. 2026-11-04: miercoles, dato nuevo chico y parejo en todo el bus. retestBar (RETEST 2m/3m/5m/15m/29m) sube a n=32083 (de 29983), E[R] 0.151 vs 0.043 de 3-capas, delta 0.109 CI90=[0.091,0.127] -- delta mas fuerte que el 11-02 (0.101), sigue sin cruzar cero con una confirmacion mas y la muestra mas grande hasta ahora. retestBar2 (RETEST 1m SHORT) n=9561 (de 8758), E[R] 0.059 vs 0.02, delta 0.04 CI90=[0.012,0.067], practicamente igual a antes. candle1 (INVERSION) hoy mostro una lectura ruidosa: orig_expR salta a 2.128 (de ordenes de magnitud mas chicos en lecturas previas) con CI90=[-0.073,6.075] n=995 -- es varianza de cola gorda por SL estructural muy ajustado (slOrigTk mediana=6 ticks) combinada con n todavia chico, no un cambio real ni un bug de pipeline (el filtro invalid_geometry de analyze.py ya excluye slOrigTk<=1; esto es ruido dentro del rango valido). Sigue sin certificar, no cambia el tratamiento de candle1 como no-propuesta. Conclusion sin cambio: retestBar/retestBar2 siguen siendo el candidato mas fuerte del bus, aun sin aplicarse en Pine -- con n=32083+9561=41644 ya se acerca al umbral n>=100 por overall varias veces sobre, listo para formalizarse como propuesta concreta en la revision semanal del domingo 2026-11-08. 2026-11-05: jueves, dato nuevo chico y parejo en todo el bus (+1512 pares). sl_origin_vs_layer.by_basis.retestBar (RETEST 2m/3m/5m/15m/29m) sube a n=33281 (de 32083), E[R] 0.158 vs 0.048 de 3-capas, delta 0.11 CI90=[0.091,0.129] -- estable, una confirmacion mas. retestBar2 (RETEST 1m SHORT) n=9714 (de 9561), E[R] 0.062 vs 0.021, delta 0.041 CI90=[0.014,0.068], practicamente igual. Hallazgo del dia en since_change (medicion desde que el cambio se aplico el 2026-09-26, distinta de by_basis que es paralela sin fecha): 1m/RETEST/LONG, el unico de los 6 segmentos RETEST que seguia al filo cruzando cero, vuelve a cruzar a positivo (delta 0.034 CI90=[0.003,0.065], n=7660->8003) -- con esto los 6 de 6 segmentos RETEST tienen delta_beats_zero=true en since_change de forma simultanea, algo que ya paso una vez (2026-10-20) y se revirtio en este mismo segmento. Dado ese historial de vaiven justo en el limite, se trata como una recuperacion a vigilar 2-3 lecturas mas, no como confirmacion definitiva del 6/6. Conclusion sin cambio de fondo: retestBar/retestBar2 siguen siendo el candidato mas fuerte del bus para la propuesta formal de la revision semanal del domingo 2026-11-08, aun sin aplicarse en Pine. 2026-11-06: viernes, dato nuevo chico y parejo en todo el bus (+1337 pares). sl_origin_vs_layer.by_basis.retestBar (RETEST 2m/3m/5m/15m/29m) sube a n=34155 (de 33281), E[R] 0.166 vs 0.052 de 3-capas, delta 0.115 CI90=[0.096,0.134] -- un poco mas fuerte que ayer (0.11), sigue sin cruzar cero con una confirmacion mas. retestBar2 (RETEST 1m SHORT) n=9972 (de 9714), E[R] 0.065 vs 0.023, delta 0.042 CI90=[0.015,0.07], practicamente igual. since_change (desde 2026-09-26): 1m/RETEST/LONG mantiene por segundo dia consecutivo delta_beats_zero=true tras el cruce de ayer (delta=0.034 CI90=[0.004,0.064], n=8003->8193, practicamente plano) -- los 6 de 6 segmentos RETEST siguen con delta_beats_zero=true de forma simultanea por segunda lectura seguida; se mantiene la cautela (ya se revirtio una vez el 2026-10-20 justo despues de certificar), vigilar 1-2 lecturas mas antes de llamarlo estable. Conclusion sin cambio de fondo: retestBar/retestBar2 siguen siendo el candidato mas fuerte del bus para la propuesta formal de la revision semanal del domingo 2026-11-08, aun sin aplicarse en Pine. 2026-11-08 (domingo, REVISION SEMANAL 2026-week-45): se formaliza el estado de este experimento -- sl_origin_vs_layer.since_change (n=31991) confirma los 6 segmentos clasicos (1m/2m/5m x LONG/SHORT) sin ninguna reversion en 44 dias (1m LONG, el mas fragil, delta=0.032 CI90=[0.003,0.061] n=8288; 5m SHORT el efecto mas grande, delta=0.407 CI90=[0.184,0.711] n=1784) y SUMA dos TF nuevos que certifican limpio por primera vez con muestra post-cambio ya grande: 3m LONG delta=0.242 CI90=[0.162,0.323] n=1536 y 15m LONG delta=0.724 CI90=[0.34,1.174] n=567 (ambos TF heredan el mismo SL del Pine desde que existen, no requieren un cambio nuevo). Quedan sin certificar por edad/muestra (ningun delta negativo, solo CI90 cruzando cero): 3m SHORT (0.079 [-0.013,0.178] n=1370), 15m SHORT (0.161 [-0.025,0.37] n=505), 29m LONG (0.378 [-0.012,0.864] n=257), 29m SHORT (0.037 [-0.104,0.207] n=296). DECISION FORMAL: se trata este experimento como confirmado en la practica para 8/12 segmentos RETEST, aunque el verdict mecanico de eval_experiments() (beforeN=18341, afterN=37917) siga en 'flat' por el mismatch de metrica ya documentado desde 2026-09-27 (mide rMultiple, la base que el propio cambio reemplazo, no rOrig). Esta limitacion se declara PERMANENTE desde hoy: no se recalcula ni se replantea cada corrida -- la medicion que manda para este experimento especifico es sl_origin_vs_layer.since_change, el verdict generico de eval_experiments() queda documentado como no aplicable a un experimento que redefine la base de medicion de si mismo. No se modifica eval_experiments() para crear un caso especial (riesgo de romper la evaluacion generica de otros experimentos). Ningun cambio de input nuevo en scalp_command.pine: el cambio real sigue aplicado desde 2026-09-26, sin ajustes. Detalle completo en reviews/2026-week-45.md. 2026-11-10: martes, dato nuevo chico y parejo en todo el bus (+942 pares LONG, +552 SHORT). sl_origin_vs_layer.by_basis.retestBar (RETEST 2m/3m/5m/15m/29m) sube a n=36470 (de 34155), E[R] 0.201 vs 0.058 de 3-capas, delta 0.143 CI90=[0.11,0.183] -- mas fuerte que el 11-06 (0.115), sigue sin cruzar cero con una confirmacion mas. retestBar2 (RETEST 1m SHORT) n=10470 (de 9972), E[R] 0.064 vs 0.027, delta 0.037 CI90=[0.011,0.065], practicamente igual. HALLAZGO DEL DIA en since_change: 29m/RETEST/LONG -- el segmento exacto del gate de ejecucion -- certifica por PRIMERA VEZ (delta=0.351 CI90=[0.009,0.783] n=291, ayer [-0.005,0.828] n=271 al filo negativo). Con esto 9/12 segmentos RETEST certifican de forma limpia (antes 8/12). El limite inferior (0.009) es muy ajustado y el n todavia chico (291) -- mismo patron de 'cruce justo en el filo' que ya se revirtio una vez en 1m/RETEST/LONG el 2026-10-20, asi que se trata como hallazgo a confirmar 2-3 lecturas mas, NO como slCauseMitigated=true del gate (ese campo depende del verdict formal de eval_experiments(), que sigue flat por el mismatch de metrica ya documentado como PERMANENTE desde 2026-11-08). Quedan sin certificar: 3m SHORT (0.072 [-0.012,0.167] n=1490), 15m SHORT (0.158 [-0.008,0.354] n=596, el mas cerca de certificar), 29m SHORT (0.08 [-0.052,0.236] n=329) -- ninguno con delta negativo, los tres mejoran su limite inferior frente a ayer. Ningun cambio de input nuevo en scalp_command.pine: el cambio real sigue aplicado desde 2026-09-26, sin ajustes. 2026-11-11: miercoles, dato nuevo moderado y parejo en todo el bus (+625 pares LONG, +695 SHORT). sl_origin_vs_layer.by_basis.retestBar (RETEST 2m/3m/5m/15m/29m) sube a n=37429 (de 36470), E[R] 0.203 vs 0.058 de 3-capas, delta 0.145 CI90=[0.114,0.186] -- mas fuerte que el 11-10 (0.143), sigue sin cruzar cero con una confirmacion mas. retestBar2 (RETEST 1m SHORT) n=10643 (de 10470), E[R] 0.064 vs 0.028, delta 0.036 CI90=[0.008,0.063], practicamente igual. HALLAZGO DEL DIA en since_change: dos cambios de estado simultaneos -- (1) 3m/RETEST/SHORT certifica por PRIMERA VEZ (delta=0.086 CI90=[0.012,0.174] n=1670, ayer [-0.012,0.167] n=1490, al filo negativo); (2) 29m/RETEST/LONG -- el segmento exacto del gate de ejecucion -- tiene su SEGUNDA lectura consecutiva confirmando (delta=0.36 CI90=[0.041,0.764] n=318, ayer [0.009,0.783] n=291) y el limite inferior mejora de 0.009 a 0.041, mas comodo que la primera lectura. Con esto 10/12 segmentos RETEST certifican de forma limpia (antes 9/12). Quedan sin certificar: 15m SHORT (0.135 [-0.013,0.311] n=647) y 29m SHORT (0.121 [-0.003,0.274] n=361, el mas cerca de certificar) -- ninguno con delta negativo. Politica sin cambio: 29m/RETEST/LONG necesita 2-3 lecturas seguidas antes de tratarse como estable (esta es la #2, criterio de reversion ya visto una vez en 1m/RETEST/LONG el 2026-10-20); no se marca slCauseMitigated=true del gate todavia (ese campo depende del verdict formal de eval_experiments(), que sigue flat por el mismatch de metrica ya documentado como PERMANENTE desde 2026-11-08). Ningun cambio de input nuevo en scalp_command.pine: el cambio real sigue aplicado desde 2026-09-26, sin ajustes. 2026-11-12: jueves, dato nuevo moderado (+1222 pares LONG, +520 SHORT). sl_origin_vs_layer.by_basis.retestBar n=38805 (de 37429), E[R] 0.208 vs 0.061, delta 0.147 CI90=[0.118,0.187], estable/ligeramente mas fuerte. retestBar2 (1m SHORT) n=10755, delta 0.035 CI90=[0.007,0.062] -- positivo pero limite inferior estrechandose lectura a lectura (0.012->0.008->0.007), vigilar. HALLAZGO DEL DIA en since_change: (1) 29m/RETEST/LONG -- segmento del gate -- TERCERA lectura consecutiva confirmando (delta=0.402 CI90=[0.106,0.771] n=344), limite inferior subiendo tres dias seguidos (0.009->0.041->0.106): cumple la politica de 2-3 lecturas, se trata como estable en la medicion paralela; (2) 29m/RETEST/SHORT certifica por PRIMERA VEZ (delta=0.134 CI90=[0.019,0.265] n=407). 11/12 segmentos RETEST certifican; solo falta 15m SHORT (0.114 [-0.023,0.277] n=697). slCauseMitigated del gate sigue false (verdict mecanico flat, mismatch permanente desde 2026-11-08). Ningun cambio de input nuevo en scalp_command.pine. 2026-11-13: viernes, +1653 pares en el bus. by_basis.retestBar n=40017, E[R] 0.226 vs 0.063, delta 0.163 CI90=[0.127,0.204] (mas fuerte que ayer 0.147). retestBar2 (1m SHORT) n=10926 delta 0.036 CI90=[0.009,0.063]. since_change: 29m/RETEST/LONG (gate) CUARTA lectura seguida certificando, delta=0.483 CI90=[0.182,0.834] n=375, limite inferior subiendo 4 dias seguidos. 29m SHORT segunda lectura (0.149 [0.034,0.276]). 11/12 certifican; 15m SHORT sigue sin (0.12 [-0.015,0.28] n=718). 1m SHORT limite inferior 0.006, vigilar. candle1 (INVERSION) aparece 'certificando' en by_basis pero lo produce un outlier en 5m/INV/SHORT (delta 68.7, n=29): ruido, no se propone. slCauseMitigated sigue false (mismatch permanente). Sin cambio de input en Pine. 2026-11-15 (domingo, REVISION SEMANAL 2026-week-46): QUINTA lectura consecutiva confirmando en 29m/RETEST/LONG (segmento del gate), delta=0.544 CI90=[0.226,0.834->0.918] n=403 (ayer 0.483 [0.182,0.834] n=375) -- limite inferior sube por quinto dia seguido (0.009->0.041->0.106->0.182->0.226). 29m/RETEST/SHORT confirma tambien (delta=0.146 CI90=[0.038,0.274] n=438). 11/12 segmentos RETEST certifican hoy en since_change; solo 15m/RETEST/SHORT sigue al filo (delta=0.119 CI90=[-0.009,0.269] n=768). Novedad metodologica de la semana (no de este experimento en si): ayer (2026-11-14) se agrego a analyze.py el E[R] NETO de costes (COST_TICKS) en toda tabla, incluida segment_significance (ahora survives_fdr10 mide neto). Aplicado a sl_origin_vs_layer esto no cambia nada (sl_origin_vs_layer mide rOrig vs rMultiple, ambos con el mismo signo de costes, se cancelan en el delta); la limitacion permanente del verdict mecanico de eval_experiments() (mide rMultiple, no rOrig) declarada el 2026-11-08 sigue sin cambios y sigue siendo la razon de que slCauseMitigated del gate siga false. Ningun cambio de input nuevo en scalp_command.pine: el cambio real sigue aplicado desde 2026-09-26, sin ajustes. Detalle completo de la revision semanal en reviews/2026-week-46.md (el hallazgo principal de hoy es sobre shadow_rules, no sobre este experimento). 2026-11-21/22: CORRECCION IMPORTANTE. La investigacion de sl-inv-fvg-candle1-2026-11-21 (reviews/2026-11-21-inv-candle1.md) encontro que el 'since_change certifica 11/12 segmentos' de este experimento esta inflado por el mismo artefacto que en INV: estirones de 1-3 ticks de stop que cobran decenas de R y dominan la media bruta. Se agrego by_basis_min_stop (stop estructural >=0.3 ATR 1m) a sl_origin_vs_layer y, 2026-11-22, un by_tf_kind_side_min_stop dentro de since_change para medir por segmento con el mismo filtro + neto de costes + IC90 por dias. Resultado (since_change, post-2026-09-26, filtrado): 1m/LONG delta_net=-0.145 CI90=[-0.18,-0.107] n=8541 (PIERDE); 1m/SHORT delta_net=-0.086 CI90=[-0.112,-0.061] n=9185 (PIERDE); 2m/LONG delta_net=-0.102 CI90=[-0.131,-0.073] n=4546 (PIERDE); 2m/SHORT delta_net=-0.09 CI90=[-0.123,-0.052] n=4460 (PIERDE); 3m/LONG delta_net=-0.03 CI90=[-0.057,-0.002] n=2802 (pierde, al filo); 3m/SHORT delta_net=-0.064 CI90=[-0.107,-0.023] n=2524 (PIERDE); 5m/LONG delta_net=+0.055 CI90=[0.022,0.09] n=3101 (GANA); 5m/SHORT delta_net=+0.055 CI90=[0.004,0.106] n=2781 (GANA); 15m/LONG delta_net=+0.124 CI90=[0.063,0.194] n=1095 (GANA); 15m/SHORT delta_net=-0.016 CI90=[-0.092,0.046] n=966 (sin evidencia, cruza cero); 29m/LONG (gate) delta_net=+0.066 CI90=[-0.037,0.166] n=482 (sin evidencia, cruza cero); 29m/SHORT delta_net=+0.047 CI90=[-0.05,0.133] n=528 (sin evidencia, cruza cero). CONCLUSION: el cambio aplicado (global, todos los TF RETEST) es una MEZCLA -- confirma que PIERDE en 1m/2m/3m (el volumen mas grande del bus, ~27500 pares) y confirma que GANA en 5m y 15m/LONG (~7000 pares); 15m/SHORT y 29m (ambos lados, incluido el segmento del gate) siguen sin evidencia en ninguna direccion. El bus-level agregado (retestBar, n=41318) sale negativo (delta_net=-0.066 CI90=[-0.084,-0.049]) porque el volumen de 1m/2m/3m domina el promedio. Las 6 predicciones originales de predictions.jsonl (W37/W39, todas con signo positivo esperado +0.14 a +0.57) tenian razon de direccion solo en 5m (2/6); 1m/2m LONG y SHORT se revierten respecto a lo predicho. Esto explica el prediction_scoreboard de hoy (hit_direction_rate=33.3%, peor que azar). Propuesta formal en reviews/2026-week-47.md: revertir el input a 3-capas en 1m/2m/3m, mantenerlo en 5m y 15m/LONG, dejar 15m/SHORT y 29m sin tocar hasta tener evidencia. status sigue 'applied' (el cambio global SIGUE activo en TradingView sin ajuste todavia) pero ya no se trata como 'confirma 11/12 limpio'; ver experimento nuevo sl-basis-retest-narrow-2026-11-22 para la propuesta de acotar el scope. 2026-12-13 (REVISION SEMANAL week-50): since_change.by_tf_kind_side_min_stop con muestra mucho mayor confirma la mezcla -- 1m/2m/3m (ambos lados) PIERDEN neto con certeza (incluido 3m, antes al filo); 5m-LONG y 15m-LONG GANAN neto; 5m-SHORT se debilita a sin-evidencia (antes ganaba al filo); 29m-SHORT gana neto por primera vez. Ver sl-basis-retest-narrow-2026-11-22 para la propuesta actualizada; no se añade más narrativa diaria a este campo, ya es el experimento superseded.",
    "param": "sl_basis_retest",
    "from": "3-capas (sc_slbuf x ATR1m + piso sc_floor_atr5 + techo sc_cap_atr5 / sc_cap_adr)",
    "to": "mecha de la vela del retest (lg_slOrig con slBasis=retestBar / retestBar2, crudo)",
    "changeDate": "2026-09-26",
    "segment": {
      "kind": "RETEST"
    },
    "targetMetric": "expR",
    "minAfterN": 40,
    "evidence": {
      "source": "sl_origin_vs_layer.by_basis / by_tf_kind_side (medicion PARALELA: misma entrada y mismos TP, solo se mueve el stop; rMultiple = base 3-capas, rOrig = base mecha del retest). No requiere cambio en TradingView para medir.",
      "asOf": "2026-09-21 (lunes). Primer dia habil con dato nuevo genuino tras el fin de semana (+72 pares en todo el bus). n de pares resueltos subio de 13132 a 13204.",
      "retest_1m_long": {
        "n": 4111,
        "deltaER_orig_minus_layer": 0.147,
        "ci90": [
          0.084,
          0.21
        ],
        "ci90_no_cruza_cero": true,
        "nota": "n subio de 4078 a 4111, delta estable (0.152->0.147) -- decimotercera confirmacion."
      },
      "retest_1m_short": {
        "n": 2440,
        "deltaER_orig_minus_layer": 0.153,
        "ci90": [
          0.066,
          0.244
        ],
        "ci90_no_cruza_cero": true,
        "nota": "n subio de 2432 a 2440, delta identico (0.153) -- decimotercera confirmacion."
      },
      "retest_2m_long": {
        "n": 1919,
        "deltaER_orig_minus_layer": 0.151,
        "ci90": [
          0.078,
          0.228
        ],
        "ci90_no_cruza_cero": true,
        "nota": "TERCERA lectura consecutiva con dato genuinamente nuevo (primera 09-18, segunda 09-19, el 09-20 fue fin de semana sin trade real y no conto): n subio de 1897 a 1919, delta estable (0.153->0.151), CI90 practicamente igual (limite inferior 0.079->0.078). Cumple el criterio de '2-3 lecturas seguidas' que el experimento se puso a si mismo -- SE PROMUEVE a candidato de la propuesta formal hoy, con la misma advertencia de historial volatil que se le puso a 5m LONG cuando se sumo."
      },
      "retest_2m_short": {
        "n": 1097,
        "deltaER_orig_minus_layer": 0.134,
        "ci90": [
          0.04,
          0.232
        ],
        "ci90_no_cruza_cero": true,
        "nota": "n subio de 1092 a 1097, delta identico (0.134), limite inferior del CI90 practicamente igual (0.039->0.04) -- sigue candidato debil/al filo, no se promueve."
      },
      "retest_5m_long": {
        "n": 713,
        "deltaER_orig_minus_layer": 0.276,
        "ci90": [
          0.111,
          0.466
        ],
        "ci90_no_cruza_cero": true,
        "nota": "sin senales 5m LONG nuevas hoy (n identico a ayer, 713) -- no cuenta como lectura independiente nueva, se mantiene en su novena confirmacion."
      },
      "retest_5m_short": {
        "n": 409,
        "deltaER_orig_minus_layer": 0.489,
        "ci90": [
          0.138,
          0.896
        ],
        "ci90_no_cruza_cero": true,
        "nota": "n subio de 408 a 409 (+1), delta practicamente identico (0.49->0.489) -- sigue siendo la lectura mas solida del experimento por margen."
      },
      "overall_by_basis_retestBar": {
        "n": 8374,
        "deltaER": 0.175,
        "ci90": [
          0.133,
          0.219
        ],
        "nota": "n subio de 8313 a 8374, delta estable (0.178->0.175) -- sigue sin usarse sola como evidencia, la decision es por tf/side de la tabla de arriba."
      }
    },
    "next_steps": [
      "2026-09-05: se recupero signals/2026-09-03.jsonl (ver nota de la corrida en state.json/narrative y en el historico de los playbooks) -- estaba truncado de 1280 a 24 lineas por un commit 'heal' que en realidad BORRO datos en vez de repararlos.",
      "2026-09-06: EL MISMO BUG SE REPITIO -- un segundo commit 'heal 24 orphan signal(s) 2026-09-03' (0cf0a30, autor jesusreyna2016, ts commit 2026-09-04 20:31 -0500) volvio a truncar signals/2026-09-03.jsonl de 1280 a 24 lineas, DESPUES de que el agente ya lo habia arreglado el dia anterior (commit 945c337). Se restauro de nuevo desde 945c337. Se anadio una guarda permanente en analyze.py (file_integrity_check: compara lineas de cada signals/outcomes/*.jsonl contra el maximo visto en corridas previas via state.json.file_line_counts, y alerta si algun archivo ENCOGIO). Jesus debe revisar/desactivar el job externo de 'heal' de huerfanos -- esta confundiendo señales legitimas con duplicados y borrando datos reales dos veces en 3 dias.",
      "2026-09-07 (lunes): PRIMER DIA SIN REPETICION DEL BUG -- file_line_counts confirma que ningun signals/outcomes/*.jsonl encogio; todos los archivos crecieron o se mantuvieron. La guarda de analyze.py sigue activa por si vuelve a pasar. Llego dato genuinamente nuevo (38 signals, 44 outcomes de 2026-09-07 + 69/62 de 2026-09-06 que no estaban contados en la corrida anterior) -- retest_1m_long y retest_1m_short subieron de n con delta estable, primera confirmacion independiente real (ver evidence arriba).",
      "2026-09-08 (martes): SEGUNDO DIA SIN REPETICION DEL BUG, salto grande de dato genuinamente nuevo (primer dia habil completo post-feriado). retest_1m_long/short mejoran o se mantienen (segunda confirmacion independiente); retest_2m_short y retest_5m_long CERTIFICAN POR PRIMERA VEZ (este ultimo al filo del cero, tratar como debil). Nota de metodo importante: en el mismo dia, segment_significance de 2m/RETEST (ambos lados) REVIRTIO su certificacion negativa de ayer al cruzar el CI90 de nuevo por cero con mas muestra -- prueba de que hay que seguir siendo conservador incluso con lecturas que 'parecian asentadas' con n mediano (cientos, no miles). Aplicar el mismo escepticismo a las certificaciones nuevas de hoy (2m short, 5m long) hasta que se sostengan 2-3 corridas mas.",
      "Revision semanal del domingo: confirmar sobre walk-forward + segment_significance (FDR 10%), no solo in-sample (walk_forward todavia no esta listo, solo 2 semanas de datos).",
      "Anadir linea a predictions.jsonl con predictedDeltaER antes de aplicar.",
      "Cuando se confirme con datos nuevos genuinos (no solo restaurados) durante varios dias mas y walk-forward este listo: cambio en Pine = para RETEST usar lg_slOrig (mecha de la vela del retest) como SL de trabajo en 1m (long y short) y 5m/2m SHORT; en 2m LONG y 5m LONG esperar mas confirmacion (5m LONG certifica pero al filo). Poner changeDate el dia que se aplique en los 12 graficos.",
      "Vigilar: retestBar2 (1m SHORT = mecha vela retest + vela previa) sigue siendo una fraccion chica de la muestra 1m short -- puede mover el numero cuando crezca.",
      "2026-09-10 (jueves): salto grande de dato nuevo (bus asento signals/outcomes/2026-09-08.jsonl completos, +1203 pares en todo el dataset). Patron de metodo importante que se repite: 1m SHORT paso de un delta que parecia muy fuerte (n=514, delta=0.417) a uno mas moderado pero todavia solido (n=898, delta=0.181) -- confirma otra vez que las lecturas con n en los cientos bajos pueden sobrestimar el efecto, tratar el numero mas reciente (mayor n) como el mas representativo, no promediar con lecturas viejas de n mas chico. 5m LONG PERDIO la certificacion 'al filo' de ayer (CI90 volvio a cruzar cero) -- se cumplio la advertencia de tratarlo como debil; sacarlo de cualquier propuesta hasta que vuelva a certificar sostenido. 2m SHORT tambien se debilito (certifica al filo, limite inferior del CI90 en 0.001). El unico segmento que se fortalecio con mas confianza fue 1m LONG (tercera confirmacion, delta estable) y 5m SHORT (sigue siendo el efecto mas grande, con margen). Vista global: SOLO 1m LONG, 1m SHORT y 5m SHORT siguen siendo candidatos solidos para la propuesta de la revision semanal del domingo 2026-09-13; 2m SHORT es candidato debil; 2m LONG y 5m LONG quedan fuera por ahora.",
      "2026-09-11 (viernes): incidente de repo (origin/main reescrito rio arriba, sin ancestro comun con la rama local; verificado como superset sin perdida de datos, resuelto con git reset --hard origin/main -- ver playbooks para el detalle). Dato nuevo genuino post-reset. Vista actualizada de candidatos: 1m LONG sigue solido (cuarta confirmacion, delta 0.163); 1m SHORT certifica pero a un paso de perder la certificacion (limite inferior del CI90 bajo a 0.003, vigilar de cerca); 5m SHORT sigue siendo el efecto mas grande y ahora la lectura mas solida (CI90 se estrecho); 5m LONG RECUPERA la certificacion que habia perdido ayer (tercer vaiven en 3 dias, seguir tratando como inestable). 2m SHORT PIERDE la certificacion 'al filo' de ayer (CI90 volvio a cruzar cero) -- se une a 2m LONG como no-candidato. Vista para la revision semanal del domingo 2026-09-13: candidatos solidos = 1m LONG y 5m SHORT; candidato debil/al filo = 1m SHORT; inestable (no incluir todavia) = 5m LONG; fuera = 2m LONG y 2m SHORT.",
      "2026-09-12 (sabado, ultima corrida antes de la revision semanal de manana domingo 2026-09-13): dato nuevo genuino sin incidentes de repo (+713 pares). Dos movimientos favorables: 1m SHORT deja de estar 'al filo' -- el limite inferior de su CI90 subio de 0.003 a 0.022, ya no es el candidato mas fragil de los tres solidos. Y sobre todo: **5m LONG certifica por SEGUNDA lectura seguida** (09-11 y hoy, delta 0.154->0.187, CI90 cada vez mas lejos de cero) -- es la primera vez que cumple la barra de '2 lecturas seguidas del mismo lado' que el propio experimento se puso el 09-08 tras tres vaivenes en 3 dias; pasa de 'inestable, no incluir' a candidato EXPERIMENTAL para la propuesta de manana, con la advertencia explicita de su historial volatil (no tratarlo al mismo nivel de confianza que 1m LONG/SHORT o 5m SHORT hasta una tercera lectura). 1m LONG (quinta confirmacion) y 5m SHORT (sigue siendo el efecto mas grande, CI90 mas angosto) se mantienen como los dos candidatos mas solidos sin cambios de fondo. 2m LONG (sexta lectura sin certificar) sigue fuera; 2m SHORT sigue sin certificar pero ahora es el no-candidato mas cerca de cero (limite inferior del CI90 = -0.001). PARA LA REVISION SEMANAL DE MANANA: candidatos solidos = 1m LONG, 1m SHORT (ya no al filo), 5m SHORT; candidato experimental (2 lecturas, vigilar una tercera) = 5m LONG; fuera = 2m LONG y 2m SHORT (este ultimo el mas cerca de flipear, seguir vigilando aunque no se proponga todavia).",
      "2026-09-13 (domingo, REVISION SEMANAL): dato nuevo genuino (+719 pares, sin incidentes de perdida real -- ver nota de proceso en `asOf`, hubo un `git pull` con 'forced update' al iniciar la corrida por una reescritura upstream de `origin/main`, verificada como superset y resuelta sin perder trabajo local). **5m LONG cumple hoy su TERCERA lectura seguida certificando** (delta 0.187->0.255, CI90 cada vez mas lejos de cero) -- se gradua de 'candidato experimental' a candidato SOLIDO, aunque se mantiene la nota de historial volatil (3 vaivenes entre 09-08 y 09-11) como diferencia frente a 1m LONG (sexta confirmacion sin un solo vaiven en su historia). DECISION DE LA REVISION SEMANAL: se propone formalmente a Jesus aplicar el cambio de SL en `scalp_command.pine` (usar `lg_slOrig`/mecha del retest en vez del stop de 3 capas) en los 4 segmentos que certifican de forma estable con n>=20 post-cambio exigido: **1m LONG, 1m SHORT, 5m LONG, 5m SHORT**. 2m LONG y 2m SHORT quedan explicitamente fuera de la propuesta (septima y octava lectura sin certificar de forma estable). Se anadieron 4 lineas a `predictions.jsonl` (una por segmento, `predictedDeltaER` = delta medido hoy) para poder puntuar el acierto una vez Jesus aplique el cambio y se junte muestra post-cambio (afterN>=40, marcar `experimental` hasta 40+ muestras y 2 semanas consecutivas en la misma direccion, per agent-instructions.md). Ver `reviews/2026-week-37.md` para el detalle completo de la revision. Status del experimento se mantiene en `proposed` (no aplicado todavia en TradingView, `changeDate` sigue null) -- pasara a medirse antes/despues (y potencialmente a `confirmed`) recien cuando Jesus ponga fecha de cambio en los graficos.",
      "2026-09-14 (lunes, primer dia habil tras la revision semanal): dato nuevo minimo (+96 pares en todo el dataset, reapertura de Globex del domingo). **Los 4 segmentos propuestos ayer (1m LONG, 1m SHORT, 5m LONG, 5m SHORT) se mantienen todos con `delta_beats_zero=true` sin ningun retroceso** -- primer dia de confirmacion post-propuesta, deltas practicamente identicos a ayer en los cuatro. 5m LONG suma su CUARTA lectura seguida certificando. 2m LONG y 2m SHORT siguen fuera (octava y novena lectura sin certificar). Sin cambios a la propuesta: sigue en estado `proposed`, `changeDate` null, esperando que Jesus aplique el cambio en TradingView.",
      "2026-09-15 (martes, primer dia habil despues de la reapertura de Globex del domingo, dato genuino): los 4 segmentos propuestos en la revision semanal del 09-13 (1m LONG, 1m SHORT, 5m LONG, 5m SHORT) se mantienen TODOS con delta_beats_zero=true y sin ningun retroceso -- 1m LONG suma su octava confirmacion, 1m SHORT y 5m SHORT se mantienen estables, 5m LONG suma su QUINTA lectura seguida certificando (ya el doble del umbral de '2 lecturas seguidas' que se puso el propio experimento el 09-08). Movimiento notable: 2m SHORT se fortalecio (delta 0.093->0.117, CI90 ya no cruza cero) pero su limite inferior (0.014) sigue demasiado pegado a cero para promoverlo -- se mantiene como candidato debil/al filo, fuera de la propuesta hasta una segunda lectura consecutiva lejos de cero. 2m LONG sigue sin certificar (novena lectura). Sin cambios de estado: sigue `proposed`, `changeDate` null, esperando que Jesus aplique el cambio en TradingView. Nota de mantenimiento (no de dato): se corrigio hoy un bug de analyze.py que hacia que la alerta MUESTRA de 2026-W36/W37 (caida de n ya explicada por dedup, sin perdida de archivo real) se repitiera identica cada corrida para siempre en vez de solo mientras la cifra siguiera empeorando; el efecto se vera desde la proxima corrida.",
      "2026-09-16 (miercoles, dato nuevo genuino, +284 pares resueltos en todo el bus): los 4 segmentos propuestos el 09-13 (1m LONG, 1m SHORT, 5m LONG, 5m SHORT) se mantienen TODOS con `delta_beats_zero=true` y sin ningun retroceso -- 1m LONG suma su NOVENA confirmacion, 1m SHORT y 5m SHORT estables, **5m LONG suma su SEXTA lectura seguida certificando**. 2m SHORT se mantiene exactamente igual (delta 0.117, limite inferior del CI90 baja un poco de 0.014 a 0.011 -- sigue candidato debil/al filo, todavia sin una segunda lectura clara lejos de cero). 2m LONG sigue sin certificar, decima lectura seguida (delta 0.035, CI90 cruza cero). Sin cambios de estado: sigue `proposed`, `changeDate` null. La escalera de ejecucion sigue bloqueada en el peldano 0 (asesor) porque, aun con `gate.readyForLive=true` en 5m/RETEST/LONG (n>=100, E[R]>0, PF>=1.3, WR>=50), este mismo experimento -- la causa de SL dominante en RETEST -- sigue sin un `changeDate` ni muestra post-cambio; ese es exactamente el requisito que falta segun `execution-ladder.md` peldano 2. Nada accionable nuevo para Jesus hoy mas alla de: si va a aplicar el cambio de SL estructural en los 12 graficos, este es el dia con la evidencia mas solida acumulada hasta ahora (6 confirmaciones seguidas en el candidato mas fragil, 5m LONG).",
      "2026-09-17 (jueves, dato nuevo genuino, +1097 pares resueltos en todo el bus, el salto mas grande en varios dias): los 4 segmentos propuestos el 09-13 (1m LONG, 1m SHORT, 5m LONG, 5m SHORT) se mantienen TODOS con `delta_beats_zero=true` y sin ningun retroceso -- 1m LONG suma su DECIMA confirmacion (n=2737->3095, delta 0.15->0.142, CI90 [0.066,0.218]), 1m SHORT sube (n=1971->2085, delta 0.127->0.143, CI90 [0.046,0.247]), 5m LONG suma su SEPTIMA lectura seguida certificando (n=492->555, delta 0.248->0.218, CI90 [0.05,0.403]) y 5m SHORT sigue siendo el efecto mas grande, con margen (n=309->324, delta 0.554->0.514, CI90 [0.133,0.987]). 2m SHORT se mantiene candidato debil/al filo por otra corrida mas (n=895->939, delta 0.117->0.113, limite inferior del CI90 practicamente igual, 0.011 vs 0.012). 2m LONG sigue sin certificar, undecima lectura seguida (n=1327->1477, delta 0.035->0.05, CI90 [-0.018,0.12] -- el delta sube y el limite inferior se acerca a cero, vigilar si se acerca a certificar en las proximas corridas). Nota de gate: la semana ya cerrada 2026-W37 en el segmento 5m/RETEST/LONG (el segmento objetivo del gate de ejecucion) paso de PF=1.44 a PF=1.45 pero perdio 6 pares de muestra por el mismo mecanismo de dedup que ya afectaba los conteos agregados (n=241->235) -- primera vez que se ve este efecto a nivel de segmento individual, sin evidencia de perdida real de archivo (file_integrity_check limpio). Sin cambios de estado: sigue `proposed`, `changeDate` null, esperando que Jesus aplique el cambio en TradingView. Hallazgo nuevo en paralelo (no de este experimento): por primera vez el veredicto SA=GO certifica con significancia junto a SA=WAIT en el cruce agregado con Session Analyst (ver report.alerts); y en el desglose por kind/side, la rama AVOID de RETEST/LONG cruza a E[R] negativo por primera vez mientras la rama WAIT de RETEST/SHORT cruza a positivo -- ver playbooks para el detalle por lado.",
      "2026-09-18 (viernes): HEAD quedo detached tras el `git pull` porque `origin/main` fue reescrito rio arriba (historia sin ancestro comun con la rama local, primera vez que pasa desde 09-11) -- verificado que el commit remoto contenia todo el trabajo esperado (mismo tip de datos, ultimos 50 commits del bus) antes de resolver con `checkout -B main origin/main`, sin perdida. Dato nuevo genuino grande (+768 pares en todo el dataset). **HALLAZGO PRINCIPAL: retest_2m_long CERTIFICA POR PRIMERA VEZ** tras 11 lecturas seguidas sin lograrlo (delta 0.05->0.074, CI90 [-0.018,0.12]->[0.005,0.145], limite inferior cruza por encima de cero) -- se trata como candidato nuevo y fragil, no se suma todavia a la propuesta formal (mismo criterio de '2-3 lecturas seguidas' que se aplico a 5m LONG en la semana pasada). Los 4 segmentos ya propuestos (1m LONG/SHORT, 5m LONG/SHORT) se mantienen TODOS con `delta_beats_zero=true` y se fortalecen: 1m LONG suma su UNDECIMA confirmacion, 1m SHORT sube de delta 0.143 a 0.155, 5m LONG suma su OCTAVA lectura seguida con un salto notable (0.218->0.312), 5m SHORT estable como el efecto mas grande. 2m SHORT tiene su mejor lectura hasta ahora (limite inferior del CI90 0.011->0.031) pero se mantiene un dia mas como candidato debil antes de promoverlo. Nota de gate: en el segmento objetivo (5m/RETEST/LONG), la semana ya cerrada 2026-W36 volvio a perder 1 par por dedup (n=242, PF=1.18, sigue <1.3) y 2026-W37 tambien perdio 1 par (n=234, pero PF SUBIO a 1.47) -- el dedup a nivel de segmento sigue siendo benigno (sin evidencia de perdida real de archivo) pero ya van 3 corridas seguidas afectando este segmento especifico, vigilar que no erosione la serie. Sin cambios de estado en el experimento: sigue `proposed`, `changeDate` null, esperando que Jesus aplique el cambio en TradingView -- con 4 segmentos solidos (2 de ellos en su octava/undecima confirmacion sin un solo retroceso desde el 09-13) mas un quinto candidato nuevo (2m LONG), esta es la evidencia acumulada mas fuerte hasta ahora para aplicar el cambio.",
      "2026-09-19 (sabado): salto de dato grande, el mayor en varios dias (n 11452->13092, +1640; el bus asento de una vez los archivos de 2026-09-18, mismo 'forced update' inofensivo de origin/main de siempre). Los 4 segmentos ya propuestos el 09-13 (1m LONG/SHORT, 5m LONG/SHORT) se mantienen TODOS con delta_beats_zero=true y sin ningun retroceso -- 1m LONG y 1m SHORT suman su DUODECIMA confirmacion (ambos practicamente sin cambio de delta), 5m LONG su NOVENA lectura seguida (delta baja un poco, 0.312->0.276, sigue muy lejos de cero) y 5m SHORT sigue siendo el efecto mas grande. HALLAZGO DEL DIA: 2m LONG suma su SEGUNDA lectura seguida certificando y se fortalece mucho (delta 0.074->0.153, CI90 limite inferior 0.005->0.079) -- un paso mas cerca de cumplir el criterio de '2-3 lecturas' para sumarse a la propuesta formal (vigilar una tercera lectura). 2m SHORT tiene su mejor lectura hasta ahora (limite inferior del CI90 0.031->0.039) pero se mantiene un dia mas como candidato debil antes de promoverlo. Vista actualizada: candidatos solidos sin cambio = 1m LONG, 1m SHORT, 5m LONG, 5m SHORT (los 4 ya propuestos); candidato experimental en camino de promocion = 2m LONG (segunda lectura, falta una tercera); candidato debil/al filo = 2m SHORT. Sin cambios de estado: sigue `proposed`, `changeDate` null, esperando que Jesus aplique el cambio en TradingView -- con 4 segmentos solidos y un quinto candidato acercandose (2m LONG en su segunda confirmacion), esta sigue siendo la evidencia mas fuerte acumulada hasta ahora para aplicar el cambio.",
      "2026-09-20 (domingo, REVISION SEMANAL, cierre de 2026-W38): primer fin de semana sin ningun archivo signals/outcomes nuevo desde que arranco el bus -- los +37 pares resueltos de hoy en todo el bus son TIMEOUT forzado de senales pendientes desde el viernes, sin trade real nuevo. Por eso esta medicion (que solo usa pares con outcome real) da exactamente los mismos numeros que ayer en los 6 segmentos RETEST: 1m LONG n=4078 delta=0.152, 1m SHORT n=2432 delta=0.153, 2m LONG n=1897 delta=0.153, 2m SHORT n=1092 delta=0.134, 5m LONG n=713 delta=0.276, 5m SHORT n=408 delta=0.49 -- NO cuenta como una lectura independiente nueva para ningun candidato (2m LONG sigue en su segunda lectura, todavia sin la tercera que pedia el criterio de promocion). Revision semanal completa en reviews/2026-week-38.md: se mantiene la propuesta formal de 4 segmentos (1m LONG/SHORT, 5m LONG/SHORT) sin cambios; 2m LONG y 2m SHORT siguen fuera, mas cerca que nunca pero sin una tercera lectura genuina.",
      "2026-09-21 (lunes, primer dia habil con dato nuevo genuino tras el fin de semana, +72 pares en todo el bus): 1m LONG y 1m SHORT suman su DECIMOTERCERA confirmacion sin ningun retroceso (n=4111 y n=2440). 5m LONG y 5m SHORT no tuvieron senales 5m nuevas hoy (5m LONG n identico 713, 5m SHORT +1 a 409) -- se mantienen en su novena/decima lectura respectivamente, sin avance ni retroceso. HALLAZGO PRINCIPAL: 2m LONG cumple hoy su TERCERA lectura consecutiva con dato genuinamente nuevo sosteniendo la certificacion (delta 0.153->0.151, CI90 practicamente sin cambio) -- se GRADUA de 'candidato experimental, vigilar una tercera lectura' a candidato de la propuesta formal, con la misma advertencia de historial volatil que se le puso a 5m LONG cuando se sumo el 09-13. La propuesta pasa de 4 a 5 segmentos: 1m LONG, 1m SHORT, 2m LONG, 5m LONG, 5m SHORT. 2m SHORT sigue sin alcanzar el mismo umbral (delta identico a ayer, limite inferior del CI90 practicamente sin moverse, 0.039->0.04) -- sigue fuera de la propuesta. Sin cambios de estado: sigue 'proposed', changeDate null, esperando que Jesus aplique el cambio en TradingView -- con 5 segmentos ahora con evidencia solida/experimental, esta es la evidencia acumulada mas fuerte y mas amplia hasta ahora para aplicar el cambio.",
      "2026-09-22 (martes, salto de dato grande y genuino: el bus asento de una vez el lote de +1027 outcomes de 2026-09-21, n total de pares resueltos 13204->14160): los 5 segmentos ya propuestos (1m LONG/SHORT, 2m LONG, 5m LONG/SHORT) se mantienen TODOS con delta_beats_zero=true y sin ningun retroceso -- 1m LONG y 1m SHORT suman su DECIMOCUARTA/DECIMOQUINTA confirmacion (n=4493 y n=2611, deltas estables 0.132 y 0.142), 2m LONG suma su CUARTA lectura seguida (n=2081, delta 0.14, practicamente identico a ayer) y 5m LONG/SHORT tienen su primera lectura con dato nuevo desde el 09-21 y ambos se fortalecen (5m LONG delta 0.276->0.299, 5m SHORT delta 0.489->0.455 -- este ultimo baja un poco pero sigue siendo el efecto mas grande). HALLAZGO DEL DIA: 2m SHORT tiene su MEJOR lectura hasta ahora -- el limite inferior del CI90 sube de 0.04 a 0.057 (+42%), la subida mas grande en varias corridas -- pero todavia queda por debajo del rango tipico de graduacion de los 5 segmentos ya promovidos (~0.07-0.08 de limite inferior); se mantiene un dia mas como candidato debil/al filo, mas cerca que nunca. Nota en paralelo (no de este experimento, mismo mecanismo de SL): en INV/LONG (buy-ifvg.md) 1m certifica por primera vez a favor del SL de 3 capas (delta -0.323, CI90 no cruza cero) y 2m certifica por primera vez a favor del SL de vela-1 (delta +1.169, CI90 muy ancho, n=48 todavia chico) -- direcciones opuestas entre si, ninguno accionable todavia, pero primera senal estadistica real de esta medicion fuera de RETEST. Sin cambios de estado en este experimento: sigue 'proposed', changeDate null.",
      "2026-09-24 (jueves, dato nuevo genuino y parejo en los 6 segmentos, +189/+218/+137/+105/+50/+34 en n de 1m LONG/1m SHORT/2m LONG/2m SHORT/5m LONG/5m SHORT respectivamente): los 6 segmentos RETEST se mantienen TODOS con delta_beats_zero=true y sin ningun retroceso -- 1m LONG n=5025 delta=0.13 CI90=[0.076,0.188], 1m SHORT n=3032 delta=0.146 CI90=[0.071,0.226], 2m LONG n=2299 delta=0.153 CI90=[0.086,0.224], 2m SHORT n=1357 delta=0.138 CI90=[0.052,0.225] (segundo dia seguido sosteniendo la graduacion del 09-23, ya no es lectura de un solo dia), 5m LONG n=827 delta=0.297 CI90=[0.146,0.468], 5m SHORT n=498 delta=0.365 CI90=[0.091,0.706] (sigue siendo el efecto mas grande). Con las 6 ramas certificando de forma estable durante varias semanas seguidas y muestras que van de cientos a miles, este es el experimento mas maduro de todo el bus -- la evidencia acumulada ya no deja ningun segmento RETEST fuera de la propuesta. Sigue 'proposed', changeDate null, esperando que Jesus aplique el cambio de SL estructural (lg_slOrig, mecha del retest) en scalp_command.pine.",
      "2026-09-26 (sabado, dato de 2026-09-25 (viernes) llegando completo, +499/+436/+219/+214/+96/+77 en n de 1m LONG/1m SHORT/2m LONG/2m SHORT/5m LONG/5m SHORT respectivamente): los 6 segmentos RETEST se mantienen TODOS con delta_beats_zero=true y sin ninguna reversion -- 1m LONG n=5545 delta=0.148 CI90=[0.094,0.204] (se fortalece un poco de 0.13), 1m SHORT n=3468 delta=0.15 CI90=[0.083,0.222] (estable), 2m LONG n=2530 delta=0.154 CI90=[0.09,0.223] (estable), 2m SHORT n=1571 delta=0.151 CI90=[0.064,0.244] (se fortalece de 0.138), 5m LONG n=933 delta=0.273 CI90=[0.139,0.43] (baja un poco de 0.297, sigue muy lejos de cero), 5m SHORT n=575 delta=0.363 CI90=[0.097,0.653] (estable, sigue el efecto mas grande). Nota de metodo importante: el mismo dia, el E[R] crudo de SELL RETEST (1m/2m/5m SHORT) se debilito en las tres ramas en `by_tf_kind_side`/`segment_significance` (1m SHORT incluso perdio el CI90-fuera-de-cero por primera vez) -- pero el delta de ESTE experimento (SL estructural vs 3 capas) NO comparte esa debilidad, se mantiene igual o mejor en los tres TF SHORT. Confirma que este experimento mide algo distinto del nivel absoluto de E[R] (compara dos bases de SL con la misma entrada y mismo TP), y es una senal de robustez: la ventaja del SL estructural no depende de que el dia sea bueno o malo para SHORT. Incidente de repo distinto a los anteriores: el harness bloqueo `checkout -B`/`reset --hard` como destruccion local irreversible; resuelto sin perder nada con `git merge origin/main --allow-unrelated-histories -X theirs` (arbol final identico a origin/main). Mejora permanente a analyze.py: nueva funcion `shadow_weekly()` (desglosa el modo sombra por semana ISO) -- primer resultado, no de este experimento pero relacionado: el modo sombra actual (que todavia NO incorpora este SL estructural, sigue usando el stop de 3 capas del indicador) le gano al indicador crudo 3 semanas seguidas (W36-W38) pero perdio esta semana (W39 parcial) -- otro argumento a favor de aplicar el cambio de SL antes de subir de peldano. Sigue 'proposed', changeDate null.",
      "2026-09-27 (domingo, REVISION SEMANAL, cierre 2026-W39): primer dia sin trade nuevo desde el cambio (aplicado ayer sabado, fin de semana sin sesion CME) -- prediction_scoreboard confirma appliedDate=2026-09-26 en las 6 lineas de predictions.jsonl (4 de W37 + 2 nuevas de 2m LONG/SHORT anadidas hoy), todas en status 'accruing' con afterN=0, como se esperaba. Antes del cambio, los 6 segmentos RETEST cerraron su ultima lectura in-sample con delta_orig_minus_layer/CI90: 1m LONG 0.148 [0.094,0.204] n=5545, 1m SHORT 0.15 [0.083,0.222] n=3468, 2m LONG 0.154 [0.09,0.223] n=2530, 2m SHORT 0.151 [0.064,0.244] n=1571, 5m LONG 0.273 [0.139,0.43] n=933, 5m SHORT 0.363 [0.097,0.653] n=575 -- sin ninguna reversion en ninguno de los 6 en toda su historia de confirmaciones. sl_origin_vs_layer sigue corriendo la medicion paralela (rMultiple=3-capas, rOrig=mecha) independiente del cambio real en TradingView, asi que se puede seguir comparando ambos stops aunque el SL real ya cambio -- util para verificar que el efecto medido en produccion coincide con lo medido in-sample. Primer chequeo real: esperar hasta que haya trades del lunes 2026-09-28 en adelante (afterN>=20 minimo, 40 para no marcarlo 'experimental' segun agent-instructions.md) antes de poder comparar antes/despues real. Nada que decidir hoy sobre este experimento mas alla de seguir vigilando el scoreboard cada corrida.",
      "2026-09-28 (lunes, primer dia con trades reales bajo el SL nuevo -- el cambio se aplico el sabado 2026-09-26 y no hubo sesion CME el domingo): se encontro y arreglo un bug en analyze.py -- eval_experiments() solo calculaba beforeN/afterN/verdict para status 'running'/'proposed', nunca para 'applied'. Como este experimento paso a 'applied' el 09-26, se habria quedado sin medicion antes/despues PARA SIEMPRE (el verdict confirmed/rejected que este mismo archivo lleva semanas anticipando nunca se habria calculado). Se agrego 'applied' a la lista de estados elegibles (mejora permanente, commit de hoy). Con el fix, el agregado (segment={'kind':'RETEST'}, sin desglose tf/side) da beforeN=17449 afterN=89 expR 0.057->0.225, verdict mecanico 'confirmed' (delta=0.168>0.05, afterN=89>=40) y dispara la alerta EXPERIMENTO CONFIRMADO en report.md de hoy. NO SE TOMA ESE VERDICT AL PIE DE LA LETRA: el desglose real por segmento en prediction_scoreboard (las lineas de predictions.jsonl por tf/side) muestra un primer dia volatil y contradictorio -- 1m LONG (n=37, la rama con mas historia e in-sample mas estable de las seis) sale con realDeltaER=-0.055, DIRECCION CONTRARIA a lo predicho (+0.152); 1m SHORT (n=33) sale con realDeltaER=+0.567, mas de 4x lo predicho (+0.143); 2m LONG/SHORT y 5m LONG/SHORT todavia con afterN de un solo digito (1, 3, 6, 9), sin ninguna base para leer direccion. Esto es exactamente el patron que el propio historial in-sample de este experimento documento una y otra vez ('lecturas con n en los cientos bajos pueden sobrestimar el efecto') pero mas extremo (aqui n esta en las decenas, no en los cientos, y es UN SOLO DIA). DECISION: el status se mantiene en 'applied', NO se sube a 'confirmed' todavia pese al verdict mecanico de hoy -- se sigue vigilando dia a dia hasta que cada segmento (no el agregado) junte afterN>=40 y, per agent-instructions.md, se vea la misma direccion sostenida 2 semanas seguidas antes de tratarlo como resultado real. Revisar de nuevo mañana con el segundo dia de dato real.",
      "2026-09-29 (martes, tercer dia real de trading bajo el SL nuevo desde el sabado 09-26): salto grande de afterN agregado (89->999) al asentarse mas dato real. El verdict mecanico de eval_experiments() sigue en 'confirmed' a nivel agregado (beforeN=17367 afterN=999, expR 0.056->0.114) pero el desglose por segmento en prediction_scoreboard (predictions.jsonl) ya tiene muestra suficiente para desconfiar del agregado, NO para confirmarlo: de los 6 segmentos propuestos, SOLO 2 van en la direccion predicha -- 1m SHORT (n=454) realDeltaER=+0.16 vs +0.143 predicho (acierta) y 2m SHORT (n=164) realDeltaER=+0.354 vs +0.151 predicho (acierta, sobra) -- mientras que LOS OTROS 4 SALEN EN DIRECCION CONTRARIA: 1m LONG (n=199) realDeltaER=-0.174 vs +0.152 predicho, 2m LONG (n=83) realDeltaER=-0.097 vs +0.154 predicho, 5m LONG (n=44) realDeltaER=-0.228 vs +0.255 predicho, 5m SHORT (n=55) realDeltaER=-0.277 vs +0.567 predicho. hit_direction_rate del prediction_scoreboard cae a 33.3% (2/6) con mae_deltaER=0.354, la peor calificacion del scoreboard hasta la fecha. Es el patron opuesto al que domina el resto del bus (donde SHORT y LONG solian moverse parecido): aqui el SL nuevo parece estar ayudando en SHORT (1m y 2m, n ya no chico) y perjudicando en LONG (los 3 TF, incluido 1m LONG que era la rama con mas historia in-sample de las seis) mas 5m SHORT (n todavia chico, 55, tratar con cautela). DECISION: el estado se mantiene en 'applied', el verdict mecanico 'confirmed' del agregado NO se toma al pie de la letra y no se reporta a Jesus como exito -- se recomienda EXPLICITAMENTE seguir vigilando dia a dia sin tocar nada mas (ni revertir ni reforzar) hasta que: (a) cada segmento LONG junte afterN>=40 (1m y 2m ya lo cumplen hoy, 5m LONG con 44 esta al filo) y (b) se sostenga la misma direccion 2 semanas seguidas por segmento, per agent-instructions.md. Si el patron LONG-negativo se sostiene con mas muestra en las proximas corridas (en particular 1m LONG, que ya tiene n=199 y viene de ser el segmento mas maduro y estable de toda la evidencia in-sample), ese es el escenario que justificaria proponer revertir el SL a 3 capas SOLO en el lado LONG de RETEST en la revision semanal del domingo 2026-10-04, dejando SHORT con el SL nuevo. No se propone ese revert todavia porque 3 dias (con un fin de semana sin sesion CME de por medio) es muy poca muestra temporal para distinguir una reversion real de ruido post-cambio -- ver el propio historial de este experimento (in-sample) documentando varias veces que lecturas con n en las decenas/cientos bajos sobrestiman el efecto en cualquier direccion.",
      "2026-09-30 (miercoles, cuarto dia real de trading bajo el SL nuevo): el verdict mecanico agregado SIGUE en 'confirmed' (dispara la alerta EXPERIMENTO CONFIRMADO en report.md de hoy otra vez) y SIGUE sin tomarse al pie de la letra -- el desglose por segmento de prediction_scoreboard, con n ya bastante mas grande en los 6 (1m LONG n=437, 1m SHORT n=800, 2m LONG n=194, 2m SHORT n=318, 5m LONG n=76, 5m SHORT n=114 -- los 6 superan ya el afterN>=40 de agent-instructions.md), mantiene EXACTAMENTE el mismo patron de direccion que ayer, ahora con mucha mas muestra detras: 1m SHORT realDeltaER=+0.142 (vs +0.143 predicho, acierta casi exacto) y 2m SHORT realDeltaER=+0.167 (vs +0.151 predicho, acierta) siguen siendo los UNICOS 2 segmentos que confirman; 1m LONG realDeltaER=-0.028, 2m LONG realDeltaER=-0.097, 5m LONG realDeltaER=-0.151 y 5m SHORT realDeltaER=-0.086 siguen en direccion CONTRARIA a lo predicho (hit_direction_rate=33.3%, mae_deltaER=0.251). Nota importante: la hipotesis de ayer ('SHORT ayuda, LONG perjudica') ya NO describe el patron con precision -- 5m SHORT tambien se dio vuelta a negativo hoy con n=114 (ya no es 'n todavia chico', son 4 dias seguidos de dato real). El patron mas preciso hoy es: SOLO 1m y 2m SHORT confirman; las 3 ramas LONG (1m/2m/5m) Y 5m SHORT no confirman. Es el CUARTO dia consecutivo (09-28, 09-29, 09-30, y contando) con la misma division 2-vs-4, cada vez con mas muestra, sin ninguna reversion hacia el lado predicho en los 4 segmentos que fallan. Todavia no se cumple el criterio propio del experimento de '2 semanas consecutivas en la misma direccion' antes de tratarlo como resultado real, pero con afterN ya por encima de 40 en los 6 segmentos y 3-4 dias seguidos sin cambio de signo, el balance de evidencia se esta inclinando hacia un revert parcial. RECOMENDACION EXPLICITA para la revision semanal del domingo 2026-10-04 (no antes, hace falta ver si el patron se mantiene el resto de la semana): si 1m LONG, 2m LONG, 5m LONG y 5m SHORT siguen en direccion negativa el domingo, proponer formalmente revertir sl_basis_retest a '3-capas' en esos 4 segmentos (mantener la mecha del retest solo en 1m y 2m SHORT, que son los que realmente mejoraron). Correlacion en paralelo (no causal, anotar solo): el mismo segmento 2m/RETEST/LONG perdio hoy su significancia en segment_significance (survives_fdr10 paso de true a false, CI90=[-0.008,0.069] cruza cero por primera vez en semanas, ver report.alerts de hoy) -- dos senales independientes (el experimento de SL y la significancia cruda del segmento) apuntando en la misma direccion de deterioro para 2m LONG en la misma corrida.",
      "2026-10-02 (viernes, sexto dia habil real bajo el SL nuevo desde el sabado 09-26): afterN agregado ya grande en los 6 segmentos (1m LONG=1310, 1m SHORT=1323, 2m LONG=581, 2m SHORT=593, 5m LONG=201, 5m SHORT=203). Los 3 segmentos LONG SIGUEN en direccion CONTRARIA a lo predicho y sin mejorar vs ayer: 1m realDeltaER=-0.091 (predicho +0.152), 2m realDeltaER=-0.092 (predicho +0.154), 5m realDeltaER=-0.072 (predicho +0.255). NOVEDAD: el lado SHORT, que venia confirmando con claridad, se debilita en los 3 TF -- 1m SHORT casi plano (realDeltaER=+0.003 vs +0.143 predicho, ayer era +0.081), 2m SHORT sigue positivo pero mas debil (+0.038 vs +0.151 predicho, ayer +0.061), 5m SHORT empeora (-0.139 vs +0.567 predicho, ayer -0.072). hit_direction_rate se mantiene en 33.3% (2/6) pero mae_deltaER sube a 0.296, la peor lectura del scoreboard hasta la fecha. decay_weekly_by_segment de W40 (casi cerrada) muestra ruido adicional en 5m: 5m LONG se da vuelta a POSITIVO esta semana (n=196 E[R]=+0.068, rompe 2 semanas negativas) mientras 5m SHORT se da vuelta a NEGATIVO (n=201 E[R]=-0.033, rompe su racha positiva) -- consistente con que 5m (menor n) es el TF mas ruidoso de los 6, no un cambio de regimen. 1m y 2m LONG, los de mayor muestra y mas consistentes dia a dia, siguen negativos sin ninguna reversion desde el cambio. DECISION: siguen siendo 6 dias habiles de calendario desde el cambio (09-28 a 10-02), todavia no las '2 semanas consecutivas' del propio criterio del experimento -- se mantiene NO revertir hoy. Para la revision semanal del domingo 2026-10-04: si 1m y 2m LONG siguen negativos (son los que importan, con mas muestra y sin ruido de 5m), proponer formalmente revertir sl_basis_retest a 3-capas en RETEST LONG (1m/2m al menos; 5m LONG revirtio hoy a positivo, tratar con mas cautela y mas muestra antes de meterlo en el mismo paquete). El lado SHORT ya no es un bloque limpio de 'mejora en los 3 TF' -- sostener 1m/2m SHORT con el SL nuevo pero vigilar 1m SHORT (casi plano) y 5m SHORT (ya negativo) de cerca, no asumir que todo SHORT se mantiene con la misma fuerza que hace una semana.",
      "2026-10-03 (sabado, septimo dia de calendario desde el cambio, pero el hallazgo de hoy es metodologico, no de muestra nueva): se revisa la cadena de razonamiento de los ultimos 6 dias (09-28 a 10-02) que usaba prediction_scoreboard/eval_experiments para decir 'LONG se esta revirtiendo, preparar revert parcial el domingo'. Esa lectura compara expR de rMultiple ANTES vs DESPUES de changeDate -- pero appliedNote ya decia que 'el feed NO cambia: sigue registrando el 3 capas como rMultiple y la mecha como rOrig'. Si rMultiple se calcula IGUAL antes y despues del cambio (siempre 3 capas, sin importar que input este activo en el Pine), un before/after sobre rMultiple NO puede medir el efecto de mover el SL -- solo mide como vino el mercado en el periodo 'after' (28 sep - 2 oct, que coincide con la semana W40 de bajo E[R] global, ver decay_weekly W40=0.013, casi identico al 'after' agregado de este experimento =0.014). Es una confusion clasica de regimen de mercado disfrazada de efecto del experimento. SE AGREGO HOY a analyze.py un campo nuevo sl_origin_vs_layer.since_change: el mismo emparejado (rOrig vs rMultiple, simultaneos, sin mezclar con calendario) que ya certifica el experimento en agregado, pero restringido a recvDate>=2026-09-26 (n=4734 en total RETEST). Resultado con la metrica correcta: NINGUN segmento sale negativo (delta_below_zero=false en los 6). 1m LONG delta=+0.001 CI90=[-0.071,0.078] (plano, no niega el experimento); 1m SHORT delta=+0.055 CI90=[-0.025,0.137] (plano, no confirma todavia); 2m LONG delta=+0.193 CI90=[0.075,0.322] -- CONFIRMA POSITIVO incluso solo con dato post-cambio (n=780); 2m SHORT delta=+0.025 CI90 cruza cero (plano); 5m LONG delta=+0.063 CI90 cruza cero (plano, n=278); 5m SHORT delta=+0.075 CI90 cruza cero (plano, n=208). El patron real es: el efecto se ENCOGIO frente a la estimacion in-sample completa (esperable, optimismo de haber minado 6 segmentos durante semanas) pero NO SE INVIRTIO en ninguno. CORRECCION DE RUMBO: se retira la recomendacion de las corridas 09-29 a 10-02 de formalizar un revert parcial de sl_basis_retest a LONG en la revision semanal de manana domingo 2026-10-04. Recomendacion para manana: NO revertir nada; documentar en la revision semanal que prediction_scoreboard no es la metrica valida para ESTE experimento en particular (si lo es para experimentos que cambien directamente el input que alimenta rMultiple) y que sl_origin_vs_layer.since_change es la referencia a vigilar de aqui en adelante. Seguir mirando since_change semana a semana; si algun segmento desarrolla delta_below_zero=true con n>=40 ahi si habria caso real para revertir ese segmento especifico.",
      "2026-10-04 (domingo, REVISION SEMANAL, octavo dia de calendario desde el cambio, sin dato jsonl nuevo del cron pero con el cierre formal de la semana 2026-W40): since_change (n=4734 total RETEST) con el cierre de W40 confirma la correccion de ayer con un dia mas de perspectiva. De los 6 segmentos con n>=100 post-cambio, SOLO 2m/RETEST/LONG sigue confirmando limpio (n=780, delta=+0.193 CI90=[0.075,0.322], no cruza cero); los otros 5 (1m LONG n=1545, 1m SHORT n=1236, 2m SHORT n=559, 5m LONG n=278, 5m SHORT n=208) quedan planos -- CI90 cruza cero en los dos sentidos, NINGUNO con delta_below_zero=true. Nueva alerta permanente agregada a analyze.py hoy (material_alerts): compara automaticamente cuantos segmentos con n>=100 confirman en since_change vs el total, para no depender de que el agente lo note a mano cada vez. Lectura honesta para la revision semanal (ver reviews/2026-week-40.md): el 'cambio del mes' del 2026-09-26 se declaro con 6/6 segmentos certificando en agregado historico (mezcla pre+post cambio) y una racha de ~18 lecturas sin reversion -- pero la UNICA medicion que aisla el efecto real (pareada, solo post-cambio) hoy solo sostiene esa fuerza en 1 de 6 segmentos; el resto simplemente no tiene evidencia suficiente todavia para confirmar NI para revertir. prediction_scoreboard (hit_direction_rate=33.3%, peor que un volado) mide lo mismo que ya se identifico como confundido con el regimen de mercado (rMultiple no cambia con el input del Pine) -- no usar ese numero para juzgar este experimento especifico, pero SI como leccion de metodo: la proxima vez que 6/6 segmentos certifiquen en agregado historico sin haber visto una sola lectura post-cambio real, declarar el 'cambio del mes' con mas cautela (marcar explicitamente 'pendiente de since_change' en vez de 'evidencia madura'). DECISION: no revertir nada. Mantener aplicado en los 6 segmentos, seguir acumulando since_change semana a semana; solo revertir un segmento especifico si desarrolla delta_below_zero=true con n>=40.",
      "2026-10-06 (martes, incidente de repo del dia -- ver buy-retest.md -- sin perdida de dato): eval_experiments() en report.json pone por primera vez verdict=\"flat\" para este experimento en su evaluacion agregada formal antes/despues (beforeN=16583 expR=0.061 vs afterN=6438 expR=0.013) -- confirma con muestra ya grande lo que la alerta de ayer avisaba (\"el efecto se encoge\"). NO es \"rejected\" (expR post-cambio sigue positivo, no negativo), asi que sigue sin caso para revertir, pero ya no corresponde describirlo como \"cambio ganador\" en el agregado. since_change por segmento (n=5895 total RETEST, recvDate>=2026-09-26) con un dia mas de perspectiva: SOLO 2m/RETEST/LONG sigue confirmando limpio (n=954, delta=+0.145 CI90=[0.039,0.258]); los otros 5 (1m LONG n=1900 delta=-0.015, 1m SHORT n=1557 delta=+0.04, 2m SHORT n=713 delta=+0.028, 5m LONG n=342 delta=+0.04, 5m SHORT n=273 delta=+0.059) siguen planos, ninguno delta_below_zero=true. Dato adicional que contextualiza el verdict=\"flat\": en 1m/RETEST/LONG, TANTO layer_expR (-0.05) COMO orig_expR (-0.065) son negativos desde el cambio -- el deterioro de ese segmento (ver decay_weekly_by_segment, 3 semanas cayendo, W41 ya en -0.108) no depende de que SL se use, es de regimen/muestra, no del experimento en si. DECISION: sin cambio -- mantener aplicado en los 6 segmentos, no revertir nada; bajar la confianza declarada del \"cambio del mes\" de 2026-09-26 a \"neutro en agregado, con una excepcion que si gana (2m LONG)\". Vigilar si algun segmento desarrolla delta_below_zero=true con n>=40, que seria el primer caso real para revertir.",
      "2026-10-07 (miercoles): since_change (recvDate>=2026-09-26) sigue el mismo patron que ayer sin cambio de fondo -- de los 6 segmentos RETEST con n>=100, SOLO 2m/RETEST/LONG sigue confirmando limpio (delta_beats_zero=true). verdict agregado formal sigue en 'flat' (sin recalculo nuevo hoy en report.json mas alla del crecimiento de n). Sin reversion en ningun segmento (delta_below_zero=false en todos). DECISION sin cambio: mantener aplicado en los 6 segmentos, no revertir nada.",
      "2026-10-08 (jueves): since_change (recvDate>=2026-09-26, muestra mas grande hoy, n=7610 total RETEST+INV) AMPLIA la confirmacion limpia de 1 a 4 de los 6 segmentos RETEST: 2m/RETEST/LONG sigue confirmando (delta=+0.105 CI90=[0.025,0.198]); 5m/RETEST/LONG CERTIFICA POR PRIMERA VEZ (n=485, delta=+0.245 CI90=[0.022,0.523], antes plano con CI90=[-0.059,0.137]); 1m/RETEST/SHORT CERTIFICA POR PRIMERA VEZ (n=1904, delta=+0.084 CI90=[0.008,0.158], antes plano). 1m/RETEST/LONG sigue plano (n=2542, delta=+0.015 CI90=[-0.048,0.073]) y 2m/5m SHORT siguen planos sin cambio de fondo. Ningun segmento sale delta_below_zero=true. Sube la confianza del cambio aplicado el 09-26 aunque el verdict agregado formal (que mezcla los 6 segmentos y toda la ventana before/after sin distinguir) siga en 'flat' -- la lectura por segmento es mas informativa que el agregado aqui. Se corrio ademas sl_origin_vs_layer.since_change por primera vez con muestra real para kind=INV (fuera del alcance de este experimento, que es RETEST-only): mixto y negativo con significancia en 2 de 3 TF de INV/LONG y en 1m INV/SHORT -- confirma que la exclusion original de kind=INV en este experimento fue correcta, no evaluar extenderlo ahi (ver buy-ifvg.md/sell-ifvg.md). DECISION sin cambio: mantener aplicado en los 6 segmentos RETEST, no revertir nada, no extender a INV.",
      "2026-10-11 (domingo, REVISION SEMANAL): con el pareo de sigId corregido anoche (analyze.py commit 57c2aee, recupera pares que 'last-wins' descartaba) y afterN ya en 10296, la confirmacion por segmento RETIENE sólo 2 de 6 segmentos (antes 4 el 2026-10-08): 1m/RETEST/SHORT (n=2142, delta=+0.099 CI90=[0.032,0.169]) y 5m/RETEST/LONG (n=593, delta=+0.243 CI90=[0.052,0.472]). 1m/RETEST/LONG (n=3290, delta=+0.056 CI90=[-0.011,0.13]), 2m/RETEST/LONG (n=1608, delta=+0.07 CI90=[-0.006,0.149]), 2m/RETEST/SHORT (n=973, delta=+0.031 CI90=[-0.057,0.12]) y 5m/RETEST/SHORT (n=365, delta=+0.038 CI90=[-0.062,0.139]) vuelven a plano. Ningun segmento sale delta_below_zero=true. Verdict agregado formal (eval_experiments, mezcla los 6 segmentos): 'flat' (beforeN=18341 expR=0.052 -> afterN=10296 expR=0.037). No esta claro si el pareo corregido es la causa de que la confirmacion por segmento haya bajado de 4 a 2 (mas muestra real con el mismo pareo tambien podria explicarlo) -- vigilar la proxima corrida con dato nuevo real (esta semana fue fin de semana, sin sesion CME) para separar ambos efectos. DECISION sin cambio: mantener aplicado en los 6 segmentos RETEST, no revertir nada (ninguno negativo con significancia), no declarar 'confirmed' a nivel de gate (slCauseMitigated de 5m/RETEST/LONG sigue false pese a que ese segmento si certifica individualmente -- ver reviews/2026-week-41.md).",
      "2026-10-12 (lunes, feriado bancario EEUU/Columbus Day, sesion CME de bajo volumen, dia habil pero corto en dato real): since_change (recvDate>=2026-09-26, n=9349 total RETEST+INV, subio de 9237 el 10-11) mantiene la misma foto que el domingo -- SOLO 2 de 6 segmentos RETEST siguen confirmando limpio: 1m/RETEST/SHORT (n=2145, delta=+0.099 CI90=[0.029,0.175]) y 5m/RETEST/LONG (n=616, delta=+0.224 CI90=[0.035,0.443], el segmento del gate de ejecucion). 2m/RETEST/LONG sigue al filo sin certificar (n=1633, delta=+0.071 CI90=[-0.007,0.146], limite inferior casi en cero, igual que el domingo). 1m/RETEST/LONG (n=3349, delta=+0.057 CI90=[-0.007,0.126]), 2m/RETEST/SHORT (n=973, delta=+0.031 CI90=[-0.057,0.12]) y 5m/RETEST/SHORT (n=365, delta=+0.038 CI90=[-0.062,0.139]) siguen planos. Ningun segmento sale delta_below_zero=true. Verdict agregado formal (eval_experiments) sigue en \"flat\". Sin cambio de fondo desde la revision semanal del 10-11 (dato nuevo escaso por el feriado) -- DECISION sin cambio: mantener aplicado en los 6 segmentos RETEST, no revertir nada, seguir vigilando since_change semana a semana.",
      "2026-10-13 (martes, primer dia habil completo post-feriado): since_change (recvDate>=2026-09-26, n=10149, subio de 9349 ayer) mantiene la misma foto -- de los 7 segmentos con n>=100 post-cambio, SOLO 2 siguen confirmando limpio: 1m/RETEST/SHORT (n=2271, delta=+0.091 CI90=[0.024,0.16]) y 5m/RETEST/LONG (n=669, delta=+0.212 CI90=[0.043,0.415]). 2m/RETEST/LONG sigue al filo sin certificar (n=1775, delta=+0.064 CI90=[-0.007,0.139], practicamente identico a ayer). Ningun segmento sale delta_below_zero=true. Verdict agregado formal (eval_experiments) sigue en flat (beforeN=18341 expR=0.052 -> afterN=11291 expR=0.036). Nota en paralelo (no de este experimento, mismo mecanismo de SL): walk_forward.testWeeks avanzo a [W41,W42]; en esa ventana nueva, rr1_threshold_cut_oos (experimento sc-min-rr-cut, cerrado rejected_oos) muestra que el baseline SIN ningun corte se fortalece en 2m y 5m RETEST/LONG (2m ya certifica limpio OOS, antes al filo) mientras se debilita en los tres TF RETEST/SHORT (los tres pierden la significancia que tenian) -- posible rotacion de regimen LONG/SHORT entre ventanas, no tiene que ver con el SL de este experimento pero contextualiza por que 5m/RETEST/SHORT perdio su survives_fdr10 hoy por primera vez (ver sell-retest.md). DECISION sin cambio: mantener aplicado en los 6 segmentos RETEST, no revertir nada, seguir vigilando since_change semana a semana.",
      "2026-10-14 (miercoles, CPI 13:30 UTC): since_change (recvDate>=2026-09-26, n=10942, subio de 10149 ayer) da el salto mas grande hasta ahora en el lado LONG -- AHORA CONFIRMAN LOS TRES TF LONG (antes solo 5m): 1m/RETEST/LONG (n=4040, delta=+0.069 CI90=[0.012,0.134], confirma por primera vez), 2m/RETEST/LONG (n=1906, delta=+0.08 CI90=[0.01,0.154], sale del filo de ayer [-0.007,0.139] y confirma limpio), 5m/RETEST/LONG (n=730, delta=+0.184 CI90=[0.037,0.363], sigue confirmando). El lado SHORT no se mueve: 1m/RETEST/SHORT sigue confirmando (n=2421, delta=+0.09 CI90=[0.028,0.155]); 2m/RETEST/SHORT (n=1105, delta=+0.058 CI90=[-0.03,0.155]) y 5m/RETEST/SHORT (n=427, delta=+0.035 CI90=[-0.052,0.126]) siguen planos, sin cruzar. Con esto son 4 de 6 segmentos RETEST confirmando limpio post-cambio (antes 2 de 6/7) y ninguno sale delta_below_zero=true. Verdict agregado formal (eval_experiments, mezcla los 6 segmentos) sigue en \"flat\" -- la mejora de hoy es por segmento, no cambia el agregado todavia. DECISION sin cambio: mantener aplicado en los 6 segmentos RETEST, no revertir nada; vigilar 2-3 corridas mas antes de proponer declarar el efecto LONG como candidato a confirmed en la revision semanal del domingo 2026-10-18 (si se sostiene).",
      "2026-10-15 (jueves): since_change (recvDate>=2026-09-26, n=11969, subio de 10942 ayer) mantiene la misma foto de ayer -- siguen confirmando limpio los mismos 4 de 6 segmentos RETEST: 1m/RETEST/LONG (n=4348, delta=+0.08 CI90=[0.024,0.14]), 2m/RETEST/LONG (n=2067, delta=+0.076 CI90=[0.01,0.147]), 5m/RETEST/LONG (n=777, delta=+0.183 CI90=[0.039,0.373]), 1m/RETEST/SHORT (n=2738, delta=+0.084 CI90=[0.021,0.15]). 2m/RETEST/SHORT mejora un poco pero sigue al filo (n=1223, delta=+0.087 CI90=[-0.005,0.185], limite inferior casi en cero) y 5m/RETEST/SHORT baja a plano (n=472, delta=+0.013 CI90=[-0.073,0.103], ayer 0.035). Ningun segmento RETEST sale delta_below_zero=true. Verdict agregado formal (eval_experiments) sigue en flat (beforeN=18341 expR=0.052 -> afterN=13242 expR=0.042). Nota en paralelo (no de este experimento, mismo mecanismo de SL): el segmento objetivo del gate (5m/RETEST/LONG) tuvo su W42 parcial pasar de n=121 (WR51.2 PF1.39, cumplia el gate numerico) a n=172 (WR50.0 PF1.24, ya NO cumple PF>=1.3) al sumar mas muestra -- mismo patron de lecturas tempranas de semana sobrestimando el efecto que ya se documento varias veces en este experimento. Tambien el modo sombra perdio la recuperacion de W42 que parecia tener ayer (ver state.json/shadow_weekly): con casi el doble de muestra el E[R] quedo empatado shadow=raw=0.058 (shadow_beats_raw=false), van 2 semanas seguidas sin batir claramente al crudo. DECISION sin cambio: mantener aplicado en los 6 segmentos RETEST, no revertir nada, seguir vigilando since_change semana a semana.",
      "2026-10-16 (viernes): since_change (recvDate>=2026-09-26, n=12231, subio de 11969 ayer) mantiene la misma foto de los ultimos dias -- siguen confirmando limpio los mismos 4 de 6 segmentos RETEST: 1m/RETEST/LONG (n=4426, delta=+0.091 CI90=[0.031,0.149]), 2m/RETEST/LONG (n=2113, delta=+0.073 CI90=[0.013,0.136]), 5m/RETEST/LONG (n=786, delta=+0.188 CI90=[0.043,0.36]), 1m/RETEST/SHORT (n=2821, delta=+0.087 CI90=[0.031,0.15]). 2m/RETEST/SHORT sigue al filo sin certificar (n=1244, delta=+0.085 CI90=[-0.005,0.18], practicamente igual a ayer) y 5m/RETEST/SHORT mejora bastante aunque sigue sin cruzar cero (n=487, delta=+0.049 CI90=[-0.05,0.154], ayer 0.013). Ningun segmento RETEST sale delta_below_zero=true. Verdict agregado formal (eval_experiments) sigue en flat (beforeN=18341 expR=0.052 -> afterN=13538 expR=0.038) -- se aclaro en los playbooks que este verdict agregado mide con la metrica rMultiple vieja (el feed no recalcula tras el cambio real en TradingView, ver appliedNote), asi que la evidencia real de este experimento sigue viviendo en since_change/by_basis, no en ese verdict. Nota en paralelo: el segmento objetivo del gate (5m/RETEST/LONG) tuvo su W42 parcial pasar de n=172 (WR50.0 PF1.24) a n=181 (WR49.7 PF1.20) -- por primera vez el WR tambien cae bajo 50, tercera corrida seguida en que la lectura de la semana se modera a la baja con mas muestra. DECISION sin cambio: mantener aplicado en los 6 segmentos RETEST, no revertir nada, seguir vigilando since_change semana a semana.",
      "2026-10-17 (sabado): since_change (recvDate>=2026-09-26, n=13497, subio de 12231 ayer) ahora confirma limpio 5 de 6 segmentos RETEST -- se suma 2m/RETEST/SHORT (n=1326, delta=+0.098 CI90=[0.007,0.194], primera vez que cruza fuera de cero) a los 4 que ya confirmaban: 1m/RETEST/LONG (n=5034, delta=+0.104 CI90=[0.051,0.16]), 1m/RETEST/SHORT (n=2995, delta=+0.086 CI90=[0.028,0.144]), 2m/RETEST/LONG (n=2353, delta=+0.092 CI90=[0.03,0.156]), 5m/RETEST/LONG (n=885, delta=+0.213 CI90=[0.081,0.368]). Solo 5m/RETEST/SHORT sigue plano (n=517, delta=+0.07 CI90=[-0.028,0.177], limite inferior aun bajo cero). Ningun segmento sale delta_below_zero=true. Verdict agregado formal (eval_experiments, mide con la metrica rMultiple vieja, no refleja el cambio real) sigue en 'flat' -- la evidencia real sigue viviendo en since_change/by_basis. Nota en paralelo (mismo mecanismo de SL, otro indicador): el segmento objetivo del gate (5m/RETEST/LONG) cerro su semana W42 completa en n=286 WR53.1 PF1.23 -- sigue sin cumplir PF>=1.3 (W41 si cumplio, W39/W40/W42 no), asi que weeklyStable3 sigue false. Tambien el modo sombra (shadow_rules, mecanismo distinto, mismo gate de execution-ladder.md) va 2 semanas seguidas (W41, W42) sin batir claramente al indicador crudo tras 4 semanas seguidas batiendolo (W37-W40) -- vigilar en la revision semanal de manana si se convierte en una tercera semana, podria estar relacionado con la misma rotacion de regimen LONG/SHORT que ya se noto el 10-13. DECISION sin cambio: mantener aplicado en los 6 segmentos RETEST, no revertir nada, seguir vigilando since_change semana a semana.",
      "2026-10-21 (miercoles, tercer dia de dato real de la semana): since_change (recvDate>=2026-09-26, n=15081, sube de 13497 ayer) mantiene y profundiza el hito de ayer -- siguen confirmando limpio los 6 de 6 segmentos RETEST, segundo dia consecutivo: 1m/RETEST/LONG (n=5627, delta=+0.119 CI90=[0.07,0.174]), 1m/RETEST/SHORT (n=3323, delta=+0.079 CI90=[0.024,0.132]), 2m/RETEST/LONG (n=2629, delta=+0.105 CI90=[0.048,0.164]), 2m/RETEST/SHORT (n=1474, delta=+0.098 CI90=[0.015,0.189]), 5m/RETEST/LONG (n=995, delta=+0.201 CI90=[0.081,0.342]), 5m/RETEST/SHORT (n=602, delta=+0.136 CI90=[0.016,0.283], ya no roza cero como ayer). Ningun segmento sale delta_below_zero=true. Verdict agregado formal (eval_experiments, mide con la metrica rMultiple vieja) sigue en 'flat' (beforeN=18341 expR=0.052 -> afterN=16630 expR=0.029) -- sin cambio de fondo, la evidencia real sigue viviendo en since_change/by_basis. Nota en paralelo (mismo mecanismo de SL, no de este experimento): el agregado historico completo de RETEST/LONG tuvo una semana de mercado floja los ultimos 3 dias (W43 en curso, los tres TF LONG en rojo, ver buy-retest.md) sin que esto afecte la direccion de since_change en ningun segmento LONG -- confirma otra vez que este experimento mide algo distinto del nivel absoluto de E[R] del dia. DECISION sin cambio: mantener aplicado en los 6 segmentos RETEST, no revertir nada. Con 2 dias consecutivos de 6/6 confirmando limpio, se considera para la revision semanal del domingo 2026-10-25 subir la confianza documentada del experimento de 'aplicado, parcial' a 'aplicado, 6/6 certifican de forma sostenida' -- no se decide hoy.",
      "2026-10-22 (jueves, cuarto dia de dato real de la semana): since_change (recvDate>=2026-09-26, n=15908, sube de 15081 ayer) completa su TERCER dia consecutivo con los 6 de 6 segmentos RETEST confirmando limpio: 1m/RETEST/LONG (n=5814, delta=+0.117 CI90=[0.067,0.17]), 1m/RETEST/SHORT (n=3585, delta=+0.085 CI90=[0.032,0.144]), 2m/RETEST/LONG (n=2715, delta=+0.121 CI90=[0.06,0.182]), 2m/RETEST/SHORT (n=1623, delta=+0.1 CI90=[0.021,0.181]), 5m/RETEST/LONG (n=1052, delta=+0.218 CI90=[0.105,0.356]), 5m/RETEST/SHORT (n=667, delta=+0.153 CI90=[0.04,0.287]). Ningun segmento sale delta_below_zero=true. Verdict agregado formal (eval_experiments, metrica rMultiple vieja) sigue en 'flat'. Nota en paralelo (mismo mecanismo de SL, no de este experimento): el agregado historico completo de 5m/RETEST/SHORT volvio a rozar cero en segment_significance (CI90 [0.003,0.118]->[-0.001,0.117]) porque W43 profundiza su rojo en ese TF especifico (n=62->127, E[R]-0.184->-0.105) -- esto NO afecta a since_change de este experimento, que sigue limpio en los 6/6; es evidencia adicional de que el experimento mide algo distinto del nivel absoluto de E[R] semanal. Tambien en paralelo: walk_forward.OOS E[R] del bus bajo de 0.015 a 0.008 (sigue positivo, margen muy delgado) y el modo sombra (shadow_weekly) sigue perdiendo en W43 (shadow n=2015 E[R]=-0.112 vs raw n=2171 E[R]=-0.096) -- si cierra asi serian 3 semanas seguidas sin batir al indicador crudo. DECISION sin cambio: mantener aplicado en los 6 segmentos RETEST, no revertir nada. Con 3 dias consecutivos de 6/6 confirmando limpio, se mantiene para la revision semanal del domingo 2026-10-25 la propuesta de subir la confianza documentada de 'aplicado, parcial' a 'aplicado, 6/6 certifican de forma sostenida' -- no se decide hoy.",
      "2026-10-23 (viernes, quinto dia de dato real de la semana): since_change (recvDate>=2026-09-26, n=17191, sube de 15908 ayer) completa su CUARTO dia consecutivo con los 6 de 6 segmentos RETEST confirmando limpio: 1m/RETEST/LONG (n=6363, delta=+0.111 CI90=[0.064,0.16]), 1m/RETEST/SHORT (n=3806, delta=+0.092 CI90=[0.036,0.15]), 2m/RETEST/LONG (n=3000, delta=+0.118 CI90=[0.061,0.18]), 2m/RETEST/SHORT (n=1710, delta=+0.093 CI90=[0.02,0.171]), 5m/RETEST/LONG (n=1136, delta=+0.206 CI90=[0.097,0.335]), 5m/RETEST/SHORT (n=697, delta=+0.147 CI90=[0.035,0.272]). Ningun segmento sale delta_below_zero=true. Verdict agregado formal (eval_experiments, metrica rMultiple vieja) sigue en 'flat'. Nota en paralelo (mismo mecanismo de SL, no de este experimento): walk_forward OOS E[R] del bus sube de 0.008 a 0.015, primera mejora tras varios dias de caida; decay_weekly_by_segment de W43 revierte parte de su rojo en RETEST/LONG (2m cruza a positivo por primera vez esta semana, 1m mejora fuerte) mientras en RETEST/SHORT 1m cruza a negativo por primera vez (ver buy-retest.md/sell-retest.md). El modo sombra (shadow_weekly) sigue perdiendo en W43 pero la brecha shadow-raw se estrecha (shadow n=3403 E[R]=-0.046 vs raw n=3559 E[R]=-0.039, de -0.016 a -0.007) -- si cierra asi serian 3 semanas seguidas sin batir al indicador crudo. DECISION sin cambio: mantener aplicado en los 6 segmentos RETEST, no revertir nada. Con 4 dias consecutivos de 6/6 confirmando limpio, se mantiene para la revision semanal del domingo 2026-10-25 la propuesta de subir la confianza documentada de 'aplicado, parcial' a 'aplicado, 6/6 certifican de forma sostenida' -- no se decide hoy.",
      "2026-10-25 (domingo, REVISION SEMANAL 2026-week-43): since_change (recvDate>=2026-09-26, n=18022, sube de 17191 el viernes) completa su SEXTO dia consecutivo con los 6 de 6 segmentos RETEST confirmando limpio -- y por primera vez 5m SHORT deja de estar 'al filo': 1m/RETEST/LONG (n=6555, delta=+0.115 CI90=[0.066,0.162]), 1m/RETEST/SHORT (n=4122, delta=+0.084 CI90=[0.034,0.139]), 2m/RETEST/LONG (n=3080, delta=+0.124 CI90=[0.065,0.185]), 2m/RETEST/SHORT (n=1842, delta=+0.098 CI90=[0.029,0.172]), 5m/RETEST/LONG (n=1186, delta=+0.204 CI90=[0.099,0.319]), 5m/RETEST/SHORT (n=742, delta=+0.128 CI90=[0.022,0.249] -- ya no cruza cero, el ultimo de los 6 en despejarse). Ningun segmento sale delta_below_zero=true desde el cambio, casi un mes sin ninguna reversion. DECISION de esta revision semanal (ver reviews/2026-week-43.md): se sube la confianza documentada del experimento de 'aplicado, parcial/mayoria certifica' a 'aplicado, 6/6 certifican de forma sostenida (~1 mes sin reversion)'. En paralelo, se marca que el criterio de madurez que shadow_rules venia esperando para decidir si medir con rOrig en vez de rMultiple YA SE CUMPLE -- no se implementa el cambio de metrica en esta misma corrida (toca el calculo historico del gate sombra-vs-crudo, que ademas esta en su tercera semana cerrada consecutiva sin batir al indicador crudo, ver shadow_weekly y la alerta nueva anadida hoy a analyze.py; conviene revisar el resultado con calma antes de tocar dos cosas la misma corrida) -- queda marcado 'listo para implementar' en la proxima corrida, ya no 'pendiente de madurar'. Nota de pipeline, no de este experimento: no llego ningun dato nuevo desde el jueves 2026-10-22 (falta el viernes 2026-10-23 completo, ver reviews/2026-week-43.md hallazgo 1) -- el n de este experimento solo subio por el recuento, no por dato genuinamente nuevo hoy.",
      "2026-10-26 (lunes): since_change (recvDate>=2026-09-26, n=18175, sube de 18022 el domingo) cumple hoy ~1 MES desde el changeDate (2026-09-26->2026-10-26) con los 6 de 6 segmentos RETEST todavia confirmando limpio, sin una sola reversion en todo el mes: 1m/RETEST/LONG (n=6560, delta=+0.114 CI90=[0.066,0.163]), 1m/RETEST/SHORT (n=4193, delta=+0.079 CI90=[0.03,0.133]), 2m/RETEST/LONG (n=3085, delta=+0.124 CI90=[0.067,0.185]), 2m/RETEST/SHORT (n=1879, delta=+0.107 CI90=[0.034,0.18]), 5m/RETEST/LONG (n=1189, delta=+0.204 CI90=[0.099,0.324]), 5m/RETEST/SHORT (n=772, delta=+0.146 CI90=[0.039,0.266]). Hallazgo nuevo de hoy: se reviso por primera vez a este nivel de detalle el since_change del lado INV (fuera del scope del experimento, kind=RETEST unicamente) y el efecto NO generaliza -- signo CONTRARIO en SHORT (1m/INV/SHORT n=129 delta=-0.305 CI90=[-0.538,-0.08], estructuralmente peor) e inconcluyente en LONG (1m/INV/LONG n=219 delta=+0.349 CI90=[0.073,0.655], positivo pero n demasiado chico y fuera de scope para actuar). Esto refuerza que el segment de este experimento debe seguir siendo {'kind':'RETEST'} unicamente -- no extender a INV sin evidencia propia y mayor muestra (ver buy-ifvg.md / sell-ifvg.md). Modo sombra: la alerta permanente anadida ayer a analyze.py dispara hoy por primera vez (3 semanas CERRADAS seguidas sin batir al indicador crudo: W41/W42/W43) -- no afecta a este experimento directamente (es un gate distinto, peldano 0->1 de la escalera), pero queda anotado como contexto: el cambio de metrica de shadow_rules (rMultiple-> rOrig) sigue 'listo para implementar', pendiente de ejecutarse. No se decide nada nuevo hoy sobre el verdict agregado (sigue 'flat' por la limitacion de metrica ya conocida).",
      "2026-10-27 (martes): since_change (recvDate>=2026-09-26, n=18697, sube de 18175 ayer) pasa su PRIMER MES COMPLETO desde el changeDate (2026-09-26->2026-10-27) con los 6 de 6 segmentos RETEST todavia confirmando limpio, sin una sola reversion en 31 dias: 1m/RETEST/LONG (n=6688, delta=+0.11 CI90=[0.063,0.158]); 2m/RETEST/LONG (n=3147, delta=+0.124 CI90=[0.066,0.182]); 5m/RETEST/LONG (n=1219, delta=+0.248 CI90=[0.128,0.391], el mas fuerte, sube de 0.204 ayer); 1m/RETEST/SHORT (n=4350, delta=+0.075 CI90=[0.024,0.125]); 2m/RETEST/SHORT (n=1977, delta=+0.107 CI90=[0.035,0.176]); 5m/RETEST/SHORT (n=804, delta=+0.14 CI90=[0.043,0.251]). Sin cambio de confianza documentada (sigue en \"aplicado, 6/6 certifican de forma sostenida\").",
      "2026-10-29 (jueves): CORRECCION DE METODO, no reversion de senal. analyze.py tenia un piso demasiado bajo en invalid_geometry (excluia solo slOrigTk<=0); con slOrigTk=1 (SL estructural a 1 tick de la entrada, denominador casi cero) rOrig explotaba a valores absurdos (hasta 3403R en BTCUSDT, tambien visto en NQ/GC/YM, no es exclusivo de un simbolo). Eso inflaba by_basis y since_change: antes de hoy by_basis.retestBar reportaba delta=0.397 (n=30186) y since_change decia 6/6 segmentos RETEST certificando limpio un mes completo sin reversion. Se subio el piso a slOrigTk<=1 (excluye ~2723 filas degeneradas de retestBar y ~716 de retestBar2) y se recalculo: by_basis.retestBar delta bajo a 0.087 CI90=[0.068,0.105] (n=27463, sigue sin cruzar cero, la direccion del edge es real, la magnitud previa era ficticia) y retestBar2 a delta=0.033 CI90=[0.004,0.061] (n=8046, al filo). since_change con el piso corregido: de los 6 segmentos RETEST, SOLO 3 certifican limpio hoy (2m/RETEST/LONG delta=0.061 CI90=[0.018,0.103] n=3515; 5m/RETEST/LONG delta=0.138 CI90=[0.065,0.233] n=1547; 5m/RETEST/SHORT delta=0.077 CI90=[0.002,0.168] n=1070); 1m/RETEST/LONG (delta=0.032 CI90=[0.0,0.065] n=7130), 1m/RETEST/SHORT (delta=0.031 CI90=[-0.005,0.065] n=4909) y 2m/RETEST/SHORT (delta=0.054 CI90=[0.0,0.111] n=2266) ya NO certifican (CI90 toca o cruza cero). La narrativa previa de \"6/6 certifican, un mes sin reversion\" era optimismo inflado por la geometria degenerada, no evidencia real de ese alcance. No se revierte el cambio aplicado en TradingView (la direccion sigue siendo real donde certifica, y no hay evidencia de que haga dano en 1m/2m SHORT, solo que no esta confirmado ahi). Se baja la confianza documentada de \"aplicado, 6/6 certifican de forma sostenida\" a \"aplicado, 3/6 certifican tras corregir geometria degenerada (2m LONG, 5m LONG, 5m SHORT); 1m LONG, 1m SHORT y 2m SHORT sin confirmar, vigilar si recuperan CI90>0 con mas muestra o si se mantienen al filo\". Vigilar en corridas futuras si 1m/2m SHORT recuperan certificacion con mas dato limpio.",
      "2026-11-01 (domingo, REVISION SEMANAL 2026-week-44): since_change (geometria corregida del 10-29) se recupera con mas dato limpio -- los 6 segmentos clasicos vuelven a certificar (delta_beats_zero=true en los 6), aunque 1m/RETEST/LONG sigue al filo (delta=0.033 CI90=[0.001,0.066] n=7475, limite inferior casi en cero, el mas debil de los 6, sin cambio desde ayer por falta de dato nuevo de domingo). 2m/RETEST/LONG delta=0.06 CI90=[0.019,0.102] n=3684; 1m/RETEST/SHORT delta=0.043 CI90=[0.008,0.077] n=5607; 2m/RETEST/SHORT delta=0.052 CI90=[0.005,0.1] n=2582; 5m/RETEST/LONG delta=0.183 CI90=[0.107,0.275] n=1770; 5m/RETEST/SHORT delta=0.172 CI90=[0.062,0.3] n=1304 -- los 6 recuperan la certificacion limpia que se habia perdido parcialmente el 10-29 (entonces 3/6). Primera lectura de since_change para los TF nuevos (medicion paralela, no requiere que el cambio se 'aplicara' a ellos): 3m/RETEST/LONG delta=0.331 CI90=[0.205,0.465] n=657 certifica fuerte; 3m/RETEST/SHORT delta=0.102 CI90=[-0.002,0.213] n=653 al filo (no certifica); 5m->15m/RETEST/LONG delta=0.577 CI90=[0.245,0.996] n=255 certifica; 15m/RETEST/SHORT delta=0.175 CI90=[-0.007,0.38] n=268 no certifica; 29m/RETEST/LONG delta=0.925 CI90=[0.08,2.114] n=106 certifica (CI90 muy ancho, muestra chica); 29m/RETEST/SHORT delta=0.237 CI90=[0.045,0.494] n=163 certifica. Se sube la confianza documentada de 'aplicado, 3/6 certifican tras corregir geometria degenerada' a 'aplicado, 6/6 clasicos vuelven a certificar (1m LONG al filo), mas evidencia nueva favorable en 3/4 TF nuevos (3m LONG, 15m LONG, 29m LONG/SHORT; 3m SHORT y 15m SHORT todavia al filo)'. Hallazgo de la revision semanal de hoy (no de este experimento): se diagnostico y corrigio un artefacto de alcance en shadow_rules (v3->v4, ver reviews/2026-week-44.md) -- no cambia nada de este experimento, se anota por el cruce de ambos temas (shadow_rules segui pendiente de pasar de rMultiple a rOrig, sin cambio hoy).",
      "2026-11-03 (martes): since_change (post-2026-09-26) con mas dato, n total sube a 26784. 1m/RETEST/LONG, el mas fragil de los 6 clasicos, CRUZA hoy a NO certificar: delta=0.03 CI90=[-0.001,0.061] n=7619 (limite inferior pasa a ligeramente negativo, de [0.001,0.066] el 2026-11-01) -- primera vez que el limite inferior toca negativo desde que se viene vigilando 'al filo'; no amerita revertir (delta sigue positivo, n grande, solo un cruce marginal de CI90). Los otros 5 clasicos se mantienen o mejoran: 1m/RETEST/SHORT delta=0.038 CI90=[0.005,0.07] n=5966; 2m/RETEST/LONG delta=0.062 CI90=[0.023,0.104] n=3757; 2m/RETEST/SHORT delta=0.056 CI90=[0.006,0.11] n=2751; 5m/RETEST/LONG delta=0.182 CI90=[0.11,0.263] n=1926; 5m/RETEST/SHORT delta=0.227 CI90=[0.096,0.387] n=1422. TF nuevos: 3m/RETEST/LONG delta=0.281 CI90=[0.173,0.401] n=881 fuerte; 3m/RETEST/SHORT delta=0.064 CI90=[-0.033,0.167] n=814 al filo (no certifica, bajo frente a ayer); 15m/RETEST/LONG delta=0.746 CI90=[0.337,1.249] n=351 fuerte; 15m/RETEST/SHORT delta=0.296 CI90=[0.061,0.589] n=340 certifica; 29m/RETEST/LONG delta=0.62 CI90=[0.026,1.428] n=152 certifica (recupera FDR agregado tambien hoy, ver segment_significance); 29m/RETEST/SHORT delta=0.149 CI90=[-0.027,0.375] n=193 al filo (no certifica). A nivel de bus (ALERTAS de hoy): by_basis.retestBar (incluye pre-cambio) n=31023 E[R] 0.147 vs 0.042 delta 0.105 CI90=[0.086,0.123]; by_basis.retestBar2 (1m SHORT + vela previa) n=9103 delta 0.037 CI90=[0.009,0.066]. Sin cambio de decision: ningun segmento desarrolla delta_below_zero=true, no se revierte nada; se vigila de cerca 1m/RETEST/LONG, ahora el unico de los 6 clasicos sin certificar limpio en since_change."
    ],
    "appliedNote": "2026-09-26: aplicado en scalp_command.pine (input sc_sl_retest_basis, default 'Auto (como se midio)'): en RETEST el SL real pasa a la mecha de la vela del retest; 1m SHORT suma la vela previa (retestBar2), igual que la medicion paralela. Base: los 6 segmentos RETEST certifican con CI90 > 0 (n=11273, E[R] 0.238 vs 0.065). El tier se sigue calculando con el stop de 3 capas. El feed NO cambia: sigue registrando el 3 capas como rMultiple y la mecha como rOrig, asi que sl_origin_vs_layer sigue siendo la vigilancia. Rige en cada grafico desde que Jesus re-pega scalp_cc_FULL_for_tradingview.pine. Revertir = poner la base en '3 capas'.",
    "beforeN": 18341,
    "afterN": 80334,
    "before": {
      "n": 18341,
      "wrTP1": 45.8,
      "nSL": 8436,
      "nTO": 1513,
      "expR": 0.052,
      "pf": 1.11,
      "expRnet": -0.103,
      "pfNet": 0.82,
      "mfe_p25": 8.0,
      "mfe_p50": 18.0,
      "mfe_p75": 40.0,
      "winnerMAE_p75": 12.0,
      "winnerMAE_p90": 24.0,
      "loserMFEbeforeSL_p50": 4.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 4.0,
      "entryZoneTk_p50": -14.0,
      "revAfterSL_rate": 32.8
    },
    "after": {
      "n": 80334,
      "wrTP1": 47.9,
      "nSL": 37172,
      "nTO": 4698,
      "expR": 0.071,
      "pf": 1.15,
      "expRnet": -0.028,
      "pfNet": 0.95,
      "mfe_p25": 12.0,
      "mfe_p50": 31.0,
      "mfe_p75": 101.0,
      "winnerMAE_p75": 29.0,
      "winnerMAE_p90": 171.0,
      "loserMFEbeforeSL_p50": 4.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -26.0,
      "revAfterSL_rate": 39.7
    },
    "verdict": "flat"
  },
  {
    "id": "sc-min-rr-cut-2026-09-20",
    "status": "rejected_oos",
    "hypothesis": "Subir sc_min_rr (o sc_aplus_rr) para exigir mas RR desde el origen de la senal sube el E[R] en RETEST porque ataca directo la causa de SL dominante 'RR-bajo' (37-38% de las perdidas en RETEST toda la vida del bus). Contrapartida esperada: baja el win rate (menos senales pasan el filtro, y las que pasan tienen el TP mas lejos del SL) pero las que sobreviven pagan mas R, y el neto deberia mejorar -- misma logica que el experimento sl-retest-wick pero del lado de la ENTRADA (que senales se toman), no de la gestion (donde se pone el stop).",
    "param": "sc_min_rr / sc_aplus_rr",
    "from": "sin piso explicito medido hoy (rr1 crudo del indicador)",
    "to": "candidatos a evaluar: 1.2 / 1.3 / 1.5 / 2.0 (ver evidencia por segmento)",
    "changeDate": null,
    "segment": {
      "kind": "RETEST"
    },
    "targetMetric": "expR",
    "minAfterN": 40,
    "evidence": {
      "source": "nuevo corte permanente en analyze.py de hoy (rr1_threshold_cut): por cada segmento tf/kind/side de RETEST, compara el E[R]/WR/PF/CI90 del segmento completo contra el subconjunto que solo toma senales con rr1>=X (contrafactual de entrada, no cambia gestion ni SL). Llena el hueco que la revision de 2026-week-37 dejo pendiente ('no hay todavia un corte contrafactual de rr1>=X').",
      "asOf": "2026-09-20 (domingo), primera lectura, dato identico al de ayer (fin de semana sin trade nuevo, ver nota de sl-retest-wick arriba).",
      "1m_short": {
        "baseline_n": 2998,
        "baseline_expR": 0.051,
        "rr1_ge_1_2_n": 1219,
        "rr1_ge_1_2_expR": 0.101,
        "ci90": [
          0.026,
          0.181
        ],
        "wr_baseline": 45.8,
        "wr_cut": 28.4
      },
      "2m_short": {
        "baseline_n": 1267,
        "baseline_expR": 0.099,
        "rr1_ge_1_2_n": 457,
        "rr1_ge_1_2_expR": 0.2,
        "ci90": [
          0.068,
          0.328
        ],
        "wr_baseline": 50.0,
        "wr_cut": 31.9
      },
      "5m_long": {
        "baseline_n": 767,
        "baseline_expR": 0.183,
        "rr1_ge_1_2_n": 276,
        "rr1_ge_1_2_expR": 0.408,
        "ci90": [
          0.231,
          0.582
        ],
        "wr_baseline": 53.8,
        "wr_cut": 38.0
      },
      "1m_long": {
        "baseline_n": 4695,
        "baseline_expR": 0.039,
        "rr1_ge_1_2_n": 1886,
        "rr1_ge_1_2_expR": 0.041,
        "ci90": "practicamente sin cambio vs baseline, efecto plano/nulo en este segmento -- no generalizar del resto"
      },
      "nota": "1m SHORT, 2m SHORT y 5m LONG muestran una relacion consistente: subir el piso de rr1 sube E[R] y PF de forma monotona-ish con CI90 que no cruza cero en ningun escalon (aunque son subconjuntos anidados, no lecturas independientes -- no comparar los CI90 entre escalones como si fueran experimentos separados). 1m LONG y 2m LONG NO muestran el mismo efecto (practicamente plano). Esto es coherente con el coeficiente mas grande del modelo P(TP1) (rr1, peso -1.185): mas RR exigido = menos probabilidad de tocar TP1, pero el modelo no dice si el NETO en R mejora o empeora, que es justo lo que mide este corte."
    },
    "next_steps": [
      "2026-09-20: primera lectura, in-sample, un solo dia de dato (identico a ayer por el fin de semana). NO proponer un valor concreto de sc_min_rr todavia -- falta: (a) walk_forward.ready (solo 3 semanas de historial), (b) que el patron se sostenga con dato genuinamente nuevo en corridas futuras, (c) decidir el punto exacto del trade-off WR-vs-E[R] que Jesus esta dispuesto a aceptar (WR cae de ~46-54% a ~28-38% en los tres segmentos donde el efecto es real).",
      "Vigilar en corridas futuras: si 1m SHORT, 2m SHORT y 5m LONG siguen mostrando el mismo patron con muestra nueva, y si 1m LONG / 2m LONG se mantienen planos (en cuyo caso la regla seria 'sc_min_rr mas alto solo para esos 3 segmentos', no un cambio global).",
      "Cuando haya 2-3 lecturas independientes seguidas confirmando: sumar a la propuesta formal de la revision semanal con predictedDeltaER en predictions.jsonl, igual que se hizo con sl-retest-wick.",
      "2026-09-21 (lunes, segunda lectura, primera con dato genuinamente nuevo desde que se anadio el corte el 09-20): el patron se mantiene igual que el domingo -- 1m SHORT, 2m SHORT y 5m LONG siguen mostrando que subir el piso de rr1 sube E[R] y PF de forma consistente con CI90 que no cruza cero; 1m LONG y 2m LONG siguen practicamente planos. Todavia in-sample, todavia sin walk_forward.ready con suficientes semanas -- sigue sin proponerse un valor concreto de sc_min_rr. Vigilar 2-3 lecturas mas con dato nuevo antes de sumarlo a una propuesta formal.",
      "2026-09-22 (martes, tercera lectura, con el lote grande de dato nuevo genuino del dia -- +1027 outcomes en todo el bus): 1m SHORT (cut>=1.2 n=1273 expR=0.124 CI90=[0.043,0.202]), 2m SHORT (n=475 expR=0.176 CI90=[0.051,0.297]) y 5m LONG (n=286 expR=0.45 CI90=[0.282,0.626]) siguen mostrando el mismo patron monotono, sin reversion en la tercera lectura. CAMBIO A VIGILAR: 1m LONG, que llevaba dos lecturas practicamente plano, hoy muestra un CI90 que ya no cruza cero (n=2055 expR=0.108 CI90=[0.051,0.167] vs baseline expR=0.075) -- todavia mas debil que los otros tres segmentos, pero ya no es claramente 'sin efecto'; 2m LONG sigue el mas debil/plano (n=850 expR=0.068 CI90=[-0.027,0.163], cruza cero). walk_forward.ready=true desde hace unos dias pero este corte especifico (rr1_threshold_cut) sigue sin evaluarse contra el split OOS -- pendiente antes de proponer un valor concreto. Sigue sin proponerse sc_min_rr en la revision semanal (la ultima fue el 09-20); revisar el patron de 1m LONG una vez mas el domingo antes de decidir si se suma a la propuesta.",
      "2026-09-24 (jueves): sin corte nuevo calculado explicitamente hoy en esta nota (ver report.json.rr1_threshold_cut para las cifras crudas del dia), el patron narrado el 09-22 se mantiene sin reversion conocida: 1m SHORT, 2m SHORT y 5m LONG siguen siendo los tres segmentos donde subir el piso de rr1 sube E[R]/PF de forma monotona con CI90 que no cruza cero; 1m LONG sigue mostrando un efecto mas debil que los otros tres pero ya no claramente plano (ver lectura del 09-22, CI90 dejo de cruzar cero en el corte 1.2); 2m LONG sigue siendo el mas plano/cruza cero. Sigue pendiente evaluar este corte contra el split walk-forward OOS (walk_forward.ready=true desde hace dias, pero el corte especifico rr1_threshold_cut todavia no se compara contra W38-W39) antes de proponer un valor concreto de sc_min_rr en la revision semanal del domingo 2026-09-27.",
      "2026-09-26 (sabado, cuarta lectura con corte recalculado, dato de 2026-09-25 completo): el patron se debilita en el corte 1.2 en varios segmentos a la vez, coincidiendo con la debilidad general de E[R] crudo en SELL RETEST que se vio hoy en todo el bus (ver playbooks) -- 1m SHORT (n=1638 expR=0.073 CI90=[0.007,0.138] vs baseline 0.043) sigue sin cruzar cero pero mas cerca que el 09-22 (era 0.124); 2m SHORT (n=646 expR=0.131 CI90=[0.035,0.235] vs baseline 0.097) sigue sin cruzar cero pero tambien mas debil que el 09-22 (0.176); 5m LONG (n=343 expR=0.375 CI90=[0.217,0.538] vs baseline 0.163) SIGUE siendo el mas fuerte y estable de los tres, practicamente igual al 09-22 (0.45) -- el unico de los tres candidatos que no comparte la debilidad de hoy. 1m LONG vuelve a mostrar un CI90 que cruza cero (n=2568 expR=0.055 CI90=[0.003,0.107] vs baseline 0.056, practicamente identico -- efecto nulo, revierte la lectura mas fuerte del 09-22) y 2m LONG sigue el mas plano/cruza cero (n=1026 expR=0.024 CI90=[-0.062,0.106]). Primera lectura separada de 5m SHORT (antes no se reportaba en esta nota): n=233 expR=0.138 CI90=[-0.044,0.326] vs baseline 0.106 -- cruza cero, no se suma como cuarto candidato todavia. Con dos de los tres candidatos (1m SHORT, 2m SHORT) debilitandose el mismo dia que el E[R] crudo de SHORT en general, hay que esperar el dato del lunes antes de decidir si es ruido de un viernes flojo o un cambio real del patron -- no se suma ni se descarta ningun segmento hoy. Sigue sin proponerse un valor concreto de sc_min_rr; sigue pendiente evaluar contra el split walk-forward OOS.",
      "2026-09-27 (domingo, REVISION SEMANAL): se agrego hoy a analyze.py el corte pendiente contra el split walk-forward (rr1_threshold_cut_oos, nueva funcion permanente) que este experimento llevaba pidiendo desde el 2026-09-22 ('pendiente evaluar este corte contra el split walk-forward OOS'). Resultado con testWeeks W38-W39 (mismo split que walk_forward.testWeeks): SOLO 5m LONG confirma fuera de muestra de forma clara -- baseline test n=544 expR=0.148 CI90=[0.056,0.247]; cortes 1.2/1.3/1.5 SUBEN el E[R] a 0.35-0.37 con CI90 que NO cruza cero (n=141-182, PF hasta 1.66) -- el patron in-sample se replica limpio fuera de muestra. Los otros dos candidatos in-sample (1m SHORT, 2m SHORT) NO se confirman: 1m SHORT sube de expR=0.052 a 0.073-0.094 con los cortes pero el CI90 sigue cruzando cero en el test set aislado (n mas chico, 425-836, falta potencia, no se descarta, solo no certifica todavia); 2m SHORT de hecho SE REVIERTE en el test set -- baseline test expR=0.058 (ya al filo, CI90=[-0.001,0.118]) y los 4 cortes dan expR NEGATIVO (-0.02 a -0.162), el corte 2.0 con CI90=[-0.382,0.05] casi enteramente del lado negativo. 1m LONG (que nunca certifico in-sample con consistencia) tambien se revierte en el test set: baseline test ya positivo (0.091) y los 4 cortes BAJAN el E[R] de forma monotona hasta 0.036 -- confirma que subir el piso de rr1 en 1m LONG no ayuda, va en contra. DECISION: no se propone sc_min_rr global. Se propone en la revision semanal de hoy (reviews/2026-week-39.md) SOLO un cambio experimental y acotado a 5m/RETEST/LONG (candidato a sc_aplus_rr o un filtro nuevo especifico de ese segmento, ya que sc_min_rr es global a todos los tf/side y subirlo global arriesga empeorar 1m LONG y 2m SHORT segun este mismo corte). Marcar 2m SHORT como alerta de metodo: un patron en apariencia solido in-sample (3+ lecturas consistentes) no sobrevivio el primer chequeo OOS real -- tratarlo como caso de estudio de por que el walk-forward es el numero que cuenta, no el contrafactual in-sample.",
      "2026-09-29 (martes): el walk-forward testWeeks avanzo de [W38,W39] a [W39,W40] (W39 ya cerro, W40 es la semana en curso) y con la ventana nueva el unico candidato que habia confirmado OOS limpio el 09-27 (5m/RETEST/LONG) PIERDE la certificacion: baseline test n=287 expR=0.084 CI90=[-0.046,0.215] (cruza cero, antes n=544 expR=0.148 CI90=[0.056,0.247] no cruzaba) y los cortes 1.2/1.3 salen con CI90 igual de anchos y cruzando cero (ej. 1.2: expR=0.161 CI90=[-0.175,0.527]) -- el patron todavia apunta en la misma direccion (subir el piso de rr1 sube el E[R] observado) pero ya no certifica fuera de muestra con esta ventana mas chica (W40 apenas tiene unos dias de dato). No es una reversion de signo, es perdida de potencia estadistica al cambiar de ventana de test -- vigilar si vuelve a certificar cuando W40 cierre con mas muestra. Sigue sin proponerse ningun valor concreto de sc_aplus_rr; la linea 7 de predictions.jsonl sigue sin appliedDate.",
      "2026-10-04 (domingo, REVISION SEMANAL): el walk-forward testWeeks avanzo otra vez, ahora de [W38,W39] a [W39,W40] (los dos ya cerrados, no una semana parcial como el 09-29). El candidato que SI habia confirmado limpio en la revision de 2026-week-39.md con la ventana [W38,W39] (5m/RETEST/LONG, rr1>=1.2, baseline n=544 expR=0.148 CI90=[0.056,0.247], corte expR=0.372 CI90=[0.149,0.605]) deja de confirmar con [W39,W40]: baseline n=515 expR=0.102 CI90=[0.013,0.192] (todavia positivo), corte 1.2 n=178 expR=0.178 pero CI90=[-0.045,0.409] cruza cero. A diferencia del 09-29 (donde la perdida de potencia era por W40 parcial con pocos dias), esta vez W40 esta completa -- es una perdida de confirmacion real con la ventana madura, no un artefacto de muestra chica. Se retira como candidato activo esta semana (ver reviews/2026-week-40.md); como nunca se aplico en TradingView (status sigue 'proposed', predictions.jsonl linea de 2026-W39 sigue con appliedDate=null), no hay nada que revertir. Ningun otro segmento de RETEST confirma el corte de rr1 con el split OOS actual. Leccion de metodo: un candidato que confirma con una ventana OOS de 2 semanas puede dejar de confirmar en la siguiente sin que el patron in-sample cambie -- tratar cualquier confirmacion OOS de una sola ventana como fragil hasta verla sostenerse en 2-3 rodadas de la ventana, no solo una.",
      "2026-10-07 (miercoles): walk_forward.testWeeks sigue en [W40,W41] (sin avanzar desde la lectura del 10-05/10-06), pero rr1_threshold_cut_oos no se habia narrado todavia contra esta ventana concreta -- se hace hoy. Resultado: de los 4 segmentos que alguna vez confirmaron en alguna ventana OOS pasada (1m SHORT, 2m SHORT, 5m LONG, y ahora se agrega 2m LONG que no se habia mirado antes), NINGUNO confirma positivo en [W40,W41] -- 1m/RETEST/SHORT baseline n=1765 expR=0.045 CI90=[-0.001,0.094] (al filo de cero) y cae a plano/negativo en todos los cortes (cut>=2.0 expR=-0.012); 2m/RETEST/SHORT baseline n=789 expR=0.082 CI90=[0.012,0.159] (unico baseline que certifica) pero el corte lo EMPEORA monotonicamente (1.2:+0.049 -> 1.5:-0.03 -> 2.0:-0.022, todos CI90 cruzando cero); 5m/RETEST/LONG baseline n=379 expR=0.093 CI90=[-0.008,0.198] y el corte sube con muestra chica pero CI90 nunca deja de cruzar cero (cut 1.2 n=133 expR=0.189 CI90=[-0.048,0.433]). NUEVO Y MAS FUERTE: 2m/RETEST/LONG, que nunca se habia reportado como candidato de este corte, sale CLARAMENTE NEGATIVO y con muestra grande -- baseline n=1071 expR=-0.024 CI90=[-0.076,0.032] (ya negativo) y cada escalon de corte lo empeora con CI90 que NO cruza cero: cut>=1.2 n=404 expR=-0.174 CI90=[-0.285,-0.056]; cut>=1.5 n=307 expR=-0.306 CI90=[-0.439,-0.172]; cut>=2.0 n=195 expR=-0.342 CI90=[-0.515,-0.148]. Es la primera vez que este corte sale negativo fuera de muestra con significancia real (delta_below_zero equivalente), no solo 'deja de confirmar'. LECTURA: la racha de confirmaciones in-sample de 1m/2m SHORT y 5m LONG que motivo esta propuesta en 09-20/09-22 lleva ya DOS ventanas OOS distintas ([W39,W40] y [W40,W41]) sin replicarse, y ahora hay evidencia nueva de que subir el piso de rr1 puede ser CONTRAPRODUCENTE en 2m LONG. DECISION: no se propone sc_min_rr/sc_aplus_rr en ninguna revision semanal mientras este patron se mantenga -- se baja la prioridad de este experimento de 'candidato pendiente de confirmar' a 'probablemente no generaliza, vigilar solo si vuelve a aparecer con 2+ ventanas OOS seguidas en la misma direccion'. No cambia status (sigue 'proposed', nunca se aplico en TradingView, nada que revertir).",
      "2026-10-08 (jueves): walk_forward.testWeeks sigue en [W40,W41]. Hallazgo mas fuerte que el 10-07: en esta ventana OOS el BASELINE sin ningun corte de rr1 ya es negativo con significancia en 1m/RETEST/LONG (n=2841, expR=-0.047, CI90=[-0.081,-0.009]) y cada escalon de corte lo empeora mas (hasta expR=-0.208 en cut>=2.0). 2m/RETEST/LONG baseline esta plano (n=1348, expR=-0.005, CI90=[-0.051,0.044]) pero cualquier corte lo vuelve negativo con significancia (cut>=1.2 expR=-0.137 CI90=[-0.237,-0.03]). Del lado SHORT, 2m/RETEST/SHORT sigue siendo el unico baseline OOS significativo y positivo (n=919, expR=0.101, CI90=[0.035,0.169]) pero los cortes no mejoran eso (CI90 vuelve a cruzar cero en todos). 1m SHORT sigue al filo (CI90=[-0.001,0.085)). 5m LONG baseline sigue positivo y significativo (n=483, expR=0.123, CI90=[0.031,0.215]) -- el unico TF RETEST que sostiene el edge OOS limpio hoy entre los 6. CONCLUSION: subir rr1 no soluciona nada donde el problema es que el baseline mismo ya es negativo (1m/2m LONG); seguir sin proponer sc_min_rr/sc_aplus_rr al alza en ningun segmento mientras esto se sostenga.",
      "2026-10-09 (viernes): walk_forward.testWeeks sigue en [W40,W41]. Con esta ventana ya se evaluaron los 6 segmentos RETEST (los 3 LONG desde el 10-07/10-08, ahora tambien los 3 SHORT) y en NINGUNO el corte de rr1 mejora el E[R] fuera de muestra -- incluidos 1m SHORT y 2m SHORT, los dos candidatos originales de este experimento (09-20/09-22) que nunca se habian evaluado formalmente contra el split OOS actual hasta hoy. 2m/RETEST/SHORT baseline sigue siendo el unico SHORT que certifica (n=1013, expR=0.087, CI90=[0.024,0.152]) pero los 4 cortes de rr1 lo vuelven no significativo (CI90 cruza cero en todos, ej. cut>=1.2 expR=0.069 CI90=[-0.066,0.207]). 1m/RETEST/SHORT baseline sigue al filo (n=2292, expR=0.041, CI90=[0.002,0.083]) y el corte 2.0 lo manda a negativo (expR=-0.041). En LONG, 2m/RETEST/LONG ahora tiene los 4 cortes negativos con significancia (antes solo se sabia de un corte el 10-07); 1m/RETEST/LONG baseline mejora un poco (-0.047 -> -0.033) pero sigue compatible con negativo (CI90=[-0.066,0.001]). Solo 5m/RETEST/LONG se mantiene positivo y significativo en baseline sin necesidad de ningun corte (n=535, expR=0.1, CI90=[0.015,0.185]). DECISION: con los 6 segmentos ya evaluados contra 2+ ventanas OOS sin que ningun corte de rr1 generalice, se cierra este experimento como 'rejected_oos' -- nunca se aplico en TradingView (status previo 'proposed'), asi que no hay nada que revertir. Si se quiere perseguir la idea de RR minimo en el futuro, deberia evaluarse de nuevo desde cero con una ventana OOS distinta y mayor muestra, no reabrir este mismo experimento."
    ]
  },
  {
    "id": "aligned-shift-detected-2026-10-26",
    "status": "detected_unconfirmed",
    "hypothesis": "No es un experimento propuesto por el agente, es un cambio detectado en el DATO que agent-instructions.md pide registrar como posible cambio de input de Jesus: el campo aligned (que define la causa de SL contra-sesgo) paso de ser casi siempre 1 (aligned=0 en ~0.0-0.1% de las perdidas, W36-W43) a aligned=0 en 20-46% de las senales desde 2026-10-26, visible en TODOS los simbolos (YM 20.9%, GC 23.5%, NQ 29.4%, ES 30.3%, CL 32.1% desde esa fecha), no solo en los simbolos nuevos BTCUSDT/ETHUSDT (42-46%, mas alto pero no categoricamente distinto). El campo ver se mantiene en v4 todo el tiempo, por lo que si hubo un cambio de input no quedo registrado ahi. Contraintuitivo: aligned=0 NO rinde peor -- by_aligned de hoy da aligned=0 E[R]=0.084 PF=1.19 WR=54.3% (n=2471) vs aligned=1 E[R]=0.039 PF=1.08 WR=46.2% (n=45549), es decir el grupo contra-sesgo rinde MEJOR. El salto de causas_pct contra-sesgo a 27% en sl_post_mortem_weekly_trend (W44) es un efecto de que crecio mucho de muestra, no evidencia de que el bias filter se haya roto o deba endurecerse. 2026-10-31: se mantiene el patron contraintuitivo con mas muestra -- by_aligned de hoy: aligned=0 n=2660 E[R]=0.066 PF=1.14 WR=53.3% vs aligned=1 n=46734 E[R]=0.038 PF=1.08 WR=46.3%. El salto de la causa 'contra-sesgo' a 25.4% de las perdidas en sl_post_mortem_weekly_trend W44 (vs 0.0% en W41-43) es, de nuevo, crecimiento de muestra del grupo aligned=0, no un problema nuevo -- ese grupo sigue rindiendo mejor que aligned=1, no peor. Confirmacion repetida, no se toca el filtro de sesgo. 2026-11-01 (REVISION SEMANAL 2026-week-44): CUARTA confirmacion consecutiva del patron contraintuitivo, con mas muestra -- by_aligned de hoy: aligned=0 n=2745 E[R]=0.071 PF=1.16 WR=53.4% vs aligned=1 n=46836 E[R]=0.038 PF=1.08 WR=46.2%. El salto de la causa 'contra-sesgo' en sl_post_mortem_weekly_trend (25.6% en W44) sigue siendo el mismo efecto de muestra ya diagnosticado, no un problema nuevo. Dato adicional de esta revision (sin resolver la pregunta pendiente): la aparicion de BTCUSDT/ETHUSDT y de los TF 3m/15m/29m se confirmo hoy como un cambio real y deliberado de alcance del indicador (no artefacto de dato), con primera aparicion el 2026-10-26/27 en signals/*.jsonl -- coincide con la fecha de este cambio de 'aligned', reforzando la hipotesis de que ambos cambios vinieron juntos en la misma actualizacion de Jesus, pero sigue sin confirmacion directa de el. Sigue pendiente la pregunta a Jesus. 2026-11-03: QUINTA confirmacion consecutiva del patron contraintuitivo, con mas muestra -- by_aligned de hoy: aligned=0 n=3182 E[R]=0.093 PF=1.21 WR=54.1% vs aligned=1 n=48259 E[R]=0.04 PF=1.08 WR=46.3%. Sigue pendiente la pregunta a Jesus sobre el origen del cambio del 2026-10-26; mientras no se confirme, no se toca el filtro de sesgo. 2026-11-04: SEXTA confirmacion consecutiva del patron contraintuitivo, con mas muestra -- by_aligned de hoy: aligned=0 n=3540 E[R]=0.096 PF=1.21 WR=53.9% vs aligned=1 n=49619 E[R]=0.039 PF=1.08 WR=46.3%, la brecha a favor de aligned=0 sigue ampliandose (de 0.093 vs 0.04 el 11-03 a 0.096 vs 0.039 hoy). Dato adicional: el modelo P(TP1) de hoy (model.coefficients, n=49776) pesa `aligned` en -0.017 (negativo) -- el modelo in-sample corrobora la misma direccion que el corte empirico (aligned=1 resta probabilidad de TP1), consistente entre dos metodos independientes. Sigue sin confirmacion directa de Jesus sobre el origen del cambio del 2026-10-26; mientras no se confirme, no se toca el filtro de sesgo. 2026-11-05: se mantiene el patron contraintuitivo con mas muestra -- by_aligned de hoy: aligned=0 n=3805 E[R]=0.087 PF=1.19 WR=53.5% vs aligned=1 n=50871 E[R]=0.044 PF=1.09 WR=46.4%. Sin cambio de conclusion: el grupo contra-sesgo sigue rindiendo mejor, no peor; no se toca el filtro. Aun sin confirmar con Jesus que cambio exactamente el 2026-10-26 en el calculo de aligned/biasScore. 2026-11-06: se mantiene el patron contraintuitivo con mas muestra -- by_aligned de hoy: aligned=0 n=4052 E[R]=0.083 PF=1.18 WR=53.1% vs aligned=1 n=51961 E[R]=0.047 PF=1.1 WR=46.4%. Sin cambio de conclusion: el grupo contra-sesgo sigue rindiendo mejor, no peor; no se toca el filtro. Aun sin confirmar con Jesus que cambio exactamente el 2026-10-26 en el calculo de aligned/biasScore. 2026-11-08 (REVISION SEMANAL 2026-week-45): SEPTIMA confirmacion consecutiva del patron contraintuitivo, con mas muestra -- by_aligned de hoy: aligned=0 n=4439 E[R]=0.101 PF=1.22 WR=53.2% vs aligned=1 n=53129 E[R]=0.047 PF=1.1 WR=46.3%, la brecha sigue ampliandose (0.096 el 11-06 -> 0.101 hoy). El salto de la causa 'contra-sesgo' en sl_post_mortem_weekly_trend baja de 26.0% (W44) a 19.6% (W45) a medida que crece el denominador de perdidas de la semana -- mismo efecto de muestra ya diagnosticado, no un problema nuevo. Sigue sin confirmacion directa de Jesus sobre el origen del cambio del 2026-10-26; mientras no se confirme, no se toca el filtro de sesgo. Detalle en reviews/2026-week-45.md. 2026-11-15 (REVISION SEMANAL 2026-week-46): OCTAVA confirmacion consecutiva del patron contraintuitivo, con mas muestra -- by_aligned de hoy: aligned=0 n=6149 E[R]=0.126 PF=1.28 WR=53.5% vs aligned=1 n=59985 E[R]=0.05 PF=1.1 WR=46.3%, la brecha a favor de aligned=0 se mantiene amplia. Han pasado 20 dias desde la deteccion (2026-10-26) sin confirmacion directa de Jesus sobre que input cambio. Mientras no se confirme, no se toca el filtro de sesgo -- el grupo contra-sesgo sigue rindiendo mejor, no peor. Sin relacion con el hallazgo principal de la semana (E[R] neto de costes); ver reviews/2026-week-46.md.",
    "param": "desconocido -- posible cambio en el calculo de biasScore/aligned del Pine, o en el input que fija el umbral de alineacion con el sesgo de TF superior; no identificable solo con el feed de datos",
    "from": "aligned=0 en ~0% de las senales (historico W36-W43)",
    "to": "aligned=0 en 20-46% de las senales por simbolo desde 2026-10-26",
    "changeDate": "2026-10-26",
    "segment": {},
    "targetMetric": "by_aligned.expR / sl_post_mortem causa contra-sesgo (share)",
    "minAfterN": 40,
    "note": "PENDIENTE DE CONFIRMAR CON JESUS: preguntar si cambio algun input de sesgo/alineacion (o el indicador en si) alrededor del 2026-10-26, coincide con la aparicion de BTCUSDT/ETHUSDT y del tf=29m nuevo en el bus. Mientras no se confirme, NO se trata como experimento con before/after formal (no hay un input concreto que medir antes/despues), solo se vigila que by_aligned siga sano."
  },
  {
    "id": "sl-inv-fvg-candle1-2026-11-21",
    "status": "rejected",
    "hypothesis": "En INV (inversion de FVG), poner el SL en la vela 1 del FVG en vez del stop de 3 capas sube el E[R]: el stop baja de ~24 a ~7 ticks (p50), el WR a TP1 cae de 52% a 29%, pero cada ganador paga mucha mas R. Es la misma logica que ya se aplico en RETEST (sl-retest-wick-2026-09-03).",
    "param": "SL basis en INV (hoy 3 capas; input nuevo o extender sc_sl_retest_basis a INV)",
    "from": "3-capas (sc_slbuf x ATR1m + piso sc_floor_atr5 + techo sc_cap_atr5 / sc_cap_adr)",
    "to": "vela 1 del FVG (basis candle1)",
    "changeDate": null,
    "segment": {
      "kind": "INV"
    },
    "targetMetric": "expR neto de costes",
    "minAfterN": 40,
    "evidence": "report.md 2026-11-15, sl_origin_vs_layer.by_basis.candle1 (medicion PARALELA, misma entrada y mismos TP): n 1206, E[R] bruto 3 capas 0.117 vs vela 1 1.879, delta 1.762 CI90 [0.019, 5.054]; WR TP1 52.2% vs 28.6%; slTk p50 24 vs 7; orig_caused_SL 287 vs orig_saved_from_SL 3. Alerta del reporte: 'candidato para experiments.json + revision semanal'.",
    "risks": "1) Es BRUTO: con COST_TICKS 2 sobre un stop de ~7 ticks el coste es ~0.29R por trade (vs ~0.08R con 3 capas); hay que confirmarlo NETO. 2) El CI90 es muy ancho (limite inferior 0.019): lo empujan pocos ganadores grandes; mirar mediana y el peso del top 5% antes de aplicar. 3) Stops de 7 ticks son sensibles a slippage real. 4) 'RETEST stops: sin outcomes del build con SL vela 1 todavia': el build que lo mide en vivo aun no manda datos.",
    "next_steps": [
      "2026-11-21: propuesto (no aplicado). Antes de tocar el Pine: (a) la revision semanal lo evalua NETO con day-clustered bootstrap por tf/side dentro de INV; (b) solo pasa a 'applied' si el CI90 neto no cruza cero en el segmento objetivo y lo aprueba Jesus; (c) al aplicarlo, poner changeDate y medir since_change con sl_origin_vs_layer (no con before/after de rMultiple, ver nota 2026-10-03 de sl-retest-wick)."
    ],
    "notes": [
      "2026-11-21: alta por pedido de Jesus en la revision del bus (Claude). Sin cambio en scalp_command.pine.",
      "2026-11-21 (mismo dia, cierre): investigado en reviews/2026-11-21-inv-candle1.md. Con stop minimo 0.3 ATR(1m), neto de costes, IC90 por dias: delta neto -0.273 [-0.378,-0.170] n=1136 (vela 1 PIERDE vs 3 capas). Sin filtro, el 1% de trades con mas R suma el 153% del total (stops de 1-2 ticks cobrando decenas de R); con 1 tick de deslizamiento la vela 1 pasa a negativa en todos los cortes con n>=30. Veredicto: 'Artefacto. No merece prueba en vivo.' Se agrega by_basis_min_stop a analyze.py.",
      "2026-11-22: SEGUNDA lectura, mismo resultado con mas muestra (sl_origin_vs_layer.by_basis_min_stop.candle1): n=1099, E[R]neto 3capas=0.037 vs vela1=-0.183, delta_net=-0.22 CI90=[-0.322,-0.115] (confirma negativo, no cruza cero). Cierra como RECHAZADO, no proponer de nuevo sin evidencia nueva desde cero.",
      "2026-11-29 (REVISION SEMANAL 2026-week-48): TERCERA lectura, mas muestra todavia (sl_origin_vs_layer.by_basis_min_stop.candle1): n=1222, E[R]neto 3capas=0.032 vs vela1=-0.155, delta_net=-0.187 CI90=[-0.293,-0.09] (sigue negativo, no cruza cero). Se reitera la recomendacion de REVERTIR si algun build en TradingView llego a activar esta base en INV; mantener el SL de 3 capas en INV. Sin evidencia nueva que reabra el caso.",
      "2026-12-20 (NOTA DE RECUPERACION, ver reviews/2026-week-51.md): esta entrada venia de la rama recover-cglveu (week-50, branch origin/claude/practical-edison-cglveu) que nunca llego a main -- faltaba la nota del 2026-11-29/week-48 (rama separada origin/claude/practical-edison-ldpjo2, tampoco mergeada). Se inserta aqui en orden cronologico correcto al reconstruir el historial; no hay perdida de dato, solo de continuidad de la nota semanal en main durante 3 semanas. Ver alerta PIPELINE en report.md de hoy.",
      "2026-12-13 (REVISION SEMANAL week-50): aclaracion para Jesus -- el alert generico de analyze.py dice 'EXPERIMENTO RECHAZADO (revertir)' pero changeDate sigue null, nunca se aplico en TradingView; el SL de INV sigue siendo 3-capas sin cambios, no hay nada que revertir en Pine. TERCERA lectura con mas muestra (sl_origin_vs_layer.by_basis_min_stop.candle1): n=1306 (de 1099), E[R]neto 3capas=0.023 vs vela1=-0.165, medianaRnet=-1.125, delta_net=-0.188 CI90=[-0.288,-0.095] (sigue confirmando negativo, no cruza cero; orig_caused_SL=274 vs orig_saved_from_SL=3). Sin cambio de recomendacion: mantener 3 capas en INV."
    ],
    "verdict": "rejected"
  },
  {
    "id": "sl-basis-retest-narrow-2026-11-22",
    "status": "proposed",
    "hypothesis": "sl_basis_retest (aplicado globalmente a todo RETEST desde 2026-09-26) PIERDE neto en 1m/2m/3m y GANA neto en 5m/15m-LONG (ver nota 2026-11-22 de sl-retest-wick-2026-09-03). Acotar el input a solo 5m y 15m-LONG, y volver a 3 capas en 1m/2m/3m, deberia subir el E[R] neto agregado de RETEST sin perder la ganancia donde el SL estructural si funciona.",
    "param": "sl_basis_retest (alcance por TF/lado, no el basis en si)",
    "from": "aplicado a todos los TF y lados RETEST",
    "to": "aplicado solo en 5m LONG y 15m LONG (confirmado); 29m SHORT se añade como experimental (primera lectura, confirma hoy pero CI90 al filo); 3 capas en 1m, 2m, 3m (ambos lados, CONFIRMADO que pierden, incluido 3m que antes estaba al filo), 5m SHORT (debilitado a sin-evidencia, ya NO se trata como ganador), 15m SHORT y 29m LONG (sin evidencia en ninguna direccion)",
    "changeDate": null,
    "segment": {
      "kind": "RETEST"
    },
    "targetMetric": "expR neto de costes",
    "minAfterN": 40,
    "evidence": "sl_origin_vs_layer.since_change.by_tf_kind_side_min_stop (2026-12-13, filtro stop>=0.3 ATR 1m, neto, IC90 por dias, ~2.5x la muestra del 2026-11-22): 1m/LONG delta_net=-0.151 CI90=[-0.184,-0.114] n=9812; 1m/SHORT delta_net=-0.08 CI90=[-0.105,-0.057] n=9959; 2m/LONG delta_net=-0.103 CI90=[-0.13,-0.077] n=5670; 2m/SHORT delta_net=-0.084 CI90=[-0.115,-0.051] n=5135; 3m/LONG delta_net=-0.025 CI90=[-0.048,-0.003] n=4919 (CONFIRMADO, antes al filo con n=2802); 3m/SHORT delta_net=-0.043 CI90=[-0.074,-0.014] n=4138 (CONFIRMADO, antes certificaba con menos de la mitad de este n); 5m/LONG delta_net=+0.065 CI90=[0.04,0.09] n=4698 (GANA, mantiene); 5m/SHORT delta_net=+0.036 CI90=[-0.002,0.076] n=3984 (SE DEBILITA A SIN-EVIDENCIA, antes +0.055 CI90=[0.004,0.106] n=2781); 15m/LONG delta_net=+0.118 CI90=[0.064,0.171] n=1817 (GANA, mantiene); 15m/SHORT delta_net=+0.002 CI90=[-0.047,0.046] n=1551 (sin evidencia, sin cambio); 29m/LONG delta_net=+0.052 CI90=[-0.019,0.117] n=800 (sin evidencia, sin cambio, es el segmento del gate); 29m/SHORT delta_net=+0.076 CI90=[0.001,0.147] n=801 (CONFIRMA GANAR por primera vez, antes sin evidencia con CI90=[-0.05,0.133] n=528; limite inferior muy ajustado, lectura unica).",
    "risks": "1) No se sabe si el Pine actual permite activar sl_basis_retest por TF/lado o es un toggle global unico -- confirmar con Jesus antes de proponer el cambio en firme. 2) 15m/SHORT y 29m (ambos lados) quedan en 'mantener 3 capas' por falta de evidencia, no porque se haya confirmado que pierden -- revisar cuando acumulen muestra. 3) marcar experimental hasta 40+ muestras post-cambio en cada segmento tocado, por el historial de este parametro (ya tuvo un veredicto mecanico 'flat' permanente por mismatch de metrica).",
    "next_steps": [
      "2026-11-22: propuesto en reviews/2026-week-47.md. No aplicado. Si Jesus lo implementa, poner changeDate y medir con sl_origin_vs_layer.since_change (no con prediction_scoreboard antes/despues de rMultiple, que ya demostro acertar la direccion solo 2/6 veces en el cambio original)."
    ],
    "notes": [
      "2026-11-22: alta tras cerrar que el experimento aplicado 2026-09-26 es una mezcla por TF, no un resultado uniforme. Ver sl-retest-wick-2026-09-03 para el detalle completo.",
      "2026-11-29 (REVISION SEMANAL 2026-week-48): SEPTIMA lectura aproximada desde que se abrio, con n mucho mayor y misma direccion en los 12 segmentos, ahora con LONG y SHORT reportados por separado (sl_origin_vs_layer.since_change.by_tf_kind_side_min_stop de hoy): 1m/LONG delta_net=-0.151 CI90=[-0.184,-0.114] n=9812 (PIERDE); 1m/SHORT delta_net=-0.08 CI90=[-0.105,-0.057] n=9959 (PIERDE); 2m/LONG delta_net=-0.103 CI90=[-0.13,-0.076] n=5161 (PIERDE); 2m/SHORT delta_net=-0.084 CI90=[-0.118,-0.05] n=4825 (PIERDE); 3m/LONG delta_net=-0.042 CI90=[-0.068,-0.015] n=3519 (PIERDE); 3m/SHORT delta_net=-0.051 CI90=[-0.088,-0.015] n=3115 (PIERDE); 5m/LONG delta_net=+0.068 CI90=[0.039,0.098] n=3797 (GANA); 5m/SHORT delta_net=+0.045 CI90=[-0.001,0.092] n=3239 (sin evidencia, al filo); 15m/LONG delta_net=+0.139 CI90=[0.081,0.201] n=1491 (GANA); 15m/SHORT delta_net=-0.01 CI90=[-0.069,0.041] n=1267 (sin evidencia); 29m/LONG delta_net=+0.059 CI90=[-0.025,0.137] n=644 (sin evidencia, es el segmento del gate); 29m/SHORT delta_net=+0.055 CI90=[-0.025,0.131] n=667 (sin evidencia). Conclusion sin cambio de fondo, ahora con n total mas que duplicado respecto al 2026-11-22, y ningun segmento cambio de signo: 1m/2m/3m (ambos lados) siguen PERDIENDO de forma clara y estadisticamente firme, 5m-LONG y 15m-LONG siguen GANANDO, el resto sigue sin evidencia en ninguna direccion (CI90 cruza cero), incluido el segmento del gate (29m/LONG). Se formaliza esta propuesta como el 'cambio del mes' de reviews/2026-week-48.md -- unica propuesta con FDR+evidencia estable en multiples lecturas separadas por semanas. Sigue sin aplicarse en Pine (status='proposed'); ver predictions.jsonl para las entradas W48 por segmento.",
      "2026-12-20 (NOTA DE RECUPERACION, ver reviews/2026-week-51.md): esta entrada venia de la rama recover-cglveu (week-50, branch origin/claude/practical-edison-cglveu) que nunca llego a main -- faltaba la nota del 2026-11-29/week-48 (rama separada origin/claude/practical-edison-ldpjo2, tampoco mergeada). Se inserta aqui en orden cronologico correcto al reconstruir el historial; no hay perdida de dato, solo de continuidad de la nota semanal en main durante 3 semanas. Ver alerta PIPELINE en report.md de hoy.",
      "2026-12-13 (REVISION SEMANAL week-50): refinado con ~2.5x la muestra del 2026-11-22. 3m confirma perder en ambos lados (antes al filo). 5m-SHORT se debilita a sin-evidencia (antes ganaba al filo con n=2781, hoy n=3984 CI cruza cero) -- ya no se incluye como ganador. 29m-SHORT confirma ganar por primera vez (n=801, CI90=[0.001,0.147], limite inferior muy ajustado, tratar como lectura unica, no estable todavia). minAfterN sigue en 40 para cualquier aplicacion real; changeDate sigue null, nada se cambio en Pine esta semana."
    ],
    "beforeN": 98675,
    "afterN": 0,
    "before": {
      "n": 98675,
      "wrTP1": 47.5,
      "nSL": 45608,
      "nTO": 6211,
      "expR": 0.068,
      "pf": 1.14,
      "expRnet": -0.042,
      "pfNet": 0.92,
      "mfe_p25": 11.0,
      "mfe_p50": 28.0,
      "mfe_p75": 81.0,
      "winnerMAE_p75": 24.0,
      "winnerMAE_p90": 112.0,
      "loserMFEbeforeSL_p50": 4.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -23.0,
      "revAfterSL_rate": 38.4
    },
    "after": {
      "n": 0
    }
  }
]
```

## Session Analyst
```json
{
  "available": true,
  "latest_plan": {
    "date": "2026-12-26",
    "session": "asia",
    "runType": "pre-asia",
    "generatedAt": "2026-12-25T16:30:00-06:00",
    "schema": "sa-plan-2",
    "cleanest": "GC",
    "focus": {
      "sym": "GC",
      "verdict": "WAIT",
      "window": "17:00-23:00 CT",
      "setup": {
        "es": "techo VAH+maximo del dia+iFVG 15m 3671.4-3677.6, 13 toques sin una sola mecha de reclamo (A+ del metodo, fade VAH, ahora 60% de hoja, winN 8)",
        "en": "VAH+today's-high+15m-iFVG ceiling 3671.4-3677.6, 13 touches with not one reclaim wick (A+ of the method, fade VAH, now 60% at leaf level, winN 8)"
      },
      "trigger": {
        "es": "cierre 5m de rechazo de vuelta bajo 3671.4 al reintentar el techo, con volumen real, no una mecha en un tape vacio",
        "en": "a 5m rejection close back below 3671.4 on a retest of the ceiling, with real volume, not a wick on an empty tape"
      },
      "invalid": {
        "es": "cierre 5m sobre 3677.6",
        "en": "5m close above 3677.6"
      },
      "note": {
        "es": "sigue siendo la zona mas limpia de las 5, pero esto ya no es solo Navidad: el feriado se fundio con el cierre normal de fin de semana (4 corridas seguidas sin una vela nueva en mas de 28h) y lo mas probable es que siga asi hasta la reapertura del domingo 17:00 CT; no fuerces nada solo porque el nivel se ve perfecto",
        "en": "still the cleanest zone of the five, but this is no longer just Christmas: the holiday has merged into the normal weekend closure (4 runs in a row with no new candle in over 28h) and it will most likely stay that way until Sunday's 17:00 CT reopen; don't force anything just because the level looks perfect"
      }
    },
    "alarm": {
      "es": "datos ausentes en los 5 instrumentos (feed/orb/regime/trendcl, sin una vela nueva en mas de 28h): feriado de Navidad fundido con el cierre de fin de semana, confirmado en 4 corridas seguidas (pre-asia, pre-london, pre-ny de ayer y esta pre-asia); reapertura esperada el domingo 17:00 CT",
      "en": "missing data across all 5 instruments (feed/orb/regime/trendcl, no new candle in over 28h): the Christmas holiday has merged into the weekend closure, confirmed across 4 runs in a row (yesterday's pre-asia, pre-london, pre-ny and this pre-asia); reopen expected Sunday 17:00 CT"
    },
    "dataHealth": {
      "snapshot": "OK",
      "builtAtAgeMin": 29,
      "stale": [],
      "missing": [
        "feed@NQ",
        "orb@NQ",
        "regime@NQ",
        "trendcl@NQ",
        "feed@ES",
        "orb@ES",
        "regime@ES",
        "trendcl@ES",
        "feed@GC",
        "orb@GC",
        "regime@GC",
        "trendcl@GC",
        "feed@YM",
        "orb@YM",
        "regime@YM",
        "trendcl@YM",
        "feed@CL",
        "orb@CL",
        "regime@CL",
        "trendcl@CL"
      ],
      "notes": {
        "es": "el snapshot envoltorio sigue fresco (el cron de Netlify sigue refrescando cada 15 min), pero el f
```

## Session Analyst x resultado scalp (hipotesis AVOID rinde peor)
```json
{
  "available": true,
  "n_matched": 60436,
  "by_verdict": {
    "AVOID": {
      "n": 6558,
      "wrTP1": 46.4,
      "nSL": 3055,
      "nTO": 457,
      "expR": 0.103,
      "pf": 1.21,
      "expRnet": -0.022,
      "pfNet": 0.96,
      "mfe_p25": 11.0,
      "mfe_p50": 24.0,
      "mfe_p75": 53.0,
      "winnerMAE_p75": 17.0,
      "winnerMAE_p90": 34.0,
      "loserMFEbeforeSL_p50": 4.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -18.0,
      "revAfterSL_rate": 40.4
    },
    "GO": {
      "n": 5321,
      "wrTP1": 47.9,
      "nSL": 2532,
      "nTO": 242,
      "expR": 0.014,
      "pf": 1.03,
      "expRnet": -0.128,
      "pfNet": 0.77,
      "mfe_p25": 8.0,
      "mfe_p50": 20.0,
      "mfe_p75": 47.0,
      "winnerMAE_p75": 16.0,
      "winnerMAE_p90": 34.0,
      "loserMFEbeforeSL_p50": 3.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -17.0,
      "revAfterSL_rate": 40.6
    },
    "WAIT": {
      "n": 48557,
      "wrTP1": 47.7,
      "nSL": 22526,
      "nTO": 2887,
      "expR": 0.07,
      "pf": 1.15,
      "expRnet": -0.063,
      "pfNet": 0.88,
      "mfe_p25": 9.0,
      "mfe_p50": 22.0,
      "mfe_p75": 52.0,
      "winnerMAE_p75": 16.0,
      "winnerMAE_p90": 37.0,
      "loserMFEbeforeSL_p50": 4.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -18.0,
      "revAfterSL_rate": 37.8
    }
  },
  "by_verdict_ci90": {
    "AVOID": {
      "expR": 0.103,
      "ci90": [
        0.034,
        0.187
      ],
      "p_mean_le_0": 0.003,
      "expRnet": -0.022,
      "ci90net": [
        -0.091,
        0.064
      ],
      "p_net_le_0": 0.679,
      "n": 6305,
      "days": 48,
      "ci_method": "day-clustered bootstrap"
    },
    "GO": {
      "expR": 0.014,
      "ci90": [
        -0.036,
        0.067
      ],
      "p_mean_le_0": 0.322,
      "expRnet": -0.128,
      "ci90net": [
        -0.179,
        -0.073
      ],
      "p_net_le_0": 0.998,
      "n": 5192,
      "days": 44,
      "ci_method": "day-clustered bootstrap"
    },
    "WAIT": {
      "expR": 0.07,
      "ci90": [
        0.047,
        0.092
      ],
      "p_mean_le_0": 0.0,
      "expRnet": -0.063,
      "ci90net": [
        -0.086,
        -0.04
      ],
      "p_net_le_0": 1.0,
      "n": 47144,
      "days": 82,
      "ci_method": "day-clustered bootstrap"
    }
  },
  "avoid_vs_rest": {
    "AVOID": {
      "n": 6558,
      "wrTP1": 46.4,
      "nSL": 3055,
      "nTO": 457,
      "expR": 0.103,
      "pf": 1.21,
      "expRnet": -0.022,
      "pfNet": 0.96,
      "mfe_p25": 11.0,
      "mfe_p50": 24.0,
      "mfe_p75": 53.0,
      "winnerMAE_p75": 17.0,
      "winnerMAE_p90": 34.0,
      "loserMFEbeforeSL_p50": 4.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -18.0,
      "revAfterSL_rate": 40.4
    },
    "GO_or_WAIT": {
      "n": 53878,
      "wrTP1": 47.7,
      "nSL": 25058,
      "nTO": 3129,
      "expR": 0.064,
      "pf": 1.13,
      "expRnet": -0.069,
      "pfNet": 0.87,
      "mfe_p25": 9.0,
      "mfe_p50": 22.0,
      "mfe_p75": 52.0,
      "winnerMAE_p75": 16.0,
      "winnerMAE_p90": 37.0,
      "loserMFEbeforeSL_p50": 4.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -18.0,
      "revAfterSL_rate": 38.1
    }
  },
  "avoid_vs_rest_ci90": {
    "AVOID": {
      "expR": 0.103,
      "ci90": [
        0.034,
        0.187
      ],
      "p_mean_le_0": 0.003,
      "expRnet": -0.022,
      "ci90net": [
        -0.091,
        0.064
      ],
      "p_net_le_0": 0.679,
      "n": 6305,
      "days": 48,
      "ci_method": "day-clustered bootstrap"
    },
    "GO_or_WAIT": {
      "expR": 0.064,
      "ci90": [
        0.044,
        0.085
      ],
      "p_mean_le_0": 0.0,
      "expRnet": -0.069,
      "ci90net": [
        -0.092,
        -0.046
      ],
      "p_net_le_0": 1.0,
      "n": 52336,
      "days": 82,
      "ci_method": "day-clustered bootstrap"
    }
  },
  "by_kind_side": {
    "INV/LONG": {
      "AVOID": {
        "n": 87,
        "wrTP1": 50.6,
        "nSL": 34,
        "nTO": 9,
        "expR": 0.038,
        "pf": 1.09,
        "expRnet": -0.069,
        "pfNet": 0.85,
        "mfe_p25": 7.5,
        "mfe_p50": 19.0,
        "mfe_p75": 34.5,
        "winnerMAE_p75": 17.5,
        "winnerMAE_p90": 59.000000000000085,
        "loserMFEbeforeSL_p50": 4.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 4.5,
        "entryZoneTk_p50": -13.0,
        "revAfterSL_rate": 41.2
      },
      "GO": {
        "n": 74,
        "wrTP1": 56.8,
        "nSL": 27,
        "nTO": 5,
        "expR": 0.203,
        "pf": 1.54,
        "expRnet": 0.076,
        "pfNet": 1.18,
        "mfe_p25": 7.0,
        "mfe_p50": 19.0,
        "mfe_p75": 39.0,
        "winnerMAE_p75": 13.75,
        "winnerMAE_p90": 38.9,
        "loserMFEbeforeSL_p50": 2.0,
        "bars_win_p50": 5.0,
        "bars_loss_p50": 5.0,
        "entryZoneTk_p50": -10.0,
        "revAfterSL_rate": 29.6
      },
      "WAIT": {
        "n": 662,
        "wrTP1": 48.8,
        "nSL": 276,
        "nTO": 63,
        "expR": 0.082,
        "pf": 1.19,
        "expRnet": -0.041,
        "pfNet": 0.92,
        "mfe_p25": 7.0,
        "mfe_p50": 18.0,
        "mfe_p75": 38.5,
        "winnerMAE_p75": 14.0,
        "winnerMAE_p90": 33.0,
        "loserMFEbeforeSL_p50": 4.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 6.0,
        "entryZoneTk_p50": -13.0,
        "revAfterSL_rate": 16.3
      }
    },
    "INV/SHORT": {
      "AVOID": {
        "n": 66,
        "wrTP1": 47.0,
        "nSL": 27,
        "nTO": 8,
        "expR": 0.045,
        "pf": 1.1,
        "expRnet": -0.067,
        "pfNet": 0.86,
        "mfe_p25": 9.5,
        "mfe_p50": 22.0,
        "mfe_p75": 39.0,
        "winnerMAE_p75": 11.5,
        "winnerMAE_p90": 27.0,
        "loserMFEbeforeSL_p50": 11.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 6.0,
        "entryZoneTk_p50": -15.0,
        "revAfterSL_rate": 25.9
      },
      "GO": {
        "n": 40,
        "wrTP1": 60.0,
        "nSL": 13,
        "nTO": 3,
        "expR": 0.086,
        "pf": 1.26,
        "expRnet": 0.007,
        "pfNet": 1.02,
        "mfe_p25": 15.75,
        "mfe_p50": 26.5,
        "mfe_p75": 64.0,
        "winnerMAE_p75": 21.5,
        "winnerMAE_p90": 108.59999999999997,
        "loserMFEbeforeSL_p50": 25.0,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 9.0,
        "entryZoneTk_p50": -16.0,
        "revAfterSL_rate": 7.7
      },
      "WAIT": {
        "n": 519,
        "wrTP1": 53.2,
        "nSL": 194,
        "nTO": 49,
        "expR": 0.14,
        "pf": 1.36,
        "expRnet": 0.044,
        "pfNet": 1.1,
        "mfe_p25": 10.0,
        "mfe_p50": 26.0,
        "mfe_p75": 58.25,
        "winnerMAE_p75": 19.25,
        "winnerMAE_p90": 43.0,
        "loserMFEbeforeSL_p50": 5.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 5.0,
        "entryZoneTk_p50": -15.0,
        "revAfterSL_rate": 27.3
      }
    },
    "RETEST/LONG": {
      "AVOID": {
        "n": 3757,
        "wrTP1": 45.4,
        "nSL": 1806,
        "nTO": 247,
        "expR": 0.056,
        "pf": 1.11,
        "expRnet": -0.074,
        "pfNet": 0.87,
        "mfe_p25": 10.0,
        "mfe_p50": 23.0,
        "mfe_p75": 52.0,
        "winnerMAE_p75": 16.0,
        "winnerMAE_p90": 32.0,
        "loserMFEbeforeSL_p50": 4.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -17.0,
        "revAfterSL_rate": 39.2
      },
      "GO": {
        "n": 3286,
        "wrTP1": 47.4,
        "nSL": 1578,
        "nTO": 152,
        "expR": 0.007,
        "pf": 1.01,
        "expRnet": -0.157,
        "pfNet": 0.73,
        "mfe_p25": 7.0,
        "mfe_p50": 17.0,
        "mfe_p75": 40.0,
        "winnerMAE_p75": 13.0,
        "winnerMAE_p90": 29.0,
        "loserMFEbeforeSL_p50": 3.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -14.0,
        "revAfterSL_rate": 39.7
      },
      "WAIT": {
        "n": 25312,
        "wrTP1": 47.2,
        "nSL": 11863,
        "nTO": 1499,
        "expR": 0.069,
        "pf": 1.14,
        "expRnet": -0.079,
        "pfNet": 0.86,
        "mfe_p25": 8.0,
        "mfe_p50": 20.0,
        "mfe_p75": 48.0,
        "winnerMAE_p75": 15.0,
        "winnerMAE_p90": 35.0,
        "loserMFEbeforeSL_p50": 3.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -17.0,
        "revAfterSL_rate": 37.7
      }
    },
    "RETEST/SHORT": {
      "AVOID": {
        "n": 2648,
        "wrTP1": 47.8,
        "nSL": 1188,
        "nTO": 193,
        "expR": 0.173,
        "pf": 1.37,
        "expRnet": 0.056,
        "pfNet": 1.11,
        "mfe_p25": 12.0,
        "mfe_p50": 26.0,
        "mfe_p75": 57.0,
        "winnerMAE_p75": 19.0,
        "winnerMAE_p90": 37.0,
        "loserMFEbeforeSL_p50": 4.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -20.0,
        "revAfterSL_rate": 42.5
      },
      "GO": {
        "n": 1921,
        "wrTP1": 48.2,
        "nSL": 914,
        "nTO": 82,
        "expR": 0.018,
        "pf": 1.04,
        "expRnet": -0.09,
        "pfNet": 0.83,
        "mfe_p25": 12.0,
        "mfe_p50": 26.0,
        "mfe_p75": 55.5,
        "winnerMAE_p75": 20.0,
        "winnerMAE_p90": 43.60000000000002,
        "loserMFEbeforeSL_p50": 4.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -22.0,
        "revAfterSL_rate": 43.0
      },
      "WAIT": {
        "n": 22064,
        "wrTP1": 48.0,
        "nSL": 10193,
        "nTO": 1276,
        "expR": 0.068,
        "pf": 1.14,
        "expRnet": -0.047,
        "pfNet": 0.91,
        "mfe_p25": 11.0,
        "mfe_p50": 25.0,
        "mfe_p75": 58.0,
        "winnerMAE_p75": 17.0,
        "winnerMAE_p90": 40.0,
        "loserMFEbeforeSL_p50": 4.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -21.0,
        "revAfterSL_rate": 38.6
      }
    }
  },
  "by_kind_side_ci90": {
    "INV/LONG": {
      "AVOID": {
        "expR": 0.038,
        "ci90": [
          -0.198,
          0.214
        ],
        "p_mean_le_0": 0.387,
        "expRnet": -0.069,
        "ci90net": [
          -0.304,
          0.111
        ],
        "p_net_le_0": 0.731,
        "n": 83,
        "days": 27,
        "ci_method": "day-clustered bootstrap"
      },
      "GO": {
        "expR": 0.203,
        "ci90": [
          -0.053,
          0.43
        ],
        "p_mean_le_0": 0.092,
        "expRnet": 0.076,
        "ci90net": [
          -0.18,
          0.305
        ],
        "p_net_le_0": 0.297,
        "n": 73,
        "days": 24,
        "ci_method": "day-clustered bootstrap"
      },
      "WAIT": {
        "expR": 0.082,
        "ci90": [
          -0.011,
          0.178
        ],
        "p_mean_le_0": 0.073,
        "expRnet": -0.041,
        "ci90net": [
          -0.132,
          0.052
        ],
        "p_net_le_0": 0.772,
        "n": 643,
        "days": 76,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "INV/SHORT": {
      "AVOID": {
        "expR": 0.045,
        "ci90": [
          -0.244,
          0.311
        ],
        "p_mean_le_0": 0.376,
        "expRnet": -0.067,
        "ci90net": [
          -0.342,
          0.202
        ],
        "p_net_le_0": 0.637,
        "n": 63,
        "days": 20,
        "ci_method": "day-clustered bootstrap"
      },
      "GO": {
        "expR": 0.086,
        "ci90": [
          -0.098,
          0.257
        ],
        "p_mean_le_0": 0.212,
        "expRnet": 0.007,
        "ci90net": [
          -0.183,
          0.185
        ],
        "p_net_le_0": 0.462,
        "n": 40,
        "days": 20,
        "ci_method": "day-clustered bootstrap"
      },
      "WAIT": {
        "expR": 0.14,
        "ci90": [
          0.069,
          0.207
        ],
        "p_mean_le_0": 0.0,
        "expRnet": 0.044,
        "ci90net": [
          -0.03,
          0.115
        ],
        "p_net_le_0": 0.171,
        "n": 508,
        "days": 69,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "RETEST/LONG": {
      "AVOID": {
        "expR": 0.056,
        "ci90": [
          -0.028,
          0.157
        ],
        "p_mean_le_0": 0.142,
        "expRnet": -0.074,
        "ci90net": [
          -0.155,
          0.027
        ],
        "p_net_le_0": 0.89,
        "n": 3618,
        "days": 46,
        "ci_method": "day-clustered bootstrap"
      },
      "GO": {
        "expR": 0.007,
        "ci90": [
          -0.069,
          0.081
        ],
        "p_mean_le_0": 0.467,
        "expRnet": -0.157,
        "ci90net": [
          -0.234,
          -0.081
        ],
        "p_net_le_0": 1.0,
        "n": 3208,
        "days": 42,
        "ci_method": "day-clustered bootstrap"
      },
      "WAIT": {
        "expR": 0.069,
        "ci90": [
          0.038,
          0.101
        ],
        "p_mean_le_0": 0.0,
        "expRnet": -0.079,
        "ci90net": [
          -0.113,
          -0.045
        ],
        "p_net_le_0": 1.0,
        "n": 24649,
        "days": 81,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "RETEST/SHORT": {
      "AVOID": {
        "expR": 0.173,
        "ci90": [
          0.065,
          0.302
        ],
        "p_mean_le_0": 0.003,
        "expRnet": 0.056,
        "ci90net": [
          -0.055,
          0.184
        ],
        "p_net_le_0": 0.21,
        "n": 2541,
        "days": 36,
        "ci_method": "day-clustered bootstrap"
      },
      "GO": {
        "expR": 0.018,
        "ci90": [
          -0.06,
          0.103
        ],
        "p_mean_le_0": 0.348,
        "expRnet": -0.09,
        "ci90net": [
          -0.17,
          0.006
        ],
        "p_net_le_0": 0.94,
        "n": 1871,
        "days": 37,
        "ci_method": "day-clustered bootstrap"
      },
      "WAIT": {
        "expR": 0.068,
        "ci90": [
          0.042,
          0.096
        ],
        "p_mean_le_0": 0.0,
        "expRnet": -0.047,
        "ci90net": [
          -0.076,
          -0.018
        ],
        "p_net_le_0": 0.994,
        "n": 21344,
        "days": 81,
        "ci_method": "day-clustered bootstrap"
      }
    }
  },
  "note": "join por (fecha, killzone->sesion SA asia/london/ny, simbolo); 'Sin KZ' no cruza (sin sesion SA equivalente); veredicto parseado del texto libre del resumen SA (linea 'SYM: ...'), no de un campo estructurado; by_verdict_ci90/avoid_vs_rest_ci90 = bootstrap 90% CI de E[R] (null si n<8); by_kind_side = mismo cruce desglosado por kind/side (solo celdas con n>=5); by_kind_side_ci90 = bootstrap 90% CI de E[R] por celda kind/side x veredicto (solo celdas con n>=8, null si bootstrap_er_ci no puede calcular) -- agregado 2026-11-08 porque los playbooks venian recalculando esto a mano cada corrida sin poder citar un CI90 propio del corte cruzado."
}
```

## Modo sombra (peldano 0->1, gate en execution-ladder.md)
```json
{
  "rule": {
    "version": 6,
    "definedAt": "2026-12-20",
    "criteria": {
      "kind": [
        "RETEST"
      ],
      "tf_side": [
        "15/LONG",
        "15/SHORT"
      ],
      "excludeSaVerdict": []
    },
    "rationale": "REVISION SEMANAL 2026-12-20 (v5->v6): se retira v5 por el mismo estandar que retiro v4 -- shadow_weekly.shadow_beats_raw=false 3 semanas cerradas seguidas (W49 empate/no-bate, W50 pierde, W51 pierde por el margen mas grande de las tres). Se promueve 15/LONG+15/SHORT (en vez del shadow_rules_net_candidate completo de esta semana, que incluye lo mismo hoy pero SE REDEFINE SOLO cada corrida segun quien sobrevive FDR10 en ese momento -- no es una regla fija probada hacia adelante, promoverla tal cual arrastraria ese sesgo de seleccion). 15/LONG y 15/SHORT llevan semanas sobreviviendo segment_significance NETO de forma estable (ya aparecian los dos en la tabla FDR10 de reviews/2026-week-48.md: LONG E[R]neto=0.087 CI90=[0.027,0.156] n=1635, SHORT E[R]neto=0.155 CI90=[0.079,0.238] n=1386) y hoy (2026-12-20) ambos siguen survives_fdr10=true neto + cross_instrument=universal (LONG CI90net=[0.023,0.147] n=2131 spread=0.296; SHORT CI90net=[0.076,0.21] n=1756 spread=0.257) -- mismo filtro de instrument-specific que excluyo 29m/LONG y 29m/SHORT de v1-v5 (ambos siguen instrument-specific hoy, spread 0.527/0.54). Vigilar 3 semanas cerradas de shadow_weekly con esta definicion fija antes de dar a v6 por buena; si vuelve a perder 3 seguidas, no reemplazar por el candidato net completo sin antes congelarlo el mismo numero de semanas que se le exige a cualquier otro candidato. Ver reviews/2026-week-51.md para el detalle completo. Historia v5 (pre-reemplazo, mantenida para trazabilidad): REVISION SEMANAL 2026-11-22 (v4->v5): se reemplaza el criterio completo. v4 (FDR10 bruto) incluia 1/2/3 LONG+SHORT; con significancia NETA de costes (agregada desde 2026-11-14) esos mismos segmentos resultaron PERDEDORES NETOS ciertos (1m/2m, p_net_le_0>=0.998) o inconcluyentes (3m) -- v4 nunca pudo batir al indicador crudo: shadow_weekly.shadow_beats_raw=false en las 8 semanas cerradas seguidas W40-W47. shadow_rules_net_candidate (mismo estandar FDR10+universal pero en NETO, viene calculandose desde 2026-11-14/15 sin sustituir v4, ver reviews/2026-week-46.md: 'se vigila 2-3 lecturas mas antes de promover') bate al crudo en 7 de esas 8 semanas (unica excepcion W46) -- tras mas de una semana de lecturas sin reversion, se promueve hoy. segment_significance NETO + cross_instrument=universal da hoy: 5m/SHORT (survives_fdr10=true neto, CI90net=[0.012,0.115] n=3916, universal) y 15m/SHORT (CI90net=[0.076,0.259] n=1069, universal) -- los unicos dos que cumplen ambos filtros. 29m/LONG y 29m/SHORT tambien sobreviven FDR10 neto pero son instrument-specific (dominados por YM), igual que en v1-v4 no se incluyen segmentos instrument-specific. 1m/2m/3m LONG+SHORT y 5m/15m LONG quedan fuera: no sobreviven FDR10 neto (ver segment_significance y playbook buy-retest.md/sell-retest.md de hoy). Detalle completo en reviews/2026-week-47.md. Historia v4 (pre-reemplazo, mantenida para trazabilidad): REVISION SEMANAL 2026-11-01 (v3->v4): se agrega 3/LONG y 3/SHORT a tf_side. shadow_weekly venia marcando shadow_beats_raw=false de forma sostenida (W41-W44) porque desde que aparecieron TF nuevos en el bus (3m/15m/29m, ~2026-10-29) raw_indicator los incluye pero shadow (criterio v3) no, asi que shadow dejo de ser un subconjunto distinto de raw -- en las semanas donde el criterio v3 cubre todo el universo clasico (W36-W43, antes de que 3m/15m/29m tuvieran muestra) shadow_n era literalmente igual a raw_n (comparacion trivial, nunca puede batir a algo idéntico a si mismo); en W44 (con los TF nuevos ya con muestra) raw_expR=0.027 > shadow_expR=0.01 porque las senales nuevas que shadow excluye rinden bien y raw si las cuenta. De los tres TF nuevos, 3m/RETEST/LONG (n=764, survives_fdr10=true, CI90=[0.008,0.141]) y 3m/RETEST/SHORT (n=738, survives_fdr10=true, CI90=[0.04,0.177]) cumplen HOY el mismo estandar que uso la revision v1->v2 para sumar 2m LONG/5m SHORT (FDR 10% + cross_instrument verdict=universal, spread 0.323 y 0.327 respectivamente) -- se agregan. 15m (survives_fdr10=false en ambos lados) y 29m (survives_fdr10=true en SHORT pero cross_instrument=instrument-specific, spread 0.916, y sin una sola semana ISO cerrada de historial, todo su n vive en W44) NO cumplen el estandar todavia -- quedan fuera de v4, igual que 2m LONG/5m SHORT se quedaron fuera de v1 hasta madurar. Ver reviews/2026-week-44.md para el detalle. Historia v1/v2/v3 abajo. REVISION 2026-10-31 (v2->v3): se quita el filtro por veredicto Session Analyst. Con n=24k cruzados, AVOID rinde E[R] +0.022 (mejor que GO +0.005) y WAIT es el mejor (+0.043, CI90 limpio, estable desde 2026-09-11); excluir AVOID dejaba la sombra en +0.036 contra +0.038 del indicador crudo, o sea el filtro restaba. El veredicto SA es un plan de sesion para el trader, no un filtro de senales scalp: no volver a excluir por SA salvo que session_analyst_cross muestre AVOID con CI90 negativo durante 3 semanas. Historia v1/v2 abajo. kind=RETEST (prioridad 1; INV no tiene ningun segmento con survives_fdr10=true todavia). REVISION SEMANAL 2026-09-27 (v1->v2): v1 (2026-09-20) limitaba tf_side a 4 segmentos (1/LONG, 1/SHORT, 2/SHORT, 5/LONG) porque 2m LONG y 5m SHORT todavia cruzaban/rozaban cero en ese momento. Desde entonces segment_significance certifico ambos de forma sostenida durante varias corridas seguidas (2m LONG desde 2026-09-18, 5m SHORT desde antes) sin ninguna reversion, y hoy los 6 segmentos RETEST (1m/2m/5m x LONG/SHORT) tienen survives_fdr10=true con CI90 que no cruza cero -- ver segment_significance de hoy. Se amplia tf_side a los 6 segmentos certificados; la justificacion vieja de v1 (excluir 2m LONG/5m SHORT por CI90 rozando cero) ya no la sostiene el dato, quedaba pendiente de esta revision semanal desde 2026-09-24 (ver playbook buy-retest.md, historico). Se excluyen senales del dia/sesion en un instrumento con veredicto Session Analyst=AVOID: avoid_vs_rest_ci90.AVOID no es significativo (p_mean_le_0 alto) mientras GO y WAIT si lo son (session_analyst_cross). SL/objetivo = el mismo del indicador (3 capas); el SL estructural de experiments.json (sl-retest-wick) SE APLICO en TradingView el 2026-09-26 pero el feed sigue registrando el 3-capas como rMultiple (el SL real ya cambio, la medicion paralela sigue corriendo en sl_origin_vs_layer) -- no se incorpora a la sombra hasta que haya muestra post-cambio suficiente para decidir si usar rOrig en vez de rMultiple."
  },
  "shadow": {
    "n": 4285,
    "wrTP1": 51.3,
    "nSL": 1879,
    "nTO": 208,
    "expR": 0.147,
    "pf": 1.32,
    "expRnet": 0.104,
    "pfNet": 1.22,
    "mfe_p25": 40.0,
    "mfe_p50": 161.0,
    "mfe_p75": 1061.5,
    "winnerMAE_p75": 329.75,
    "winnerMAE_p90": 5431.499999999998,
    "loserMFEbeforeSL_p50": 0.0,
    "bars_win_p50": 1.0,
    "bars_loss_p50": 1.0,
    "entryZoneTk_p50": -190.0,
    "revAfterSL_rate": 58.7
  },
  "shadow_ci90": {
    "expR": 0.147,
    "ci90": [
      0.112,
      0.183
    ],
    "p_mean_le_0": 0.0,
    "expRnet": 0.104,
    "ci90net": [
      0.069,
      0.141
    ],
    "p_net_le_0": 0.0,
    "n": 4111,
    "days": 62,
    "ci_method": "day-clustered bootstrap"
  },
  "raw_indicator": {
    "n": 98675,
    "wrTP1": 47.5,
    "nSL": 45608,
    "nTO": 6211,
    "expR": 0.068,
    "pf": 1.14,
    "expRnet": -0.042,
    "pfNet": 0.92,
    "mfe_p25": 11.0,
    "mfe_p50": 28.0,
    "mfe_p75": 81.0,
    "winnerMAE_p75": 24.0,
    "winnerMAE_p90": 112.0,
    "loserMFEbeforeSL_p50": 4.0,
    "bars_win_p50": 2.0,
    "bars_loss_p50": 3.0,
    "entryZoneTk_p50": -23.0,
    "revAfterSL_rate": 38.4
  },
  "raw_indicator_ci90": {
    "expR": 0.068,
    "ci90": [
      0.051,
      0.084
    ],
    "p_mean_le_0": 0.0,
    "expRnet": -0.042,
    "ci90net": [
      -0.061,
      -0.023
    ],
    "p_net_le_0": 1.0,
    "n": 95360,
    "days": 110,
    "ci_method": "day-clustered bootstrap"
  },
  "tier_ap_b_only": {
    "n": 46891,
    "wrTP1": 44.9,
    "nSL": 22596,
    "nTO": 3260,
    "expR": 0.06,
    "pf": 1.12,
    "expRnet": -0.059,
    "pfNet": 0.89,
    "mfe_p25": 10.0,
    "mfe_p50": 24.0,
    "mfe_p75": 64.0,
    "winnerMAE_p75": 18.0,
    "winnerMAE_p90": 55.0,
    "loserMFEbeforeSL_p50": 5.0,
    "bars_win_p50": 2.0,
    "bars_loss_p50": 3.0,
    "entryZoneTk_p50": -19.0,
    "revAfterSL_rate": 35.3
  },
  "tier_ap_b_only_ci90": {
    "expR": 0.06,
    "ci90": [
      0.038,
      0.082
    ],
    "p_mean_le_0": 0.0,
    "expRnet": -0.059,
    "ci90net": [
      -0.083,
      -0.036
    ],
    "p_net_le_0": 1.0,
    "n": 45359,
    "days": 110,
    "ci_method": "day-clustered bootstrap"
  },
  "note": "compara el conjunto de reglas condicionales (shadow) contra (a) el indicador crudo (todo RETEST) y (b) RETEST tier A+/B solo. Gate peldano 0->1 de execution-ladder.md: shadow debe batir a raw_indicator en E[R] durante 3 semanas seguidas, n>=60 en el segmento objetivo. bootstrap_er_ci requiere n>=8, si no devuelve null."
}
```

## Modo sombra por semana (gate: shadow_beats_raw 3 semanas seguidas, n>=60)
```json
{
  "2026-W36": {
    "shadow_n": 0,
    "shadow_expR": null,
    "raw_n": 3136,
    "raw_expR": -0.027,
    "shadow_beats_raw": false
  },
  "2026-W37": {
    "shadow_n": 0,
    "shadow_expR": null,
    "raw_n": 5248,
    "raw_expR": 0.07,
    "shadow_beats_raw": false
  },
  "2026-W38": {
    "shadow_n": 0,
    "shadow_expR": null,
    "raw_n": 4807,
    "raw_expR": 0.091,
    "shadow_beats_raw": false
  },
  "2026-W39": {
    "shadow_n": 0,
    "shadow_expR": null,
    "raw_n": 5227,
    "raw_expR": 0.051,
    "shadow_beats_raw": false
  },
  "2026-W40": {
    "shadow_n": 0,
    "shadow_expR": null,
    "raw_n": 5223,
    "raw_expR": 0.016,
    "shadow_beats_raw": false
  },
  "2026-W41": {
    "shadow_n": 0,
    "shadow_expR": null,
    "raw_n": 5084,
    "raw_expR": 0.057,
    "shadow_beats_raw": false
  },
  "2026-W42": {
    "shadow_n": 0,
    "shadow_expR": null,
    "raw_n": 4993,
    "raw_expR": 0.05,
    "shadow_beats_raw": false
  },
  "2026-W43": {
    "shadow_n": 0,
    "shadow_expR": null,
    "raw_n": 4609,
    "raw_expR": -0.005,
    "shadow_beats_raw": false
  },
  "2026-W44": {
    "shadow_n": 589,
    "shadow_expR": 0.037,
    "raw_n": 10312,
    "raw_expR": 0.027,
    "shadow_beats_raw": true
  },
  "2026-W45": {
    "shadow_n": 621,
    "shadow_expR": 0.241,
    "raw_n": 7899,
    "raw_expR": 0.121,
    "shadow_beats_raw": true
  },
  "2026-W46": {
    "shadow_n": 576,
    "shadow_expR": 0.171,
    "raw_n": 8345,
    "raw_expR": 0.092,
    "shadow_beats_raw": true
  },
  "2026-W47": {
    "shadow_n": 636,
    "shadow_expR": 0.2,
    "raw_n": 10060,
    "raw_expR": 0.097,
    "shadow_beats_raw": true
  },
  "2026-W48": {
    "shadow_n": 767,
    "shadow_expR": 0.176,
    "raw_n": 8807,
    "raw_expR": 0.091,
    "shadow_beats_raw": true
  },
  "2026-W49": {
    "shadow_n": 345,
    "shadow_expR": 0.019,
    "raw_n": 4200,
    "raw_expR": 0.11,
    "shadow_beats_raw": false
  },
  "2026-W50": {
    "shadow_n": 278,
    "shadow_expR": 0.031,
    "raw_n": 3635,
    "raw_expR": -0.024,
    "shadow_beats_raw": true
  },
  "2026-W51": {
    "shadow_n": 256,
    "shadow_expR": 0.246,
    "raw_n": 3998,
    "raw_expR": 0.099,
    "shadow_beats_raw": true
  },
  "2026-W52": {
    "shadow_n": 217,
    "shadow_expR": 0.105,
    "raw_n": 3092,
    "raw_expR": 0.187,
    "shadow_beats_raw": false
  }
}
```

## Modo sombra · candidato NET (no activo, ver reviews/2026-week-46.md)
```json
{
  "rule": {
    "version": "net-candidate",
    "definedAt": "2026-12-27",
    "criteria": {
      "kind": [
        "RETEST"
      ],
      "tf_side": [
        "15/SHORT",
        "5/LONG"
      ],
      "excludeSaVerdict": []
    },
    "rationale": "Candidato NO activo (no sustituye SHADOW_RULES_V1): mismo estandar FDR10 + cross_instrument=universal que v1-v4, pero sobre significancia NETA de costes en vez de bruta. Se añade para decidir informado en revision semanal si se promueve. Ver reviews/2026-week-46.md."
  },
  "shadow": {
    "n": 9746,
    "wrTP1": 51.3,
    "nSL": 4288,
    "nTO": 463,
    "expR": 0.126,
    "pf": 1.28,
    "expRnet": 0.067,
    "pfNet": 1.14,
    "mfe_p25": 26.0,
    "mfe_p50": 97.0,
    "mfe_p75": 699.0,
    "winnerMAE_p75": 163.0,
    "winnerMAE_p90": 3098.600000000002,
    "loserMFEbeforeSL_p50": 1.0,
    "bars_win_p50": 1.0,
    "bars_loss_p50": 2.0,
    "entryZoneTk_p50": -104.0,
    "revAfterSL_rate": 51.4
  },
  "shadow_ci90": {
    "expR": 0.126,
    "ci90": [
      0.098,
      0.154
    ],
    "p_mean_le_0": 0.0,
    "expRnet": 0.067,
    "ci90net": [
      0.038,
      0.096
    ],
    "p_net_le_0": 0.001,
    "n": 9413,
    "days": 109,
    "ci_method": "day-clustered bootstrap"
  },
  "raw_indicator": {
    "n": 98675,
    "wrTP1": 47.5,
    "nSL": 45608,
    "nTO": 6211,
    "expR": 0.068,
    "pf": 1.14,
    "expRnet": -0.042,
    "pfNet": 0.92,
    "mfe_p25": 11.0,
    "mfe_p50": 28.0,
    "mfe_p75": 81.0,
    "winnerMAE_p75": 24.0,
    "winnerMAE_p90": 112.0,
    "loserMFEbeforeSL_p50": 4.0,
    "bars_win_p50": 2.0,
    "bars_loss_p50": 3.0,
    "entryZoneTk_p50": -23.0,
    "revAfterSL_rate": 38.4
  },
  "raw_indicator_ci90": {
    "expR": 0.068,
    "ci90": [
      0.051,
      0.084
    ],
    "p_mean_le_0": 0.0,
    "expRnet": -0.042,
    "ci90net": [
      -0.061,
      -0.023
    ],
    "p_net_le_0": 1.0,
    "n": 95360,
    "days": 110,
    "ci_method": "day-clustered bootstrap"
  },
  "tier_ap_b_only": {
    "n": 46891,
    "wrTP1": 44.9,
    "nSL": 22596,
    "nTO": 3260,
    "expR": 0.06,
    "pf": 1.12,
    "expRnet": -0.059,
    "pfNet": 0.89,
    "mfe_p25": 10.0,
    "mfe_p50": 24.0,
    "mfe_p75": 64.0,
    "winnerMAE_p75": 18.0,
    "winnerMAE_p90": 55.0,
    "loserMFEbeforeSL_p50": 5.0,
    "bars_win_p50": 2.0,
    "bars_loss_p50": 3.0,
    "entryZoneTk_p50": -19.0,
    "revAfterSL_rate": 35.3
  },
  "tier_ap_b_only_ci90": {
    "expR": 0.06,
    "ci90": [
      0.038,
      0.082
    ],
    "p_mean_le_0": 0.0,
    "expRnet": -0.059,
    "ci90net": [
      -0.083,
      -0.036
    ],
    "p_net_le_0": 1.0,
    "n": 45359,
    "days": 110,
    "ci_method": "day-clustered bootstrap"
  },
  "note": "compara el conjunto de reglas condicionales (shadow) contra (a) el indicador crudo (todo RETEST) y (b) RETEST tier A+/B solo. Gate peldano 0->1 de execution-ladder.md: shadow debe batir a raw_indicator en E[R] durante 3 semanas seguidas, n>=60 en el segmento objetivo. bootstrap_er_ci requiere n>=8, si no devuelve null."
}
```

## Modo sombra · candidato NET por semana (no activo)
```json
{
  "2026-W36": {
    "shadow_n": 245,
    "shadow_expR": 0.083,
    "raw_n": 3136,
    "raw_expR": -0.027,
    "shadow_beats_raw": true
  },
  "2026-W37": {
    "shadow_n": 245,
    "shadow_expR": 0.209,
    "raw_n": 5248,
    "raw_expR": 0.07,
    "shadow_beats_raw": true
  },
  "2026-W38": {
    "shadow_n": 323,
    "shadow_expR": 0.18,
    "raw_n": 4807,
    "raw_expR": 0.091,
    "shadow_beats_raw": true
  },
  "2026-W39": {
    "shadow_n": 271,
    "shadow_expR": 0.091,
    "raw_n": 5227,
    "raw_expR": 0.051,
    "shadow_beats_raw": true
  },
  "2026-W40": {
    "shadow_n": 294,
    "shadow_expR": 0.1,
    "raw_n": 5223,
    "raw_expR": 0.016,
    "shadow_beats_raw": true
  },
  "2026-W41": {
    "shadow_n": 352,
    "shadow_expR": 0.16,
    "raw_n": 5084,
    "raw_expR": 0.057,
    "shadow_beats_raw": true
  },
  "2026-W42": {
    "shadow_n": 321,
    "shadow_expR": 0.086,
    "raw_n": 4993,
    "raw_expR": 0.05,
    "shadow_beats_raw": true
  },
  "2026-W43": {
    "shadow_n": 289,
    "shadow_expR": -0.075,
    "raw_n": 4609,
    "raw_expR": -0.005,
    "shadow_beats_raw": false
  },
  "2026-W44": {
    "shadow_n": 1099,
    "shadow_expR": 0.064,
    "raw_n": 10312,
    "raw_expR": 0.027,
    "shadow_beats_raw": true
  },
  "2026-W45": {
    "shadow_n": 848,
    "shadow_expR": 0.178,
    "raw_n": 7899,
    "raw_expR": 0.121,
    "shadow_beats_raw": true
  },
  "2026-W46": {
    "shadow_n": 1070,
    "shadow_expR": 0.149,
    "raw_n": 8345,
    "raw_expR": 0.092,
    "shadow_beats_raw": true
  },
  "2026-W47": {
    "shadow_n": 712,
    "shadow_expR": 0.178,
    "raw_n": 10060,
    "raw_expR": 0.097,
    "shadow_beats_raw": true
  },
  "2026-W48": {
    "shadow_n": 1204,
    "shadow_expR": 0.122,
    "raw_n": 8807,
    "raw_expR": 0.091,
    "shadow_beats_raw": true
  },
  "2026-W49": {
    "shadow_n": 742,
    "shadow_expR": 0.131,
    "raw_n": 4200,
    "raw_expR": 0.11,
    "shadow_beats_raw": true
  },
  "2026-W50": {
    "shadow_n": 564,
    "shadow_expR": 0.017,
    "raw_n": 3635,
    "raw_expR": -0.024,
    "shadow_beats_raw": true
  },
  "2026-W51": {
    "shadow_n": 615,
    "shadow_expR": 0.114,
    "raw_n": 3998,
    "raw_expR": 0.099,
    "shadow_beats_raw": true
  },
  "2026-W52": {
    "shadow_n": 552,
    "shadow_expR": 0.273,
    "raw_n": 3092,
    "raw_expR": 0.187,
    "shadow_beats_raw": true
  }
}
```
