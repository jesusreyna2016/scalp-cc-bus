# Scalp CC · report 2026-11-29T02:15Z
- signals=85386 outcomes=82638 pares_resueltos=85381 pendientes=5 huerfanos=66

## ⚠ ALERTAS (llevar al frente del resumen)
- EXPERIMENTO RECHAZADO (revertir): SL basis en INV (hoy 3 capas; input nuevo o extender sc_sl_retest_basis a INV) 3-capas (sc_slbuf x ATR1m + piso sc_floor_atr5 + techo sc_cap_atr5 / sc_cap_adr)->vela 1 del FVG (basis candle1) (sl-inv-fvg-candle1-2026-11-21).
- GATE: 29m/RETEST/LONG cumple el chequeo numerico agregado (n/PF/WR) pero NO el gate completo todavia -- weeklyStable3=False, slCauseMitigated=False. Es un near-miss a vigilar, no subir de peldano.
- SL: SL en la vela 1 del FVG (inversion) rinde PEOR que el de 3 capas (E[R] neto -0.155 vs 0.032, mediana -1.143, delta neto -0.187 CI90 por dias [-0.293, -0.09], n 1222, stop >= 0.3 ATR 1m). Mantener el actual ahi.
- SL: SL en la mecha de la vela del retest rinde PEOR que el de 3 capas (E[R] neto -0.1 vs -0.037, mediana -1.029, delta neto -0.062 CI90 por dias [-0.079, -0.046], n 47029, stop >= 0.3 ATR 1m). Mantener el actual ahi.
- SL: SL en la mecha del retest + vela previa (1m short) rinde PEOR que el de 3 capas (E[R] neto -0.156 vs -0.067, mediana -1.056, delta neto -0.089 CI90 por dias [-0.111, -0.068], n 12687, stop >= 0.3 ATR 1m). Mantener el actual ahi.
- SESSION ANALYST: senales scalp con veredicto SA=AVOID rinden MEJOR de forma no-random (E[R] 0.077 CI90 [0.015, 0.156], n 5780). Contrario a la hipotesis original de agent-instructions.md.
- SESSION ANALYST: senales scalp con veredicto SA=WAIT rinden MEJOR de forma no-random (E[R] 0.078 CI90 [0.055, 0.101], n 41661). Consistente con la hipotesis original de agent-instructions.md.
- METODO: tus predicciones de direccion aciertan 33.3% (peor que un volado, n=6, MAE=0.241). Se mas conservador con 'cambio del mes' y marcar experimental mas tiempo antes de subir confianza.

- E[R] global: {"expR": 0.065, "ci90": [0.046, 0.082], "p_mean_le_0": 0.0, "expRnet": -0.054, "ci90net": [-0.075, -0.033], "p_net_le_0": 1.0, "n": 82572, "days": 82, "ci_method": "day-clustered bootstrap"}
- gate ejecucion: {"readyForLive": true, "segment": "29m/RETEST/LONG", "weeklyStable3": false, "weeklyDetail": [{"week": "2026-W45", "wrTP1": 51.8, "pfNet": 1.91, "ok": true}, {"week": "2026-W46", "wrTP1": 53.7, "pfNet": 1.77, "ok": true}, {"week": "2026-W47", "wrTP1": 47.1, "pfNet": 1.05, "ok": false}], "slCauseMitigated": false, "fullyReady": false, "costTicks": {"default": 2.0}, "note": "Todo NETO de costes (COST_TICKS). readyForLive: n>=100 & E[R] neto>0 & PF neto>=1.3 & WR>=50 en un segmento tf/kind/side (solo agregado historico). fullyReady exige ademas weeklyStable3 (3 semanas CERRADAS seguidas con WR>=50 & PF neto>=1.3 en ese mismo segmento) y slCauseMitigated (experimento con verdict=confirmed dirigido a ese segmento). Solo fullyReady=true es luz verde real para subir de peldano; readyForLive=true con fullyReady=false es un near-miss a vigilar."}
- RETEST stops: sin outcomes del build con SL vela 1 todavia

## Plan Agent · señales OR / IB
- n=6014 · excluidas por stop/TP del lado equivocado: {'IB': 742, 'OR': 342} · R del indicador (TP/SL fijos); neto = menos COST_TICKS. Misma señal en varios tf o simbolos cuenta una vez por grafico.
| seg | n | dias | win% | E[R] | E[R] neto | lb |
|---|--|--|--|--|--|--|
| IB | 4561 | 36 | 33.7 | 0.257 | 0.07 | 0.007 |
| OR | 1453 | 35 | 44.1 | 0.103 | 0.091 | -0.008 |
| IB|NY | 2411 | 35 | 26.4 | 0.159 | -0.007 | -0.084 |
| IB|Globex | 2150 | 36 | 41.8 | 0.366 | 0.156 | 0.051 |
| OR|Asia | 468 | 34 | 48.3 | 0.207 | 0.194 | 0.047 |
| OR|NY | 439 | 33 | 40.8 | 0.019 | 0.014 | -0.156 |
| OR|Globex | 412 | 35 | 46.4 | 0.159 | 0.148 | -0.001 |
| OR|None | 134 | 5 | 33.6 | -0.16 | -0.191 | -0.455 |
| IB|A | 4125 | 36 | 34.5 | 0.239 | 0.066 | 0.007 |
| OR|A | 883 | 35 | 43.3 | 0.082 | 0.072 | -0.017 |
| OR|A+ | 570 | 32 | 45.4 | 0.136 | 0.12 | -0.026 |
| IB|A+ | 436 | 34 | 25.2 | 0.424 | 0.111 | -0.129 |
| IB|fade=- | 4561 | 36 | 33.7 | 0.257 | 0.07 | 0.007 |
| OR|fade=0 | 1453 | 35 | 44.1 | 0.103 | 0.091 | -0.008 |
| IB|bias=neutral | 4561 | 36 | 33.7 | 0.257 | 0.07 | 0.007 |
| OR|bias=si | 1453 | 35 | 44.1 | 0.103 | 0.091 | -0.008 |
| IB|chop=- | 4561 | 36 | 33.7 | 0.257 | 0.07 | 0.007 |
| OR|chop=0 | 1392 | 35 | 43.6 | 0.09 | 0.079 | -0.02 |
| OR|chop=1 | 61 | 22 | 55.7 | 0.393 | 0.376 | 0.179 |
| IB|5m | 1289 | 35 | 38.6 | 0.284 | 0.196 | 0.12 |
| IB|1m | 1234 | 29 | 25.5 | 0.128 | -0.147 | -0.221 |
| IB|2m | 859 | 29 | 29.7 | 0.277 | 0.036 | -0.058 |
| IB|3m | 646 | 29 | 31.7 | 0.181 | -0.065 | -0.142 |
| IB|15m | 529 | 36 | 49.1 | 0.552 | 0.491 | 0.374 |
| OR|5m | 436 | 35 | 43.8 | 0.095 | 0.088 | 0.003 |
| OR|15m | 303 | 35 | 44.2 | 0.106 | 0.099 | 0.003 |
| OR|1m | 280 | 27 | 42.5 | 0.062 | 0.046 | -0.103 |
| OR|2m | 232 | 28 | 47.8 | 0.196 | 0.179 | 0.032 |
| OR|3m | 200 | 27 | 42.0 | 0.05 | 0.034 | -0.1 |
| IB|ES | 1981 | 29 | 29.6 | 0.127 | -0.25 | -0.357 |
| IB|NQ | 1435 | 29 | 30.9 | 0.329 | 0.268 | 0.151 |
| IB|ETHUSDT | 575 | 34 | 41.6 | 0.331 | 0.31 | 0.161 |
| IB|BTCUSDT | 570 | 35 | 46.5 | 0.451 | 0.444 | 0.318 |
| OR|ES | 530 | 27 | 45.3 | 0.132 | 0.104 | -0.046 |
| OR|NQ | 499 | 29 | 40.7 | 0.017 | 0.014 | -0.157 |
| OR|ETHUSDT | 245 | 35 | 43.7 | 0.092 | 0.09 | -0.067 |
| OR|BTCUSDT | 179 | 33 | 50.8 | 0.271 | 0.27 | 0.133 |

Walk-forward (corte 2026-11-15): IB|NY|A|fade=- in 0.053 (n1313) -> out -0.061 (n882); IB|Globex|A|fade=- in 0.102 (n1307) -> out 0.196 (n623); IB|Globex|A+|fade=- in 0.452 (n169) -> out 0.081 (n51); OR|NY|A|fade=0 in 0.106 (n153) -> out 0.134 (n112); OR|Asia|A|fade=0 in -0.312 (n150) -> out 0.452 (n137); OR|Globex|A|fade=0 in -0.111 (n150) -> out 0.259 (n136); IB|NY|A+|fade=- in 0.237 (n144) -> out -0.918 (n72); OR|NY|A+|fade=0 in -0.407 (n96) -> out 0.181 (n78); OR|Asia|A+|fade=0 in 0.044 (n96) -> out 0.84 (n85); OR|None|A+|fade=0 in -0.275 (n89) -> out None (n0); OR|Globex|A+|fade=0 in -0.039 (n77) -> out 0.927 (n49); OR|None|A|fade=0 in -0.025 (n45) -> out None (n0)

## Integridad de sigId (colisiones, posible causa de alertas MUESTRA)
```json
{
  "signals": {
    "total_sigIds": 73869,
    "collided_sigIds": 10196,
    "collided_pct": 13.8,
    "delta_days_histogram": {
      "14": 1815,
      "7": 1605,
      "21": 1050,
      "28": 830,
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
    "total_sigIds": 71823,
    "collided_sigIds": 9616,
    "collided_pct": 13.39,
    "delta_days_histogram": {
      "14": 1756,
      "7": 1496,
      "21": 1003,
      "28": 785,
      "42": 648,
      "35": 606,
      "49": 573,
      "56": 466,
      "63": 379,
      "70": 302
    },
    "conflicting_result_n": 5777,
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
| 15m/INV/LONG | 12 | 75.0 | 0.298 | 0.264 | 2.19 | 2.01 | 3 | 82.0 | 204.0 | 33.3 |
| 15m/INV/SHORT | 8 | 62.5 | 0.348 | 0.314 | 1.93 | 1.8 | 3 | 134.5 | 2683.0 | 33.3 |
| 15m/RETEST/LONG | 1696 | 51.6 | 0.132 | 0.087 | 1.29 | 1.18 | 749 | 131.0 | 308.0 | 59.1 |
| 15m/RETEST/SHORT | 1439 | 52.7 | 0.198 | 0.155 | 1.45 | 1.33 | 613 | 171.5 | 298.0 | 65.4 |
| 1m/INV/LONG | 632 | 44.9 | 0.113 | -0.026 | 1.25 | 0.95 | 270 | 16.0 | 11.0 | 15.2 |
| 1m/INV/SHORT | 518 | 48.1 | 0.153 | 0.048 | 1.38 | 1.1 | 197 | 23.5 | 14.0 | 18.8 |
| 1m/RETEST/LONG | 22586 | 44.3 | 0.027 | -0.133 | 1.05 | 0.77 | 10856 | 16.0 | 11.0 | 28.6 |
| 1m/RETEST/SHORT | 18791 | 45.0 | 0.056 | -0.065 | 1.11 | 0.88 | 8769 | 21.0 | 14.0 | 28.9 |
| 29m/INV/LONG | 9 | 66.7 | 0.265 | 0.258 | 2.06 | 2.02 | 2 | 1251.0 | 3980.75 | 0.0 |
| 29m/INV/SHORT | 6 | 83.3 | 0.462 | 0.45 | 3.77 | 3.7 | 1 | 458.5 | 287.0 | 0.0 |
| 29m/RETEST/LONG | 733 | 52.8 | 0.276 | 0.237 | 1.64 | 1.53 | 294 | 164.0 | 298.0 | 60.2 |
| 29m/RETEST/SHORT | 757 | 49.7 | 0.161 | 0.118 | 1.35 | 1.24 | 330 | 188.0 | 404.5 | 73.6 |
| 2m/INV/LONG | 231 | 51.1 | 0.012 | -0.085 | 1.03 | 0.82 | 96 | 19.0 | 15.5 | 14.6 |
| 2m/INV/SHORT | 184 | 52.7 | 0.188 | 0.106 | 1.5 | 1.26 | 67 | 32.0 | 22.0 | 31.3 |
| 2m/RETEST/LONG | 9893 | 46.9 | 0.033 | -0.107 | 1.07 | 0.81 | 4698 | 20.0 | 13.0 | 38.3 |
| 2m/RETEST/SHORT | 8176 | 47.4 | 0.045 | -0.061 | 1.09 | 0.89 | 3851 | 27.0 | 17.0 | 39.3 |
| 3m/INV/LONG | 54 | 55.6 | -0.062 | -0.12 | 0.84 | 0.7 | 20 | 23.0 | 21.5 | 70.0 |
| 3m/INV/SHORT | 38 | 78.9 | 0.226 | 0.184 | 2.19 | 1.94 | 7 | 37.0 | 30.25 | 14.3 |
| 3m/RETEST/LONG | 4827 | 52.2 | 0.089 | -0.016 | 1.2 | 0.97 | 2143 | 26.0 | 18.0 | 50.0 |
| 3m/RETEST/SHORT | 4267 | 53.2 | 0.117 | 0.012 | 1.26 | 1.02 | 1843 | 27.0 | 21.0 | 53.6 |
| 5m/INV/LONG | 80 | 67.5 | 0.132 | 0.075 | 1.48 | 1.26 | 21 | 43.0 | 40.5 | 57.1 |
| 5m/INV/SHORT | 60 | 50.0 | 0.005 | -0.038 | 1.01 | 0.92 | 26 | 55.0 | 68.75 | 38.5 |
| 5m/RETEST/LONG | 5759 | 51.4 | 0.105 | 0.041 | 1.23 | 1.08 | 2546 | 76.0 | 134.0 | 51.5 |
| 5m/RETEST/SHORT | 4625 | 51.6 | 0.128 | 0.072 | 1.29 | 1.15 | 1979 | 82.0 | 115.0 | 49.9 |

## Por tier
| seg | n | WR TP1 | E[R] bruto | E[R] neto | PF | PF neto | SL | MFE p50 | winMAE p75 | rev% |
|---|--|--|--|--|--|--|--|--|--|--|
| A+ | 5385 | 23.7 | 0.046 | -0.092 | 1.07 | 0.88 | 3473 | 31.0 | 15.0 | 20.2 |
| B | 36599 | 47.7 | 0.053 | -0.071 | 1.11 | 0.87 | 16725 | 21.0 | 15.0 | 37.4 |
| C | 43397 | 50.0 | 0.077 | -0.035 | 1.17 | 0.93 | 19186 | 27.0 | 23.0 | 40.4 |

## Por killzone
| seg | n | WR TP1 | E[R] bruto | E[R] neto | PF | PF neto | SL | MFE p50 | winMAE p75 | rev% |
|---|--|--|--|--|--|--|--|--|--|--|
| Asia | 30465 | 49.7 | 0.084 | -0.071 | 1.18 | 0.87 | 13673 | 18.0 | 14.0 | 38.6 |
| London | 12347 | 47.1 | 0.043 | -0.081 | 1.09 | 0.86 | 5935 | 23.0 | 17.0 | 38.9 |
| NY | 15784 | 45.7 | 0.076 | -0.007 | 1.15 | 0.99 | 7432 | 36.0 | 27.0 | 40.9 |
| Sin KZ | 26785 | 45.8 | 0.046 | -0.049 | 1.1 | 0.91 | 12344 | 27.0 | 20.0 | 33.1 |

## Por nearEdge
| seg | n | WR TP1 | E[R] bruto | E[R] neto | PF | PF neto | SL | MFE p50 | winMAE p75 | rev% |
|---|--|--|--|--|--|--|--|--|--|--|
| edge=-1 | 26415 | 46.2 | 0.07 | -0.029 | 1.15 | 0.95 | 12278 | 30.0 | 24.0 | 37.5 |
| edge=0 | 29914 | 49.4 | 0.064 | -0.068 | 1.14 | 0.87 | 13518 | 21.0 | 16.0 | 38.5 |
| edge=1 | 29052 | 46.2 | 0.06 | -0.062 | 1.12 | 0.89 | 13588 | 23.0 | 19.0 | 36.1 |

## Por aligned
| seg | n | WR TP1 | E[R] bruto | E[R] neto | PF | PF neto | SL | MFE p50 | winMAE p75 | rev% |
|---|--|--|--|--|--|--|--|--|--|--|
| aligned=0 | 9763 | 53.6 | 0.129 | 0.039 | 1.29 | 1.08 | 4310 | 45.0 | 75.0 | 62.9 |
| aligned=1 | 75618 | 46.5 | 0.056 | -0.066 | 1.12 | 0.88 | 35074 | 23.0 | 17.0 | 34.2 |

## Por kind/side x nearEdge
| seg | n | WR TP1 | E[R] bruto | E[R] neto | PF | PF neto | SL | MFE p50 | winMAE p75 | rev% |
|---|--|--|--|--|--|--|--|--|--|--|
| INV/LONG|edge=-1 | 61 | 50.8 | -0.038 | -0.116 | 0.92 | 0.77 | 28 | 27.0 | 67.5 | 32.1 |
| INV/LONG|edge=0 | 364 | 58.2 | 0.162 | 0.044 | 1.45 | 1.11 | 125 | 22.0 | 14.0 | 31.2 |
| INV/LONG|edge=1 | 593 | 43.5 | 0.051 | -0.068 | 1.11 | 0.87 | 259 | 18.0 | 13.0 | 13.1 |
| INV/SHORT|edge=-1 | 488 | 48.2 | 0.172 | 0.083 | 1.43 | 1.19 | 186 | 28.0 | 15.5 | 20.4 |
| INV/SHORT|edge=0 | 280 | 52.1 | 0.105 | 0.005 | 1.26 | 1.01 | 104 | 22.0 | 22.75 | 28.8 |
| INV/SHORT|edge=1 | 46 | 76.1 | 0.317 | 0.26 | 2.33 | 1.99 | 11 | 48.5 | 82.0 | 18.2 |
| RETEST/LONG|edge=-1 | 7416 | 51.6 | 0.114 | 0.012 | 1.24 | 1.02 | 3374 | 38.0 | 54.0 | 56.7 |
| RETEST/LONG|edge=0 | 16381 | 48.9 | 0.044 | -0.105 | 1.09 | 0.81 | 7537 | 19.0 | 15.0 | 38.3 |
| RETEST/LONG|edge=1 | 21697 | 44.0 | 0.038 | -0.091 | 1.08 | 0.84 | 10375 | 21.0 | 15.0 | 29.9 |
| RETEST/SHORT|edge=-1 | 18450 | 44.0 | 0.05 | -0.048 | 1.1 | 0.91 | 8690 | 28.0 | 19.0 | 30.4 |
| RETEST/SHORT|edge=0 | 12889 | 49.8 | 0.086 | -0.027 | 1.18 | 0.95 | 5752 | 25.0 | 17.0 | 39.2 |
| RETEST/SHORT|edge=1 | 6716 | 53.4 | 0.129 | 0.029 | 1.29 | 1.06 | 2943 | 37.0 | 45.0 | 60.1 |

## Por kind/side x tier
| seg | n | WR TP1 | E[R] bruto | E[R] neto | PF | PF neto | SL | MFE p50 | winMAE p75 | rev% |
|---|--|--|--|--|--|--|--|--|--|--|
| INV/LONG|tier=B | 359 | 40.7 | 0.026 | -0.099 | 1.05 | 0.82 | 170 | 18.0 | 13.0 | 10.6 |
| INV/LONG|tier=C | 659 | 53.9 | 0.118 | 0.007 | 1.31 | 1.02 | 242 | 20.0 | 16.0 | 26.4 |
| INV/SHORT|tier=B | 277 | 49.8 | 0.167 | 0.07 | 1.43 | 1.16 | 104 | 26.0 | 12.75 | 13.5 |
| INV/SHORT|tier=C | 537 | 51.8 | 0.153 | 0.065 | 1.39 | 1.15 | 197 | 27.0 | 27.0 | 28.4 |
| RETEST/LONG|tier=A+ | 3043 | 23.4 | 0.043 | -0.115 | 1.06 | 0.85 | 1990 | 25.0 | 12.0 | 17.6 |
| RETEST/LONG|tier=B | 19610 | 47.8 | 0.051 | -0.086 | 1.11 | 0.84 | 9006 | 19.0 | 14.0 | 38.6 |
| RETEST/LONG|tier=C | 22841 | 49.5 | 0.055 | -0.068 | 1.12 | 0.87 | 10290 | 25.0 | 22.0 | 39.6 |
| RETEST/SHORT|tier=A+ | 2342 | 24.1 | 0.049 | -0.061 | 1.07 | 0.92 | 1483 | 42.0 | 19.0 | 23.7 |
| RETEST/SHORT|tier=B | 16353 | 47.7 | 0.054 | -0.055 | 1.11 | 0.89 | 7445 | 24.0 | 17.0 | 37.0 |
| RETEST/SHORT|tier=C | 19360 | 50.4 | 0.099 | 0.001 | 1.22 | 1.0 | 8457 | 30.0 | 25.0 | 42.1 |

## Por kind/side x aligned
| seg | n | WR TP1 | E[R] bruto | E[R] neto | PF | PF neto | SL | MFE p50 | winMAE p75 | rev% |
|---|--|--|--|--|--|--|--|--|--|--|
| INV/LONG|aligned=0 | 32 | 65.6 | 0.131 | 0.086 | 1.42 | 1.26 | 10 | 38.5 | 135.0 | 60.0 |
| INV/LONG|aligned=1 | 986 | 48.7 | 0.084 | -0.035 | 1.2 | 0.93 | 402 | 19.0 | 14.0 | 18.9 |
| INV/SHORT|aligned=0 | 27 | 74.1 | 0.146 | 0.109 | 1.56 | 1.4 | 7 | 53.0 | 110.0 | 28.6 |
| INV/SHORT|aligned=1 | 787 | 50.3 | 0.158 | 0.065 | 1.4 | 1.15 | 294 | 26.0 | 19.25 | 23.1 |
| RETEST/LONG|aligned=0 | 4735 | 52.5 | 0.122 | 0.038 | 1.26 | 1.08 | 2145 | 51.0 | 90.0 | 62.7 |
| RETEST/LONG|aligned=1 | 40759 | 46.4 | 0.045 | -0.093 | 1.09 | 0.83 | 19141 | 20.0 | 15.0 | 34.2 |
| RETEST/SHORT|aligned=0 | 4969 | 54.5 | 0.135 | 0.039 | 1.31 | 1.08 | 2148 | 40.0 | 62.0 | 63.3 |
| RETEST/SHORT|aligned=1 | 33086 | 46.6 | 0.067 | -0.037 | 1.14 | 0.93 | 15237 | 26.0 | 18.0 | 34.8 |

## Autopsia de SL
n_losses=39384  causas: RR-bajo×15441, stop-en-el-minimo×14718, contra-estructura×14444, killzone-Asia-largo×7672, estirado×6840, chop×5896, sin-nivel-detras×5739, SL-muy-pegado×4742, contra-sesgo×4310, sin-causa-clara×3903
- INV/LONG (n=412): killzone-Asia-largo×194, RR-bajo×167, contra-estructura×136, estirado×86, stop-en-el-minimo×82, sin-nivel-detras×51, SL-muy-pegado×48, chop×46, sin-causa-clara×29, contra-sesgo×10
- INV/SHORT (n=301): RR-bajo×133, contra-estructura×88, stop-en-el-minimo×70, estirado×54, sin-causa-clara×50, SL-muy-pegado×41, chop×40, sin-nivel-detras×31, contra-sesgo×7
- RETEST/LONG (n=21286): RR-bajo×8367, contra-estructura×8063, stop-en-el-minimo×7899, killzone-Asia-largo×7478, estirado×3738, sin-nivel-detras×3234, chop×3109, SL-muy-pegado×2431, contra-sesgo×2145, sin-causa-clara×1706
- RETEST/SHORT (n=17385): RR-bajo×6774, stop-en-el-minimo×6667, contra-estructura×6157, estirado×2962, chop×2701, sin-nivel-detras×2423, SL-muy-pegado×2222, contra-sesgo×2148, sin-causa-clara×2118

## Autopsia de SL · semana 2026-W48 (para revision semanal)
n_losses=3943  causas: stop-en-el-minimo×1638, contra-estructura×1552, RR-bajo×1542, killzone-Asia-largo×867, contra-sesgo×769, estirado×722, chop×612, SL-muy-pegado×436, sin-nivel-detras×385, sin-causa-clara×349
ejemplos por causa: {"stop-en-el-minimo": ["NQ-2-22142-S", "ES-2-22143-S", "NQ-2-22145-S", "CL-1-23472-L", "ES-2-22205-S"], "contra-estructura": ["GC-1-23618-S", "GC-1-23776-S", "CL-1-24469-L", "CL-1-24573-L", "CL-1-24792-L"], "RR-bajo": ["NQ-2-22142-S", "ES-2-22143-S", "NQ-2-22145-S", "GC-1-23618-S", "CL-1-23472-L"]}

## Autopsia de SL · tendencia semanal de causas (% de las perdidas de esa semana)
```json
{
  "2026-W41": {
    "n_losses": 2378,
    "causes_pct": {
      "RR-bajo": 36.0,
      "contra-estructura": 34.3,
      "stop-en-el-minimo": 31.4,
      "killzone-Asia-largo": 27.5,
      "sin-nivel-detras": 21.7,
      "estirado": 15.4,
      "chop": 14.3,
      "SL-muy-pegado": 13.0,
      "sin-causa-clara": 10.1
    }
  },
  "2026-W42": {
    "n_losses": 2434,
    "causes_pct": {
      "RR-bajo": 36.6,
      "contra-estructura": 34.5,
      "stop-en-el-minimo": 33.4,
      "killzone-Asia-largo": 27.8,
      "estirado": 17.3,
      "chop": 15.7,
      "sin-nivel-detras": 15.4,
      "SL-muy-pegado": 13.6,
      "sin-causa-clara": 9.9
    }
  },
  "2026-W43": {
    "n_losses": 2319,
    "causes_pct": {
      "RR-bajo": 34.8,
      "contra-estructura": 33.4,
      "stop-en-el-minimo": 29.1,
      "killzone-Asia-largo": 24.4,
      "sin-nivel-detras": 18.9,
      "estirado": 16.9,
      "chop": 15.6,
      "SL-muy-pegado": 13.4,
      "sin-causa-clara": 11.6
    }
  },
  "2026-W44": {
    "n_losses": 4964,
    "causes_pct": {
      "RR-bajo": 45.9,
      "stop-en-el-minimo": 42.2,
      "contra-estructura": 41.7,
      "contra-sesgo": 26.0,
      "estirado": 18.2,
      "killzone-Asia-largo": 15.9,
      "chop": 12.8,
      "SL-muy-pegado": 11.1,
      "sin-nivel-detras": 8.5,
      "sin-causa-clara": 8.3
    }
  },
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
    "n_losses": 3943,
    "causes_pct": {
      "stop-en-el-minimo": 41.5,
      "contra-estructura": 39.4,
      "RR-bajo": 39.1,
      "killzone-Asia-largo": 22.0,
      "contra-sesgo": 19.5,
      "estirado": 18.3,
      "chop": 15.5,
      "SL-muy-pegado": 11.1,
      "sin-nivel-detras": 9.8,
      "sin-causa-clara": 8.9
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
    "n": 82559,
    "naive_expR": 0.065,
    "managed_expR": 0.113,
    "delta": 0.048,
    "avgEntryBetterTk_p50": 2.8,
    "fill_t3plus_pct": 43.4,
    "fill_full_pct": 30.7,
    "m1_rate": 37.4,
    "m2_rate": 22.6,
    "m3_rate": 11.8,
    "beAfterM1_rate": 18.7
  },
  "by_tf_kind_side": {
    "15m/INV/LONG": {
      "n": 12,
      "naive_expR": 0.298,
      "managed_expR": 0.21,
      "delta": -0.088,
      "avgEntryBetterTk_p50": 26.1,
      "fill_t3plus_pct": 41.7,
      "fill_full_pct": 33.3,
      "m1_rate": 41.7,
      "m2_rate": 33.3,
      "m3_rate": 8.3,
      "beAfterM1_rate": 8.3
    },
    "15m/INV/SHORT": {
      "n": 8,
      "naive_expR": 0.348,
      "managed_expR": 0.188,
      "delta": -0.16,
      "avgEntryBetterTk_p50": 2.4,
      "fill_t3plus_pct": 12.5,
      "fill_full_pct": 12.5,
      "m1_rate": 50.0,
      "m2_rate": 37.5,
      "m3_rate": 0.0,
      "beAfterM1_rate": 25.0
    },
    "15m/RETEST/LONG": {
      "n": 1635,
      "naive_expR": 0.132,
      "managed_expR": -0.1,
      "delta": -0.232,
      "avgEntryBetterTk_p50": 0.0,
      "fill_t3plus_pct": 28.8,
      "fill_full_pct": 20.9,
      "m1_rate": 32.8,
      "m2_rate": 18.2,
      "m3_rate": 9.6,
      "beAfterM1_rate": 17.7
    },
    "15m/RETEST/SHORT": {
      "n": 1386,
      "naive_expR": 0.198,
      "managed_expR": 0.049,
      "delta": -0.149,
      "avgEntryBetterTk_p50": 0.0,
      "fill_t3plus_pct": 26.0,
      "fill_full_pct": 16.5,
      "m1_rate": 38.5,
      "m2_rate": 21.7,
      "m3_rate": 12.8,
      "beAfterM1_rate": 21.0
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
    "29m/INV/LONG": {
      "n": 8,
      "naive_expR": 0.265,
      "managed_expR": 0.37,
      "delta": 0.105,
      "avgEntryBetterTk_p50": 0.0,
      "fill_t3plus_pct": 12.5,
      "fill_full_pct": 12.5,
      "m1_rate": 50.0,
      "m2_rate": 25.0,
      "m3_rate": 12.5,
      "beAfterM1_rate": 25.0
    },
    "29m/INV/SHORT": {
      "n": 6,
      "naive_expR": 0.462,
      "managed_expR": 0.447,
      "delta": -0.015,
      "avgEntryBetterTk_p50": 0.0,
      "fill_t3plus_pct": 0.0,
      "fill_full_pct": 0.0,
      "m1_rate": 50.0,
      "m2_rate": 16.7,
      "m3_rate": 16.7,
      "beAfterM1_rate": 33.3
    },
    "29m/RETEST/LONG": {
      "n": 685,
      "naive_expR": 0.276,
      "managed_expR": -0.02,
      "delta": -0.296,
      "avgEntryBetterTk_p50": 8.4,
      "fill_t3plus_pct": 34.9,
      "fill_full_pct": 24.8,
      "m1_rate": 36.6,
      "m2_rate": 23.8,
      "m3_rate": 14.6,
      "beAfterM1_rate": 15.9
    },
    "29m/RETEST/SHORT": {
      "n": 711,
      "naive_expR": 0.161,
      "managed_expR": -0.062,
      "delta": -0.222,
      "avgEntryBetterTk_p50": 0.0,
      "fill_t3plus_pct": 24.1,
      "fill_full_pct": 13.5,
      "m1_rate": 36.4,
      "m2_rate": 20.8,
      "m3_rate": 12.5,
      "beAfterM1_rate": 18.6
    },
    "2m/INV/LONG": {
      "n": 226,
      "naive_expR": 0.012,
      "managed_expR": 0.102,
      "delta": 0.09,
      "avgEntryBetterTk_p50": 4.35,
      "fill_t3plus_pct": 55.8,
      "fill_full_pct": 40.3,
      "m1_rate": 28.8,
      "m2_rate": 17.7,
      "m3_rate": 7.1,
      "beAfterM1_rate": 12.4
    },
    "2m/INV/SHORT": {
      "n": 179,
      "naive_expR": 0.188,
      "managed_expR": 0.329,
      "delta": 0.141,
      "avgEntryBetterTk_p50": 4.2,
      "fill_t3plus_pct": 48.6,
      "fill_full_pct": 38.0,
      "m1_rate": 39.1,
      "m2_rate": 26.8,
      "m3_rate": 15.6,
      "beAfterM1_rate": 14.5
    },
    "2m/RETEST/LONG": {
      "n": 9598,
      "naive_expR": 0.033,
      "managed_expR": 0.086,
      "delta": 0.053,
      "avgEntryBetterTk_p50": 2.8,
      "fill_t3plus_pct": 45.1,
      "fill_full_pct": 32.0,
      "m1_rate": 36.0,
      "m2_rate": 21.6,
      "m3_rate": 11.4,
      "beAfterM1_rate": 18.7
    },
    "2m/RETEST/SHORT": {
      "n": 7937,
      "naive_expR": 0.045,
      "managed_expR": 0.136,
      "delta": 0.091,
      "avgEntryBetterTk_p50": 3.5,
      "fill_t3plus_pct": 44.1,
      "fill_full_pct": 31.0,
      "m1_rate": 38.0,
      "m2_rate": 23.4,
      "m3_rate": 12.2,
      "beAfterM1_rate": 19.6
    },
    "3m/INV/LONG": {
      "n": 53,
      "naive_expR": -0.062,
      "managed_expR": -0.024,
      "delta": 0.038,
      "avgEntryBetterTk_p50": 8.1,
      "fill_t3plus_pct": 50.9,
      "fill_full_pct": 37.7,
      "m1_rate": 18.9,
      "m2_rate": 5.7,
      "m3_rate": 3.8,
      "beAfterM1_rate": 11.3
    },
    "3m/INV/SHORT": {
      "n": 37,
      "naive_expR": 0.226,
      "managed_expR": 0.335,
      "delta": 0.109,
      "avgEntryBetterTk_p50": 8.2,
      "fill_t3plus_pct": 37.8,
      "fill_full_pct": 27.0,
      "m1_rate": 18.9,
      "m2_rate": 10.8,
      "m3_rate": 8.1,
      "beAfterM1_rate": 8.1
    },
    "3m/RETEST/LONG": {
      "n": 4713,
      "naive_expR": 0.089,
      "managed_expR": 0.04,
      "delta": -0.049,
      "avgEntryBetterTk_p50": 2.8,
      "fill_t3plus_pct": 39.9,
      "fill_full_pct": 27.8,
      "m1_rate": 36.2,
      "m2_rate": 19.5,
      "m3_rate": 8.6,
      "beAfterM1_rate": 20.2
    },
    "3m/RETEST/SHORT": {
      "n": 4162,
      "naive_expR": 0.117,
      "managed_expR": 0.076,
      "delta": -0.041,
      "avgEntryBetterTk_p50": 2.5,
      "fill_t3plus_pct": 37.6,
      "fill_full_pct": 25.9,
      "m1_rate": 38.1,
      "m2_rate": 20.6,
      "m3_rate": 9.9,
      "beAfterM1_rate": 21.5
    },
    "5m/INV/LONG": {
      "n": 76,
      "naive_expR": 0.132,
      "managed_expR": 0.13,
      "delta": -0.002,
      "avgEntryBetterTk_p50": 1.9,
      "fill_t3plus_pct": 36.8,
      "fill_full_pct": 30.3,
      "m1_rate": 19.7,
      "m2_rate": 6.6,
      "m3_rate": 2.6,
      "beAfterM1_rate": 14.5
    },
    "5m/INV/SHORT": {
      "n": 58,
      "naive_expR": 0.005,
      "managed_expR": 0.096,
      "delta": 0.091,
      "avgEntryBetterTk_p50": 8.4,
      "fill_t3plus_pct": 56.9,
      "fill_full_pct": 43.1,
      "m1_rate": 25.9,
      "m2_rate": 17.2,
      "m3_rate": 12.1,
      "beAfterM1_rate": 12.1
    },
    "5m/RETEST/LONG": {
      "n": 5587,
      "naive_expR": 0.105,
      "managed_expR": 0.059,
      "delta": -0.047,
      "avgEntryBetterTk_p50": 0.7,
      "fill_t3plus_pct": 33.5,
      "fill_full_pct": 23.5,
      "m1_rate": 36.7,
      "m2_rate": 21.4,
      "m3_rate": 10.5,
      "beAfterM1_rate": 20.2
    },
    "5m/RETEST/SHORT": {
      "n": 4445,
      "naive_expR": 0.128,
      "managed_expR": 0.105,
      "delta": -0.023,
      "avgEntryBetterTk_p50": 0.0,
      "fill_t3plus_pct": 31.9,
      "fill_full_pct": 21.6,
      "m1_rate": 37.1,
      "m2_rate": 22.0,
      "m3_rate": 11.0,
      "beAfterM1_rate": 20.0
    }
  }
}
```

## SL de 3 capas vs SL = vela 1 del FVG (medicion paralela, mismos TP)
```json
{
  "overall": {
    "n": 70411,
    "layer_expR": 0.063,
    "orig_expR": 0.254,
    "delta_orig_minus_layer": 0.191,
    "delta_ci90": [
      0.144,
      0.254
    ],
    "delta_beats_zero": true,
    "delta_below_zero": false,
    "layer_expRnet": -0.038,
    "orig_expRnet": -0.006,
    "orig_medianRnet": -1.057,
    "delta_net": 0.032,
    "delta_net_ci90_days": [
      -0.023,
      0.1
    ],
    "delta_net_beats_zero": false,
    "delta_net_below_zero": false,
    "layer_wrTP1": 48.9,
    "orig_wrTP1": 36.0,
    "slTk_p50": 26.0,
    "slOrigTk_p50": 13.0,
    "orig_wider_pct": 5.8,
    "orig_saved_from_SL": 241,
    "orig_caused_SL": 9281
  },
  "note": "overall/by_tf_kind_side = solo build retestBar (legacy excluido)",
  "invalid_geometry": 5391,
  "invalid_by_seg": {
    "2m/RETEST/LONG": 612,
    "1m/RETEST/SHORT": 1114,
    "2m/RETEST/SHORT": 362,
    "1m/RETEST/LONG": 2186,
    "1m/INV/SHORT": 69,
    "5m/RETEST/LONG": 202,
    "1m/INV/LONG": 105,
    "2m/INV/LONG": 24,
    "5m/INV/LONG": 4,
    "2m/INV/SHORT": 10,
    "5m/RETEST/SHORT": 125,
    "5m/INV/SHORT": 4,
    "3m/RETEST/LONG": 288,
    "3m/RETEST/SHORT": 215,
    "15m/RETEST/LONG": 23,
    "29m/RETEST/SHORT": 10,
    "15m/RETEST/SHORT": 26,
    "29m/RETEST/LONG": 7,
    "3m/INV/LONG": 4,
    "3m/INV/SHORT": 1
  },
  "by_basis": {
    "candle1": {
      "n": 1532,
      "layer_expR": 0.124,
      "orig_expR": 1.545,
      "delta_orig_minus_layer": 1.421,
      "delta_ci90": [
        0.03,
        3.996
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": 0.032,
      "orig_expRnet": 1.163,
      "orig_medianRnet": -1.182,
      "delta_net": 1.132,
      "delta_net_ci90_days": [
        -0.24,
        3.549
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 52.7,
      "orig_wrTP1": 28.7,
      "slTk_p50": 27.0,
      "slOrigTk_p50": 7.0,
      "orig_wider_pct": 3.7,
      "orig_saved_from_SL": 3,
      "orig_caused_SL": 371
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
      "n": 53769,
      "layer_expR": 0.065,
      "orig_expR": 0.265,
      "delta_orig_minus_layer": 0.2,
      "delta_ci90": [
        0.165,
        0.241
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": -0.034,
      "orig_expRnet": 0.013,
      "orig_medianRnet": -1.047,
      "delta_net": 0.047,
      "delta_net_ci90_days": [
        -0.001,
        0.096
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 49.6,
      "orig_wrTP1": 37.1,
      "slTk_p50": 28.0,
      "slOrigTk_p50": 14.0,
      "orig_wider_pct": 6.9,
      "orig_saved_from_SL": 228,
      "orig_caused_SL": 6940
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
    "15m/INV/LONG": {
      "n": 12,
      "layer_expR": 0.298,
      "orig_expR": 1.033,
      "delta_orig_minus_layer": 0.735,
      "delta_ci90": [
        -0.122,
        1.662
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 0.264,
      "orig_expRnet": 0.907,
      "orig_medianRnet": 0.355,
      "delta_net": 0.643,
      "delta_net_ci90_days": [
        -0.204,
        1.4
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 75.0,
      "orig_wrTP1": 58.3,
      "slTk_p50": 51.5,
      "slOrigTk_p50": 14.5,
      "orig_wider_pct": 25.0,
      "orig_saved_from_SL": 0,
      "orig_caused_SL": 2
    },
    "15m/INV/SHORT": {
      "n": 8,
      "layer_expR": 0.348,
      "orig_expR": 0.292,
      "delta_orig_minus_layer": -0.055,
      "delta_ci90": [
        -1.03,
        0.861
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 0.314,
      "orig_expRnet": 0.187,
      "orig_medianRnet": -0.721,
      "delta_net": -0.126,
      "delta_net_ci90_days": [
        -1.348,
        0.769
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 62.5,
      "orig_wrTP1": 37.5,
      "slTk_p50": 67.0,
      "slOrigTk_p50": 107.0,
      "orig_wider_pct": 25.0,
      "orig_saved_from_SL": 0,
      "orig_caused_SL": 2
    },
    "15m/RETEST/LONG": {
      "n": 1590,
      "layer_expR": 0.128,
      "orig_expR": 1.653,
      "delta_orig_minus_layer": 1.525,
      "delta_ci90": [
        0.76,
        2.478
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": 0.086,
      "orig_expRnet": 1.574,
      "orig_medianRnet": 0.133,
      "delta_net": 1.488,
      "delta_net_ci90_days": [
        0.641,
        2.493
      ],
      "delta_net_beats_zero": true,
      "delta_net_below_zero": false,
      "layer_wrTP1": 53.7,
      "orig_wrTP1": 50.9,
      "slTk_p50": 97.5,
      "slOrigTk_p50": 86.0,
      "orig_wider_pct": 29.9,
      "orig_saved_from_SL": 36,
      "orig_caused_SL": 80
    },
    "15m/RETEST/SHORT": {
      "n": 1334,
      "layer_expR": 0.206,
      "orig_expR": 0.347,
      "delta_orig_minus_layer": 0.141,
      "delta_ci90": [
        0.041,
        0.247
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": 0.164,
      "orig_expRnet": 0.265,
      "orig_medianRnet": -0.869,
      "delta_net": 0.101,
      "delta_net_ci90_days": [
        -0.001,
        0.203
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 55.4,
      "orig_wrTP1": 48.5,
      "slTk_p50": 103.0,
      "slOrigTk_p50": 92.0,
      "orig_wider_pct": 26.4,
      "orig_saved_from_SL": 27,
      "orig_caused_SL": 119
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
    "29m/INV/LONG": {
      "n": 8,
      "layer_expR": 0.265,
      "orig_expR": 0.559,
      "delta_orig_minus_layer": 0.294,
      "delta_ci90": [
        -0.381,
        1.027
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 0.258,
      "orig_expRnet": 0.548,
      "orig_medianRnet": 0.289,
      "delta_net": 0.29,
      "delta_net_ci90_days": [
        -0.569,
        0.679
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 75.0,
      "orig_wrTP1": 62.5,
      "slTk_p50": 926.0,
      "slOrigTk_p50": 1013.0,
      "orig_wider_pct": 50.0,
      "orig_saved_from_SL": 0,
      "orig_caused_SL": 1
    },
    "29m/INV/SHORT": {
      "n": 6,
      "layer_expR": 0.462,
      "orig_expR": -0.148,
      "delta_orig_minus_layer": -0.61,
      "delta_ci90": [
        null,
        null
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 0.45,
      "orig_expRnet": -0.195,
      "orig_medianRnet": -1.012,
      "delta_net": null,
      "delta_net_ci90_days": null,
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 83.3,
      "orig_wrTP1": 33.3,
      "slTk_p50": 251.0,
      "slOrigTk_p50": 103.0,
      "orig_wider_pct": 16.7,
      "orig_saved_from_SL": 0,
      "orig_caused_SL": 3
    },
    "29m/RETEST/LONG": {
      "n": 674,
      "layer_expR": 0.272,
      "orig_expR": 0.721,
      "delta_orig_minus_layer": 0.449,
      "delta_ci90": [
        0.217,
        0.702
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": 0.235,
      "orig_expRnet": 0.662,
      "orig_medianRnet": 0.21,
      "delta_net": 0.427,
      "delta_net_ci90_days": [
        0.213,
        0.645
      ],
      "delta_net_beats_zero": true,
      "delta_net_below_zero": false,
      "layer_wrTP1": 56.5,
      "orig_wrTP1": 57.3,
      "slTk_p50": 91.0,
      "slOrigTk_p50": 125.5,
      "orig_wider_pct": 49.4,
      "orig_saved_from_SL": 26,
      "orig_caused_SL": 21
    },
    "29m/RETEST/SHORT": {
      "n": 694,
      "layer_expR": 0.173,
      "orig_expR": 0.348,
      "delta_orig_minus_layer": 0.175,
      "delta_ci90": [
        0.043,
        0.33
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": 0.133,
      "orig_expRnet": 0.28,
      "orig_medianRnet": 0.177,
      "delta_net": 0.147,
      "delta_net_ci90_days": [
        0.001,
        0.311
      ],
      "delta_net_beats_zero": true,
      "delta_net_below_zero": false,
      "layer_wrTP1": 53.6,
      "orig_wrTP1": 53.6,
      "slTk_p50": 97.5,
      "slOrigTk_p50": 119.5,
      "orig_wider_pct": 41.1,
      "orig_saved_from_SL": 36,
      "orig_caused_SL": 36
    },
    "2m/INV/LONG": {
      "n": 202,
      "layer_expR": 0.033,
      "orig_expR": 0.283,
      "delta_orig_minus_layer": 0.251,
      "delta_ci90": [
        -0.103,
        0.641
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": -0.056,
      "orig_expRnet": -0.065,
      "orig_medianRnet": -1.174,
      "delta_net": -0.009,
      "delta_net_ci90_days": [
        -0.356,
        0.376
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 53.5,
      "orig_wrTP1": 28.2,
      "slTk_p50": 31.5,
      "slOrigTk_p50": 9.0,
      "orig_wider_pct": 3.5,
      "orig_saved_from_SL": 0,
      "orig_caused_SL": 51
    },
    "2m/INV/SHORT": {
      "n": 168,
      "layer_expR": 0.17,
      "orig_expR": 0.053,
      "delta_orig_minus_layer": -0.117,
      "delta_ci90": [
        -0.334,
        0.11
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 0.093,
      "orig_expRnet": -0.288,
      "orig_medianRnet": -1.143,
      "delta_net": -0.381,
      "delta_net_ci90_days": [
        -0.591,
        -0.133
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": true,
      "layer_wrTP1": 54.2,
      "orig_wrTP1": 29.8,
      "slTk_p50": 32.0,
      "slOrigTk_p50": 8.0,
      "orig_wider_pct": 3.6,
      "orig_saved_from_SL": 1,
      "orig_caused_SL": 42
    },
    "2m/RETEST/LONG": {
      "n": 8262,
      "layer_expR": 0.031,
      "orig_expR": 0.119,
      "delta_orig_minus_layer": 0.088,
      "delta_ci90": [
        0.059,
        0.118
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": -0.089,
      "orig_expRnet": -0.165,
      "orig_medianRnet": -1.08,
      "delta_net": -0.076,
      "delta_net_ci90_days": [
        -0.117,
        -0.035
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": true,
      "layer_wrTP1": 48.6,
      "orig_wrTP1": 35.9,
      "slTk_p50": 23.0,
      "slOrigTk_p50": 11.0,
      "orig_wider_pct": 3.7,
      "orig_saved_from_SL": 7,
      "orig_caused_SL": 1056
    },
    "2m/RETEST/SHORT": {
      "n": 7013,
      "layer_expR": 0.046,
      "orig_expR": 0.134,
      "delta_orig_minus_layer": 0.088,
      "delta_ci90": [
        0.042,
        0.141
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": -0.048,
      "orig_expRnet": -0.107,
      "orig_medianRnet": -1.065,
      "delta_net": -0.058,
      "delta_net_ci90_days": [
        -0.101,
        -0.01
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": true,
      "layer_wrTP1": 49.0,
      "orig_wrTP1": 35.6,
      "slTk_p50": 27.0,
      "slOrigTk_p50": 14.0,
      "orig_wider_pct": 3.3,
      "orig_saved_from_SL": 13,
      "orig_caused_SL": 952
    },
    "3m/INV/LONG": {
      "n": 49,
      "layer_expR": -0.072,
      "orig_expR": -0.109,
      "delta_orig_minus_layer": -0.036,
      "delta_ci90": [
        -0.345,
        0.293
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": -0.128,
      "orig_expRnet": -0.45,
      "orig_medianRnet": -1.182,
      "delta_net": -0.322,
      "delta_net_ci90_days": [
        -0.604,
        -0.008
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": true,
      "layer_wrTP1": 55.1,
      "orig_wrTP1": 30.6,
      "slTk_p50": 39.0,
      "slOrigTk_p50": 7.0,
      "orig_wider_pct": 4.1,
      "orig_saved_from_SL": 0,
      "orig_caused_SL": 12
    },
    "3m/INV/SHORT": {
      "n": 36,
      "layer_expR": 0.222,
      "orig_expR": 0.535,
      "delta_orig_minus_layer": 0.312,
      "delta_ci90": [
        -0.568,
        1.631
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 0.181,
      "orig_expRnet": 0.229,
      "orig_medianRnet": -1.104,
      "delta_net": 0.048,
      "delta_net_ci90_days": [
        -0.823,
        1.518
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 80.6,
      "orig_wrTP1": 30.6,
      "slTk_p50": 59.0,
      "slOrigTk_p50": 7.0,
      "orig_wider_pct": 0.0,
      "orig_saved_from_SL": 0,
      "orig_caused_SL": 18
    },
    "3m/RETEST/LONG": {
      "n": 4149,
      "layer_expR": 0.079,
      "orig_expR": 0.327,
      "delta_orig_minus_layer": 0.248,
      "delta_ci90": [
        0.188,
        0.311
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": -0.015,
      "orig_expRnet": 0.075,
      "orig_medianRnet": -1.053,
      "delta_net": 0.089,
      "delta_net_ci90_days": [
        0.035,
        0.148
      ],
      "delta_net_beats_zero": true,
      "delta_net_below_zero": false,
      "layer_wrTP1": 53.5,
      "orig_wrTP1": 39.5,
      "slTk_p50": 26.0,
      "slOrigTk_p50": 13.0,
      "orig_wider_pct": 4.6,
      "orig_saved_from_SL": 8,
      "orig_caused_SL": 590
    },
    "3m/RETEST/SHORT": {
      "n": 3711,
      "layer_expR": 0.123,
      "orig_expR": 0.281,
      "delta_orig_minus_layer": 0.158,
      "delta_ci90": [
        0.102,
        0.213
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": 0.028,
      "orig_expRnet": 0.019,
      "orig_medianRnet": -1.057,
      "delta_net": -0.009,
      "delta_net_ci90_days": [
        -0.077,
        0.069
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 55.1,
      "orig_wrTP1": 39.3,
      "slTk_p50": 27.0,
      "slOrigTk_p50": 12.0,
      "orig_wider_pct": 2.9,
      "orig_saved_from_SL": 7,
      "orig_caused_SL": 593
    },
    "5m/INV/LONG": {
      "n": 72,
      "layer_expR": 0.15,
      "orig_expR": 0.578,
      "delta_orig_minus_layer": 0.428,
      "delta_ci90": [
        -0.225,
        1.344
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 0.098,
      "orig_expRnet": 0.356,
      "orig_medianRnet": -1.0,
      "delta_net": 0.258,
      "delta_net_ci90_days": [
        -0.418,
        1.09
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 72.2,
      "orig_wrTP1": 48.6,
      "slTk_p50": 54.0,
      "slOrigTk_p50": 14.5,
      "orig_wider_pct": 11.1,
      "orig_saved_from_SL": 0,
      "orig_caused_SL": 17
    },
    "5m/INV/SHORT": {
      "n": 53,
      "layer_expR": 0.071,
      "orig_expR": 37.576,
      "delta_orig_minus_layer": 37.505,
      "delta_ci90": [
        -0.445,
        112.887
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 0.031,
      "orig_expRnet": 37.325,
      "orig_medianRnet": -1.034,
      "delta_net": 37.294,
      "delta_net_ci90_days": [
        -0.71,
        110.812
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": false,
      "layer_wrTP1": 54.7,
      "orig_wrTP1": 30.2,
      "slTk_p50": 72.0,
      "slOrigTk_p50": 16.0,
      "orig_wider_pct": 11.3,
      "orig_saved_from_SL": 0,
      "orig_caused_SL": 13
    },
    "5m/RETEST/LONG": {
      "n": 5136,
      "layer_expR": 0.093,
      "orig_expR": 0.55,
      "delta_orig_minus_layer": 0.457,
      "delta_ci90": [
        0.276,
        0.719
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": 0.034,
      "orig_expRnet": 0.429,
      "orig_medianRnet": -1.0,
      "delta_net": 0.395,
      "delta_net_ci90_days": [
        0.208,
        0.655
      ],
      "delta_net_beats_zero": true,
      "delta_net_below_zero": false,
      "layer_wrTP1": 53.0,
      "orig_wrTP1": 44.6,
      "slTk_p50": 71.0,
      "slOrigTk_p50": 46.0,
      "orig_wider_pct": 13.4,
      "orig_saved_from_SL": 39,
      "orig_caused_SL": 467
    },
    "5m/RETEST/SHORT": {
      "n": 4144,
      "layer_expR": 0.119,
      "orig_expR": 0.479,
      "delta_orig_minus_layer": 0.36,
      "delta_ci90": [
        0.226,
        0.523
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": 0.068,
      "orig_expRnet": 0.367,
      "orig_medianRnet": -1.0,
      "delta_net": 0.299,
      "delta_net_ci90_days": [
        0.148,
        0.472
      ],
      "delta_net_beats_zero": true,
      "delta_net_below_zero": false,
      "layer_wrTP1": 53.5,
      "orig_wrTP1": 43.6,
      "slTk_p50": 69.0,
      "slOrigTk_p50": 49.0,
      "orig_wider_pct": 13.2,
      "orig_saved_from_SL": 24,
      "orig_caused_SL": 437
    }
  },
  "min_stop_atr1m": 0.3,
  "by_basis_min_stop": {
    "candle1": {
      "n": 1222,
      "layer_expR": 0.132,
      "orig_expR": 0.167,
      "delta_orig_minus_layer": 0.035,
      "delta_ci90": [
        -0.056,
        0.13
      ],
      "delta_beats_zero": false,
      "delta_below_zero": false,
      "layer_expRnet": 0.032,
      "orig_expRnet": -0.155,
      "orig_medianRnet": -1.143,
      "delta_net": -0.187,
      "delta_net_ci90_days": [
        -0.293,
        -0.09
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": true,
      "layer_wrTP1": 53.6,
      "orig_wrTP1": 32.7,
      "slTk_p50": 25.0,
      "slOrigTk_p50": 8.0,
      "orig_wider_pct": 4.6,
      "orig_saved_from_SL": 3,
      "orig_caused_SL": 258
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
      "n": 47029,
      "layer_expR": 0.064,
      "orig_expR": 0.107,
      "delta_orig_minus_layer": 0.043,
      "delta_ci90": [
        0.034,
        0.052
      ],
      "delta_beats_zero": true,
      "delta_below_zero": false,
      "layer_expRnet": -0.037,
      "orig_expRnet": -0.1,
      "orig_medianRnet": -1.029,
      "delta_net": -0.062,
      "delta_net_ci90_days": [
        -0.079,
        -0.046
      ],
      "delta_net_beats_zero": false,
      "delta_net_below_zero": true,
      "layer_wrTP1": 49.9,
      "orig_wrTP1": 39.5,
      "slTk_p50": 28.0,
      "slOrigTk_p50": 16.0,
      "orig_wider_pct": 7.9,
      "orig_saved_from_SL": 228,
      "orig_caused_SL": 5135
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
    "n": 56092,
    "by_tf_kind_side": {
      "15m/INV/LONG": {
        "n": 12,
        "layer_expR": 0.298,
        "orig_expR": 1.033,
        "delta_orig_minus_layer": 0.735,
        "delta_ci90": [
          -0.122,
          1.662
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.264,
        "orig_expRnet": 0.907,
        "orig_medianRnet": 0.355,
        "delta_net": 0.643,
        "delta_net_ci90_days": [
          -0.204,
          1.4
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 75.0,
        "orig_wrTP1": 58.3,
        "slTk_p50": 51.5,
        "slOrigTk_p50": 14.5,
        "orig_wider_pct": 25.0,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 2
      },
      "15m/INV/SHORT": {
        "n": 8,
        "layer_expR": 0.348,
        "orig_expR": 0.292,
        "delta_orig_minus_layer": -0.055,
        "delta_ci90": [
          -1.03,
          0.861
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.314,
        "orig_expRnet": 0.187,
        "orig_medianRnet": -0.721,
        "delta_net": -0.126,
        "delta_net_ci90_days": [
          -1.348,
          0.769
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 62.5,
        "orig_wrTP1": 37.5,
        "slTk_p50": 67.0,
        "slOrigTk_p50": 107.0,
        "orig_wider_pct": 25.0,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 2
      },
      "15m/RETEST/LONG": {
        "n": 1590,
        "layer_expR": 0.128,
        "orig_expR": 1.653,
        "delta_orig_minus_layer": 1.525,
        "delta_ci90": [
          0.76,
          2.478
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.086,
        "orig_expRnet": 1.574,
        "orig_medianRnet": 0.133,
        "delta_net": 1.488,
        "delta_net_ci90_days": [
          0.641,
          2.493
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 53.7,
        "orig_wrTP1": 50.9,
        "slTk_p50": 97.5,
        "slOrigTk_p50": 86.0,
        "orig_wider_pct": 29.9,
        "orig_saved_from_SL": 36,
        "orig_caused_SL": 80
      },
      "15m/RETEST/SHORT": {
        "n": 1334,
        "layer_expR": 0.206,
        "orig_expR": 0.347,
        "delta_orig_minus_layer": 0.141,
        "delta_ci90": [
          0.041,
          0.247
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.164,
        "orig_expRnet": 0.265,
        "orig_medianRnet": -0.869,
        "delta_net": 0.101,
        "delta_net_ci90_days": [
          -0.001,
          0.203
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 55.4,
        "orig_wrTP1": 48.5,
        "slTk_p50": 103.0,
        "slOrigTk_p50": 92.0,
        "orig_wider_pct": 26.4,
        "orig_saved_from_SL": 27,
        "orig_caused_SL": 119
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
      "29m/INV/LONG": {
        "n": 8,
        "layer_expR": 0.265,
        "orig_expR": 0.559,
        "delta_orig_minus_layer": 0.294,
        "delta_ci90": [
          -0.381,
          1.027
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.258,
        "orig_expRnet": 0.548,
        "orig_medianRnet": 0.289,
        "delta_net": 0.29,
        "delta_net_ci90_days": [
          -0.569,
          0.679
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 75.0,
        "orig_wrTP1": 62.5,
        "slTk_p50": 926.0,
        "slOrigTk_p50": 1013.0,
        "orig_wider_pct": 50.0,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 1
      },
      "29m/INV/SHORT": {
        "n": 6,
        "layer_expR": 0.462,
        "orig_expR": -0.148,
        "delta_orig_minus_layer": -0.61,
        "delta_ci90": [
          null,
          null
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.45,
        "orig_expRnet": -0.195,
        "orig_medianRnet": -1.012,
        "delta_net": null,
        "delta_net_ci90_days": null,
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 83.3,
        "orig_wrTP1": 33.3,
        "slTk_p50": 251.0,
        "slOrigTk_p50": 103.0,
        "orig_wider_pct": 16.7,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 3
      },
      "29m/RETEST/LONG": {
        "n": 674,
        "layer_expR": 0.272,
        "orig_expR": 0.721,
        "delta_orig_minus_layer": 0.449,
        "delta_ci90": [
          0.217,
          0.702
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.235,
        "orig_expRnet": 0.662,
        "orig_medianRnet": 0.21,
        "delta_net": 0.427,
        "delta_net_ci90_days": [
          0.213,
          0.645
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 56.5,
        "orig_wrTP1": 57.3,
        "slTk_p50": 91.0,
        "slOrigTk_p50": 125.5,
        "orig_wider_pct": 49.4,
        "orig_saved_from_SL": 26,
        "orig_caused_SL": 21
      },
      "29m/RETEST/SHORT": {
        "n": 694,
        "layer_expR": 0.173,
        "orig_expR": 0.348,
        "delta_orig_minus_layer": 0.175,
        "delta_ci90": [
          0.043,
          0.33
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.133,
        "orig_expRnet": 0.28,
        "orig_medianRnet": 0.177,
        "delta_net": 0.147,
        "delta_net_ci90_days": [
          0.001,
          0.311
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 53.6,
        "orig_wrTP1": 53.6,
        "slTk_p50": 97.5,
        "slOrigTk_p50": 119.5,
        "orig_wider_pct": 41.1,
        "orig_saved_from_SL": 36,
        "orig_caused_SL": 36
      },
      "2m/INV/LONG": {
        "n": 151,
        "layer_expR": 0.053,
        "orig_expR": 0.177,
        "delta_orig_minus_layer": 0.123,
        "delta_ci90": [
          -0.205,
          0.535
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.029,
        "orig_expRnet": -0.163,
        "orig_medianRnet": -1.167,
        "delta_net": -0.134,
        "delta_net_ci90_days": [
          -0.468,
          0.247
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 54.3,
        "orig_wrTP1": 28.5,
        "slTk_p50": 33.0,
        "slOrigTk_p50": 9.0,
        "orig_wider_pct": 2.0,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 39
      },
      "2m/INV/SHORT": {
        "n": 118,
        "layer_expR": 0.162,
        "orig_expR": -0.063,
        "delta_orig_minus_layer": -0.225,
        "delta_ci90": [
          -0.465,
          0.034
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.096,
        "orig_expRnet": -0.386,
        "orig_medianRnet": -1.148,
        "delta_net": -0.482,
        "delta_net_ci90_days": [
          -0.716,
          -0.215
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 58.5,
        "orig_wrTP1": 28.0,
        "slTk_p50": 37.0,
        "slOrigTk_p50": 8.0,
        "orig_wider_pct": 3.4,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 36
      },
      "2m/RETEST/LONG": {
        "n": 5771,
        "layer_expR": 0.025,
        "orig_expR": 0.104,
        "delta_orig_minus_layer": 0.079,
        "delta_ci90": [
          0.046,
          0.117
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": -0.091,
        "orig_expRnet": -0.176,
        "orig_medianRnet": -1.08,
        "delta_net": -0.085,
        "delta_net_ci90_days": [
          -0.127,
          -0.044
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 48.3,
        "orig_wrTP1": 35.3,
        "slTk_p50": 22.0,
        "slOrigTk_p50": 11.0,
        "orig_wider_pct": 3.7,
        "orig_saved_from_SL": 4,
        "orig_caused_SL": 752
      },
      "2m/RETEST/SHORT": {
        "n": 5490,
        "layer_expR": 0.039,
        "orig_expR": 0.119,
        "delta_orig_minus_layer": 0.081,
        "delta_ci90": [
          0.03,
          0.142
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": -0.051,
        "orig_expRnet": -0.114,
        "orig_medianRnet": -1.065,
        "delta_net": -0.063,
        "delta_net_ci90_days": [
          -0.114,
          -0.003
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 48.5,
        "orig_wrTP1": 34.8,
        "slTk_p50": 28.0,
        "slOrigTk_p50": 15.0,
        "orig_wider_pct": 3.1,
        "orig_saved_from_SL": 11,
        "orig_caused_SL": 758
      },
      "3m/INV/LONG": {
        "n": 49,
        "layer_expR": -0.072,
        "orig_expR": -0.109,
        "delta_orig_minus_layer": -0.036,
        "delta_ci90": [
          -0.345,
          0.293
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.128,
        "orig_expRnet": -0.45,
        "orig_medianRnet": -1.182,
        "delta_net": -0.322,
        "delta_net_ci90_days": [
          -0.604,
          -0.008
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 55.1,
        "orig_wrTP1": 30.6,
        "slTk_p50": 39.0,
        "slOrigTk_p50": 7.0,
        "orig_wider_pct": 4.1,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 12
      },
      "3m/INV/SHORT": {
        "n": 36,
        "layer_expR": 0.222,
        "orig_expR": 0.535,
        "delta_orig_minus_layer": 0.312,
        "delta_ci90": [
          -0.568,
          1.631
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.181,
        "orig_expRnet": 0.229,
        "orig_medianRnet": -1.104,
        "delta_net": 0.048,
        "delta_net_ci90_days": [
          -0.823,
          1.518
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 80.6,
        "orig_wrTP1": 30.6,
        "slTk_p50": 59.0,
        "slOrigTk_p50": 7.0,
        "orig_wider_pct": 0.0,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 18
      },
      "3m/RETEST/LONG": {
        "n": 4149,
        "layer_expR": 0.079,
        "orig_expR": 0.327,
        "delta_orig_minus_layer": 0.248,
        "delta_ci90": [
          0.188,
          0.311
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": -0.015,
        "orig_expRnet": 0.075,
        "orig_medianRnet": -1.053,
        "delta_net": 0.089,
        "delta_net_ci90_days": [
          0.035,
          0.148
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 53.5,
        "orig_wrTP1": 39.5,
        "slTk_p50": 26.0,
        "slOrigTk_p50": 13.0,
        "orig_wider_pct": 4.6,
        "orig_saved_from_SL": 8,
        "orig_caused_SL": 590
      },
      "3m/RETEST/SHORT": {
        "n": 3711,
        "layer_expR": 0.123,
        "orig_expR": 0.281,
        "delta_orig_minus_layer": 0.158,
        "delta_ci90": [
          0.102,
          0.213
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.028,
        "orig_expRnet": 0.019,
        "orig_medianRnet": -1.057,
        "delta_net": -0.009,
        "delta_net_ci90_days": [
          -0.077,
          0.069
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 55.1,
        "orig_wrTP1": 39.3,
        "slTk_p50": 27.0,
        "slOrigTk_p50": 12.0,
        "orig_wider_pct": 2.9,
        "orig_saved_from_SL": 7,
        "orig_caused_SL": 593
      },
      "5m/INV/LONG": {
        "n": 54,
        "layer_expR": 0.055,
        "orig_expR": 0.901,
        "delta_orig_minus_layer": 0.847,
        "delta_ci90": [
          0.029,
          2.072
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.011,
        "orig_expRnet": 0.732,
        "orig_medianRnet": 0.017,
        "delta_net": 0.72,
        "delta_net_ci90_days": [
          -0.106,
          1.854
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 70.4,
        "orig_wrTP1": 51.9,
        "slTk_p50": 58.0,
        "slOrigTk_p50": 17.0,
        "orig_wider_pct": 9.3,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 10
      },
      "5m/INV/SHORT": {
        "n": 43,
        "layer_expR": -0.0,
        "orig_expR": 46.416,
        "delta_orig_minus_layer": 46.417,
        "delta_ci90": [
          -0.33,
          139.385
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.035,
        "orig_expRnet": 46.176,
        "orig_medianRnet": -1.015,
        "delta_net": 46.211,
        "delta_net_ci90_days": [
          -0.631,
          135.806
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 51.2,
        "orig_wrTP1": 27.9,
        "slTk_p50": 98.0,
        "slOrigTk_p50": 15.0,
        "orig_wider_pct": 7.0,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 10
      },
      "5m/RETEST/LONG": {
        "n": 4213,
        "layer_expR": 0.087,
        "orig_expR": 0.61,
        "delta_orig_minus_layer": 0.523,
        "delta_ci90": [
          0.297,
          0.849
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.037,
        "orig_expRnet": 0.506,
        "orig_medianRnet": -1.0,
        "delta_net": 0.469,
        "delta_net_ci90_days": [
          0.241,
          0.763
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 52.7,
        "orig_wrTP1": 44.5,
        "slTk_p50": 125.0,
        "slOrigTk_p50": 66.0,
        "orig_wider_pct": 12.7,
        "orig_saved_from_SL": 32,
        "orig_caused_SL": 378
      },
      "5m/RETEST/SHORT": {
        "n": 3568,
        "layer_expR": 0.131,
        "orig_expR": 0.527,
        "delta_orig_minus_layer": 0.396,
        "delta_ci90": [
          0.237,
          0.581
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.085,
        "orig_expRnet": 0.423,
        "orig_medianRnet": -1.0,
        "delta_net": 0.338,
        "delta_net_ci90_days": [
          0.167,
          0.545
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 54.1,
        "orig_wrTP1": 43.6,
        "slTk_p50": 103.0,
        "slOrigTk_p50": 63.0,
        "orig_wider_pct": 11.7,
        "orig_saved_from_SL": 17,
        "orig_caused_SL": 390
      }
    },
    "by_tf_kind_side_min_stop": {
      "15m/INV/LONG": {
        "n": 12,
        "layer_expR": 0.298,
        "orig_expR": 1.033,
        "delta_orig_minus_layer": 0.735,
        "delta_ci90": [
          -0.122,
          1.662
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.264,
        "orig_expRnet": 0.907,
        "orig_medianRnet": 0.355,
        "delta_net": 0.643,
        "delta_net_ci90_days": [
          -0.204,
          1.4
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 75.0,
        "orig_wrTP1": 58.3,
        "slTk_p50": 51.5,
        "slOrigTk_p50": 14.5,
        "orig_wider_pct": 25.0,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 2
      },
      "15m/INV/SHORT": {
        "n": 7,
        "layer_expR": 0.139,
        "orig_expR": 0.477,
        "delta_orig_minus_layer": 0.339,
        "delta_ci90": [
          null,
          null
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.104,
        "orig_expRnet": 0.428,
        "orig_medianRnet": -0.437,
        "delta_net": null,
        "delta_net_ci90_days": null,
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 57.1,
        "orig_wrTP1": 42.9,
        "slTk_p50": 68.0,
        "slOrigTk_p50": 121.0,
        "orig_wider_pct": 28.6,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 1
      },
      "15m/RETEST/LONG": {
        "n": 1491,
        "layer_expR": 0.101,
        "orig_expR": 0.263,
        "delta_orig_minus_layer": 0.162,
        "delta_ci90": [
          0.115,
          0.209
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.058,
        "orig_expRnet": 0.197,
        "orig_medianRnet": 0.147,
        "delta_net": 0.139,
        "delta_net_ci90_days": [
          0.081,
          0.201
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 53.5,
        "orig_wrTP1": 51.4,
        "slTk_p50": 96.0,
        "slOrigTk_p50": 91.0,
        "orig_wider_pct": 31.9,
        "orig_saved_from_SL": 36,
        "orig_caused_SL": 66
      },
      "15m/RETEST/SHORT": {
        "n": 1267,
        "layer_expR": 0.2,
        "orig_expR": 0.215,
        "delta_orig_minus_layer": 0.015,
        "delta_ci90": [
          -0.039,
          0.069
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.158,
        "orig_expRnet": 0.147,
        "orig_medianRnet": 0.11,
        "delta_net": -0.01,
        "delta_net_ci90_days": [
          -0.069,
          0.041
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 55.4,
        "orig_wrTP1": 49.8,
        "slTk_p50": 105.0,
        "slOrigTk_p50": 102.0,
        "orig_wider_pct": 27.8,
        "orig_saved_from_SL": 27,
        "orig_caused_SL": 98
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
      "29m/INV/LONG": {
        "n": 8,
        "layer_expR": 0.265,
        "orig_expR": 0.559,
        "delta_orig_minus_layer": 0.294,
        "delta_ci90": [
          -0.381,
          1.027
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.258,
        "orig_expRnet": 0.548,
        "orig_medianRnet": 0.289,
        "delta_net": 0.29,
        "delta_net_ci90_days": [
          -0.569,
          0.679
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 75.0,
        "orig_wrTP1": 62.5,
        "slTk_p50": 926.0,
        "slOrigTk_p50": 1013.0,
        "orig_wider_pct": 50.0,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 1
      },
      "29m/INV/SHORT": {
        "n": 6,
        "layer_expR": 0.462,
        "orig_expR": -0.148,
        "delta_orig_minus_layer": -0.61,
        "delta_ci90": [
          null,
          null
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.45,
        "orig_expRnet": -0.195,
        "orig_medianRnet": -1.012,
        "delta_net": null,
        "delta_net_ci90_days": null,
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 83.3,
        "orig_wrTP1": 33.3,
        "slTk_p50": 251.0,
        "slOrigTk_p50": 103.0,
        "orig_wider_pct": 16.7,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 3
      },
      "29m/RETEST/LONG": {
        "n": 644,
        "layer_expR": 0.27,
        "orig_expR": 0.338,
        "delta_orig_minus_layer": 0.068,
        "delta_ci90": [
          -0.017,
          0.153
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.232,
        "orig_expRnet": 0.291,
        "orig_medianRnet": 0.227,
        "delta_net": 0.059,
        "delta_net_ci90_days": [
          -0.025,
          0.137
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 56.5,
        "orig_wrTP1": 57.9,
        "slTk_p50": 88.5,
        "slOrigTk_p50": 137.0,
        "orig_wider_pct": 51.7,
        "orig_saved_from_SL": 26,
        "orig_caused_SL": 17
      },
      "29m/RETEST/SHORT": {
        "n": 667,
        "layer_expR": 0.175,
        "orig_expR": 0.245,
        "delta_orig_minus_layer": 0.069,
        "delta_ci90": [
          -0.002,
          0.144
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.136,
        "orig_expRnet": 0.191,
        "orig_medianRnet": 0.198,
        "delta_net": 0.055,
        "delta_net_ci90_days": [
          -0.025,
          0.131
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 54.0,
        "orig_wrTP1": 54.7,
        "slTk_p50": 105.0,
        "slOrigTk_p50": 146.0,
        "orig_wider_pct": 42.7,
        "orig_saved_from_SL": 36,
        "orig_caused_SL": 31
      },
      "2m/INV/LONG": {
        "n": 130,
        "layer_expR": 0.056,
        "orig_expR": 0.336,
        "delta_orig_minus_layer": 0.28,
        "delta_ci90": [
          -0.086,
          0.745
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.033,
        "orig_expRnet": 0.03,
        "orig_medianRnet": -1.138,
        "delta_net": 0.062,
        "delta_net_ci90_days": [
          -0.307,
          0.475
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 55.4,
        "orig_wrTP1": 32.3,
        "slTk_p50": 29.5,
        "slOrigTk_p50": 10.0,
        "orig_wider_pct": 2.3,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 30
      },
      "2m/INV/SHORT": {
        "n": 91,
        "layer_expR": 0.133,
        "orig_expR": 0.104,
        "delta_orig_minus_layer": -0.029,
        "delta_ci90": [
          -0.267,
          0.208
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.06,
        "orig_expRnet": -0.16,
        "orig_medianRnet": -1.095,
        "delta_net": -0.219,
        "delta_net_ci90_days": [
          -0.422,
          0.008
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 59.3,
        "orig_wrTP1": 35.2,
        "slTk_p50": 32.0,
        "slOrigTk_p50": 9.0,
        "orig_wider_pct": 4.4,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 22
      },
      "2m/RETEST/LONG": {
        "n": 5161,
        "layer_expR": 0.024,
        "orig_expR": 0.041,
        "delta_orig_minus_layer": 0.017,
        "delta_ci90": [
          -0.011,
          0.044
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.094,
        "orig_expRnet": -0.197,
        "orig_medianRnet": -1.065,
        "delta_net": -0.103,
        "delta_net_ci90_days": [
          -0.13,
          -0.076
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 48.6,
        "orig_wrTP1": 37.1,
        "slTk_p50": 22.0,
        "slOrigTk_p50": 12.0,
        "orig_wider_pct": 4.1,
        "orig_saved_from_SL": 4,
        "orig_caused_SL": 597
      },
      "2m/RETEST/SHORT": {
        "n": 4825,
        "layer_expR": 0.042,
        "orig_expR": 0.053,
        "delta_orig_minus_layer": 0.012,
        "delta_ci90": [
          -0.017,
          0.041
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.048,
        "orig_expRnet": -0.132,
        "orig_medianRnet": -1.049,
        "delta_net": -0.084,
        "delta_net_ci90_days": [
          -0.118,
          -0.05
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 49.1,
        "orig_wrTP1": 37.2,
        "slTk_p50": 29.0,
        "slOrigTk_p50": 17.0,
        "orig_wider_pct": 3.5,
        "orig_saved_from_SL": 11,
        "orig_caused_SL": 585
      },
      "3m/INV/LONG": {
        "n": 37,
        "layer_expR": -0.049,
        "orig_expR": 0.031,
        "delta_orig_minus_layer": 0.08,
        "delta_ci90": [
          -0.251,
          0.416
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": -0.114,
        "orig_expRnet": -0.268,
        "orig_medianRnet": -1.125,
        "delta_net": -0.153,
        "delta_net_ci90_days": [
          -0.452,
          0.149
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 62.2,
        "orig_wrTP1": 37.8,
        "slTk_p50": 34.0,
        "slOrigTk_p50": 8.0,
        "orig_wider_pct": 5.4,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 9
      },
      "3m/INV/SHORT": {
        "n": 24,
        "layer_expR": 0.233,
        "orig_expR": 0.281,
        "delta_orig_minus_layer": 0.049,
        "delta_ci90": [
          -0.426,
          0.602
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.183,
        "orig_expRnet": 0.048,
        "orig_medianRnet": -1.054,
        "delta_net": -0.135,
        "delta_net_ci90_days": [
          -0.672,
          0.324
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 83.3,
        "orig_wrTP1": 41.7,
        "slTk_p50": 38.5,
        "slOrigTk_p50": 8.0,
        "orig_wider_pct": 0.0,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 10
      },
      "3m/RETEST/LONG": {
        "n": 3519,
        "layer_expR": 0.063,
        "orig_expR": 0.12,
        "delta_orig_minus_layer": 0.057,
        "delta_ci90": [
          0.026,
          0.09
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": -0.032,
        "orig_expRnet": -0.075,
        "orig_medianRnet": -1.036,
        "delta_net": -0.042,
        "delta_net_ci90_days": [
          -0.068,
          -0.015
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 53.7,
        "orig_wrTP1": 41.9,
        "slTk_p50": 26.0,
        "slOrigTk_p50": 16.0,
        "orig_wider_pct": 5.5,
        "orig_saved_from_SL": 8,
        "orig_caused_SL": 423
      },
      "3m/RETEST/SHORT": {
        "n": 3115,
        "layer_expR": 0.115,
        "orig_expR": 0.166,
        "delta_orig_minus_layer": 0.052,
        "delta_ci90": [
          0.015,
          0.087
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.019,
        "orig_expRnet": -0.032,
        "orig_medianRnet": -1.034,
        "delta_net": -0.051,
        "delta_net_ci90_days": [
          -0.088,
          -0.015
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": true,
        "layer_wrTP1": 55.6,
        "orig_wrTP1": 42.9,
        "slTk_p50": 26.0,
        "slOrigTk_p50": 15.0,
        "orig_wider_pct": 3.4,
        "orig_saved_from_SL": 7,
        "orig_caused_SL": 403
      },
      "5m/INV/LONG": {
        "n": 47,
        "layer_expR": 0.093,
        "orig_expR": 0.381,
        "delta_orig_minus_layer": 0.288,
        "delta_ci90": [
          -0.066,
          0.646
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.046,
        "orig_expRnet": 0.225,
        "orig_medianRnet": 0.067,
        "delta_net": 0.178,
        "delta_net_ci90_days": [
          -0.233,
          0.571
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 72.3,
        "orig_wrTP1": 55.3,
        "slTk_p50": 45.0,
        "slOrigTk_p50": 17.0,
        "orig_wider_pct": 10.6,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 8
      },
      "5m/INV/SHORT": {
        "n": 29,
        "layer_expR": 0.097,
        "orig_expR": 0.058,
        "delta_orig_minus_layer": -0.038,
        "delta_ci90": [
          -0.477,
          0.406
        ],
        "delta_beats_zero": false,
        "delta_below_zero": false,
        "layer_expRnet": 0.055,
        "orig_expRnet": -0.113,
        "orig_medianRnet": -1.009,
        "delta_net": -0.168,
        "delta_net_ci90_days": [
          -0.768,
          0.474
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 51.7,
        "orig_wrTP1": 34.5,
        "slTk_p50": 69.0,
        "slOrigTk_p50": 15.0,
        "orig_wider_pct": 10.3,
        "orig_saved_from_SL": 0,
        "orig_caused_SL": 5
      },
      "5m/RETEST/LONG": {
        "n": 3797,
        "layer_expR": 0.09,
        "orig_expR": 0.195,
        "delta_orig_minus_layer": 0.105,
        "delta_ci90": [
          0.077,
          0.133
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.038,
        "orig_expRnet": 0.106,
        "orig_medianRnet": -1.0,
        "delta_net": 0.068,
        "delta_net_ci90_days": [
          0.039,
          0.098
        ],
        "delta_net_beats_zero": true,
        "delta_net_below_zero": false,
        "layer_wrTP1": 53.6,
        "orig_wrTP1": 46.7,
        "slTk_p50": 99.0,
        "slOrigTk_p50": 74.0,
        "orig_wider_pct": 14.1,
        "orig_saved_from_SL": 32,
        "orig_caused_SL": 293
      },
      "5m/RETEST/SHORT": {
        "n": 3239,
        "layer_expR": 0.124,
        "orig_expR": 0.206,
        "delta_orig_minus_layer": 0.082,
        "delta_ci90": [
          0.043,
          0.124
        ],
        "delta_beats_zero": true,
        "delta_below_zero": false,
        "layer_expRnet": 0.078,
        "orig_expRnet": 0.123,
        "orig_medianRnet": -1.0,
        "delta_net": 0.045,
        "delta_net_ci90_days": [
          -0.001,
          0.092
        ],
        "delta_net_beats_zero": false,
        "delta_net_below_zero": false,
        "layer_wrTP1": 54.4,
        "orig_wrTP1": 45.8,
        "slTk_p50": 95.0,
        "slOrigTk_p50": 70.0,
        "orig_wider_pct": 12.9,
        "orig_saved_from_SL": 17,
        "orig_caused_SL": 298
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
  "15/RETEST/LONG": {
    "baseline": {
      "n": 1622,
      "wrTP1": 53.9,
      "nSL": 693,
      "nTO": 54,
      "expR": 0.128,
      "pf": 1.29,
      "expRnet": 0.083,
      "pfNet": 1.18,
      "mfe_p25": 38.0,
      "mfe_p50": 120.0,
      "mfe_p75": 750.75,
      "winnerMAE_p75": 308.0,
      "winnerMAE_p90": 4766.400000000001,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -170.5,
      "revAfterSL_rate": 63.9,
      "ci90": {
        "expR": 0.128,
        "ci90": [
          0.076,
          0.187
        ],
        "p_mean_le_0": 0.001,
        "expRnet": 0.083,
        "ci90net": [
          0.03,
          0.143
        ],
        "p_net_le_0": 0.005,
        "n": 1568,
        "days": 33,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 586,
        "wrTP1": 36.3,
        "nSL": 346,
        "nTO": 27,
        "expR": 0.18,
        "pf": 1.29,
        "expRnet": 0.124,
        "pfNet": 1.19,
        "mfe_p25": 50.0,
        "mfe_p50": 140.0,
        "mfe_p75": 956.0,
        "winnerMAE_p75": 430.0,
        "winnerMAE_p90": 4357.600000000007,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -116.5,
        "revAfterSL_rate": 59.0,
        "ci90": {
          "expR": 0.18,
          "ci90": [
            0.07,
            0.296
          ],
          "p_mean_le_0": 0.004,
          "expRnet": 0.124,
          "ci90net": [
            0.013,
            0.24
          ],
          "p_net_le_0": 0.034,
          "n": 559,
          "days": 33,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 470,
        "wrTP1": 32.8,
        "nSL": 292,
        "nTO": 24,
        "expR": 0.149,
        "pf": 1.23,
        "expRnet": 0.089,
        "pfNet": 1.13,
        "mfe_p25": 51.0,
        "mfe_p50": 139.0,
        "mfe_p75": 987.5,
        "winnerMAE_p75": 581.25,
        "winnerMAE_p90": 3809.7000000000053,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -108.5,
        "revAfterSL_rate": 59.9,
        "ci90": {
          "expR": 0.149,
          "ci90": [
            0.014,
            0.293
          ],
          "p_mean_le_0": 0.03,
          "expRnet": 0.089,
          "ci90net": [
            -0.047,
            0.235
          ],
          "p_net_le_0": 0.136,
          "n": 446,
          "days": 33,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 424,
        "wrTP1": 32.5,
        "nSL": 268,
        "nTO": 18,
        "expR": 0.154,
        "pf": 1.23,
        "expRnet": 0.093,
        "pfNet": 1.13,
        "mfe_p25": 50.0,
        "mfe_p50": 143.5,
        "mfe_p75": 987.5,
        "winnerMAE_p75": 727.75,
        "winnerMAE_p90": 4071.599999999998,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -107.0,
        "revAfterSL_rate": 59.7,
        "ci90": {
          "expR": 0.154,
          "ci90": [
            0.003,
            0.318
          ],
          "p_mean_le_0": 0.048,
          "expRnet": 0.093,
          "ci90net": [
            -0.062,
            0.261
          ],
          "p_net_le_0": 0.172,
          "n": 406,
          "days": 33,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 331,
        "wrTP1": 30.8,
        "nSL": 215,
        "nTO": 14,
        "expR": 0.164,
        "pf": 1.24,
        "expRnet": 0.105,
        "pfNet": 1.14,
        "mfe_p25": 56.0,
        "mfe_p50": 168.0,
        "mfe_p75": 1334.0,
        "winnerMAE_p75": 1088.5,
        "winnerMAE_p90": 4569.200000000001,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -100.0,
        "revAfterSL_rate": 55.8,
        "ci90": {
          "expR": 0.164,
          "ci90": [
            -0.028,
            0.36
          ],
          "p_mean_le_0": 0.08,
          "expRnet": 0.105,
          "ci90net": [
            -0.087,
            0.304
          ],
          "p_net_le_0": 0.19,
          "n": 317,
          "days": 33,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 194,
        "wrTP1": 29.4,
        "nSL": 127,
        "nTO": 10,
        "expR": 0.245,
        "pf": 1.36,
        "expRnet": 0.189,
        "pfNet": 1.26,
        "mfe_p25": 64.0,
        "mfe_p50": 214.5,
        "mfe_p75": 2476.0,
        "winnerMAE_p75": 1885.0,
        "winnerMAE_p90": 9559.0,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -99.0,
        "revAfterSL_rate": 48.0,
        "ci90": {
          "expR": 0.245,
          "ci90": [
            0.027,
            0.459
          ],
          "p_mean_le_0": 0.03,
          "expRnet": 0.189,
          "ci90net": [
            -0.034,
            0.407
          ],
          "p_net_le_0": 0.081,
          "n": 184,
          "days": 33,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "15/RETEST/SHORT": {
    "baseline": {
      "n": 1380,
      "wrTP1": 55.0,
      "nSL": 572,
      "nTO": 49,
      "expR": 0.182,
      "pf": 1.42,
      "expRnet": 0.138,
      "pfNet": 1.31,
      "mfe_p25": 40.0,
      "mfe_p50": 157.5,
      "mfe_p75": 1069.75,
      "winnerMAE_p75": 298.0,
      "winnerMAE_p90": 5120.200000000001,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -251.0,
      "revAfterSL_rate": 70.1,
      "ci90": {
        "expR": 0.182,
        "ci90": [
          0.119,
          0.259
        ],
        "p_mean_le_0": 0.0,
        "expRnet": 0.138,
        "ci90net": [
          0.075,
          0.217
        ],
        "p_net_le_0": 0.001,
        "n": 1332,
        "days": 33,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 492,
        "wrTP1": 38.4,
        "nSL": 281,
        "nTO": 22,
        "expR": 0.262,
        "pf": 1.44,
        "expRnet": 0.209,
        "pfNet": 1.33,
        "mfe_p25": 54.0,
        "mfe_p50": 188.0,
        "mfe_p75": 935.0,
        "winnerMAE_p75": 180.0,
        "winnerMAE_p90": 2739.800000000001,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -262.5,
        "revAfterSL_rate": 63.0,
        "ci90": {
          "expR": 0.262,
          "ci90": [
            0.12,
            0.436
          ],
          "p_mean_le_0": 0.002,
          "expRnet": 0.209,
          "ci90net": [
            0.065,
            0.386
          ],
          "p_net_le_0": 0.008,
          "n": 471,
          "days": 33,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 386,
        "wrTP1": 36.3,
        "nSL": 228,
        "nTO": 18,
        "expR": 0.294,
        "pf": 1.48,
        "expRnet": 0.239,
        "pfNet": 1.37,
        "mfe_p25": 53.0,
        "mfe_p50": 171.0,
        "mfe_p75": 939.0,
        "winnerMAE_p75": 184.5,
        "winnerMAE_p90": 2732.4000000000005,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -257.5,
        "revAfterSL_rate": 61.8,
        "ci90": {
          "expR": 0.294,
          "ci90": [
            0.113,
            0.501
          ],
          "p_mean_le_0": 0.002,
          "expRnet": 0.239,
          "ci90net": [
            0.054,
            0.448
          ],
          "p_net_le_0": 0.013,
          "n": 369,
          "days": 33,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 345,
        "wrTP1": 35.4,
        "nSL": 208,
        "nTO": 15,
        "expR": 0.3,
        "pf": 1.48,
        "expRnet": 0.243,
        "pfNet": 1.37,
        "mfe_p25": 53.5,
        "mfe_p50": 170.0,
        "mfe_p75": 959.0,
        "winnerMAE_p75": 159.5,
        "winnerMAE_p90": 2642.100000000001,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -251.0,
        "revAfterSL_rate": 59.6,
        "ci90": {
          "expR": 0.3,
          "ci90": [
            0.086,
            0.531
          ],
          "p_mean_le_0": 0.007,
          "expRnet": 0.243,
          "ci90net": [
            0.028,
            0.479
          ],
          "p_net_le_0": 0.028,
          "n": 331,
          "days": 32,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 271,
        "wrTP1": 31.7,
        "nSL": 173,
        "nTO": 12,
        "expR": 0.276,
        "pf": 1.41,
        "expRnet": 0.219,
        "pfNet": 1.31,
        "mfe_p25": 61.75,
        "mfe_p50": 154.0,
        "mfe_p75": 880.5,
        "winnerMAE_p75": 93.0,
        "winnerMAE_p90": 1237.0,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -202.0,
        "revAfterSL_rate": 57.8,
        "ci90": {
          "expR": 0.276,
          "ci90": [
            0.027,
            0.549
          ],
          "p_mean_le_0": 0.032,
          "expRnet": 0.219,
          "ci90net": [
            -0.032,
            0.497
          ],
          "p_net_le_0": 0.085,
          "n": 260,
          "days": 32,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 165,
        "wrTP1": 29.7,
        "nSL": 108,
        "nTO": 8,
        "expR": 0.401,
        "pf": 1.59,
        "expRnet": 0.346,
        "pfNet": 1.48,
        "mfe_p25": 62.5,
        "mfe_p50": 173.0,
        "mfe_p75": 842.5,
        "winnerMAE_p75": 55.0,
        "winnerMAE_p90": 1541.600000000003,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -202.0,
        "revAfterSL_rate": 48.1,
        "ci90": {
          "expR": 0.401,
          "ci90": [
            0.039,
            0.822
          ],
          "p_mean_le_0": 0.031,
          "expRnet": 0.346,
          "ci90net": [
            -0.016,
            0.77
          ],
          "p_net_le_0": 0.063,
          "n": 158,
          "days": 32,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "2/RETEST/LONG": {
    "baseline": {
      "n": 9579,
      "wrTP1": 48.5,
      "nSL": 4483,
      "nTO": 452,
      "expR": 0.029,
      "pf": 1.06,
      "expRnet": -0.113,
      "pfNet": 0.8,
      "mfe_p25": 9.0,
      "mfe_p50": 20.0,
      "mfe_p75": 44.0,
      "winnerMAE_p75": 13.0,
      "winnerMAE_p90": 30.0,
      "loserMFEbeforeSL_p50": 4.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -17.0,
      "revAfterSL_rate": 40.1,
      "ci90": {
        "expR": 0.029,
        "ci90": [
          -0.005,
          0.063
        ],
        "p_mean_le_0": 0.081,
        "expRnet": -0.113,
        "ci90net": [
          -0.146,
          -0.079
        ],
        "p_net_le_0": 1.0,
        "n": 9297,
        "days": 75,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 4446,
        "wrTP1": 32.1,
        "nSL": 2701,
        "nTO": 318,
        "expR": 0.022,
        "pf": 1.04,
        "expRnet": -0.13,
        "pfNet": 0.82,
        "mfe_p25": 12.0,
        "mfe_p50": 26.0,
        "mfe_p75": 57.0,
        "winnerMAE_p75": 12.0,
        "winnerMAE_p90": 27.0,
        "loserMFEbeforeSL_p50": 6.0,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -16.0,
        "revAfterSL_rate": 32.7,
        "ci90": {
          "expR": 0.022,
          "ci90": [
            -0.04,
            0.086
          ],
          "p_mean_le_0": 0.27,
          "expRnet": -0.13,
          "ci90net": [
            -0.191,
            -0.067
          ],
          "p_net_le_0": 1.0,
          "n": 4283,
          "days": 74,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 3625,
        "wrTP1": 28.7,
        "nSL": 2295,
        "nTO": 288,
        "expR": 0.015,
        "pf": 1.02,
        "expRnet": -0.14,
        "pfNet": 0.82,
        "mfe_p25": 12.0,
        "mfe_p50": 27.0,
        "mfe_p75": 58.0,
        "winnerMAE_p75": 11.75,
        "winnerMAE_p90": 23.0,
        "loserMFEbeforeSL_p50": 6.0,
        "bars_win_p50": 5.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -16.0,
        "revAfterSL_rate": 30.3,
        "ci90": {
          "expR": 0.015,
          "ci90": [
            -0.057,
            0.087
          ],
          "p_mean_le_0": 0.371,
          "expRnet": -0.14,
          "ci90net": [
            -0.211,
            -0.067
          ],
          "p_net_le_0": 0.999,
          "n": 3483,
          "days": 71,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 3287,
        "wrTP1": 27.5,
        "nSL": 2113,
        "nTO": 271,
        "expR": 0.018,
        "pf": 1.03,
        "expRnet": -0.137,
        "pfNet": 0.82,
        "mfe_p25": 12.0,
        "mfe_p50": 27.0,
        "mfe_p75": 60.0,
        "winnerMAE_p75": 11.0,
        "winnerMAE_p90": 24.0,
        "loserMFEbeforeSL_p50": 6.0,
        "bars_win_p50": 5.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -16.0,
        "revAfterSL_rate": 29.4,
        "ci90": {
          "expR": 0.018,
          "ci90": [
            -0.054,
            0.094
          ],
          "p_mean_le_0": 0.328,
          "expRnet": -0.137,
          "ci90net": [
            -0.207,
            -0.064
          ],
          "p_net_le_0": 0.998,
          "n": 3157,
          "days": 70,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 2737,
        "wrTP1": 24.6,
        "nSL": 1812,
        "nTO": 252,
        "expR": 0.009,
        "pf": 1.01,
        "expRnet": -0.147,
        "pfNet": 0.82,
        "mfe_p25": 12.0,
        "mfe_p50": 27.0,
        "mfe_p75": 61.0,
        "winnerMAE_p75": 11.0,
        "winnerMAE_p90": 24.0,
        "loserMFEbeforeSL_p50": 7.0,
        "bars_win_p50": 6.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -16.0,
        "revAfterSL_rate": 26.8,
        "ci90": {
          "expR": 0.009,
          "ci90": [
            -0.078,
            0.098
          ],
          "p_mean_le_0": 0.429,
          "expRnet": -0.147,
          "ci90net": [
            -0.233,
            -0.06
          ],
          "p_net_le_0": 0.998,
          "n": 2621,
          "days": 70,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 1719,
        "wrTP1": 19.5,
        "nSL": 1189,
        "nTO": 194,
        "expR": 0.022,
        "pf": 1.03,
        "expRnet": -0.136,
        "pfNet": 0.84,
        "mfe_p25": 13.0,
        "mfe_p50": 30.0,
        "mfe_p75": 67.25,
        "winnerMAE_p75": 11.0,
        "winnerMAE_p90": 22.0,
        "loserMFEbeforeSL_p50": 7.0,
        "bars_win_p50": 7.0,
        "bars_loss_p50": 4.0,
        "entryZoneTk_p50": -16.0,
        "revAfterSL_rate": 21.3,
        "ci90": {
          "expR": 0.022,
          "ci90": [
            -0.093,
            0.139
          ],
          "p_mean_le_0": 0.38,
          "expRnet": -0.136,
          "ci90net": [
            -0.247,
            -0.021
          ],
          "p_net_le_0": 0.975,
          "n": 1636,
          "days": 69,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "2/RETEST/SHORT": {
    "baseline": {
      "n": 7800,
      "wrTP1": 49.7,
      "nSL": 3585,
      "nTO": 339,
      "expR": 0.056,
      "pf": 1.12,
      "expRnet": -0.051,
      "pfNet": 0.9,
      "mfe_p25": 12.0,
      "mfe_p50": 26.0,
      "mfe_p75": 57.0,
      "winnerMAE_p75": 17.0,
      "winnerMAE_p90": 37.0,
      "loserMFEbeforeSL_p50": 5.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -21.0,
      "revAfterSL_rate": 42.2,
      "ci90": {
        "expR": 0.056,
        "ci90": [
          0.024,
          0.087
        ],
        "p_mean_le_0": 0.001,
        "expRnet": -0.051,
        "ci90net": [
          -0.083,
          -0.021
        ],
        "p_net_le_0": 0.998,
        "n": 7590,
        "days": 70,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 3633,
        "wrTP1": 33.0,
        "nSL": 2198,
        "nTO": 235,
        "expR": 0.039,
        "pf": 1.06,
        "expRnet": -0.072,
        "pfNet": 0.9,
        "mfe_p25": 17.0,
        "mfe_p50": 37.0,
        "mfe_p75": 76.0,
        "winnerMAE_p75": 19.0,
        "winnerMAE_p90": 39.0,
        "loserMFEbeforeSL_p50": 8.0,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -21.0,
        "revAfterSL_rate": 34.3,
        "ci90": {
          "expR": 0.039,
          "ci90": [
            -0.016,
            0.091
          ],
          "p_mean_le_0": 0.131,
          "expRnet": -0.072,
          "ci90net": [
            -0.127,
            -0.019
          ],
          "p_net_le_0": 0.981,
          "n": 3515,
          "days": 67,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 2952,
        "wrTP1": 29.3,
        "nSL": 1879,
        "nTO": 208,
        "expR": 0.023,
        "pf": 1.03,
        "expRnet": -0.088,
        "pfNet": 0.88,
        "mfe_p25": 18.0,
        "mfe_p50": 39.0,
        "mfe_p75": 80.0,
        "winnerMAE_p75": 18.0,
        "winnerMAE_p90": 36.0,
        "loserMFEbeforeSL_p50": 9.0,
        "bars_win_p50": 5.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -21.0,
        "revAfterSL_rate": 31.7,
        "ci90": {
          "expR": 0.023,
          "ci90": [
            -0.042,
            0.089
          ],
          "p_mean_le_0": 0.286,
          "expRnet": -0.088,
          "ci90net": [
            -0.153,
            -0.021
          ],
          "p_net_le_0": 0.987,
          "n": 2855,
          "days": 66,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 2668,
        "wrTP1": 27.8,
        "nSL": 1732,
        "nTO": 195,
        "expR": 0.017,
        "pf": 1.03,
        "expRnet": -0.093,
        "pfNet": 0.88,
        "mfe_p25": 18.0,
        "mfe_p50": 40.0,
        "mfe_p75": 81.0,
        "winnerMAE_p75": 18.0,
        "winnerMAE_p90": 36.0,
        "loserMFEbeforeSL_p50": 9.0,
        "bars_win_p50": 5.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -21.0,
        "revAfterSL_rate": 30.1,
        "ci90": {
          "expR": 0.017,
          "ci90": [
            -0.056,
            0.085
          ],
          "p_mean_le_0": 0.354,
          "expRnet": -0.093,
          "ci90net": [
            -0.167,
            -0.025
          ],
          "p_net_le_0": 0.986,
          "n": 2582,
          "days": 65,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 2211,
        "wrTP1": 25.5,
        "nSL": 1477,
        "nTO": 171,
        "expR": 0.019,
        "pf": 1.03,
        "expRnet": -0.091,
        "pfNet": 0.88,
        "mfe_p25": 19.0,
        "mfe_p50": 41.0,
        "mfe_p75": 85.0,
        "winnerMAE_p75": 19.0,
        "winnerMAE_p90": 36.0,
        "loserMFEbeforeSL_p50": 10.0,
        "bars_win_p50": 6.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -22.0,
        "revAfterSL_rate": 27.8,
        "ci90": {
          "expR": 0.019,
          "ci90": [
            -0.057,
            0.095
          ],
          "p_mean_le_0": 0.357,
          "expRnet": -0.091,
          "ci90net": [
            -0.168,
            -0.015
          ],
          "p_net_le_0": 0.974,
          "n": 2141,
          "days": 62,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 1424,
        "wrTP1": 20.4,
        "nSL": 995,
        "nTO": 138,
        "expR": 0.026,
        "pf": 1.04,
        "expRnet": -0.086,
        "pfNet": 0.89,
        "mfe_p25": 20.0,
        "mfe_p50": 44.0,
        "mfe_p75": 98.0,
        "winnerMAE_p75": 18.0,
        "winnerMAE_p90": 36.0,
        "loserMFEbeforeSL_p50": 11.0,
        "bars_win_p50": 7.0,
        "bars_loss_p50": 4.0,
        "entryZoneTk_p50": -22.0,
        "revAfterSL_rate": 22.8,
        "ci90": {
          "expR": 0.026,
          "ci90": [
            -0.078,
            0.144
          ],
          "p_mean_le_0": 0.357,
          "expRnet": -0.086,
          "ci90net": [
            -0.188,
            0.033
          ],
          "p_net_le_0": 0.898,
          "n": 1376,
          "days": 62,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "29/RETEST/LONG": {
    "baseline": {
      "n": 684,
      "wrTP1": 56.6,
      "nSL": 263,
      "nTO": 34,
      "expR": 0.279,
      "pf": 1.69,
      "expRnet": 0.239,
      "pfNet": 1.57,
      "mfe_p25": 48.0,
      "mfe_p50": 158.0,
      "mfe_p75": 937.75,
      "winnerMAE_p75": 298.0,
      "winnerMAE_p90": 6928.000000000022,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -167.5,
      "revAfterSL_rate": 67.3,
      "ci90": {
        "expR": 0.279,
        "ci90": [
          0.178,
          0.383
        ],
        "p_mean_le_0": 0.0,
        "expRnet": 0.239,
        "ci90net": [
          0.138,
          0.344
        ],
        "p_net_le_0": 0.0,
        "n": 650,
        "days": 32,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 259,
        "wrTP1": 41.7,
        "nSL": 131,
        "nTO": 20,
        "expR": 0.432,
        "pf": 1.79,
        "expRnet": 0.383,
        "pfNet": 1.66,
        "mfe_p25": 57.5,
        "mfe_p50": 214.0,
        "mfe_p75": 1299.0,
        "winnerMAE_p75": 347.0,
        "winnerMAE_p90": 6428.299999999996,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -137.0,
        "revAfterSL_rate": 62.6,
        "ci90": {
          "expR": 0.432,
          "ci90": [
            0.233,
            0.613
          ],
          "p_mean_le_0": 0.0,
          "expRnet": 0.383,
          "ci90net": [
            0.185,
            0.565
          ],
          "p_net_le_0": 0.002,
          "n": 239,
          "days": 32,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 215,
        "wrTP1": 37.2,
        "nSL": 116,
        "nTO": 19,
        "expR": 0.387,
        "pf": 1.65,
        "expRnet": 0.336,
        "pfNet": 1.54,
        "mfe_p25": 56.75,
        "mfe_p50": 206.5,
        "mfe_p75": 1389.5,
        "winnerMAE_p75": 347.0,
        "winnerMAE_p90": 5407.700000000006,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -122.0,
        "revAfterSL_rate": 60.3,
        "ci90": {
          "expR": 0.387,
          "ci90": [
            0.163,
            0.586
          ],
          "p_mean_le_0": 0.001,
          "expRnet": 0.336,
          "ci90net": [
            0.115,
            0.532
          ],
          "p_net_le_0": 0.004,
          "n": 196,
          "days": 31,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 193,
        "wrTP1": 35.8,
        "nSL": 107,
        "nTO": 17,
        "expR": 0.39,
        "pf": 1.64,
        "expRnet": 0.34,
        "pfNet": 1.53,
        "mfe_p25": 57.0,
        "mfe_p50": 219.5,
        "mfe_p75": 1629.75,
        "winnerMAE_p75": 401.0,
        "winnerMAE_p90": 6396.200000000006,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -136.0,
        "revAfterSL_rate": 57.9,
        "ci90": {
          "expR": 0.39,
          "ci90": [
            0.143,
            0.614
          ],
          "p_mean_le_0": 0.003,
          "expRnet": 0.34,
          "ci90net": [
            0.096,
            0.561
          ],
          "p_net_le_0": 0.007,
          "n": 176,
          "days": 30,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 168,
        "wrTP1": 33.9,
        "nSL": 96,
        "nTO": 15,
        "expR": 0.391,
        "pf": 1.62,
        "expRnet": 0.341,
        "pfNet": 1.52,
        "mfe_p25": 57.0,
        "mfe_p50": 218.0,
        "mfe_p75": 1311.0,
        "winnerMAE_p75": 333.0,
        "winnerMAE_p90": 6811.399999999997,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -130.0,
        "revAfterSL_rate": 57.3,
        "ci90": {
          "expR": 0.391,
          "ci90": [
            0.118,
            0.623
          ],
          "p_mean_le_0": 0.013,
          "expRnet": 0.341,
          "ci90net": [
            0.073,
            0.571
          ],
          "p_net_le_0": 0.02,
          "n": 153,
          "days": 29,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 103,
        "wrTP1": 28.2,
        "nSL": 65,
        "nTO": 9,
        "expR": 0.351,
        "pf": 1.51,
        "expRnet": 0.297,
        "pfNet": 1.41,
        "mfe_p25": 74.0,
        "mfe_p50": 230.0,
        "mfe_p75": 2287.25,
        "winnerMAE_p75": 389.0,
        "winnerMAE_p90": 6396.199999999998,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -112.0,
        "revAfterSL_rate": 66.2,
        "ci90": {
          "expR": 0.351,
          "ci90": [
            -0.037,
            0.69
          ],
          "p_mean_le_0": 0.074,
          "expRnet": 0.297,
          "ci90net": [
            -0.084,
            0.631
          ],
          "p_net_le_0": 0.105,
          "n": 94,
          "days": 26,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "29/RETEST/SHORT": {
    "baseline": {
      "n": 722,
      "wrTP1": 52.1,
      "nSL": 310,
      "nTO": 36,
      "expR": 0.158,
      "pf": 1.35,
      "expRnet": 0.115,
      "pfNet": 1.24,
      "mfe_p25": 47.0,
      "mfe_p50": 178.0,
      "mfe_p75": 1432.0,
      "winnerMAE_p75": 404.5,
      "winnerMAE_p90": 6791.5,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -260.0,
      "revAfterSL_rate": 78.4,
      "ci90": {
        "expR": 0.158,
        "ci90": [
          0.093,
          0.226
        ],
        "p_mean_le_0": 0.0,
        "expRnet": 0.115,
        "ci90net": [
          0.049,
          0.187
        ],
        "p_net_le_0": 0.002,
        "n": 686,
        "days": 31,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 242,
        "wrTP1": 38.4,
        "nSL": 134,
        "nTO": 15,
        "expR": 0.314,
        "pf": 1.53,
        "expRnet": 0.26,
        "pfNet": 1.42,
        "mfe_p25": 61.5,
        "mfe_p50": 205.0,
        "mfe_p75": 1297.5,
        "winnerMAE_p75": 347.0,
        "winnerMAE_p90": 3129.2,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -237.0,
        "revAfterSL_rate": 69.4,
        "ci90": {
          "expR": 0.314,
          "ci90": [
            0.16,
            0.495
          ],
          "p_mean_le_0": 0.001,
          "expRnet": 0.26,
          "ci90net": [
            0.106,
            0.444
          ],
          "p_net_le_0": 0.002,
          "n": 227,
          "days": 31,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 194,
        "wrTP1": 35.6,
        "nSL": 116,
        "nTO": 9,
        "expR": 0.299,
        "pf": 1.48,
        "expRnet": 0.242,
        "pfNet": 1.36,
        "mfe_p25": 69.0,
        "mfe_p50": 209.0,
        "mfe_p75": 1617.0,
        "winnerMAE_p75": 292.0,
        "winnerMAE_p90": 2646.600000000002,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -258.5,
        "revAfterSL_rate": 69.8,
        "ci90": {
          "expR": 0.299,
          "ci90": [
            0.123,
            0.5
          ],
          "p_mean_le_0": 0.001,
          "expRnet": 0.242,
          "ci90net": [
            0.063,
            0.445
          ],
          "p_net_le_0": 0.006,
          "n": 185,
          "days": 31,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 177,
        "wrTP1": 33.9,
        "nSL": 109,
        "nTO": 8,
        "expR": 0.281,
        "pf": 1.44,
        "expRnet": 0.224,
        "pfNet": 1.33,
        "mfe_p25": 71.0,
        "mfe_p50": 213.0,
        "mfe_p75": 2103.0,
        "winnerMAE_p75": 299.75,
        "winnerMAE_p90": 2577.300000000001,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -261.0,
        "revAfterSL_rate": 70.6,
        "ci90": {
          "expR": 0.281,
          "ci90": [
            0.092,
            0.509
          ],
          "p_mean_le_0": 0.003,
          "expRnet": 0.224,
          "ci90net": [
            0.034,
            0.458
          ],
          "p_net_le_0": 0.024,
          "n": 169,
          "days": 30,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 147,
        "wrTP1": 32.0,
        "nSL": 93,
        "nTO": 7,
        "expR": 0.31,
        "pf": 1.47,
        "expRnet": 0.253,
        "pfNet": 1.36,
        "mfe_p25": 75.75,
        "mfe_p50": 212.0,
        "mfe_p75": 2239.5,
        "winnerMAE_p75": 260.5,
        "winnerMAE_p90": 1170.6,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -261.0,
        "revAfterSL_rate": 68.8,
        "ci90": {
          "expR": 0.31,
          "ci90": [
            0.071,
            0.578
          ],
          "p_mean_le_0": 0.013,
          "expRnet": 0.253,
          "ci90net": [
            0.011,
            0.524
          ],
          "p_net_le_0": 0.038,
          "n": 140,
          "days": 29,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 101,
        "wrTP1": 29.7,
        "nSL": 66,
        "nTO": 5,
        "expR": 0.353,
        "pf": 1.51,
        "expRnet": 0.286,
        "pfNet": 1.39,
        "mfe_p25": 70.5,
        "mfe_p50": 206.0,
        "mfe_p75": 1226.75,
        "winnerMAE_p75": 175.75,
        "winnerMAE_p90": 560.400000000001,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -236.0,
        "revAfterSL_rate": 69.7,
        "ci90": {
          "expR": 0.353,
          "ci90": [
            0.034,
            0.758
          ],
          "p_mean_le_0": 0.034,
          "expRnet": 0.286,
          "ci90net": [
            -0.033,
            0.687
          ],
          "p_net_le_0": 0.076,
          "n": 96,
          "days": 27,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "3/RETEST/LONG": {
    "baseline": {
      "n": 4756,
      "wrTP1": 53.0,
      "nSL": 2099,
      "nTO": 138,
      "expR": 0.09,
      "pf": 1.2,
      "expRnet": -0.015,
      "pfNet": 0.97,
      "mfe_p25": 13.0,
      "mfe_p50": 26.0,
      "mfe_p75": 57.0,
      "winnerMAE_p75": 18.0,
      "winnerMAE_p90": 41.0,
      "loserMFEbeforeSL_p50": 3.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 2.0,
      "entryZoneTk_p50": -25.0,
      "revAfterSL_rate": 51.0,
      "ci90": {
        "expR": 0.09,
        "ci90": [
          0.053,
          0.125
        ],
        "p_mean_le_0": 0.0,
        "expRnet": -0.015,
        "ci90net": [
          -0.05,
          0.017
        ],
        "p_net_le_0": 0.757,
        "n": 4649,
        "days": 28,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 1835,
        "wrTP1": 38.7,
        "nSL": 1039,
        "nTO": 85,
        "expR": 0.138,
        "pf": 1.24,
        "expRnet": 0.025,
        "pfNet": 1.04,
        "mfe_p25": 18.0,
        "mfe_p50": 37.0,
        "mfe_p75": 77.0,
        "winnerMAE_p75": 17.0,
        "winnerMAE_p90": 42.0,
        "loserMFEbeforeSL_p50": 6.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -24.0,
        "revAfterSL_rate": 44.6,
        "ci90": {
          "expR": 0.138,
          "ci90": [
            0.07,
            0.201
          ],
          "p_mean_le_0": 0.001,
          "expRnet": 0.025,
          "ci90net": [
            -0.04,
            0.087
          ],
          "p_net_le_0": 0.255,
          "n": 1781,
          "days": 28,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 1422,
        "wrTP1": 36.1,
        "nSL": 833,
        "nTO": 75,
        "expR": 0.151,
        "pf": 1.25,
        "expRnet": 0.038,
        "pfNet": 1.06,
        "mfe_p25": 20.0,
        "mfe_p50": 38.0,
        "mfe_p75": 85.0,
        "winnerMAE_p75": 15.0,
        "winnerMAE_p90": 38.69999999999999,
        "loserMFEbeforeSL_p50": 6.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -24.0,
        "revAfterSL_rate": 42.5,
        "ci90": {
          "expR": 0.151,
          "ci90": [
            0.075,
            0.22
          ],
          "p_mean_le_0": 0.001,
          "expRnet": 0.038,
          "ci90net": [
            -0.036,
            0.105
          ],
          "p_net_le_0": 0.191,
          "n": 1377,
          "days": 27,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 1227,
        "wrTP1": 34.8,
        "nSL": 733,
        "nTO": 67,
        "expR": 0.153,
        "pf": 1.25,
        "expRnet": 0.041,
        "pfNet": 1.06,
        "mfe_p25": 20.0,
        "mfe_p50": 39.0,
        "mfe_p75": 86.0,
        "winnerMAE_p75": 16.0,
        "winnerMAE_p90": 42.0,
        "loserMFEbeforeSL_p50": 7.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -24.0,
        "revAfterSL_rate": 40.8,
        "ci90": {
          "expR": 0.153,
          "ci90": [
            0.072,
            0.236
          ],
          "p_mean_le_0": 0.001,
          "expRnet": 0.041,
          "ci90net": [
            -0.039,
            0.122
          ],
          "p_net_le_0": 0.196,
          "n": 1188,
          "days": 27,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 923,
        "wrTP1": 32.4,
        "nSL": 570,
        "nTO": 54,
        "expR": 0.171,
        "pf": 1.27,
        "expRnet": 0.057,
        "pfNet": 1.08,
        "mfe_p25": 21.0,
        "mfe_p50": 40.0,
        "mfe_p75": 86.0,
        "winnerMAE_p75": 15.0,
        "winnerMAE_p90": 41.19999999999999,
        "loserMFEbeforeSL_p50": 7.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -23.0,
        "revAfterSL_rate": 37.2,
        "ci90": {
          "expR": 0.171,
          "ci90": [
            0.066,
            0.282
          ],
          "p_mean_le_0": 0.004,
          "expRnet": 0.057,
          "ci90net": [
            -0.046,
            0.164
          ],
          "p_net_le_0": 0.199,
          "n": 893,
          "days": 26,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 474,
        "wrTP1": 30.2,
        "nSL": 293,
        "nTO": 38,
        "expR": 0.294,
        "pf": 1.46,
        "expRnet": 0.183,
        "pfNet": 1.26,
        "mfe_p25": 25.0,
        "mfe_p50": 45.0,
        "mfe_p75": 88.0,
        "winnerMAE_p75": 14.5,
        "winnerMAE_p90": 29.599999999999994,
        "loserMFEbeforeSL_p50": 9.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -22.5,
        "revAfterSL_rate": 30.4,
        "ci90": {
          "expR": 0.294,
          "ci90": [
            0.154,
            0.442
          ],
          "p_mean_le_0": 0.001,
          "expRnet": 0.183,
          "ci90net": [
            0.044,
            0.331
          ],
          "p_net_le_0": 0.014,
          "n": 456,
          "days": 26,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "3/RETEST/SHORT": {
    "baseline": {
      "n": 4186,
      "wrTP1": 54.2,
      "nSL": 1793,
      "nTO": 123,
      "expR": 0.122,
      "pf": 1.28,
      "expRnet": 0.016,
      "pfNet": 1.03,
      "mfe_p25": 13.0,
      "mfe_p50": 27.0,
      "mfe_p75": 60.5,
      "winnerMAE_p75": 21.0,
      "winnerMAE_p90": 47.100000000000136,
      "loserMFEbeforeSL_p50": 1.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 2.0,
      "entryZoneTk_p50": -29.0,
      "revAfterSL_rate": 55.1,
      "ci90": {
        "expR": 0.122,
        "ci90": [
          0.084,
          0.163
        ],
        "p_mean_le_0": 0.0,
        "expRnet": 0.016,
        "ci90net": [
          -0.024,
          0.057
        ],
        "p_net_le_0": 0.252,
        "n": 4091,
        "days": 28,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 1652,
        "wrTP1": 41.2,
        "nSL": 889,
        "nTO": 82,
        "expR": 0.192,
        "pf": 1.34,
        "expRnet": 0.079,
        "pfNet": 1.13,
        "mfe_p25": 18.0,
        "mfe_p50": 36.0,
        "mfe_p75": 83.0,
        "winnerMAE_p75": 21.0,
        "winnerMAE_p90": 45.0,
        "loserMFEbeforeSL_p50": 4.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -29.0,
        "revAfterSL_rate": 48.0,
        "ci90": {
          "expR": 0.192,
          "ci90": [
            0.125,
            0.261
          ],
          "p_mean_le_0": 0.0,
          "expRnet": 0.079,
          "ci90net": [
            0.01,
            0.148
          ],
          "p_net_le_0": 0.031,
          "n": 1596,
          "days": 28,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 1237,
        "wrTP1": 36.6,
        "nSL": 714,
        "nTO": 70,
        "expR": 0.168,
        "pf": 1.28,
        "expRnet": 0.055,
        "pfNet": 1.08,
        "mfe_p25": 19.0,
        "mfe_p50": 39.0,
        "mfe_p75": 89.0,
        "winnerMAE_p75": 22.0,
        "winnerMAE_p90": 49.80000000000001,
        "loserMFEbeforeSL_p50": 5.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -29.0,
        "revAfterSL_rate": 47.1,
        "ci90": {
          "expR": 0.168,
          "ci90": [
            0.088,
            0.249
          ],
          "p_mean_le_0": 0.0,
          "expRnet": 0.055,
          "ci90net": [
            -0.026,
            0.137
          ],
          "p_net_le_0": 0.14,
          "n": 1191,
          "days": 28,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 1086,
        "wrTP1": 34.4,
        "nSL": 646,
        "nTO": 66,
        "expR": 0.15,
        "pf": 1.24,
        "expRnet": 0.037,
        "pfNet": 1.05,
        "mfe_p25": 19.0,
        "mfe_p50": 39.5,
        "mfe_p75": 89.0,
        "winnerMAE_p75": 21.75,
        "winnerMAE_p90": 45.69999999999999,
        "loserMFEbeforeSL_p50": 5.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -29.0,
        "revAfterSL_rate": 45.2,
        "ci90": {
          "expR": 0.15,
          "ci90": [
            0.062,
            0.242
          ],
          "p_mean_le_0": 0.002,
          "expRnet": 0.037,
          "ci90net": [
            -0.055,
            0.13
          ],
          "p_net_le_0": 0.259,
          "n": 1044,
          "days": 28,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 828,
        "wrTP1": 31.6,
        "nSL": 507,
        "nTO": 59,
        "expR": 0.158,
        "pf": 1.25,
        "expRnet": 0.047,
        "pfNet": 1.07,
        "mfe_p25": 21.0,
        "mfe_p50": 42.0,
        "mfe_p75": 94.0,
        "winnerMAE_p75": 21.75,
        "winnerMAE_p90": 52.0,
        "loserMFEbeforeSL_p50": 5.0,
        "bars_win_p50": 3.5,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -29.5,
        "revAfterSL_rate": 43.2,
        "ci90": {
          "expR": 0.158,
          "ci90": [
            0.06,
            0.269
          ],
          "p_mean_le_0": 0.003,
          "expRnet": 0.047,
          "ci90net": [
            -0.052,
            0.158
          ],
          "p_net_le_0": 0.228,
          "n": 793,
          "days": 28,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 415,
        "wrTP1": 26.0,
        "nSL": 270,
        "nTO": 37,
        "expR": 0.178,
        "pf": 1.26,
        "expRnet": 0.069,
        "pfNet": 1.09,
        "mfe_p25": 23.0,
        "mfe_p50": 46.0,
        "mfe_p75": 101.5,
        "winnerMAE_p75": 21.25,
        "winnerMAE_p90": 46.89999999999999,
        "loserMFEbeforeSL_p50": 8.5,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -33.0,
        "revAfterSL_rate": 34.4,
        "ci90": {
          "expR": 0.178,
          "ci90": [
            0.02,
            0.349
          ],
          "p_mean_le_0": 0.033,
          "expRnet": 0.069,
          "ci90net": [
            -0.088,
            0.238
          ],
          "p_net_le_0": 0.245,
          "n": 399,
          "days": 26,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "5/RETEST/LONG": {
    "baseline": {
      "n": 5580,
      "wrTP1": 53.1,
      "nSL": 2427,
      "nTO": 191,
      "expR": 0.104,
      "pf": 1.23,
      "expRnet": 0.039,
      "pfNet": 1.08,
      "mfe_p25": 22.0,
      "mfe_p50": 75.0,
      "mfe_p75": 598.25,
      "winnerMAE_p75": 134.0,
      "winnerMAE_p90": 2697.900000000001,
      "loserMFEbeforeSL_p50": 2.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 2.0,
      "entryZoneTk_p50": -87.0,
      "revAfterSL_rate": 54.0,
      "ci90": {
        "expR": 0.104,
        "ci90": [
          0.071,
          0.137
        ],
        "p_mean_le_0": 0.0,
        "expRnet": 0.039,
        "ci90net": [
          0.005,
          0.071
        ],
        "p_net_le_0": 0.029,
        "n": 5424,
        "days": 79,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 2287,
        "wrTP1": 36.1,
        "nSL": 1332,
        "nTO": 130,
        "expR": 0.128,
        "pf": 1.21,
        "expRnet": 0.049,
        "pfNet": 1.07,
        "mfe_p25": 28.0,
        "mfe_p50": 84.0,
        "mfe_p75": 624.0,
        "winnerMAE_p75": 84.0,
        "winnerMAE_p90": 1890.4000000000035,
        "loserMFEbeforeSL_p50": 4.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -61.0,
        "revAfterSL_rate": 47.5,
        "ci90": {
          "expR": 0.128,
          "ci90": [
            0.062,
            0.194
          ],
          "p_mean_le_0": 0.002,
          "expRnet": 0.049,
          "ci90net": [
            -0.018,
            0.112
          ],
          "p_net_le_0": 0.101,
          "n": 2190,
          "days": 77,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 1840,
        "wrTP1": 33.9,
        "nSL": 1099,
        "nTO": 118,
        "expR": 0.149,
        "pf": 1.24,
        "expRnet": 0.066,
        "pfNet": 1.1,
        "mfe_p25": 28.0,
        "mfe_p50": 80.0,
        "mfe_p75": 605.5,
        "winnerMAE_p75": 66.5,
        "winnerMAE_p90": 1568.800000000001,
        "loserMFEbeforeSL_p50": 5.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -54.0,
        "revAfterSL_rate": 44.8,
        "ci90": {
          "expR": 0.149,
          "ci90": [
            0.072,
            0.227
          ],
          "p_mean_le_0": 0.001,
          "expRnet": 0.066,
          "ci90net": [
            -0.011,
            0.144
          ],
          "p_net_le_0": 0.08,
          "n": 1755,
          "days": 77,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 1679,
        "wrTP1": 32.0,
        "nSL": 1031,
        "nTO": 111,
        "expR": 0.135,
        "pf": 1.21,
        "expRnet": 0.052,
        "pfNet": 1.07,
        "mfe_p25": 29.0,
        "mfe_p50": 80.0,
        "mfe_p75": 622.0,
        "winnerMAE_p75": 70.0,
        "winnerMAE_p90": 1643.2000000000048,
        "loserMFEbeforeSL_p50": 5.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -53.0,
        "revAfterSL_rate": 43.4,
        "ci90": {
          "expR": 0.135,
          "ci90": [
            0.054,
            0.219
          ],
          "p_mean_le_0": 0.004,
          "expRnet": 0.052,
          "ci90net": [
            -0.029,
            0.136
          ],
          "p_net_le_0": 0.146,
          "n": 1601,
          "days": 77,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 1370,
        "wrTP1": 30.1,
        "nSL": 864,
        "nTO": 93,
        "expR": 0.141,
        "pf": 1.21,
        "expRnet": 0.056,
        "pfNet": 1.08,
        "mfe_p25": 29.0,
        "mfe_p50": 83.0,
        "mfe_p75": 608.0,
        "winnerMAE_p75": 66.0,
        "winnerMAE_p90": 1500.6,
        "loserMFEbeforeSL_p50": 6.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -51.0,
        "revAfterSL_rate": 41.8,
        "ci90": {
          "expR": 0.141,
          "ci90": [
            0.04,
            0.233
          ],
          "p_mean_le_0": 0.009,
          "expRnet": 0.056,
          "ci90net": [
            -0.041,
            0.148
          ],
          "p_net_le_0": 0.174,
          "n": 1309,
          "days": 77,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 842,
        "wrTP1": 22.9,
        "nSL": 578,
        "nTO": 71,
        "expR": 0.07,
        "pf": 1.1,
        "expRnet": -0.019,
        "pfNet": 0.98,
        "mfe_p25": 29.0,
        "mfe_p50": 78.0,
        "mfe_p75": 529.0,
        "winnerMAE_p75": 61.0,
        "winnerMAE_p90": 1354.8000000000002,
        "loserMFEbeforeSL_p50": 9.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -46.5,
        "revAfterSL_rate": 33.7,
        "ci90": {
          "expR": 0.07,
          "ci90": [
            -0.062,
            0.199
          ],
          "p_mean_le_0": 0.185,
          "expRnet": -0.019,
          "ci90net": [
            -0.152,
            0.109
          ],
          "p_net_le_0": 0.586,
          "n": 801,
          "days": 74,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "5/RETEST/SHORT": {
    "baseline": {
      "n": 4400,
      "wrTP1": 54.2,
      "nSL": 1837,
      "nTO": 176,
      "expR": 0.122,
      "pf": 1.28,
      "expRnet": 0.067,
      "pfNet": 1.15,
      "mfe_p25": 26.0,
      "mfe_p50": 78.0,
      "mfe_p75": 545.5,
      "winnerMAE_p75": 115.0,
      "winnerMAE_p90": 2384.4,
      "loserMFEbeforeSL_p50": 2.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 2.0,
      "entryZoneTk_p50": -85.0,
      "revAfterSL_rate": 53.7,
      "ci90": {
        "expR": 0.122,
        "ci90": [
          0.085,
          0.16
        ],
        "p_mean_le_0": 0.0,
        "expRnet": 0.067,
        "ci90net": [
          0.025,
          0.107
        ],
        "p_net_le_0": 0.004,
        "n": 4247,
        "days": 79,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.0": {
        "n": 1792,
        "wrTP1": 36.0,
        "nSL": 1035,
        "nTO": 112,
        "expR": 0.134,
        "pf": 1.22,
        "expRnet": 0.066,
        "pfNet": 1.1,
        "mfe_p25": 32.0,
        "mfe_p50": 89.0,
        "mfe_p75": 595.25,
        "winnerMAE_p75": 98.0,
        "winnerMAE_p90": 2260.4000000000024,
        "loserMFEbeforeSL_p50": 6.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -70.0,
        "revAfterSL_rate": 46.5,
        "ci90": {
          "expR": 0.134,
          "ci90": [
            0.054,
            0.222
          ],
          "p_mean_le_0": 0.002,
          "expRnet": 0.066,
          "ci90net": [
            -0.018,
            0.157
          ],
          "p_net_le_0": 0.1,
          "n": 1702,
          "days": 75,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.2": {
        "n": 1444,
        "wrTP1": 32.5,
        "nSL": 879,
        "nTO": 95,
        "expR": 0.126,
        "pf": 1.2,
        "expRnet": 0.057,
        "pfNet": 1.08,
        "mfe_p25": 33.0,
        "mfe_p50": 88.5,
        "mfe_p75": 574.5,
        "winnerMAE_p75": 98.0,
        "winnerMAE_p90": 2168.600000000001,
        "loserMFEbeforeSL_p50": 8.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -65.0,
        "revAfterSL_rate": 44.0,
        "ci90": {
          "expR": 0.126,
          "ci90": [
            0.03,
            0.237
          ],
          "p_mean_le_0": 0.013,
          "expRnet": 0.057,
          "ci90net": [
            -0.042,
            0.172
          ],
          "p_net_le_0": 0.18,
          "n": 1370,
          "days": 74,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 1316,
        "wrTP1": 30.8,
        "nSL": 822,
        "nTO": 89,
        "expR": 0.103,
        "pf": 1.16,
        "expRnet": 0.034,
        "pfNet": 1.05,
        "mfe_p25": 33.0,
        "mfe_p50": 88.5,
        "mfe_p75": 571.5,
        "winnerMAE_p75": 95.0,
        "winnerMAE_p90": 2103.600000000002,
        "loserMFEbeforeSL_p50": 8.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -64.5,
        "revAfterSL_rate": 43.9,
        "ci90": {
          "expR": 0.103,
          "ci90": [
            0.003,
            0.21
          ],
          "p_mean_le_0": 0.044,
          "expRnet": 0.034,
          "ci90net": [
            -0.068,
            0.143
          ],
          "p_net_le_0": 0.324,
          "n": 1248,
          "days": 74,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 1050,
        "wrTP1": 28.2,
        "nSL": 669,
        "nTO": 85,
        "expR": 0.109,
        "pf": 1.16,
        "expRnet": 0.037,
        "pfNet": 1.05,
        "mfe_p25": 33.0,
        "mfe_p50": 82.5,
        "mfe_p75": 471.0,
        "winnerMAE_p75": 70.75,
        "winnerMAE_p90": 647.5,
        "loserMFEbeforeSL_p50": 9.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -57.5,
        "revAfterSL_rate": 40.1,
        "ci90": {
          "expR": 0.109,
          "ci90": [
            -0.003,
            0.238
          ],
          "p_mean_le_0": 0.054,
          "expRnet": 0.037,
          "ci90net": [
            -0.078,
            0.169
          ],
          "p_net_le_0": 0.319,
          "n": 986,
          "days": 73,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 653,
        "wrTP1": 22.2,
        "nSL": 443,
        "nTO": 65,
        "expR": 0.09,
        "pf": 1.12,
        "expRnet": 0.013,
        "pfNet": 1.02,
        "mfe_p25": 33.75,
        "mfe_p50": 81.5,
        "mfe_p75": 368.0,
        "winnerMAE_p75": 56.0,
        "winnerMAE_p90": 828.1999999999946,
        "loserMFEbeforeSL_p50": 13.0,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -53.0,
        "revAfterSL_rate": 35.9,
        "ci90": {
          "expR": 0.09,
          "ci90": [
            -0.066,
            0.266
          ],
          "p_mean_le_0": 0.186,
          "expRnet": 0.013,
          "ci90net": [
            -0.146,
            0.191
          ],
          "p_net_le_0": 0.478,
          "n": 608,
          "days": 73,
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
    "2026-W47",
    "2026-W48"
  ],
  "1/RETEST/LONG": {
    "baseline": {
      "n": 2475,
      "wrTP1": 43.7,
      "nSL": 1222,
      "nTO": 171,
      "expR": -0.031,
      "pf": 0.94,
      "expRnet": -0.155,
      "pfNet": 0.73,
      "mfe_p25": 9.0,
      "mfe_p50": 19.0,
      "mfe_p75": 49.0,
      "winnerMAE_p75": 14.0,
      "winnerMAE_p90": 33.0,
      "loserMFEbeforeSL_p50": 6.0,
      "bars_win_p50": 3.0,
      "bars_loss_p50": 5.0,
      "entryZoneTk_p50": -15.0,
      "revAfterSL_rate": 30.2,
      "ci90": {
        "expR": -0.031,
        "ci90": [
          -0.104,
          0.023
        ],
        "p_mean_le_0": 0.809,
        "expRnet": -0.155,
        "ci90net": [
          -0.211,
          -0.105
        ],
        "p_net_le_0": 1.0,
        "n": 2404,
        "days": 11,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 1080,
        "wrTP1": 25.6,
        "nSL": 685,
        "nTO": 118,
        "expR": -0.081,
        "pf": 0.88,
        "expRnet": -0.207,
        "pfNet": 0.72,
        "mfe_p25": 12.0,
        "mfe_p50": 25.0,
        "mfe_p75": 62.5,
        "winnerMAE_p75": 13.0,
        "winnerMAE_p90": 33.0,
        "loserMFEbeforeSL_p50": 9.0,
        "bars_win_p50": 8.0,
        "bars_loss_p50": 6.0,
        "entryZoneTk_p50": -16.0,
        "revAfterSL_rate": 19.4,
        "ci90": {
          "expR": -0.081,
          "ci90": [
            -0.233,
            0.023
          ],
          "p_mean_le_0": 0.88,
          "expRnet": -0.207,
          "ci90net": [
            -0.341,
            -0.111
          ],
          "p_net_le_0": 1.0,
          "n": 1047,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 973,
        "wrTP1": 23.2,
        "nSL": 633,
        "nTO": 114,
        "expR": -0.104,
        "pf": 0.85,
        "expRnet": -0.228,
        "pfNet": 0.7,
        "mfe_p25": 12.0,
        "mfe_p50": 26.0,
        "mfe_p75": 64.0,
        "winnerMAE_p75": 14.75,
        "winnerMAE_p90": 34.0,
        "loserMFEbeforeSL_p50": 9.0,
        "bars_win_p50": 9.0,
        "bars_loss_p50": 6.0,
        "entryZoneTk_p50": -16.0,
        "revAfterSL_rate": 17.7,
        "ci90": {
          "expR": -0.104,
          "ci90": [
            -0.25,
            0.001
          ],
          "p_mean_le_0": 0.949,
          "expRnet": -0.228,
          "ci90net": [
            -0.355,
            -0.136
          ],
          "p_net_le_0": 1.0,
          "n": 944,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 816,
        "wrTP1": 20.2,
        "nSL": 549,
        "nTO": 102,
        "expR": -0.126,
        "pf": 0.82,
        "expRnet": -0.248,
        "pfNet": 0.68,
        "mfe_p25": 12.0,
        "mfe_p50": 27.0,
        "mfe_p75": 64.0,
        "winnerMAE_p75": 12.0,
        "winnerMAE_p90": 29.599999999999994,
        "loserMFEbeforeSL_p50": 10.0,
        "bars_win_p50": 10.0,
        "bars_loss_p50": 6.0,
        "entryZoneTk_p50": -16.0,
        "revAfterSL_rate": 15.8,
        "ci90": {
          "expR": -0.126,
          "ci90": [
            -0.29,
            -0.003
          ],
          "p_mean_le_0": 0.954,
          "expRnet": -0.248,
          "ci90net": [
            -0.393,
            -0.136
          ],
          "p_net_le_0": 1.0,
          "n": 796,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 537,
        "wrTP1": 15.1,
        "nSL": 386,
        "nTO": 70,
        "expR": -0.164,
        "pf": 0.78,
        "expRnet": -0.286,
        "pfNet": 0.65,
        "mfe_p25": 12.0,
        "mfe_p50": 27.0,
        "mfe_p75": 66.5,
        "winnerMAE_p75": 12.0,
        "winnerMAE_p90": 45.0,
        "loserMFEbeforeSL_p50": 10.0,
        "bars_win_p50": 12.0,
        "bars_loss_p50": 7.0,
        "entryZoneTk_p50": -16.0,
        "revAfterSL_rate": 10.1,
        "ci90": {
          "expR": -0.164,
          "ci90": [
            -0.325,
            -0.007
          ],
          "p_mean_le_0": 0.955,
          "expRnet": -0.286,
          "ci90net": [
            -0.43,
            -0.136
          ],
          "p_net_le_0": 0.994,
          "n": 527,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "1/RETEST/SHORT": {
    "baseline": {
      "n": 4271,
      "wrTP1": 49.1,
      "nSL": 1914,
      "nTO": 260,
      "expR": 0.102,
      "pf": 1.22,
      "expRnet": 0.007,
      "pfNet": 1.01,
      "mfe_p25": 12.0,
      "mfe_p50": 28.0,
      "mfe_p75": 65.0,
      "winnerMAE_p75": 20.0,
      "winnerMAE_p90": 44.0,
      "loserMFEbeforeSL_p50": 6.5,
      "bars_win_p50": 3.0,
      "bars_loss_p50": 4.0,
      "entryZoneTk_p50": -24.0,
      "revAfterSL_rate": 30.4,
      "ci90": {
        "expR": 0.102,
        "ci90": [
          0.055,
          0.149
        ],
        "p_mean_le_0": 0.0,
        "expRnet": 0.007,
        "ci90net": [
          -0.044,
          0.056
        ],
        "p_net_le_0": 0.408,
        "n": 4138,
        "days": 10,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 1722,
        "wrTP1": 31.0,
        "nSL": 1005,
        "nTO": 183,
        "expR": 0.151,
        "pf": 1.25,
        "expRnet": 0.057,
        "pfNet": 1.09,
        "mfe_p25": 18.0,
        "mfe_p50": 40.0,
        "mfe_p75": 92.0,
        "winnerMAE_p75": 23.0,
        "winnerMAE_p90": 51.0,
        "loserMFEbeforeSL_p50": 10.0,
        "bars_win_p50": 10.0,
        "bars_loss_p50": 5.0,
        "entryZoneTk_p50": -27.0,
        "revAfterSL_rate": 20.6,
        "ci90": {
          "expR": 0.151,
          "ci90": [
            0.042,
            0.277
          ],
          "p_mean_le_0": 0.005,
          "expRnet": 0.057,
          "ci90net": [
            -0.056,
            0.185
          ],
          "p_net_le_0": 0.22,
          "n": 1654,
          "days": 10,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 1586,
        "wrTP1": 29.6,
        "nSL": 937,
        "nTO": 180,
        "expR": 0.154,
        "pf": 1.25,
        "expRnet": 0.061,
        "pfNet": 1.09,
        "mfe_p25": 19.0,
        "mfe_p50": 41.0,
        "mfe_p75": 94.0,
        "winnerMAE_p75": 23.0,
        "winnerMAE_p90": 50.19999999999999,
        "loserMFEbeforeSL_p50": 11.0,
        "bars_win_p50": 10.0,
        "bars_loss_p50": 5.0,
        "entryZoneTk_p50": -28.0,
        "revAfterSL_rate": 20.1,
        "ci90": {
          "expR": 0.154,
          "ci90": [
            0.043,
            0.287
          ],
          "p_mean_le_0": 0.004,
          "expRnet": 0.061,
          "ci90net": [
            -0.053,
            0.196
          ],
          "p_net_le_0": 0.205,
          "n": 1520,
          "days": 10,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 1361,
        "wrTP1": 27.6,
        "nSL": 827,
        "nTO": 158,
        "expR": 0.16,
        "pf": 1.25,
        "expRnet": 0.066,
        "pfNet": 1.09,
        "mfe_p25": 19.0,
        "mfe_p50": 41.0,
        "mfe_p75": 98.0,
        "winnerMAE_p75": 23.0,
        "winnerMAE_p90": 51.5,
        "loserMFEbeforeSL_p50": 11.0,
        "bars_win_p50": 11.0,
        "bars_loss_p50": 5.0,
        "entryZoneTk_p50": -28.0,
        "revAfterSL_rate": 18.3,
        "ci90": {
          "expR": 0.16,
          "ci90": [
            0.034,
            0.311
          ],
          "p_mean_le_0": 0.009,
          "expRnet": 0.066,
          "ci90net": [
            -0.064,
            0.221
          ],
          "p_net_le_0": 0.224,
          "n": 1305,
          "days": 10,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 916,
        "wrTP1": 23.0,
        "nSL": 566,
        "nTO": 139,
        "expR": 0.204,
        "pf": 1.31,
        "expRnet": 0.109,
        "pfNet": 1.15,
        "mfe_p25": 19.75,
        "mfe_p50": 42.5,
        "mfe_p75": 98.0,
        "winnerMAE_p75": 18.0,
        "winnerMAE_p90": 47.0,
        "loserMFEbeforeSL_p50": 12.0,
        "bars_win_p50": 13.0,
        "bars_loss_p50": 5.0,
        "entryZoneTk_p50": -31.0,
        "revAfterSL_rate": 13.8,
        "ci90": {
          "expR": 0.204,
          "ci90": [
            0.053,
            0.396
          ],
          "p_mean_le_0": 0.009,
          "expRnet": 0.109,
          "ci90net": [
            -0.049,
            0.307
          ],
          "p_net_le_0": 0.148,
          "n": 868,
          "days": 10,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "15/RETEST/LONG": {
    "baseline": {
      "n": 751,
      "wrTP1": 55.1,
      "nSL": 319,
      "nTO": 18,
      "expR": 0.119,
      "pf": 1.27,
      "expRnet": 0.074,
      "pfNet": 1.16,
      "mfe_p25": 35.0,
      "mfe_p50": 127.0,
      "mfe_p75": 761.0,
      "winnerMAE_p75": 386.25,
      "winnerMAE_p90": 8254.599999999997,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -183.0,
      "revAfterSL_rate": 65.8,
      "ci90": {
        "expR": 0.119,
        "ci90": [
          0.06,
          0.178
        ],
        "p_mean_le_0": 0.002,
        "expRnet": 0.074,
        "ci90net": [
          0.014,
          0.138
        ],
        "p_net_le_0": 0.025,
        "n": 733,
        "days": 13,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 202,
        "wrTP1": 36.6,
        "nSL": 119,
        "nTO": 9,
        "expR": 0.269,
        "pf": 1.44,
        "expRnet": 0.207,
        "pfNet": 1.31,
        "mfe_p25": 48.0,
        "mfe_p50": 130.0,
        "mfe_p75": 938.0,
        "winnerMAE_p75": 381.75,
        "winnerMAE_p90": 4126.7000000000035,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -110.0,
        "revAfterSL_rate": 62.2,
        "ci90": {
          "expR": 0.269,
          "ci90": [
            0.099,
            0.449
          ],
          "p_mean_le_0": 0.006,
          "expRnet": 0.207,
          "ci90net": [
            0.03,
            0.394
          ],
          "p_net_le_0": 0.028,
          "n": 193,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 184,
        "wrTP1": 36.4,
        "nSL": 110,
        "nTO": 7,
        "expR": 0.277,
        "pf": 1.45,
        "expRnet": 0.213,
        "pfNet": 1.32,
        "mfe_p25": 47.0,
        "mfe_p50": 130.0,
        "mfe_p75": 938.0,
        "winnerMAE_p75": 556.5,
        "winnerMAE_p90": 5669.599999999995,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -100.0,
        "revAfterSL_rate": 61.8,
        "ci90": {
          "expR": 0.277,
          "ci90": [
            0.083,
            0.493
          ],
          "p_mean_le_0": 0.009,
          "expRnet": 0.213,
          "ci90net": [
            0.013,
            0.441
          ],
          "p_net_le_0": 0.041,
          "n": 177,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 142,
        "wrTP1": 32.4,
        "nSL": 92,
        "nTO": 4,
        "expR": 0.211,
        "pf": 1.32,
        "expRnet": 0.148,
        "pfNet": 1.21,
        "mfe_p25": 50.0,
        "mfe_p50": 154.5,
        "mfe_p75": 1282.75,
        "winnerMAE_p75": 1600.0,
        "winnerMAE_p90": 8771.0,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -111.5,
        "revAfterSL_rate": 59.8,
        "ci90": {
          "expR": 0.211,
          "ci90": [
            -0.04,
            0.475
          ],
          "p_mean_le_0": 0.084,
          "expRnet": 0.148,
          "ci90net": [
            -0.107,
            0.418
          ],
          "p_net_le_0": 0.177,
          "n": 138,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 81,
        "wrTP1": 33.3,
        "nSL": 50,
        "nTO": 4,
        "expR": 0.396,
        "pf": 1.61,
        "expRnet": 0.337,
        "pfNet": 1.49,
        "mfe_p25": 54.0,
        "mfe_p50": 130.0,
        "mfe_p75": 938.0,
        "winnerMAE_p75": 3083.0,
        "winnerMAE_p90": 9559.0,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -109.0,
        "revAfterSL_rate": 46.0,
        "ci90": {
          "expR": 0.396,
          "ci90": [
            0.09,
            0.715
          ],
          "p_mean_le_0": 0.018,
          "expRnet": 0.337,
          "ci90net": [
            0.024,
            0.664
          ],
          "p_net_le_0": 0.037,
          "n": 77,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "15/RETEST/SHORT": {
    "baseline": {
      "n": 540,
      "wrTP1": 58.0,
      "nSL": 205,
      "nTO": 22,
      "expR": 0.199,
      "pf": 1.5,
      "expRnet": 0.159,
      "pfNet": 1.39,
      "mfe_p25": 47.0,
      "mfe_p50": 204.5,
      "mfe_p75": 989.75,
      "winnerMAE_p75": 330.0,
      "winnerMAE_p90": 5791.000000000002,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -423.0,
      "revAfterSL_rate": 73.2,
      "ci90": {
        "expR": 0.199,
        "ci90": [
          0.097,
          0.303
        ],
        "p_mean_le_0": 0.002,
        "expRnet": 0.159,
        "ci90net": [
          0.062,
          0.258
        ],
        "p_net_le_0": 0.005,
        "n": 518,
        "days": 13,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 137,
        "wrTP1": 33.6,
        "nSL": 84,
        "nTO": 7,
        "expR": 0.125,
        "pf": 1.19,
        "expRnet": 0.07,
        "pfNet": 1.1,
        "mfe_p25": 50.25,
        "mfe_p50": 202.0,
        "mfe_p75": 737.5,
        "winnerMAE_p75": 333.75,
        "winnerMAE_p90": 3046.0,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -392.0,
        "revAfterSL_rate": 65.5,
        "ci90": {
          "expR": 0.125,
          "ci90": [
            -0.052,
            0.28
          ],
          "p_mean_le_0": 0.116,
          "expRnet": 0.07,
          "ci90net": [
            -0.1,
            0.217
          ],
          "p_net_le_0": 0.235,
          "n": 130,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 120,
        "wrTP1": 34.2,
        "nSL": 74,
        "nTO": 5,
        "expR": 0.15,
        "pf": 1.23,
        "expRnet": 0.093,
        "pfNet": 1.14,
        "mfe_p25": 50.0,
        "mfe_p50": 199.0,
        "mfe_p75": 644.0,
        "winnerMAE_p75": 231.0,
        "winnerMAE_p90": 2997.0,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -346.0,
        "revAfterSL_rate": 60.8,
        "ci90": {
          "expR": 0.15,
          "ci90": [
            -0.065,
            0.338
          ],
          "p_mean_le_0": 0.135,
          "expRnet": 0.093,
          "ci90net": [
            -0.113,
            0.274
          ],
          "p_net_le_0": 0.238,
          "n": 115,
          "days": 12,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 87,
        "wrTP1": 32.2,
        "nSL": 56,
        "nTO": 3,
        "expR": 0.131,
        "pf": 1.2,
        "expRnet": 0.063,
        "pfNet": 1.09,
        "mfe_p25": 49.5,
        "mfe_p50": 151.0,
        "mfe_p75": 514.5,
        "winnerMAE_p75": 63.75,
        "winnerMAE_p90": 2151.7000000000025,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -251.0,
        "revAfterSL_rate": 58.9,
        "ci90": {
          "expR": 0.131,
          "ci90": [
            -0.118,
            0.331
          ],
          "p_mean_le_0": 0.171,
          "expRnet": 0.063,
          "ci90net": [
            -0.176,
            0.259
          ],
          "p_net_le_0": 0.314,
          "n": 84,
          "days": 12,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 53,
        "wrTP1": 30.2,
        "nSL": 35,
        "nTO": 2,
        "expR": 0.156,
        "pf": 1.23,
        "expRnet": 0.091,
        "pfNet": 1.13,
        "mfe_p25": 54.5,
        "mfe_p50": 151.0,
        "mfe_p75": 354.5,
        "winnerMAE_p75": 13.25,
        "winnerMAE_p90": 2781.0,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -165.0,
        "revAfterSL_rate": 51.4,
        "ci90": {
          "expR": 0.156,
          "ci90": [
            -0.135,
            0.46
          ],
          "p_mean_le_0": 0.193,
          "expRnet": 0.091,
          "ci90net": [
            -0.197,
            0.39
          ],
          "p_net_le_0": 0.315,
          "n": 51,
          "days": 12,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "2/RETEST/LONG": {
    "baseline": {
      "n": 995,
      "wrTP1": 45.7,
      "nSL": 498,
      "nTO": 42,
      "expR": -0.021,
      "pf": 0.96,
      "expRnet": -0.127,
      "pfNet": 0.77,
      "mfe_p25": 12.0,
      "mfe_p50": 26.0,
      "mfe_p75": 69.0,
      "winnerMAE_p75": 21.0,
      "winnerMAE_p90": 50.0,
      "loserMFEbeforeSL_p50": 7.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -21.0,
      "revAfterSL_rate": 36.1,
      "ci90": {
        "expR": -0.021,
        "ci90": [
          -0.138,
          0.076
        ],
        "p_mean_le_0": 0.633,
        "expRnet": -0.127,
        "ci90net": [
          -0.229,
          -0.034
        ],
        "p_net_le_0": 0.984,
        "n": 979,
        "days": 11,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 427,
        "wrTP1": 27.6,
        "nSL": 284,
        "nTO": 25,
        "expR": -0.063,
        "pf": 0.91,
        "expRnet": -0.179,
        "pfNet": 0.76,
        "mfe_p25": 16.0,
        "mfe_p50": 31.0,
        "mfe_p75": 87.5,
        "winnerMAE_p75": 20.25,
        "winnerMAE_p90": 48.499999999999986,
        "loserMFEbeforeSL_p50": 10.5,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 4.0,
        "entryZoneTk_p50": -21.0,
        "revAfterSL_rate": 25.7,
        "ci90": {
          "expR": -0.063,
          "ci90": [
            -0.242,
            0.123
          ],
          "p_mean_le_0": 0.716,
          "expRnet": -0.179,
          "ci90net": [
            -0.345,
            -0.003
          ],
          "p_net_le_0": 0.952,
          "n": 423,
          "days": 10,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 405,
        "wrTP1": 26.4,
        "nSL": 274,
        "nTO": 24,
        "expR": -0.076,
        "pf": 0.89,
        "expRnet": -0.191,
        "pfNet": 0.75,
        "mfe_p25": 16.0,
        "mfe_p50": 31.0,
        "mfe_p75": 88.0,
        "winnerMAE_p75": 21.5,
        "winnerMAE_p90": 47.0,
        "loserMFEbeforeSL_p50": 10.0,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 4.0,
        "entryZoneTk_p50": -22.0,
        "revAfterSL_rate": 25.2,
        "ci90": {
          "expR": -0.076,
          "ci90": [
            -0.268,
            0.119
          ],
          "p_mean_le_0": 0.743,
          "expRnet": -0.191,
          "ci90net": [
            -0.367,
            -0.005
          ],
          "p_net_le_0": 0.955,
          "n": 402,
          "days": 10,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 343,
        "wrTP1": 22.7,
        "nSL": 243,
        "nTO": 22,
        "expR": -0.12,
        "pf": 0.83,
        "expRnet": -0.236,
        "pfNet": 0.7,
        "mfe_p25": 16.0,
        "mfe_p50": 30.0,
        "mfe_p75": 95.0,
        "winnerMAE_p75": 17.75,
        "winnerMAE_p90": 47.0,
        "loserMFEbeforeSL_p50": 10.0,
        "bars_win_p50": 6.0,
        "bars_loss_p50": 4.0,
        "entryZoneTk_p50": -23.0,
        "revAfterSL_rate": 23.0,
        "ci90": {
          "expR": -0.12,
          "ci90": [
            -0.306,
            0.098
          ],
          "p_mean_le_0": 0.83,
          "expRnet": -0.236,
          "ci90net": [
            -0.413,
            -0.017
          ],
          "p_net_le_0": 0.963,
          "n": 341,
          "days": 10,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 222,
        "wrTP1": 19.4,
        "nSL": 162,
        "nTO": 17,
        "expR": -0.102,
        "pf": 0.86,
        "expRnet": -0.212,
        "pfNet": 0.74,
        "mfe_p25": 18.0,
        "mfe_p50": 37.0,
        "mfe_p75": 110.5,
        "winnerMAE_p75": 29.5,
        "winnerMAE_p90": 46.20000000000002,
        "loserMFEbeforeSL_p50": 12.5,
        "bars_win_p50": 8.0,
        "bars_loss_p50": 4.0,
        "entryZoneTk_p50": -23.0,
        "revAfterSL_rate": 21.0,
        "ci90": {
          "expR": -0.102,
          "ci90": [
            -0.354,
            0.208
          ],
          "p_mean_le_0": 0.723,
          "expRnet": -0.212,
          "ci90net": [
            -0.457,
            0.1
          ],
          "p_net_le_0": 0.893,
          "n": 222,
          "days": 10,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "2/RETEST/SHORT": {
    "baseline": {
      "n": 1931,
      "wrTP1": 51.3,
      "nSL": 879,
      "nTO": 61,
      "expR": 0.069,
      "pf": 1.15,
      "expRnet": -0.016,
      "pfNet": 0.97,
      "mfe_p25": 15.0,
      "mfe_p50": 33.0,
      "mfe_p75": 77.75,
      "winnerMAE_p75": 22.0,
      "winnerMAE_p90": 52.0,
      "loserMFEbeforeSL_p50": 6.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -34.0,
      "revAfterSL_rate": 46.0,
      "ci90": {
        "expR": 0.069,
        "ci90": [
          0.018,
          0.119
        ],
        "p_mean_le_0": 0.011,
        "expRnet": -0.016,
        "ci90net": [
          -0.067,
          0.034
        ],
        "p_net_le_0": 0.708,
        "n": 1902,
        "days": 10,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 730,
        "wrTP1": 31.4,
        "nSL": 464,
        "nTO": 37,
        "expR": 0.035,
        "pf": 1.05,
        "expRnet": -0.055,
        "pfNet": 0.92,
        "mfe_p25": 22.0,
        "mfe_p50": 47.0,
        "mfe_p75": 117.5,
        "winnerMAE_p75": 24.0,
        "winnerMAE_p90": 50.60000000000005,
        "loserMFEbeforeSL_p50": 10.0,
        "bars_win_p50": 6.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -35.0,
        "revAfterSL_rate": 34.3,
        "ci90": {
          "expR": 0.035,
          "ci90": [
            -0.038,
            0.124
          ],
          "p_mean_le_0": 0.211,
          "expRnet": -0.055,
          "ci90net": [
            -0.127,
            0.033
          ],
          "p_net_le_0": 0.829,
          "n": 719,
          "days": 10,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 656,
        "wrTP1": 30.2,
        "nSL": 424,
        "nTO": 34,
        "expR": 0.037,
        "pf": 1.06,
        "expRnet": -0.053,
        "pfNet": 0.93,
        "mfe_p25": 22.75,
        "mfe_p50": 47.0,
        "mfe_p75": 122.25,
        "winnerMAE_p75": 23.75,
        "winnerMAE_p90": 46.0,
        "loserMFEbeforeSL_p50": 11.0,
        "bars_win_p50": 6.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -35.0,
        "revAfterSL_rate": 32.3,
        "ci90": {
          "expR": 0.037,
          "ci90": [
            -0.05,
            0.14
          ],
          "p_mean_le_0": 0.247,
          "expRnet": -0.053,
          "ci90net": [
            -0.14,
            0.05
          ],
          "p_net_le_0": 0.787,
          "n": 648,
          "days": 9,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 540,
        "wrTP1": 28.0,
        "nSL": 359,
        "nTO": 30,
        "expR": 0.039,
        "pf": 1.06,
        "expRnet": -0.05,
        "pfNet": 0.93,
        "mfe_p25": 24.0,
        "mfe_p50": 52.0,
        "mfe_p75": 129.25,
        "winnerMAE_p75": 24.0,
        "winnerMAE_p90": 43.0,
        "loserMFEbeforeSL_p50": 12.0,
        "bars_win_p50": 6.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -36.0,
        "revAfterSL_rate": 29.8,
        "ci90": {
          "expR": 0.039,
          "ci90": [
            -0.047,
            0.137
          ],
          "p_mean_le_0": 0.237,
          "expRnet": -0.05,
          "ci90net": [
            -0.138,
            0.052
          ],
          "p_net_le_0": 0.757,
          "n": 532,
          "days": 8,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 332,
        "wrTP1": 21.4,
        "nSL": 235,
        "nTO": 26,
        "expR": 0.017,
        "pf": 1.02,
        "expRnet": -0.073,
        "pfNet": 0.91,
        "mfe_p25": 25.5,
        "mfe_p50": 55.0,
        "mfe_p75": 152.5,
        "winnerMAE_p75": 27.5,
        "winnerMAE_p90": 43.0,
        "loserMFEbeforeSL_p50": 14.0,
        "bars_win_p50": 7.0,
        "bars_loss_p50": 4.0,
        "entryZoneTk_p50": -41.0,
        "revAfterSL_rate": 24.7,
        "ci90": {
          "expR": 0.017,
          "ci90": [
            -0.05,
            0.096
          ],
          "p_mean_le_0": 0.349,
          "expRnet": -0.073,
          "ci90net": [
            -0.14,
            0.007
          ],
          "p_net_le_0": 0.932,
          "n": 327,
          "days": 8,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "29/RETEST/LONG": {
    "baseline": {
      "n": 261,
      "wrTP1": 56.3,
      "nSL": 105,
      "nTO": 9,
      "expR": 0.23,
      "pf": 1.55,
      "expRnet": 0.196,
      "pfNet": 1.45,
      "mfe_p25": 53.75,
      "mfe_p50": 227.0,
      "mfe_p75": 1008.25,
      "winnerMAE_p75": 513.0,
      "winnerMAE_p90": 9691.2,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -243.0,
      "revAfterSL_rate": 70.5,
      "ci90": {
        "expR": 0.23,
        "ci90": [
          0.073,
          0.406
        ],
        "p_mean_le_0": 0.005,
        "expRnet": 0.196,
        "ci90net": [
          0.04,
          0.373
        ],
        "p_net_le_0": 0.018,
        "n": 252,
        "days": 13,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 75,
        "wrTP1": 41.3,
        "nSL": 41,
        "nTO": 3,
        "expR": 0.399,
        "pf": 1.7,
        "expRnet": 0.352,
        "pfNet": 1.59,
        "mfe_p25": 72.75,
        "mfe_p50": 364.5,
        "mfe_p75": 1858.5,
        "winnerMAE_p75": 1378.5,
        "winnerMAE_p90": 9825.0,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -230.0,
        "revAfterSL_rate": 63.4,
        "ci90": {
          "expR": 0.399,
          "ci90": [
            0.004,
            0.735
          ],
          "p_mean_le_0": 0.049,
          "expRnet": 0.352,
          "ci90net": [
            -0.039,
            0.69
          ],
          "p_net_le_0": 0.07,
          "n": 72,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 68,
        "wrTP1": 42.6,
        "nSL": 36,
        "nTO": 3,
        "expR": 0.458,
        "pf": 1.83,
        "expRnet": 0.415,
        "pfNet": 1.71,
        "mfe_p25": 78.0,
        "mfe_p50": 380.0,
        "mfe_p75": 1704.0,
        "winnerMAE_p75": 2323.0,
        "winnerMAE_p90": 9885.8,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -203.0,
        "revAfterSL_rate": 61.1,
        "ci90": {
          "expR": 0.458,
          "ci90": [
            0.003,
            0.859
          ],
          "p_mean_le_0": 0.05,
          "expRnet": 0.415,
          "ci90net": [
            -0.031,
            0.817
          ],
          "p_net_le_0": 0.069,
          "n": 65,
          "days": 12,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 61,
        "wrTP1": 41.0,
        "nSL": 33,
        "nTO": 3,
        "expR": 0.44,
        "pf": 1.77,
        "expRnet": 0.394,
        "pfNet": 1.65,
        "mfe_p25": 62.25,
        "mfe_p50": 404.5,
        "mfe_p75": 2167.5,
        "winnerMAE_p75": 5981.0,
        "winnerMAE_p90": 10007.4,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -230.0,
        "revAfterSL_rate": 60.6,
        "ci90": {
          "expR": 0.44,
          "ci90": [
            -0.021,
            0.867
          ],
          "p_mean_le_0": 0.059,
          "expRnet": 0.394,
          "ci90net": [
            -0.06,
            0.814
          ],
          "p_net_le_0": 0.077,
          "n": 58,
          "days": 12,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 28,
        "wrTP1": 28.6,
        "nSL": 20,
        "nTO": 0,
        "expR": 0.066,
        "pf": 1.09,
        "expRnet": 0.016,
        "pfNet": 1.02,
        "mfe_p25": 93.0,
        "mfe_p50": 618.0,
        "mfe_p75": 23574.75,
        "winnerMAE_p75": 8499.0,
        "winnerMAE_p90": 9916.2,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.5,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -358.5,
        "revAfterSL_rate": 70.0,
        "ci90": {
          "expR": 0.066,
          "ci90": [
            -0.398,
            0.532
          ],
          "p_mean_le_0": 0.412,
          "expRnet": 0.016,
          "ci90net": [
            -0.443,
            0.471
          ],
          "p_net_le_0": 0.477,
          "n": 28,
          "days": 10,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "29/RETEST/SHORT": {
    "baseline": {
      "n": 247,
      "wrTP1": 51.8,
      "nSL": 107,
      "nTO": 12,
      "expR": 0.099,
      "pf": 1.22,
      "expRnet": 0.068,
      "pfNet": 1.14,
      "mfe_p25": 58.5,
      "mfe_p50": 245.0,
      "mfe_p75": 4572.5,
      "winnerMAE_p75": 802.5,
      "winnerMAE_p90": 11256.4,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 1.0,
      "entryZoneTk_p50": -680.0,
      "revAfterSL_rate": 75.7,
      "ci90": {
        "expR": 0.099,
        "ci90": [
          -0.002,
          0.204
        ],
        "p_mean_le_0": 0.053,
        "expRnet": 0.068,
        "ci90net": [
          -0.032,
          0.173
        ],
        "p_net_le_0": 0.132,
        "n": 235,
        "days": 12,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 56,
        "wrTP1": 39.3,
        "nSL": 31,
        "nTO": 3,
        "expR": 0.396,
        "pf": 1.68,
        "expRnet": 0.356,
        "pfNet": 1.58,
        "mfe_p25": 78.0,
        "mfe_p50": 648.0,
        "mfe_p75": 7026.0,
        "winnerMAE_p75": 991.0,
        "winnerMAE_p90": 7775.500000000008,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -907.0,
        "revAfterSL_rate": 64.5,
        "ci90": {
          "expR": 0.396,
          "ci90": [
            0.124,
            0.714
          ],
          "p_mean_le_0": 0.006,
          "expRnet": 0.356,
          "ci90net": [
            0.091,
            0.67
          ],
          "p_net_le_0": 0.015,
          "n": 53,
          "days": 12,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 50,
        "wrTP1": 36.0,
        "nSL": 29,
        "nTO": 3,
        "expR": 0.37,
        "pf": 1.6,
        "expRnet": 0.328,
        "pfNet": 1.51,
        "mfe_p25": 84.5,
        "mfe_p50": 671.0,
        "mfe_p75": 6162.0,
        "winnerMAE_p75": 969.5,
        "winnerMAE_p90": 9150.600000000002,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.5,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -969.0,
        "revAfterSL_rate": 65.5,
        "ci90": {
          "expR": 0.37,
          "ci90": [
            0.097,
            0.678
          ],
          "p_mean_le_0": 0.015,
          "expRnet": 0.328,
          "ci90net": [
            0.06,
            0.631
          ],
          "p_net_le_0": 0.023,
          "n": 47,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 44,
        "wrTP1": 34.1,
        "nSL": 26,
        "nTO": 3,
        "expR": 0.391,
        "pf": 1.62,
        "expRnet": 0.353,
        "pfNet": 1.53,
        "mfe_p25": 137.0,
        "mfe_p50": 671.0,
        "mfe_p75": 5298.0,
        "winnerMAE_p75": 754.0,
        "winnerMAE_p90": 8226.599999999997,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -969.0,
        "revAfterSL_rate": 65.4,
        "ci90": {
          "expR": 0.391,
          "ci90": [
            0.081,
            0.724
          ],
          "p_mean_le_0": 0.017,
          "expRnet": 0.353,
          "ci90net": [
            0.044,
            0.688
          ],
          "p_net_le_0": 0.028,
          "n": 41,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 27,
        "wrTP1": 33.3,
        "nSL": 16,
        "nTO": 2,
        "expR": 0.568,
        "pf": 1.89,
        "expRnet": 0.525,
        "pfNet": 1.78,
        "mfe_p25": 137.0,
        "mfe_p50": 496.0,
        "mfe_p75": 11392.0,
        "winnerMAE_p75": 323.0,
        "winnerMAE_p90": 3250.2000000000016,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 1.0,
        "bars_loss_p50": 1.0,
        "entryZoneTk_p50": -891.0,
        "revAfterSL_rate": 75.0,
        "ci90": {
          "expR": 0.568,
          "ci90": [
            0.128,
            1.176
          ],
          "p_mean_le_0": 0.017,
          "expRnet": 0.525,
          "ci90net": [
            0.091,
            1.135
          ],
          "p_net_le_0": 0.019,
          "n": 25,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "3/RETEST/LONG": {
    "baseline": {
      "n": 1961,
      "wrTP1": 51.7,
      "nSL": 894,
      "nTO": 53,
      "expR": 0.074,
      "pf": 1.16,
      "expRnet": -0.031,
      "pfNet": 0.94,
      "mfe_p25": 13.0,
      "mfe_p50": 26.0,
      "mfe_p75": 56.0,
      "winnerMAE_p75": 18.0,
      "winnerMAE_p90": 41.700000000000045,
      "loserMFEbeforeSL_p50": 4.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 2.0,
      "entryZoneTk_p50": -27.0,
      "revAfterSL_rate": 49.7,
      "ci90": {
        "expR": 0.074,
        "ci90": [
          0.014,
          0.136
        ],
        "p_mean_le_0": 0.018,
        "expRnet": -0.031,
        "ci90net": [
          -0.089,
          0.029
        ],
        "p_net_le_0": 0.799,
        "n": 1924,
        "days": 11,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 602,
        "wrTP1": 36.4,
        "nSL": 351,
        "nTO": 32,
        "expR": 0.175,
        "pf": 1.29,
        "expRnet": 0.061,
        "pfNet": 1.09,
        "mfe_p25": 20.0,
        "mfe_p50": 39.0,
        "mfe_p75": 83.0,
        "winnerMAE_p75": 15.0,
        "winnerMAE_p90": 29.200000000000017,
        "loserMFEbeforeSL_p50": 7.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -26.5,
        "revAfterSL_rate": 41.9,
        "ci90": {
          "expR": 0.175,
          "ci90": [
            0.079,
            0.273
          ],
          "p_mean_le_0": 0.001,
          "expRnet": 0.061,
          "ci90net": [
            -0.033,
            0.154
          ],
          "p_net_le_0": 0.134,
          "n": 586,
          "days": 10,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 516,
        "wrTP1": 35.5,
        "nSL": 305,
        "nTO": 28,
        "expR": 0.189,
        "pf": 1.31,
        "expRnet": 0.075,
        "pfNet": 1.11,
        "mfe_p25": 20.0,
        "mfe_p50": 39.0,
        "mfe_p75": 84.5,
        "winnerMAE_p75": 15.0,
        "winnerMAE_p90": 32.0,
        "loserMFEbeforeSL_p50": 8.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -27.0,
        "revAfterSL_rate": 39.7,
        "ci90": {
          "expR": 0.189,
          "ci90": [
            0.084,
            0.298
          ],
          "p_mean_le_0": 0.001,
          "expRnet": 0.075,
          "ci90net": [
            -0.03,
            0.181
          ],
          "p_net_le_0": 0.117,
          "n": 502,
          "days": 10,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 397,
        "wrTP1": 33.2,
        "nSL": 242,
        "nTO": 23,
        "expR": 0.203,
        "pf": 1.32,
        "expRnet": 0.087,
        "pfNet": 1.13,
        "mfe_p25": 20.0,
        "mfe_p50": 39.5,
        "mfe_p75": 80.5,
        "winnerMAE_p75": 11.0,
        "winnerMAE_p90": 29.80000000000001,
        "loserMFEbeforeSL_p50": 8.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -27.0,
        "revAfterSL_rate": 36.0,
        "ci90": {
          "expR": 0.203,
          "ci90": [
            0.059,
            0.358
          ],
          "p_mean_le_0": 0.012,
          "expRnet": 0.087,
          "ci90net": [
            -0.054,
            0.239
          ],
          "p_net_le_0": 0.147,
          "n": 386,
          "days": 10,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 202,
        "wrTP1": 31.2,
        "nSL": 124,
        "nTO": 15,
        "expR": 0.318,
        "pf": 1.5,
        "expRnet": 0.206,
        "pfNet": 1.29,
        "mfe_p25": 23.0,
        "mfe_p50": 45.0,
        "mfe_p75": 94.0,
        "winnerMAE_p75": 17.5,
        "winnerMAE_p90": 37.40000000000001,
        "loserMFEbeforeSL_p50": 8.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -25.0,
        "revAfterSL_rate": 34.7,
        "ci90": {
          "expR": 0.318,
          "ci90": [
            0.141,
            0.493
          ],
          "p_mean_le_0": 0.0,
          "expRnet": 0.206,
          "ci90net": [
            0.028,
            0.38
          ],
          "p_net_le_0": 0.028,
          "n": 197,
          "days": 10,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "3/RETEST/SHORT": {
    "baseline": {
      "n": 1827,
      "wrTP1": 55.4,
      "nSL": 790,
      "nTO": 24,
      "expR": 0.116,
      "pf": 1.27,
      "expRnet": 0.02,
      "pfNet": 1.04,
      "mfe_p25": 14.0,
      "mfe_p50": 29.0,
      "mfe_p75": 66.0,
      "winnerMAE_p75": 23.0,
      "winnerMAE_p90": 50.0,
      "loserMFEbeforeSL_p50": 1.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 2.0,
      "entryZoneTk_p50": -34.0,
      "revAfterSL_rate": 53.9,
      "ci90": {
        "expR": 0.116,
        "ci90": [
          0.064,
          0.161
        ],
        "p_mean_le_0": 0.0,
        "expRnet": 0.02,
        "ci90net": [
          -0.04,
          0.07
        ],
        "p_net_le_0": 0.279,
        "n": 1817,
        "days": 11,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 542,
        "wrTP1": 39.3,
        "nSL": 314,
        "nTO": 15,
        "expR": 0.175,
        "pf": 1.3,
        "expRnet": 0.072,
        "pfNet": 1.11,
        "mfe_p25": 22.0,
        "mfe_p50": 41.0,
        "mfe_p75": 95.75,
        "winnerMAE_p75": 21.0,
        "winnerMAE_p90": 48.80000000000001,
        "loserMFEbeforeSL_p50": 3.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -32.0,
        "revAfterSL_rate": 46.2,
        "ci90": {
          "expR": 0.175,
          "ci90": [
            0.08,
            0.252
          ],
          "p_mean_le_0": 0.003,
          "expRnet": 0.072,
          "ci90net": [
            -0.031,
            0.155
          ],
          "p_net_le_0": 0.105,
          "n": 538,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 477,
        "wrTP1": 36.3,
        "nSL": 289,
        "nTO": 15,
        "expR": 0.135,
        "pf": 1.22,
        "expRnet": 0.032,
        "pfNet": 1.05,
        "mfe_p25": 22.0,
        "mfe_p50": 41.0,
        "mfe_p75": 95.0,
        "winnerMAE_p75": 21.0,
        "winnerMAE_p90": 44.200000000000045,
        "loserMFEbeforeSL_p50": 3.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -32.0,
        "revAfterSL_rate": 45.3,
        "ci90": {
          "expR": 0.135,
          "ci90": [
            0.027,
            0.226
          ],
          "p_mean_le_0": 0.025,
          "expRnet": 0.032,
          "ci90net": [
            -0.085,
            0.126
          ],
          "p_net_le_0": 0.298,
          "n": 473,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 345,
        "wrTP1": 32.5,
        "nSL": 218,
        "nTO": 15,
        "expR": 0.128,
        "pf": 1.2,
        "expRnet": 0.026,
        "pfNet": 1.04,
        "mfe_p25": 23.0,
        "mfe_p50": 44.0,
        "mfe_p75": 95.0,
        "winnerMAE_p75": 17.25,
        "winnerMAE_p90": 37.30000000000004,
        "loserMFEbeforeSL_p50": 5.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -33.0,
        "revAfterSL_rate": 44.0,
        "ci90": {
          "expR": 0.128,
          "ci90": [
            -0.005,
            0.25
          ],
          "p_mean_le_0": 0.053,
          "expRnet": 0.026,
          "ci90net": [
            -0.109,
            0.15
          ],
          "p_net_le_0": 0.371,
          "n": 341,
          "days": 11,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 182,
        "wrTP1": 27.5,
        "nSL": 120,
        "nTO": 12,
        "expR": 0.16,
        "pf": 1.24,
        "expRnet": 0.055,
        "pfNet": 1.07,
        "mfe_p25": 24.0,
        "mfe_p50": 43.0,
        "mfe_p75": 99.75,
        "winnerMAE_p75": 15.25,
        "winnerMAE_p90": 49.300000000000004,
        "loserMFEbeforeSL_p50": 3.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -33.0,
        "revAfterSL_rate": 35.0,
        "ci90": {
          "expR": 0.16,
          "ci90": [
            0.007,
            0.314
          ],
          "p_mean_le_0": 0.043,
          "expRnet": 0.055,
          "ci90net": [
            -0.096,
            0.212
          ],
          "p_net_le_0": 0.263,
          "n": 180,
          "days": 10,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "5/RETEST/LONG": {
    "baseline": {
      "n": 1240,
      "wrTP1": 52.3,
      "nSL": 568,
      "nTO": 23,
      "expR": 0.066,
      "pf": 1.14,
      "expRnet": 0.043,
      "pfNet": 1.09,
      "mfe_p25": 101.0,
      "mfe_p50": 467.0,
      "mfe_p75": 8013.0,
      "winnerMAE_p75": 2193.0,
      "winnerMAE_p90": 6748.200000000006,
      "loserMFEbeforeSL_p50": 4.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 2.0,
      "entryZoneTk_p50": -1260.0,
      "revAfterSL_rate": 57.4,
      "ci90": {
        "expR": 0.066,
        "ci90": [
          0.024,
          0.115
        ],
        "p_mean_le_0": 0.005,
        "expRnet": 0.043,
        "ci90net": [
          0.001,
          0.091
        ],
        "p_net_le_0": 0.05,
        "n": 1225,
        "days": 13,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 379,
        "wrTP1": 32.2,
        "nSL": 242,
        "nTO": 15,
        "expR": 0.06,
        "pf": 1.09,
        "expRnet": 0.026,
        "pfNet": 1.04,
        "mfe_p25": 75.0,
        "mfe_p50": 494.0,
        "mfe_p75": 9924.0,
        "winnerMAE_p75": 1554.25,
        "winnerMAE_p90": 4613.4000000000015,
        "loserMFEbeforeSL_p50": 0.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -453.0,
        "revAfterSL_rate": 45.0,
        "ci90": {
          "expR": 0.06,
          "ci90": [
            -0.065,
            0.195
          ],
          "p_mean_le_0": 0.228,
          "expRnet": 0.026,
          "ci90net": [
            -0.098,
            0.16
          ],
          "p_net_le_0": 0.371,
          "n": 371,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 344,
        "wrTP1": 31.1,
        "nSL": 222,
        "nTO": 15,
        "expR": 0.067,
        "pf": 1.1,
        "expRnet": 0.031,
        "pfNet": 1.05,
        "mfe_p25": 74.5,
        "mfe_p50": 494.5,
        "mfe_p75": 10047.25,
        "winnerMAE_p75": 1685.0,
        "winnerMAE_p90": 4663.800000000001,
        "loserMFEbeforeSL_p50": 0.5,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -425.5,
        "revAfterSL_rate": 42.8,
        "ci90": {
          "expR": 0.067,
          "ci90": [
            -0.067,
            0.221
          ],
          "p_mean_le_0": 0.221,
          "expRnet": 0.031,
          "ci90net": [
            -0.099,
            0.185
          ],
          "p_net_le_0": 0.366,
          "n": 336,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 290,
        "wrTP1": 29.7,
        "nSL": 189,
        "nTO": 15,
        "expR": 0.057,
        "pf": 1.09,
        "expRnet": 0.02,
        "pfNet": 1.03,
        "mfe_p25": 73.5,
        "mfe_p50": 485.5,
        "mfe_p75": 10446.25,
        "winnerMAE_p75": 1322.0,
        "winnerMAE_p90": 4551.0,
        "loserMFEbeforeSL_p50": 5.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -345.5,
        "revAfterSL_rate": 41.8,
        "ci90": {
          "expR": 0.057,
          "ci90": [
            -0.105,
            0.236
          ],
          "p_mean_le_0": 0.307,
          "expRnet": 0.02,
          "ci90net": [
            -0.142,
            0.198
          ],
          "p_net_le_0": 0.444,
          "n": 282,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 169,
        "wrTP1": 19.5,
        "nSL": 125,
        "nTO": 11,
        "expR": -0.124,
        "pf": 0.84,
        "expRnet": -0.169,
        "pfNet": 0.79,
        "mfe_p25": 55.0,
        "mfe_p50": 396.0,
        "mfe_p75": 9918.5,
        "winnerMAE_p75": 1399.0,
        "winnerMAE_p90": 4231.000000000001,
        "loserMFEbeforeSL_p50": 9.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -174.0,
        "revAfterSL_rate": 33.6,
        "ci90": {
          "expR": -0.124,
          "ci90": [
            -0.334,
            0.097
          ],
          "p_mean_le_0": 0.833,
          "expRnet": -0.169,
          "ci90net": [
            -0.378,
            0.056
          ],
          "p_net_le_0": 0.897,
          "n": 164,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
  },
  "5/RETEST/SHORT": {
    "baseline": {
      "n": 1288,
      "wrTP1": 59.1,
      "nSL": 507,
      "nTO": 20,
      "expR": 0.171,
      "pf": 1.43,
      "expRnet": 0.137,
      "pfNet": 1.33,
      "mfe_p25": 46.0,
      "mfe_p50": 228.0,
      "mfe_p75": 1941.0,
      "winnerMAE_p75": 355.0,
      "winnerMAE_p90": 4721.0,
      "loserMFEbeforeSL_p50": 0.0,
      "bars_win_p50": 1.0,
      "bars_loss_p50": 2.0,
      "entryZoneTk_p50": -686.5,
      "revAfterSL_rate": 59.2,
      "ci90": {
        "expR": 0.171,
        "ci90": [
          0.12,
          0.221
        ],
        "p_mean_le_0": 0.0,
        "expRnet": 0.137,
        "ci90net": [
          0.091,
          0.185
        ],
        "p_net_le_0": 0.0,
        "n": 1270,
        "days": 14,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "cuts": {
      "1.2": {
        "n": 378,
        "wrTP1": 38.6,
        "nSL": 221,
        "nTO": 11,
        "expR": 0.22,
        "pf": 1.37,
        "expRnet": 0.176,
        "pfNet": 1.28,
        "mfe_p25": 56.0,
        "mfe_p50": 256.0,
        "mfe_p75": 2652.0,
        "winnerMAE_p75": 237.5,
        "winnerMAE_p90": 3219.5,
        "loserMFEbeforeSL_p50": 4.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -356.5,
        "revAfterSL_rate": 50.7,
        "ci90": {
          "expR": 0.22,
          "ci90": [
            0.071,
            0.369
          ],
          "p_mean_le_0": 0.011,
          "expRnet": 0.176,
          "ci90net": [
            0.03,
            0.322
          ],
          "p_net_le_0": 0.025,
          "n": 369,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.3": {
        "n": 346,
        "wrTP1": 36.7,
        "nSL": 209,
        "nTO": 10,
        "expR": 0.197,
        "pf": 1.32,
        "expRnet": 0.154,
        "pfNet": 1.24,
        "mfe_p25": 54.0,
        "mfe_p50": 254.0,
        "mfe_p75": 1864.75,
        "winnerMAE_p75": 206.0,
        "winnerMAE_p90": 3282.000000000001,
        "loserMFEbeforeSL_p50": 2.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -356.5,
        "revAfterSL_rate": 49.8,
        "ci90": {
          "expR": 0.197,
          "ci90": [
            0.026,
            0.357
          ],
          "p_mean_le_0": 0.028,
          "expRnet": 0.154,
          "ci90net": [
            -0.013,
            0.311
          ],
          "p_net_le_0": 0.066,
          "n": 338,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "1.5": {
        "n": 253,
        "wrTP1": 34.0,
        "nSL": 157,
        "nTO": 10,
        "expR": 0.222,
        "pf": 1.35,
        "expRnet": 0.174,
        "pfNet": 1.26,
        "mfe_p25": 48.0,
        "mfe_p50": 201.0,
        "mfe_p75": 1101.0,
        "winnerMAE_p75": 100.0,
        "winnerMAE_p90": 2695.0,
        "loserMFEbeforeSL_p50": 2.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -199.0,
        "revAfterSL_rate": 45.2,
        "ci90": {
          "expR": 0.222,
          "ci90": [
            0.017,
            0.434
          ],
          "p_mean_le_0": 0.042,
          "expRnet": 0.174,
          "ci90net": [
            -0.031,
            0.38
          ],
          "p_net_le_0": 0.079,
          "n": 245,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      },
      "2.0": {
        "n": 146,
        "wrTP1": 30.8,
        "nSL": 94,
        "nTO": 7,
        "expR": 0.318,
        "pf": 1.48,
        "expRnet": 0.258,
        "pfNet": 1.37,
        "mfe_p25": 45.0,
        "mfe_p50": 166.0,
        "mfe_p75": 902.0,
        "winnerMAE_p75": 103.0,
        "winnerMAE_p90": 2745.600000000001,
        "loserMFEbeforeSL_p50": 10.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 2.0,
        "entryZoneTk_p50": -126.0,
        "revAfterSL_rate": 42.6,
        "ci90": {
          "expR": 0.318,
          "ci90": [
            0.001,
            0.631
          ],
          "p_mean_le_0": 0.05,
          "expRnet": 0.258,
          "ci90net": [
            -0.052,
            0.569
          ],
          "p_net_le_0": 0.078,
          "n": 141,
          "days": 13,
          "ci_method": "day-clustered bootstrap"
        }
      }
    }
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
    "n": 8774,
    "wrTP1": 49.4,
    "expR": 0.087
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
      "n": 398,
      "wrTP1": 53.3,
      "expR": 0.146,
      "pf": 1.33,
      "expRnet": 0.103,
      "pfNet": 1.22
    },
    "15m/RETEST/SHORT": {
      "n": 315,
      "wrTP1": 52.4,
      "expR": 0.178,
      "pf": 1.41,
      "expRnet": 0.148,
      "pfNet": 1.33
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
      "n": 178,
      "wrTP1": 55.1,
      "expR": 0.285,
      "pf": 1.73,
      "expRnet": 0.249,
      "pfNet": 1.61
    },
    "29m/RETEST/SHORT": {
      "n": 141,
      "wrTP1": 51.1,
      "expR": 0.042,
      "pf": 1.09,
      "expRnet": 0.015,
      "pfNet": 1.03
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
      "n": 958,
      "wrTP1": 56.2,
      "expR": 0.177,
      "pf": 1.43,
      "expRnet": 0.073,
      "pfNet": 1.16
    },
    "3m/RETEST/SHORT": {
      "n": 829,
      "wrTP1": 52.6,
      "expR": 0.095,
      "pf": 1.21,
      "expRnet": -0.008,
      "pfNet": 0.98
    },
    "5m/INV/LONG": {
      "n": 6,
      "wrTP1": 83.3,
      "expR": 0.372,
      "pf": 3.23,
      "expRnet": 0.338,
      "pfNet": 3.02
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
      "n": 814,
      "wrTP1": 52.2,
      "expR": 0.101,
      "pf": 1.22,
      "expRnet": 0.073,
      "pfNet": 1.16
    },
    "5m/RETEST/SHORT": {
      "n": 496,
      "wrTP1": 58.3,
      "expR": 0.205,
      "pf": 1.52,
      "expRnet": 0.176,
      "pfNet": 1.44
    }
  }
}
```

## Modelo P(TP1) (in-sample)
```json
{
  "fitted": true,
  "n": 79809,
  "brier": 0.2224,
  "bias": -0.06,
  "coefficients": [
    {
      "feature": "rr1",
      "weight": -1.205
    },
    {
      "feature": "stretchAtr",
      "weight": -0.073
    },
    {
      "feature": "atrPctUsed",
      "weight": -0.053
    },
    {
      "feature": "hourNY",
      "weight": 0.03
    },
    {
      "feature": "biasScore",
      "weight": -0.027
    },
    {
      "feature": "aligned",
      "weight": -0.025
    },
    {
      "feature": "nearTk",
      "weight": -0.022
    },
    {
      "feature": "entryZoneTk",
      "weight": -0.016
    },
    {
      "feature": "chopIdx",
      "weight": -0.015
    },
    {
      "feature": "rvol",
      "weight": 0.014
    },
    {
      "feature": "nearEdge",
      "weight": 0.008
    },
    {
      "feature": "emaStack",
      "weight": 0.007
    },
    {
      "feature": "structDir",
      "weight": 0.004
    }
  ],
  "calibration_deciles": [
    {
      "bin": 0,
      "pred": 0.172,
      "actual": 0.183,
      "n": 7980
    },
    {
      "bin": 1,
      "pred": 0.371,
      "actual": 0.329,
      "n": 7981
    },
    {
      "bin": 2,
      "pred": 0.45,
      "actual": 0.334,
      "n": 7981
    },
    {
      "bin": 3,
      "pred": 0.497,
      "actual": 0.424,
      "n": 7981
    },
    {
      "bin": 4,
      "pred": 0.536,
      "actual": 0.522,
      "n": 7981
    },
    {
      "bin": 5,
      "pred": 0.565,
      "actual": 0.575,
      "n": 7981
    },
    {
      "bin": 6,
      "pred": 0.589,
      "actual": 0.609,
      "n": 7981
    },
    {
      "bin": 7,
      "pred": 0.61,
      "actual": 0.65,
      "n": 7981
    },
    {
      "bin": 8,
      "pred": 0.63,
      "actual": 0.689,
      "n": 7981
    },
    {
      "bin": 9,
      "pred": 0.659,
      "actual": 0.751,
      "n": 7981
    }
  ],
  "note": "in-sample; interpretar signo/magnitud, no como verdad fuera de muestra hasta 200+"
}
```

## Walk-forward (fuera de muestra = el numero que cuenta)
```json
{
  "ready": true,
  "trainN": 66368,
  "testN": 19013,
  "testWeeks": [
    "2026-W47",
    "2026-W48"
  ],
  "model_oos_brier": 0.2239,
  "model_oos_n": 19013,
  "best_scheme_in_sample": {
    "scheme": "fixed_2R",
    "trainExpR": 0.059
  },
  "best_scheme_oos_expR": 0.102
}
```

## Significancia por segmento (bootstrap + FDR 10%)
```json
{
  "15m/INV/LONG": {
    "expR": 0.298,
    "ci90": [
      -0.186,
      0.657
    ],
    "p_mean_le_0": 0.155,
    "expRnet": 0.264,
    "ci90net": [
      -0.221,
      0.62
    ],
    "p_net_le_0": 0.192,
    "n": 12,
    "days": 8,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": false
  },
  "15m/INV/SHORT": {
    "expR": 0.347,
    "ci90": [
      -0.193,
      1.0
    ],
    "p_mean_le_0": 0.147,
    "expRnet": 0.314,
    "ci90net": [
      -0.244,
      0.963
    ],
    "p_net_le_0": 0.171,
    "n": 8,
    "days": 7,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": false
  },
  "15m/RETEST/LONG": {
    "expR": 0.132,
    "ci90": [
      0.074,
      0.198
    ],
    "p_mean_le_0": 0.001,
    "expRnet": 0.087,
    "ci90net": [
      0.027,
      0.156
    ],
    "p_net_le_0": 0.01,
    "n": 1635,
    "days": 33,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": true,
    "survives_fdr10_gross": true
  },
  "15m/RETEST/SHORT": {
    "expR": 0.198,
    "ci90": [
      0.123,
      0.28
    ],
    "p_mean_le_0": 0.0,
    "expRnet": 0.155,
    "ci90net": [
      0.079,
      0.238
    ],
    "p_net_le_0": 0.0,
    "n": 1386,
    "days": 34,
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
  "29m/INV/LONG": {
    "expR": 0.265,
    "ci90": [
      -0.15,
      0.54
    ],
    "p_mean_le_0": 0.136,
    "expRnet": 0.258,
    "ci90net": [
      -0.161,
      0.53
    ],
    "p_net_le_0": 0.136,
    "n": 8,
    "days": 5,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": false
  },
  "29m/RETEST/LONG": {
    "expR": 0.276,
    "ci90": [
      0.162,
      0.395
    ],
    "p_mean_le_0": 0.0,
    "expRnet": 0.237,
    "ci90net": [
      0.124,
      0.356
    ],
    "p_net_le_0": 0.0,
    "n": 685,
    "days": 32,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": true,
    "survives_fdr10_gross": true
  },
  "29m/RETEST/SHORT": {
    "expR": 0.161,
    "ci90": [
      0.088,
      0.24
    ],
    "p_mean_le_0": 0.0,
    "expRnet": 0.118,
    "ci90net": [
      0.044,
      0.199
    ],
    "p_net_le_0": 0.004,
    "n": 711,
    "days": 31,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": true,
    "survives_fdr10_gross": true
  },
  "2m/INV/LONG": {
    "expR": 0.012,
    "ci90": [
      -0.097,
      0.125
    ],
    "p_mean_le_0": 0.41,
    "expRnet": -0.085,
    "ci90net": [
      -0.196,
      0.031
    ],
    "p_net_le_0": 0.885,
    "n": 226,
    "days": 59,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": false
  },
  "2m/INV/SHORT": {
    "expR": 0.188,
    "ci90": [
      0.039,
      0.347
    ],
    "p_mean_le_0": 0.019,
    "expRnet": 0.106,
    "ci90net": [
      -0.044,
      0.266
    ],
    "p_net_le_0": 0.123,
    "n": 179,
    "days": 51,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": true
  },
  "2m/RETEST/LONG": {
    "expR": 0.033,
    "ci90": [
      -0.006,
      0.073
    ],
    "p_mean_le_0": 0.091,
    "expRnet": -0.107,
    "ci90net": [
      -0.146,
      -0.066
    ],
    "p_net_le_0": 1.0,
    "n": 9601,
    "days": 75,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": false
  },
  "2m/RETEST/SHORT": {
    "expR": 0.045,
    "ci90": [
      0.013,
      0.076
    ],
    "p_mean_le_0": 0.011,
    "expRnet": -0.061,
    "ci90net": [
      -0.094,
      -0.03
    ],
    "p_net_le_0": 0.999,
    "n": 7937,
    "days": 70,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": true
  },
  "3m/INV/LONG": {
    "expR": -0.062,
    "ci90": [
      -0.186,
      0.057
    ],
    "p_mean_le_0": 0.807,
    "expRnet": -0.12,
    "ci90net": [
      -0.244,
      -0.0
    ],
    "p_net_le_0": 0.951,
    "n": 53,
    "days": 22,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": false
  },
  "3m/INV/SHORT": {
    "expR": 0.226,
    "ci90": [
      0.082,
      0.367
    ],
    "p_mean_le_0": 0.006,
    "expRnet": 0.184,
    "ci90net": [
      0.039,
      0.324
    ],
    "p_net_le_0": 0.022,
    "n": 37,
    "days": 16,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": true,
    "survives_fdr10_gross": true
  },
  "3m/RETEST/LONG": {
    "expR": 0.089,
    "ci90": [
      0.053,
      0.123
    ],
    "p_mean_le_0": 0.0,
    "expRnet": -0.016,
    "ci90net": [
      -0.05,
      0.018
    ],
    "p_net_le_0": 0.768,
    "n": 4713,
    "days": 28,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": true
  },
  "3m/RETEST/SHORT": {
    "expR": 0.117,
    "ci90": [
      0.08,
      0.157
    ],
    "p_mean_le_0": 0.0,
    "expRnet": 0.012,
    "ci90net": [
      -0.027,
      0.053
    ],
    "p_net_le_0": 0.31,
    "n": 4162,
    "days": 28,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": true
  },
  "5m/INV/LONG": {
    "expR": 0.132,
    "ci90": [
      -0.046,
      0.303
    ],
    "p_mean_le_0": 0.103,
    "expRnet": 0.075,
    "ci90net": [
      -0.102,
      0.246
    ],
    "p_net_le_0": 0.226,
    "n": 76,
    "days": 40,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": false
  },
  "5m/INV/SHORT": {
    "expR": 0.005,
    "ci90": [
      -0.299,
      0.338
    ],
    "p_mean_le_0": 0.524,
    "expRnet": -0.038,
    "ci90net": [
      -0.346,
      0.298
    ],
    "p_net_le_0": 0.603,
    "n": 58,
    "days": 33,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": false
  },
  "5m/RETEST/LONG": {
    "expR": 0.105,
    "ci90": [
      0.068,
      0.144
    ],
    "p_mean_le_0": 0.0,
    "expRnet": 0.041,
    "ci90net": [
      0.002,
      0.079
    ],
    "p_net_le_0": 0.041,
    "n": 5587,
    "days": 80,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": false,
    "survives_fdr10_gross": true
  },
  "5m/RETEST/SHORT": {
    "expR": 0.128,
    "ci90": [
      0.086,
      0.17
    ],
    "p_mean_le_0": 0.0,
    "expRnet": 0.072,
    "ci90net": [
      0.029,
      0.117
    ],
    "p_net_le_0": 0.004,
    "n": 4446,
    "days": 79,
    "ci_method": "day-clustered bootstrap",
    "survives_fdr10": true,
    "survives_fdr10_gross": true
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
      "id": 3,
      "n": 9521,
      "wrTP1": 54.3,
      "expR": 0.132,
      "pf": 1.3,
      "defining_features": {
        "aligned": -2.75,
        "entryZoneTk": -0.46,
        "nearTk": 0.2,
        "rr1": -0.19
      }
    },
    {
      "id": 2,
      "n": 30552,
      "wrTP1": 47.0,
      "expR": 0.066,
      "pf": 1.14,
      "defining_features": {
        "biasScore": -1.0,
        "emaStack": -0.89,
        "nearEdge": -0.69,
        "structDir": -0.39
      }
    },
    {
      "id": 1,
      "n": 9783,
      "wrTP1": 42.1,
      "expR": 0.054,
      "pf": 1.11,
      "defining_features": {
        "stretchAtr": 1.78,
        "rvol": 1.47,
        "chopIdx": -1.36,
        "aligned": 0.25
      }
    },
    {
      "id": 0,
      "n": 35525,
      "wrTP1": 47.2,
      "expR": 0.048,
      "pf": 1.1,
      "defining_features": {
        "biasScore": 0.84,
        "emaStack": 0.78,
        "nearEdge": 0.57,
        "aligned": 0.36
      }
    }
  ]
}
```

## Consistencia entre instrumentos
```json
{
  "15m/INV/LONG": {
    "symbols": {
      "YM": {
        "n": 4,
        "wrTP1": 50.0,
        "expR": -0.055
      },
      "ETHUSDT": {
        "n": 3,
        "wrTP1": 100.0,
        "expR": 0.55
      },
      "ES": {
        "n": 3,
        "wrTP1": 66.7,
        "expR": 0.36
      }
    },
    "expR_spread": 0.605,
    "verdict": "instrument-specific"
  },
  "15m/RETEST/LONG": {
    "symbols": {
      "ES": {
        "n": 166,
        "wrTP1": 45.8,
        "expR": 0.189
      },
      "NQ": {
        "n": 210,
        "wrTP1": 45.2,
        "expR": -0.056
      },
      "GC": {
        "n": 209,
        "wrTP1": 48.8,
        "expR": 0.118
      },
      "CL": {
        "n": 252,
        "wrTP1": 52.0,
        "expR": 0.036
      },
      "YM": {
        "n": 233,
        "wrTP1": 49.8,
        "expR": 0.343
      },
      "ETHUSDT": {
        "n": 310,
        "wrTP1": 60.0,
        "expR": 0.181
      },
      "BTCUSDT": {
        "n": 316,
        "wrTP1": 53.5,
        "expR": 0.107
      }
    },
    "expR_spread": 0.399,
    "verdict": "universal"
  },
  "15m/RETEST/SHORT": {
    "symbols": {
      "BTCUSDT": {
        "n": 318,
        "wrTP1": 55.3,
        "expR": 0.112
      },
      "ETHUSDT": {
        "n": 268,
        "wrTP1": 51.1,
        "expR": 0.016
      },
      "YM": {
        "n": 150,
        "wrTP1": 56.0,
        "expR": 0.291
      },
      "ES": {
        "n": 171,
        "wrTP1": 50.3,
        "expR": 0.286
      },
      "GC": {
        "n": 184,
        "wrTP1": 51.6,
        "expR": 0.252
      },
      "NQ": {
        "n": 184,
        "wrTP1": 48.4,
        "expR": 0.269
      },
      "CL": {
        "n": 164,
        "wrTP1": 56.1,
        "expR": 0.347
      }
    },
    "expR_spread": 0.331,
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
  "29m/RETEST/LONG": {
    "symbols": {
      "YM": {
        "n": 106,
        "wrTP1": 55.7,
        "expR": 0.679
      },
      "NQ": {
        "n": 99,
        "wrTP1": 43.4,
        "expR": 0.056
      },
      "ES": {
        "n": 70,
        "wrTP1": 54.3,
        "expR": 0.343
      },
      "CL": {
        "n": 119,
        "wrTP1": 52.1,
        "expR": 0.14
      },
      "BTCUSDT": {
        "n": 124,
        "wrTP1": 56.5,
        "expR": 0.228
      },
      "GC": {
        "n": 92,
        "wrTP1": 48.9,
        "expR": 0.23
      },
      "ETHUSDT": {
        "n": 123,
        "wrTP1": 56.9,
        "expR": 0.278
      }
    },
    "expR_spread": 0.623,
    "verdict": "instrument-specific"
  },
  "29m/RETEST/SHORT": {
    "symbols": {
      "ES": {
        "n": 118,
        "wrTP1": 43.2,
        "expR": 0.077
      },
      "CL": {
        "n": 86,
        "wrTP1": 39.5,
        "expR": 0.002
      },
      "YM": {
        "n": 100,
        "wrTP1": 52.0,
        "expR": 0.463
      },
      "NQ": {
        "n": 109,
        "wrTP1": 53.2,
        "expR": 0.25
      },
      "ETHUSDT": {
        "n": 103,
        "wrTP1": 55.3,
        "expR": 0.148
      },
      "GC": {
        "n": 76,
        "wrTP1": 47.4,
        "expR": 0.107
      },
      "BTCUSDT": {
        "n": 165,
        "wrTP1": 53.3,
        "expR": 0.093
      }
    },
    "expR_spread": 0.461,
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
        "n": 40,
        "wrTP1": 57.5,
        "expR": -0.038
      },
      "NQ": {
        "n": 38,
        "wrTP1": 55.3,
        "expR": 0.239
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
        "n": 25,
        "wrTP1": 52.0,
        "expR": 0.06
      },
      "ES": {
        "n": 23,
        "wrTP1": 39.1,
        "expR": -0.075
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
    "expR_spread": 0.462,
    "verdict": "instrument-specific"
  },
  "2m/RETEST/LONG": {
    "symbols": {
      "NQ": {
        "n": 1910,
        "wrTP1": 46.3,
        "expR": 0.024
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
        "n": 2183,
        "wrTP1": 46.4,
        "expR": -0.011
      },
      "YM": {
        "n": 2338,
        "wrTP1": 48.4,
        "expR": 0.066
      }
    },
    "expR_spread": 0.085,
    "verdict": "universal"
  },
  "2m/RETEST/SHORT": {
    "symbols": {
      "ES": {
        "n": 1557,
        "wrTP1": 47.1,
        "expR": 0.018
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
        "n": 1434,
        "wrTP1": 44.6,
        "expR": 0.047
      },
      "CL": {
        "n": 1372,
        "wrTP1": 50.1,
        "expR": 0.044
      }
    },
    "expR_spread": 0.047,
    "verdict": "universal"
  },
  "3m/INV/LONG": {
    "symbols": {
      "CL": {
        "n": 10,
        "wrTP1": 60.0,
        "expR": 0.013
      },
      "YM": {
        "n": 18,
        "wrTP1": 61.1,
        "expR": 0.049
      },
      "NQ": {
        "n": 9,
        "wrTP1": 66.7,
        "expR": 0.128
      },
      "ES": {
        "n": 12,
        "wrTP1": 50.0,
        "expR": -0.138
      },
      "GC": {
        "n": 5,
        "wrTP1": 20.0,
        "expR": -0.756
      }
    },
    "expR_spread": 0.884,
    "verdict": "instrument-specific"
  },
  "3m/INV/SHORT": {
    "symbols": {
      "GC": {
        "n": 8,
        "wrTP1": 37.5,
        "expR": -0.415
      },
      "YM": {
        "n": 12,
        "wrTP1": 91.7,
        "expR": 0.348
      },
      "ES": {
        "n": 7,
        "wrTP1": 85.7,
        "expR": 0.323
      },
      "CL": {
        "n": 4,
        "wrTP1": 100.0,
        "expR": 0.465
      },
      "NQ": {
        "n": 7,
        "wrTP1": 85.7,
        "expR": 0.565
      }
    },
    "expR_spread": 0.98,
    "verdict": "instrument-specific"
  },
  "3m/RETEST/LONG": {
    "symbols": {
      "YM": {
        "n": 979,
        "wrTP1": 52.8,
        "expR": 0.1
      },
      "ES": {
        "n": 990,
        "wrTP1": 51.4,
        "expR": 0.056
      },
      "NQ": {
        "n": 867,
        "wrTP1": 49.0,
        "expR": 0.009
      },
      "CL": {
        "n": 1021,
        "wrTP1": 54.8,
        "expR": 0.119
      },
      "GC": {
        "n": 970,
        "wrTP1": 52.5,
        "expR": 0.15
      }
    },
    "expR_spread": 0.141,
    "verdict": "universal"
  },
  "3m/RETEST/SHORT": {
    "symbols": {
      "NQ": {
        "n": 794,
        "wrTP1": 55.4,
        "expR": 0.165
      },
      "ES": {
        "n": 829,
        "wrTP1": 51.1,
        "expR": 0.061
      },
      "GC": {
        "n": 828,
        "wrTP1": 53.6,
        "expR": 0.122
      },
      "CL": {
        "n": 937,
        "wrTP1": 53.8,
        "expR": 0.094
      },
      "YM": {
        "n": 879,
        "wrTP1": 52.1,
        "expR": 0.147
      }
    },
    "expR_spread": 0.104,
    "verdict": "universal"
  },
  "5m/INV/LONG": {
    "symbols": {
      "NQ": {
        "n": 15,
        "wrTP1": 66.7,
        "expR": 0.3
      },
      "YM": {
        "n": 16,
        "wrTP1": 68.8,
        "expR": 0.05
      },
      "ES": {
        "n": 15,
        "wrTP1": 60.0,
        "expR": -0.055
      },
      "CL": {
        "n": 10,
        "wrTP1": 70.0,
        "expR": 0.49
      },
      "GC": {
        "n": 8,
        "wrTP1": 75.0,
        "expR": 0.124
      },
      "BTCUSDT": {
        "n": 8,
        "wrTP1": 62.5,
        "expR": -0.062
      },
      "ETHUSDT": {
        "n": 8,
        "wrTP1": 75.0,
        "expR": 0.08
      }
    },
    "expR_spread": 0.552,
    "verdict": "instrument-specific"
  },
  "5m/INV/SHORT": {
    "symbols": {
      "NQ": {
        "n": 9,
        "wrTP1": 55.6,
        "expR": 0.56
      },
      "YM": {
        "n": 12,
        "wrTP1": 16.7,
        "expR": -0.782
      },
      "ES": {
        "n": 8,
        "wrTP1": 62.5,
        "expR": 0.62
      },
      "GC": {
        "n": 8,
        "wrTP1": 62.5,
        "expR": 0.326
      },
      "CL": {
        "n": 8,
        "wrTP1": 50.0,
        "expR": -0.253
      },
      "BTCUSDT": {
        "n": 11,
        "wrTP1": 63.6,
        "expR": -0.022
      },
      "ETHUSDT": {
        "n": 4,
        "wrTP1": 50.0,
        "expR": -0.148
      }
    },
    "expR_spread": 1.402,
    "verdict": "instrument-specific"
  },
  "5m/RETEST/LONG": {
    "symbols": {
      "GC": {
        "n": 497,
        "wrTP1": 49.3,
        "expR": 0.176
      },
      "ES": {
        "n": 771,
        "wrTP1": 49.8,
        "expR": 0.099
      },
      "YM": {
        "n": 818,
        "wrTP1": 50.5,
        "expR": 0.117
      },
      "CL": {
        "n": 697,
        "wrTP1": 53.1,
        "expR": 0.141
      },
      "NQ": {
        "n": 778,
        "wrTP1": 47.9,
        "expR": 0.079
      },
      "BTCUSDT": {
        "n": 1120,
        "wrTP1": 54.3,
        "expR": 0.105
      },
      "ETHUSDT": {
        "n": 1078,
        "wrTP1": 52.8,
        "expR": 0.065
      }
    },
    "expR_spread": 0.111,
    "verdict": "universal"
  },
  "5m/RETEST/SHORT": {
    "symbols": {
      "NQ": {
        "n": 474,
        "wrTP1": 45.6,
        "expR": 0.05
      },
      "ES": {
        "n": 538,
        "wrTP1": 48.9,
        "expR": 0.193
      },
      "GC": {
        "n": 783,
        "wrTP1": 48.5,
        "expR": 0.065
      },
      "YM": {
        "n": 612,
        "wrTP1": 49.7,
        "expR": 0.155
      },
      "CL": {
        "n": 545,
        "wrTP1": 49.7,
        "expR": 0.091
      },
      "ETHUSDT": {
        "n": 821,
        "wrTP1": 57.9,
        "expR": 0.185
      },
      "BTCUSDT": {
        "n": 852,
        "wrTP1": 56.1,
        "expR": 0.134
      }
    },
    "expR_spread": 0.143,
    "verdict": "universal"
  }
}
```

## Contexto de noticias
```json
{
  "available": true,
  "n_events": 7,
  "near_news_30m": {
    "n": 242,
    "wrTP1": 58.3,
    "nSL": 89,
    "nTO": 12,
    "expR": 0.308,
    "pf": 1.81,
    "expRnet": 0.191,
    "pfNet": 1.47,
    "mfe_p25": 16.0,
    "mfe_p50": 33.0,
    "mfe_p75": 124.25,
    "winnerMAE_p75": 19.0,
    "winnerMAE_p90": 65.0,
    "loserMFEbeforeSL_p50": 6.0,
    "bars_win_p50": 2.0,
    "bars_loss_p50": 2.0,
    "entryZoneTk_p50": -24.0,
    "revAfterSL_rate": 55.1
  },
  "away_from_news": {
    "n": 85139,
    "wrTP1": 47.3,
    "nSL": 39295,
    "nTO": 5560,
    "expR": 0.064,
    "pf": 1.13,
    "expRnet": -0.055,
    "pfNet": 0.9,
    "mfe_p25": 10.0,
    "mfe_p50": 24.0,
    "mfe_p75": 62.0,
    "winnerMAE_p75": 19.0,
    "winnerMAE_p90": 58.0,
    "loserMFEbeforeSL_p50": 4.0,
    "bars_win_p50": 2.0,
    "bars_loss_p50": 3.0,
    "entryZoneTk_p50": -19.0,
    "revAfterSL_rate": 37.3
  }
}
```

## Scoreboard de predicciones
```json
{
  "n": 11,
  "scored": 6,
  "mae_deltaER": 0.241,
  "hit_direction_rate": 33.3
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
    "hypothesis": "En RETEST, poner el SL en la mecha exacta de la vela del retest (crudo, sin piso ni techo) en vez del stop de 3 capas sube el E[R]. Baja el win rate (stop mas pegado, salta mas) pero los ganadores que sobreviven pagan mucha mas R, y el neto mejora. HASTA 2026-09-04 esto solo certificaba en SHORT (\"no aplica a largos\"); con la muestra de 2026-09-05 TAMBIEN certifica en 1m LONG, asi que se retira la exclusion dura de BUY RETEST y se deja como 'certifica por tf/side, no generalizar sin mirar la tabla'. 2026-09-06: mismas cifras exactas que 2026-09-05 (n identico) porque no llego dato nuevo. 2026-09-07 (lunes, primer dia con trades GENUINAMENTE nuevos post-restauracion, sin repeticion del bug de heal): retest_1m_long paso de n=1087 a n=1135 (+48 pares nuevos, no restaurados) y el delta se mantiene practicamente igual (0.181->0.183) con el CI90 todavia sin cruzar cero -- esta es la primera confirmacion independiente real que pedia el next_steps anterior. retest_1m_short tambien crecio con dato nuevo (n=219->229) y sigue certificando. 2026-09-08 (martes, primer dia habil COMPLETO post-feriado, salto grande de muestra real): retest_1m_long n=1135->1432 (delta 0.183->0.18, estable, segunda confirmacion independiente); retest_1m_short n=229->514 (delta 0.283->0.417, se hizo MAS fuerte); retest_2m_short CERTIFICA POR PRIMERA VEZ (n=129->260, CI90 dejo de cruzar cero); retest_5m_long CERTIFICA POR PRIMERA VEZ pero al filo (n=224->274, CI90=[0.005,0.36], limite inferior casi cero, vigilar que no se revierta con mas muestra); retest_2m_long sigue sin certificar y el delta bajo a casi cero (0.028->0.01, n=596->742). 2026-10-20: hito nuevo -- `since_change` certifica limpio ahora en los 6 de 6 segmentos RETEST del bus (el que faltaba, 5m SHORT, cruzo hoy su CI90 a positivo: [-0.005,0.299] -> [0.004,0.286], n=541->586, limite inferior apenas sobre cero pero real). Documentado en detalle en playbook/buy-retest.md y playbook/sell-retest.md (seccion Gestion). El verdict agregado formal de este experimento sigue en 'flat' por la limitacion de metrica ya conocida (mide con rMultiple, no con rOrig) -- no es evidencia de que el cambio no funcione, es la evidencia real viviendo fuera de ese campo. A evaluar en la revision semanal del domingo (2026-week-43): si corresponde subir la confianza documentada de 'aplicado, parcial' a 'aplicado, 6/6 certifican' y si shadow_rules deberia empezar a razonar sobre rOrig en el segmento del gate (5m LONG). No se decide hoy. 2026-10-31: muestra mucho mayor y delta estable -- retestBar (RETEST 2m/5m) E[R] 0.131 vs 0.036 de 3-capas, delta 0.095 CI90 [0.077,0.114] n=29603; retestBar2 (RETEST 1m SHORT) E[R] 0.063 vs 0.022, delta 0.041 CI90 [0.012,0.069] n=8744. Ambos CI90 siguen sin cruzar cero con n mucho mas grande que en octubre. candle1 (INVERSION) sigue sin certificar (CI90 cruza cero, n=936, bajo volumen). El verdict agregado formal sigue 'flat' por el mismo mismatch de metrica ya documentado (mide rMultiple, no rOrig); la evidencia real sigue viviendo en sl_origin_vs_layer. 2026-11-02: lunes, dato nuevo chico y parejo en todo el bus (+282 pares). retestBar (RETEST 2m/5m/15m/29m) sube a n=29983 (de 29603), E[R] 0.138 vs 0.037 de 3-capas, delta 0.101 CI90=[0.083,0.12] -- delta un poco mas fuerte que el 31-oct (0.095), CI90 sin cruzar cero con una confirmacion mas. retestBar2 (RETEST 1m SHORT) n=8758 (de 8744), E[R] 0.061 vs 0.021, delta 0.041 CI90=[0.012,0.07], practicamente igual a ayer. candle1 (INVERSION) sigue sin certificar (CI90 cruza cero, n=942). Nada cambia la conclusion: sigue siendo el candidato mas fuerte del bus, aun sin aplicarse en Pine. 2026-11-04: miercoles, dato nuevo chico y parejo en todo el bus. retestBar (RETEST 2m/3m/5m/15m/29m) sube a n=32083 (de 29983), E[R] 0.151 vs 0.043 de 3-capas, delta 0.109 CI90=[0.091,0.127] -- delta mas fuerte que el 11-02 (0.101), sigue sin cruzar cero con una confirmacion mas y la muestra mas grande hasta ahora. retestBar2 (RETEST 1m SHORT) n=9561 (de 8758), E[R] 0.059 vs 0.02, delta 0.04 CI90=[0.012,0.067], practicamente igual a antes. candle1 (INVERSION) hoy mostro una lectura ruidosa: orig_expR salta a 2.128 (de ordenes de magnitud mas chicos en lecturas previas) con CI90=[-0.073,6.075] n=995 -- es varianza de cola gorda por SL estructural muy ajustado (slOrigTk mediana=6 ticks) combinada con n todavia chico, no un cambio real ni un bug de pipeline (el filtro invalid_geometry de analyze.py ya excluye slOrigTk<=1; esto es ruido dentro del rango valido). Sigue sin certificar, no cambia el tratamiento de candle1 como no-propuesta. Conclusion sin cambio: retestBar/retestBar2 siguen siendo el candidato mas fuerte del bus, aun sin aplicarse en Pine -- con n=32083+9561=41644 ya se acerca al umbral n>=100 por overall varias veces sobre, listo para formalizarse como propuesta concreta en la revision semanal del domingo 2026-11-08. 2026-11-05: jueves, dato nuevo chico y parejo en todo el bus (+1512 pares). sl_origin_vs_layer.by_basis.retestBar (RETEST 2m/3m/5m/15m/29m) sube a n=33281 (de 32083), E[R] 0.158 vs 0.048 de 3-capas, delta 0.11 CI90=[0.091,0.129] -- estable, una confirmacion mas. retestBar2 (RETEST 1m SHORT) n=9714 (de 9561), E[R] 0.062 vs 0.021, delta 0.041 CI90=[0.014,0.068], practicamente igual. Hallazgo del dia en since_change (medicion desde que el cambio se aplico el 2026-09-26, distinta de by_basis que es paralela sin fecha): 1m/RETEST/LONG, el unico de los 6 segmentos RETEST que seguia al filo cruzando cero, vuelve a cruzar a positivo (delta 0.034 CI90=[0.003,0.065], n=7660->8003) -- con esto los 6 de 6 segmentos RETEST tienen delta_beats_zero=true en since_change de forma simultanea, algo que ya paso una vez (2026-10-20) y se revirtio en este mismo segmento. Dado ese historial de vaiven justo en el limite, se trata como una recuperacion a vigilar 2-3 lecturas mas, no como confirmacion definitiva del 6/6. Conclusion sin cambio de fondo: retestBar/retestBar2 siguen siendo el candidato mas fuerte del bus para la propuesta formal de la revision semanal del domingo 2026-11-08, aun sin aplicarse en Pine. 2026-11-06: viernes, dato nuevo chico y parejo en todo el bus (+1337 pares). sl_origin_vs_layer.by_basis.retestBar (RETEST 2m/3m/5m/15m/29m) sube a n=34155 (de 33281), E[R] 0.166 vs 0.052 de 3-capas, delta 0.115 CI90=[0.096,0.134] -- un poco mas fuerte que ayer (0.11), sigue sin cruzar cero con una confirmacion mas. retestBar2 (RETEST 1m SHORT) n=9972 (de 9714), E[R] 0.065 vs 0.023, delta 0.042 CI90=[0.015,0.07], practicamente igual. since_change (desde 2026-09-26): 1m/RETEST/LONG mantiene por segundo dia consecutivo delta_beats_zero=true tras el cruce de ayer (delta=0.034 CI90=[0.004,0.064], n=8003->8193, practicamente plano) -- los 6 de 6 segmentos RETEST siguen con delta_beats_zero=true de forma simultanea por segunda lectura seguida; se mantiene la cautela (ya se revirtio una vez el 2026-10-20 justo despues de certificar), vigilar 1-2 lecturas mas antes de llamarlo estable. Conclusion sin cambio de fondo: retestBar/retestBar2 siguen siendo el candidato mas fuerte del bus para la propuesta formal de la revision semanal del domingo 2026-11-08, aun sin aplicarse en Pine. 2026-11-08 (domingo, REVISION SEMANAL 2026-week-45): se formaliza el estado de este experimento -- sl_origin_vs_layer.since_change (n=31991) confirma los 6 segmentos clasicos (1m/2m/5m x LONG/SHORT) sin ninguna reversion en 44 dias (1m LONG, el mas fragil, delta=0.032 CI90=[0.003,0.061] n=8288; 5m SHORT el efecto mas grande, delta=0.407 CI90=[0.184,0.711] n=1784) y SUMA dos TF nuevos que certifican limpio por primera vez con muestra post-cambio ya grande: 3m LONG delta=0.242 CI90=[0.162,0.323] n=1536 y 15m LONG delta=0.724 CI90=[0.34,1.174] n=567 (ambos TF heredan el mismo SL del Pine desde que existen, no requieren un cambio nuevo). Quedan sin certificar por edad/muestra (ningun delta negativo, solo CI90 cruzando cero): 3m SHORT (0.079 [-0.013,0.178] n=1370), 15m SHORT (0.161 [-0.025,0.37] n=505), 29m LONG (0.378 [-0.012,0.864] n=257), 29m SHORT (0.037 [-0.104,0.207] n=296). DECISION FORMAL: se trata este experimento como confirmado en la practica para 8/12 segmentos RETEST, aunque el verdict mecanico de eval_experiments() (beforeN=18341, afterN=37917) siga en 'flat' por el mismatch de metrica ya documentado desde 2026-09-27 (mide rMultiple, la base que el propio cambio reemplazo, no rOrig). Esta limitacion se declara PERMANENTE desde hoy: no se recalcula ni se replantea cada corrida -- la medicion que manda para este experimento especifico es sl_origin_vs_layer.since_change, el verdict generico de eval_experiments() queda documentado como no aplicable a un experimento que redefine la base de medicion de si mismo. No se modifica eval_experiments() para crear un caso especial (riesgo de romper la evaluacion generica de otros experimentos). Ningun cambio de input nuevo en scalp_command.pine: el cambio real sigue aplicado desde 2026-09-26, sin ajustes. Detalle completo en reviews/2026-week-45.md. 2026-11-10: martes, dato nuevo chico y parejo en todo el bus (+942 pares LONG, +552 SHORT). sl_origin_vs_layer.by_basis.retestBar (RETEST 2m/3m/5m/15m/29m) sube a n=36470 (de 34155), E[R] 0.201 vs 0.058 de 3-capas, delta 0.143 CI90=[0.11,0.183] -- mas fuerte que el 11-06 (0.115), sigue sin cruzar cero con una confirmacion mas. retestBar2 (RETEST 1m SHORT) n=10470 (de 9972), E[R] 0.064 vs 0.027, delta 0.037 CI90=[0.011,0.065], practicamente igual. HALLAZGO DEL DIA en since_change: 29m/RETEST/LONG -- el segmento exacto del gate de ejecucion -- certifica por PRIMERA VEZ (delta=0.351 CI90=[0.009,0.783] n=291, ayer [-0.005,0.828] n=271 al filo negativo). Con esto 9/12 segmentos RETEST certifican de forma limpia (antes 8/12). El limite inferior (0.009) es muy ajustado y el n todavia chico (291) -- mismo patron de 'cruce justo en el filo' que ya se revirtio una vez en 1m/RETEST/LONG el 2026-10-20, asi que se trata como hallazgo a confirmar 2-3 lecturas mas, NO como slCauseMitigated=true del gate (ese campo depende del verdict formal de eval_experiments(), que sigue flat por el mismatch de metrica ya documentado como PERMANENTE desde 2026-11-08). Quedan sin certificar: 3m SHORT (0.072 [-0.012,0.167] n=1490), 15m SHORT (0.158 [-0.008,0.354] n=596, el mas cerca de certificar), 29m SHORT (0.08 [-0.052,0.236] n=329) -- ninguno con delta negativo, los tres mejoran su limite inferior frente a ayer. Ningun cambio de input nuevo en scalp_command.pine: el cambio real sigue aplicado desde 2026-09-26, sin ajustes. 2026-11-11: miercoles, dato nuevo moderado y parejo en todo el bus (+625 pares LONG, +695 SHORT). sl_origin_vs_layer.by_basis.retestBar (RETEST 2m/3m/5m/15m/29m) sube a n=37429 (de 36470), E[R] 0.203 vs 0.058 de 3-capas, delta 0.145 CI90=[0.114,0.186] -- mas fuerte que el 11-10 (0.143), sigue sin cruzar cero con una confirmacion mas. retestBar2 (RETEST 1m SHORT) n=10643 (de 10470), E[R] 0.064 vs 0.028, delta 0.036 CI90=[0.008,0.063], practicamente igual. HALLAZGO DEL DIA en since_change: dos cambios de estado simultaneos -- (1) 3m/RETEST/SHORT certifica por PRIMERA VEZ (delta=0.086 CI90=[0.012,0.174] n=1670, ayer [-0.012,0.167] n=1490, al filo negativo); (2) 29m/RETEST/LONG -- el segmento exacto del gate de ejecucion -- tiene su SEGUNDA lectura consecutiva confirmando (delta=0.36 CI90=[0.041,0.764] n=318, ayer [0.009,0.783] n=291) y el limite inferior mejora de 0.009 a 0.041, mas comodo que la primera lectura. Con esto 10/12 segmentos RETEST certifican de forma limpia (antes 9/12). Quedan sin certificar: 15m SHORT (0.135 [-0.013,0.311] n=647) y 29m SHORT (0.121 [-0.003,0.274] n=361, el mas cerca de certificar) -- ninguno con delta negativo. Politica sin cambio: 29m/RETEST/LONG necesita 2-3 lecturas seguidas antes de tratarse como estable (esta es la #2, criterio de reversion ya visto una vez en 1m/RETEST/LONG el 2026-10-20); no se marca slCauseMitigated=true del gate todavia (ese campo depende del verdict formal de eval_experiments(), que sigue flat por el mismatch de metrica ya documentado como PERMANENTE desde 2026-11-08). Ningun cambio de input nuevo en scalp_command.pine: el cambio real sigue aplicado desde 2026-09-26, sin ajustes. 2026-11-12: jueves, dato nuevo moderado (+1222 pares LONG, +520 SHORT). sl_origin_vs_layer.by_basis.retestBar n=38805 (de 37429), E[R] 0.208 vs 0.061, delta 0.147 CI90=[0.118,0.187], estable/ligeramente mas fuerte. retestBar2 (1m SHORT) n=10755, delta 0.035 CI90=[0.007,0.062] -- positivo pero limite inferior estrechandose lectura a lectura (0.012->0.008->0.007), vigilar. HALLAZGO DEL DIA en since_change: (1) 29m/RETEST/LONG -- segmento del gate -- TERCERA lectura consecutiva confirmando (delta=0.402 CI90=[0.106,0.771] n=344), limite inferior subiendo tres dias seguidos (0.009->0.041->0.106): cumple la politica de 2-3 lecturas, se trata como estable en la medicion paralela; (2) 29m/RETEST/SHORT certifica por PRIMERA VEZ (delta=0.134 CI90=[0.019,0.265] n=407). 11/12 segmentos RETEST certifican; solo falta 15m SHORT (0.114 [-0.023,0.277] n=697). slCauseMitigated del gate sigue false (verdict mecanico flat, mismatch permanente desde 2026-11-08). Ningun cambio de input nuevo en scalp_command.pine. 2026-11-13: viernes, +1653 pares en el bus. by_basis.retestBar n=40017, E[R] 0.226 vs 0.063, delta 0.163 CI90=[0.127,0.204] (mas fuerte que ayer 0.147). retestBar2 (1m SHORT) n=10926 delta 0.036 CI90=[0.009,0.063]. since_change: 29m/RETEST/LONG (gate) CUARTA lectura seguida certificando, delta=0.483 CI90=[0.182,0.834] n=375, limite inferior subiendo 4 dias seguidos. 29m SHORT segunda lectura (0.149 [0.034,0.276]). 11/12 certifican; 15m SHORT sigue sin (0.12 [-0.015,0.28] n=718). 1m SHORT limite inferior 0.006, vigilar. candle1 (INVERSION) aparece 'certificando' en by_basis pero lo produce un outlier en 5m/INV/SHORT (delta 68.7, n=29): ruido, no se propone. slCauseMitigated sigue false (mismatch permanente). Sin cambio de input en Pine. 2026-11-15 (domingo, REVISION SEMANAL 2026-week-46): QUINTA lectura consecutiva confirmando en 29m/RETEST/LONG (segmento del gate), delta=0.544 CI90=[0.226,0.834->0.918] n=403 (ayer 0.483 [0.182,0.834] n=375) -- limite inferior sube por quinto dia seguido (0.009->0.041->0.106->0.182->0.226). 29m/RETEST/SHORT confirma tambien (delta=0.146 CI90=[0.038,0.274] n=438). 11/12 segmentos RETEST certifican hoy en since_change; solo 15m/RETEST/SHORT sigue al filo (delta=0.119 CI90=[-0.009,0.269] n=768). Novedad metodologica de la semana (no de este experimento en si): ayer (2026-11-14) se agrego a analyze.py el E[R] NETO de costes (COST_TICKS) en toda tabla, incluida segment_significance (ahora survives_fdr10 mide neto). Aplicado a sl_origin_vs_layer esto no cambia nada (sl_origin_vs_layer mide rOrig vs rMultiple, ambos con el mismo signo de costes, se cancelan en el delta); la limitacion permanente del verdict mecanico de eval_experiments() (mide rMultiple, no rOrig) declarada el 2026-11-08 sigue sin cambios y sigue siendo la razon de que slCauseMitigated del gate siga false. Ningun cambio de input nuevo en scalp_command.pine: el cambio real sigue aplicado desde 2026-09-26, sin ajustes. Detalle completo de la revision semanal en reviews/2026-week-46.md (el hallazgo principal de hoy es sobre shadow_rules, no sobre este experimento). 2026-11-21/22: CORRECCION IMPORTANTE. La investigacion de sl-inv-fvg-candle1-2026-11-21 (reviews/2026-11-21-inv-candle1.md) encontro que el 'since_change certifica 11/12 segmentos' de este experimento esta inflado por el mismo artefacto que en INV: estirones de 1-3 ticks de stop que cobran decenas de R y dominan la media bruta. Se agrego by_basis_min_stop (stop estructural >=0.3 ATR 1m) a sl_origin_vs_layer y, 2026-11-22, un by_tf_kind_side_min_stop dentro de since_change para medir por segmento con el mismo filtro + neto de costes + IC90 por dias. Resultado (since_change, post-2026-09-26, filtrado): 1m/LONG delta_net=-0.145 CI90=[-0.18,-0.107] n=8541 (PIERDE); 1m/SHORT delta_net=-0.086 CI90=[-0.112,-0.061] n=9185 (PIERDE); 2m/LONG delta_net=-0.102 CI90=[-0.131,-0.073] n=4546 (PIERDE); 2m/SHORT delta_net=-0.09 CI90=[-0.123,-0.052] n=4460 (PIERDE); 3m/LONG delta_net=-0.03 CI90=[-0.057,-0.002] n=2802 (pierde, al filo); 3m/SHORT delta_net=-0.064 CI90=[-0.107,-0.023] n=2524 (PIERDE); 5m/LONG delta_net=+0.055 CI90=[0.022,0.09] n=3101 (GANA); 5m/SHORT delta_net=+0.055 CI90=[0.004,0.106] n=2781 (GANA); 15m/LONG delta_net=+0.124 CI90=[0.063,0.194] n=1095 (GANA); 15m/SHORT delta_net=-0.016 CI90=[-0.092,0.046] n=966 (sin evidencia, cruza cero); 29m/LONG (gate) delta_net=+0.066 CI90=[-0.037,0.166] n=482 (sin evidencia, cruza cero); 29m/SHORT delta_net=+0.047 CI90=[-0.05,0.133] n=528 (sin evidencia, cruza cero). CONCLUSION: el cambio aplicado (global, todos los TF RETEST) es una MEZCLA -- confirma que PIERDE en 1m/2m/3m (el volumen mas grande del bus, ~27500 pares) y confirma que GANA en 5m y 15m/LONG (~7000 pares); 15m/SHORT y 29m (ambos lados, incluido el segmento del gate) siguen sin evidencia en ninguna direccion. El bus-level agregado (retestBar, n=41318) sale negativo (delta_net=-0.066 CI90=[-0.084,-0.049]) porque el volumen de 1m/2m/3m domina el promedio. Las 6 predicciones originales de predictions.jsonl (W37/W39, todas con signo positivo esperado +0.14 a +0.57) tenian razon de direccion solo en 5m (2/6); 1m/2m LONG y SHORT se revierten respecto a lo predicho. Esto explica el prediction_scoreboard de hoy (hit_direction_rate=33.3%, peor que azar). Propuesta formal en reviews/2026-week-47.md: revertir el input a 3-capas en 1m/2m/3m, mantenerlo en 5m y 15m/LONG, dejar 15m/SHORT y 29m sin tocar hasta tener evidencia. status sigue 'applied' (el cambio global SIGUE activo en TradingView sin ajuste todavia) pero ya no se trata como 'confirma 11/12 limpio'; ver experimento nuevo sl-basis-retest-narrow-2026-11-22 para la propuesta de acotar el scope.",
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
    "afterN": 65208,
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
      "n": 65208,
      "wrTP1": 47.7,
      "nSL": 30235,
      "nTO": 3857,
      "expR": 0.067,
      "pf": 1.14,
      "expRnet": -0.042,
      "pfNet": 0.92,
      "mfe_p25": 11.0,
      "mfe_p50": 27.0,
      "mfe_p75": 72.0,
      "winnerMAE_p75": 21.0,
      "winnerMAE_p90": 81.0,
      "loserMFEbeforeSL_p50": 4.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -22.0,
      "revAfterSL_rate": 39.0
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
      "2026-11-22: SEGUNDA lectura, mismo resultado con mas muestra (sl_origin_vs_layer.by_basis_min_stop.candle1): n=1099, E[R]neto 3capas=0.037 vs vela1=-0.183, delta_net=-0.22 CI90=[-0.322,-0.115] (confirma negativo, no cruza cero). Cierra como RECHAZADO, no proponer de nuevo sin evidencia nueva desde cero."
    ],
    "verdict": "rejected"
  },
  {
    "id": "sl-basis-retest-narrow-2026-11-22",
    "status": "proposed",
    "hypothesis": "sl_basis_retest (aplicado globalmente a todo RETEST desde 2026-09-26) PIERDE neto en 1m/2m/3m y GANA neto en 5m/15m-LONG (ver nota 2026-11-22 de sl-retest-wick-2026-09-03). Acotar el input a solo 5m y 15m-LONG, y volver a 3 capas en 1m/2m/3m, deberia subir el E[R] neto agregado de RETEST sin perder la ganancia donde el SL estructural si funciona.",
    "param": "sl_basis_retest (alcance por TF/lado, no el basis en si)",
    "from": "aplicado a todos los TF y lados RETEST",
    "to": "aplicado solo en 5m (LONG y SHORT) y 15m LONG; 3 capas en 1m, 2m, 3m, 15m SHORT y 29m (ambos lados)",
    "changeDate": null,
    "segment": {
      "kind": "RETEST"
    },
    "targetMetric": "expR neto de costes",
    "minAfterN": 40,
    "evidence": "sl_origin_vs_layer.since_change.by_tf_kind_side_min_stop (2026-11-22, filtro stop>=0.3 ATR 1m, neto, IC90 por dias): 1m/LONG delta_net=-0.145 CI90=[-0.18,-0.107] n=8541; 1m/SHORT delta_net=-0.086 CI90=[-0.112,-0.061] n=9185; 2m/LONG delta_net=-0.102 CI90=[-0.131,-0.073] n=4546; 2m/SHORT delta_net=-0.09 CI90=[-0.123,-0.052] n=4460; 3m/LONG delta_net=-0.03 CI90=[-0.057,-0.002] n=2802; 3m/SHORT delta_net=-0.064 CI90=[-0.107,-0.023] n=2524; 5m/LONG delta_net=+0.055 CI90=[0.022,0.09] n=3101; 5m/SHORT delta_net=+0.055 CI90=[0.004,0.106] n=2781; 15m/LONG delta_net=+0.124 CI90=[0.063,0.194] n=1095; 15m/SHORT delta_net=-0.016 CI90=[-0.092,0.046] n=966 (sin evidencia); 29m/LONG delta_net=+0.066 CI90=[-0.037,0.166] n=482 (sin evidencia, es el segmento del gate); 29m/SHORT delta_net=+0.047 CI90=[-0.05,0.133] n=528 (sin evidencia).",
    "risks": "1) No se sabe si el Pine actual permite activar sl_basis_retest por TF/lado o es un toggle global unico -- confirmar con Jesus antes de proponer el cambio en firme. 2) 15m/SHORT y 29m (ambos lados) quedan en 'mantener 3 capas' por falta de evidencia, no porque se haya confirmado que pierden -- revisar cuando acumulen muestra. 3) marcar experimental hasta 40+ muestras post-cambio en cada segmento tocado, por el historial de este parametro (ya tuvo un veredicto mecanico 'flat' permanente por mismatch de metrica).",
    "next_steps": [
      "2026-11-22: propuesto en reviews/2026-week-47.md. No aplicado. Si Jesus lo implementa, poner changeDate y medir con sl_origin_vs_layer.since_change (no con prediction_scoreboard antes/despues de rMultiple, que ya demostro acertar la direccion solo 2/6 veces en el cambio original)."
    ],
    "notes": [
      "2026-11-22: alta tras cerrar que el experimento aplicado 2026-09-26 es una mezcla por TF, no un resultado uniforme. Ver sl-retest-wick-2026-09-03 para el detalle completo."
    ],
    "beforeN": 83549,
    "afterN": 0,
    "before": {
      "n": 83549,
      "wrTP1": 47.3,
      "nSL": 38671,
      "nTO": 5370,
      "expR": 0.064,
      "pf": 1.13,
      "expRnet": -0.055,
      "pfNet": 0.9,
      "mfe_p25": 10.0,
      "mfe_p50": 25.0,
      "mfe_p75": 62.0,
      "winnerMAE_p75": 19.0,
      "winnerMAE_p90": 58.0,
      "loserMFEbeforeSL_p50": 4.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -20.0,
      "revAfterSL_rate": 37.7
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
    "date": "2026-11-28",
    "session": "asia",
    "runType": "pre-asia",
    "generatedAt": "2026-11-27T16:36:00-06:00",
    "schema": "sa-plan-2",
    "cleanest": "ES",
    "focus": {
      "sym": "ES",
      "verdict": "WAIT",
      "window": "domingo 17:00 - 02:00 CT",
      "setup": {
        "es": "pullback EMA20/50 5m 7290.75-7295.75 antes de un retest del máximo de la semana",
        "en": "5m EMA20/50 pullback 7290.75-7295.75 before a retest of the week's high"
      },
      "trigger": {
        "es": "reclamo con cierre 5m sobre 7296 tras tocar el cluster",
        "en": "5m closing reclaim above 7296 after tagging the cluster"
      },
      "invalid": {
        "es": "cierre 1h bajo 7254.50 (EMA50 1h)",
        "en": "1h close below 7254.50 (1h EMA50)"
      },
      "note": {
        "es": "ES es el más limpio de los 5 (sin frameConflict) pero sin dato fresco de fin de semana no hay GO; no fuerces nada hasta que reabra el domingo",
        "en": "ES is the cleanest of the 5 (no frame conflict) but without fresh weekend data there's no GO; don't force anything until Sunday's reopen"
      }
    },
    "alarm": null,
    "dataHealth": {
      "snapshot": "OK",
      "builtAtAgeMin": 51,
      "stale": [],
      "missing": [],
      "notes": {
        "es": "feed por símbolo congelado desde el cierre anticipado de Black Friday (~12:00-13:45 CT, NQ/ES/YM; ~13:45 CT GC/CL) hasta la reapertura del domingo 17:00 CT: no es una caída del cron, es el parón de fin de semana. Conviccion de los 5 instrumentos capada a 'baja' esta corrida por la regla dura de datos (sin feed fresco no hay GO). El calendario de noticias tampoco trae eventos nuevos para la semana que entra (puede no estar refrescado aún).",
        "en": "per-symbol feed frozen since Black Friday's early close (~12:00-13:45 CT for NQ/ES/YM; ~13:45 CT for GC/CL) until Sunday's 17:00 CT reopen: this is not a cron outage, it's the weekend pause. All 5 instruments' conviction is capped at 'low' this run under the hard data rule (no fresh feed, no GO). The news calendar also carries no new events for the coming week yet (it may not have refreshed)."
      }
    },
    "calendarContext": {
      "tags": [],
      "note": {
        "es": "sin FOMC/NFP/CPI para la reapertura del domingo; fin de mes cae el lunes 30-nov, fuera de esta sesión",
        "en": "no FOMC/NFP/CPI for Sunday's reopen; month-end falls on Monday Nov 30, outside this session"
      }
    },
    "newsRisk": {
      "level": "NINGUNA",
      "session": "asia",
      "events": [],
      "note": {
        "es": "sin eventos de alto impacto cargados para la reapertura; revisar en la corrida del domingo cuando el calendario de la semana entre al feed",
        "en": "no high-impact events loaded for the reopen; check again on Sunday's run once the coming week's calendar loads into the feed"
      }
    },
    "macroContext": {
      "risk": "BAJO",
      "drivers": [
        {
  
```

## Session Analyst x resultado scalp (hipotesis AVOID rinde peor)
```json
{
  "available": true,
  "n_matched": 53665,
  "by_verdict": {
    "AVOID": {
      "n": 5989,
      "wrTP1": 46.1,
      "nSL": 2839,
      "nTO": 391,
      "expR": 0.077,
      "pf": 1.16,
      "expRnet": -0.048,
      "pfNet": 0.91,
      "mfe_p25": 11.0,
      "mfe_p50": 23.0,
      "mfe_p75": 51.0,
      "winnerMAE_p75": 16.0,
      "winnerMAE_p90": 32.0,
      "loserMFEbeforeSL_p50": 4.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -17.0,
      "revAfterSL_rate": 39.1
    },
    "GO": {
      "n": 4732,
      "wrTP1": 47.4,
      "nSL": 2262,
      "nTO": 228,
      "expR": -0.006,
      "pf": 0.99,
      "expRnet": -0.159,
      "pfNet": 0.72,
      "mfe_p25": 8.0,
      "mfe_p50": 18.0,
      "mfe_p75": 40.0,
      "winnerMAE_p75": 13.0,
      "winnerMAE_p90": 29.0,
      "loserMFEbeforeSL_p50": 3.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -15.0,
      "revAfterSL_rate": 40.7
    },
    "WAIT": {
      "n": 42944,
      "wrTP1": 47.7,
      "nSL": 19797,
      "nTO": 2651,
      "expR": 0.078,
      "pf": 1.16,
      "expRnet": -0.06,
      "pfNet": 0.89,
      "mfe_p25": 9.0,
      "mfe_p50": 21.0,
      "mfe_p75": 49.0,
      "winnerMAE_p75": 15.0,
      "winnerMAE_p90": 33.0,
      "loserMFEbeforeSL_p50": 4.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -17.0,
      "revAfterSL_rate": 37.4
    }
  },
  "by_verdict_ci90": {
    "AVOID": {
      "expR": 0.077,
      "ci90": [
        0.015,
        0.156
      ],
      "p_mean_le_0": 0.021,
      "expRnet": -0.048,
      "ci90net": [
        -0.112,
        0.034
      ],
      "p_net_le_0": 0.847,
      "n": 5780,
      "days": 36,
      "ci_method": "day-clustered bootstrap"
    },
    "GO": {
      "expR": -0.006,
      "ci90": [
        -0.059,
        0.043
      ],
      "p_mean_le_0": 0.57,
      "expRnet": -0.159,
      "ci90net": [
        -0.207,
        -0.109
      ],
      "p_net_le_0": 1.0,
      "n": 4610,
      "days": 34,
      "ci_method": "day-clustered bootstrap"
    },
    "WAIT": {
      "expR": 0.078,
      "ci90": [
        0.055,
        0.101
      ],
      "p_mean_le_0": 0.0,
      "expRnet": -0.06,
      "ci90net": [
        -0.086,
        -0.035
      ],
      "p_net_le_0": 1.0,
      "n": 41661,
      "days": 63,
      "ci_method": "day-clustered bootstrap"
    }
  },
  "avoid_vs_rest": {
    "AVOID": {
      "n": 5989,
      "wrTP1": 46.1,
      "nSL": 2839,
      "nTO": 391,
      "expR": 0.077,
      "pf": 1.16,
      "expRnet": -0.048,
      "pfNet": 0.91,
      "mfe_p25": 11.0,
      "mfe_p50": 23.0,
      "mfe_p75": 51.0,
      "winnerMAE_p75": 16.0,
      "winnerMAE_p90": 32.0,
      "loserMFEbeforeSL_p50": 4.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -17.0,
      "revAfterSL_rate": 39.1
    },
    "GO_or_WAIT": {
      "n": 47676,
      "wrTP1": 47.7,
      "nSL": 22059,
      "nTO": 2879,
      "expR": 0.069,
      "pf": 1.15,
      "expRnet": -0.07,
      "pfNet": 0.87,
      "mfe_p25": 9.0,
      "mfe_p50": 21.0,
      "mfe_p75": 48.0,
      "winnerMAE_p75": 14.0,
      "winnerMAE_p90": 33.0,
      "loserMFEbeforeSL_p50": 4.0,
      "bars_win_p50": 2.0,
      "bars_loss_p50": 3.0,
      "entryZoneTk_p50": -17.0,
      "revAfterSL_rate": 37.7
    }
  },
  "avoid_vs_rest_ci90": {
    "AVOID": {
      "expR": 0.077,
      "ci90": [
        0.015,
        0.156
      ],
      "p_mean_le_0": 0.021,
      "expRnet": -0.048,
      "ci90net": [
        -0.112,
        0.034
      ],
      "p_net_le_0": 0.847,
      "n": 5780,
      "days": 36,
      "ci_method": "day-clustered bootstrap"
    },
    "GO_or_WAIT": {
      "expR": 0.069,
      "ci90": [
        0.048,
        0.092
      ],
      "p_mean_le_0": 0.0,
      "expRnet": -0.07,
      "ci90net": [
        -0.095,
        -0.045
      ],
      "p_net_le_0": 1.0,
      "n": 46271,
      "days": 63,
      "ci_method": "day-clustered bootstrap"
    }
  },
  "by_kind_side": {
    "INV/LONG": {
      "AVOID": {
        "n": 85,
        "wrTP1": 51.8,
        "nSL": 32,
        "nTO": 9,
        "expR": 0.063,
        "pf": 1.16,
        "expRnet": -0.042,
        "pfNet": 0.9,
        "mfe_p25": 7.0,
        "mfe_p50": 19.0,
        "mfe_p75": 35.0,
        "winnerMAE_p75": 17.5,
        "winnerMAE_p90": 59.000000000000085,
        "loserMFEbeforeSL_p50": 4.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 4.5,
        "entryZoneTk_p50": -13.0,
        "revAfterSL_rate": 37.5
      },
      "GO": {
        "n": 70,
        "wrTP1": 57.1,
        "nSL": 25,
        "nTO": 5,
        "expR": 0.231,
        "pf": 1.63,
        "expRnet": 0.099,
        "pfNet": 1.23,
        "mfe_p25": 7.0,
        "mfe_p50": 18.0,
        "mfe_p75": 39.0,
        "winnerMAE_p75": 13.25,
        "winnerMAE_p90": 39.300000000000004,
        "loserMFEbeforeSL_p50": 2.0,
        "bars_win_p50": 5.0,
        "bars_loss_p50": 5.0,
        "entryZoneTk_p50": -9.0,
        "revAfterSL_rate": 32.0
      },
      "WAIT": {
        "n": 592,
        "wrTP1": 46.8,
        "nSL": 254,
        "nTO": 61,
        "expR": 0.061,
        "pf": 1.14,
        "expRnet": -0.069,
        "pfNet": 0.87,
        "mfe_p25": 7.0,
        "mfe_p50": 17.0,
        "mfe_p75": 36.0,
        "winnerMAE_p75": 12.0,
        "winnerMAE_p90": 26.0,
        "loserMFEbeforeSL_p50": 4.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 6.0,
        "entryZoneTk_p50": -12.0,
        "revAfterSL_rate": 16.1
      }
    },
    "INV/SHORT": {
      "AVOID": {
        "n": 61,
        "wrTP1": 45.9,
        "nSL": 25,
        "nTO": 8,
        "expR": 0.064,
        "pf": 1.15,
        "expRnet": -0.055,
        "pfNet": 0.89,
        "mfe_p25": 9.0,
        "mfe_p50": 20.5,
        "mfe_p75": 35.75,
        "winnerMAE_p75": 9.5,
        "winnerMAE_p90": 20.800000000000004,
        "loserMFEbeforeSL_p50": 11.0,
        "bars_win_p50": 2.5,
        "bars_loss_p50": 6.0,
        "entryZoneTk_p50": -14.0,
        "revAfterSL_rate": 20.0
      },
      "GO": {
        "n": 34,
        "wrTP1": 61.8,
        "nSL": 10,
        "nTO": 3,
        "expR": 0.129,
        "pf": 1.43,
        "expRnet": 0.044,
        "pfNet": 1.13,
        "mfe_p25": 15.25,
        "mfe_p50": 25.0,
        "mfe_p75": 59.75,
        "winnerMAE_p75": 21.0,
        "winnerMAE_p90": 35.0,
        "loserMFEbeforeSL_p50": 25.0,
        "bars_win_p50": 4.0,
        "bars_loss_p50": 10.0,
        "entryZoneTk_p50": -15.0,
        "revAfterSL_rate": 10.0
      },
      "WAIT": {
        "n": 475,
        "wrTP1": 52.8,
        "nSL": 177,
        "nTO": 47,
        "expR": 0.153,
        "pf": 1.4,
        "expRnet": 0.054,
        "pfNet": 1.13,
        "mfe_p25": 10.0,
        "mfe_p50": 25.0,
        "mfe_p75": 58.0,
        "winnerMAE_p75": 19.5,
        "winnerMAE_p90": 44.0,
        "loserMFEbeforeSL_p50": 5.0,
        "bars_win_p50": 3.0,
        "bars_loss_p50": 5.0,
        "entryZoneTk_p50": -14.0,
        "revAfterSL_rate": 26.0
      }
    },
    "RETEST/LONG": {
      "AVOID": {
        "n": 3470,
        "wrTP1": 45.0,
        "nSL": 1691,
        "nTO": 219,
        "expR": 0.042,
        "pf": 1.08,
        "expRnet": -0.091,
        "pfNet": 0.84,
        "mfe_p25": 10.0,
        "mfe_p50": 22.0,
        "mfe_p75": 49.0,
        "winnerMAE_p75": 14.25,
        "winnerMAE_p90": 30.100000000000136,
        "loserMFEbeforeSL_p50": 4.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -16.0,
        "revAfterSL_rate": 38.7
      },
      "GO": {
        "n": 3050,
        "wrTP1": 47.4,
        "nSL": 1463,
        "nTO": 140,
        "expR": 0.005,
        "pf": 1.01,
        "expRnet": -0.165,
        "pfNet": 0.72,
        "mfe_p25": 7.0,
        "mfe_p50": 16.0,
        "mfe_p75": 37.0,
        "winnerMAE_p75": 12.0,
        "winnerMAE_p90": 26.0,
        "loserMFEbeforeSL_p50": 3.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -13.0,
        "revAfterSL_rate": 39.6
      },
      "WAIT": {
        "n": 21838,
        "wrTP1": 47.0,
        "nSL": 10222,
        "nTO": 1342,
        "expR": 0.074,
        "pf": 1.15,
        "expRnet": -0.082,
        "pfNet": 0.85,
        "mfe_p25": 8.0,
        "mfe_p50": 18.0,
        "mfe_p75": 44.0,
        "winnerMAE_p75": 13.0,
        "winnerMAE_p90": 30.0,
        "loserMFEbeforeSL_p50": 3.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -15.0,
        "revAfterSL_rate": 37.0
      }
    },
    "RETEST/SHORT": {
      "AVOID": {
        "n": 2373,
        "wrTP1": 47.5,
        "nSL": 1091,
        "nTO": 155,
        "expR": 0.13,
        "pf": 1.27,
        "expRnet": 0.013,
        "pfNet": 1.02,
        "mfe_p25": 12.0,
        "mfe_p50": 26.0,
        "mfe_p75": 55.0,
        "winnerMAE_p75": 18.0,
        "winnerMAE_p90": 35.0,
        "loserMFEbeforeSL_p50": 4.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -19.0,
        "revAfterSL_rate": 40.1
      },
      "GO": {
        "n": 1578,
        "wrTP1": 46.5,
        "nSL": 764,
        "nTO": 80,
        "expR": -0.041,
        "pf": 0.92,
        "expRnet": -0.163,
        "pfNet": 0.71,
        "mfe_p25": 10.0,
        "mfe_p50": 21.0,
        "mfe_p75": 44.0,
        "winnerMAE_p75": 15.0,
        "winnerMAE_p90": 31.700000000000045,
        "loserMFEbeforeSL_p50": 4.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 2.5,
        "entryZoneTk_p50": -19.0,
        "revAfterSL_rate": 43.5
      },
      "WAIT": {
        "n": 20039,
        "wrTP1": 48.4,
        "nSL": 9144,
        "nTO": 1201,
        "expR": 0.08,
        "pf": 1.17,
        "expRnet": -0.039,
        "pfNet": 0.93,
        "mfe_p25": 11.0,
        "mfe_p50": 24.0,
        "mfe_p75": 55.0,
        "winnerMAE_p75": 16.0,
        "winnerMAE_p90": 38.0,
        "loserMFEbeforeSL_p50": 4.0,
        "bars_win_p50": 2.0,
        "bars_loss_p50": 3.0,
        "entryZoneTk_p50": -20.0,
        "revAfterSL_rate": 38.6
      }
    }
  },
  "by_kind_side_ci90": {
    "INV/LONG": {
      "AVOID": {
        "expR": 0.063,
        "ci90": [
          -0.16,
          0.234
        ],
        "p_mean_le_0": 0.296,
        "expRnet": -0.042,
        "ci90net": [
          -0.26,
          0.127
        ],
        "p_net_le_0": 0.664,
        "n": 81,
        "days": 26,
        "ci_method": "day-clustered bootstrap"
      },
      "GO": {
        "expR": 0.231,
        "ci90": [
          -0.022,
          0.458
        ],
        "p_mean_le_0": 0.069,
        "expRnet": 0.099,
        "ci90net": [
          -0.162,
          0.327
        ],
        "p_net_le_0": 0.258,
        "n": 69,
        "days": 21,
        "ci_method": "day-clustered bootstrap"
      },
      "WAIT": {
        "expR": 0.061,
        "ci90": [
          -0.036,
          0.168
        ],
        "p_mean_le_0": 0.158,
        "expRnet": -0.069,
        "ci90net": [
          -0.166,
          0.036
        ],
        "p_net_le_0": 0.873,
        "n": 574,
        "days": 60,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "INV/SHORT": {
      "AVOID": {
        "expR": 0.064,
        "ci90": [
          -0.246,
          0.344
        ],
        "p_mean_le_0": 0.344,
        "expRnet": -0.055,
        "ci90net": [
          -0.352,
          0.234
        ],
        "p_net_le_0": 0.611,
        "n": 58,
        "days": 16,
        "ci_method": "day-clustered bootstrap"
      },
      "GO": {
        "expR": 0.129,
        "ci90": [
          -0.065,
          0.321
        ],
        "p_mean_le_0": 0.122,
        "expRnet": 0.044,
        "ci90net": [
          -0.154,
          0.238
        ],
        "p_net_le_0": 0.351,
        "n": 34,
        "days": 15,
        "ci_method": "day-clustered bootstrap"
      },
      "WAIT": {
        "expR": 0.153,
        "ci90": [
          0.078,
          0.221
        ],
        "p_mean_le_0": 0.0,
        "expRnet": 0.054,
        "ci90net": [
          -0.025,
          0.127
        ],
        "p_net_le_0": 0.139,
        "n": 465,
        "days": 57,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "RETEST/LONG": {
      "AVOID": {
        "expR": 0.042,
        "ci90": [
          -0.047,
          0.147
        ],
        "p_mean_le_0": 0.238,
        "expRnet": -0.091,
        "ci90net": [
          -0.179,
          0.012
        ],
        "p_net_le_0": 0.925,
        "n": 3352,
        "days": 35,
        "ci_method": "day-clustered bootstrap"
      },
      "GO": {
        "expR": 0.005,
        "ci90": [
          -0.074,
          0.077
        ],
        "p_mean_le_0": 0.474,
        "expRnet": -0.165,
        "ci90net": [
          -0.241,
          -0.091
        ],
        "p_net_le_0": 1.0,
        "n": 2979,
        "days": 32,
        "ci_method": "day-clustered bootstrap"
      },
      "WAIT": {
        "expR": 0.074,
        "ci90": [
          0.039,
          0.11
        ],
        "p_mean_le_0": 0.001,
        "expRnet": -0.082,
        "ci90net": [
          -0.122,
          -0.043
        ],
        "p_net_le_0": 1.0,
        "n": 21254,
        "days": 62,
        "ci_method": "day-clustered bootstrap"
      }
    },
    "RETEST/SHORT": {
      "AVOID": {
        "expR": 0.13,
        "ci90": [
          0.039,
          0.228
        ],
        "p_mean_le_0": 0.007,
        "expRnet": 0.013,
        "ci90net": [
          -0.081,
          0.113
        ],
        "p_net_le_0": 0.411,
        "n": 2289,
        "days": 28,
        "ci_method": "day-clustered bootstrap"
      },
      "GO": {
        "expR": -0.041,
        "ci90": [
          -0.117,
          0.023
        ],
        "p_mean_le_0": 0.856,
        "expRnet": -0.163,
        "ci90net": [
          -0.235,
          -0.094
        ],
        "p_net_le_0": 0.999,
        "n": 1528,
        "days": 28,
        "ci_method": "day-clustered bootstrap"
      },
      "WAIT": {
        "expR": 0.08,
        "ci90": [
          0.054,
          0.109
        ],
        "p_mean_le_0": 0.0,
        "expRnet": -0.039,
        "ci90net": [
          -0.068,
          -0.008
        ],
        "p_net_le_0": 0.981,
        "n": 19368,
        "days": 63,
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
    "version": 5,
    "definedAt": "2026-11-22",
    "criteria": {
      "kind": [
        "RETEST"
      ],
      "tf_side": [
        "5/SHORT",
        "15/SHORT"
      ],
      "excludeSaVerdict": []
    },
    "rationale": "REVISION SEMANAL 2026-11-22 (v4->v5): se reemplaza el criterio completo. v4 (FDR10 bruto) incluia 1/2/3 LONG+SHORT; con significancia NETA de costes (agregada desde 2026-11-14) esos mismos segmentos resultaron PERDEDORES NETOS ciertos (1m/2m, p_net_le_0>=0.998) o inconcluyentes (3m) -- v4 nunca pudo batir al indicador crudo: shadow_weekly.shadow_beats_raw=false en las 8 semanas cerradas seguidas W40-W47. shadow_rules_net_candidate (mismo estandar FDR10+universal pero en NETO, viene calculandose desde 2026-11-14/15 sin sustituir v4, ver reviews/2026-week-46.md: 'se vigila 2-3 lecturas mas antes de promover') bate al crudo en 7 de esas 8 semanas (unica excepcion W46) -- tras mas de una semana de lecturas sin reversion, se promueve hoy. segment_significance NETO + cross_instrument=universal da hoy: 5m/SHORT (survives_fdr10=true neto, CI90net=[0.012,0.115] n=3916, universal) y 15m/SHORT (CI90net=[0.076,0.259] n=1069, universal) -- los unicos dos que cumplen ambos filtros. 29m/LONG y 29m/SHORT tambien sobreviven FDR10 neto pero son instrument-specific (dominados por YM), igual que en v1-v4 no se incluyen segmentos instrument-specific. 1m/2m/3m LONG+SHORT y 5m/15m LONG quedan fuera: no sobreviven FDR10 neto (ver segment_significance y playbook buy-retest.md/sell-retest.md de hoy). Detalle completo en reviews/2026-week-47.md. Historia v4 (pre-reemplazo, mantenida para trazabilidad): REVISION SEMANAL 2026-11-01 (v3->v4): se agrega 3/LONG y 3/SHORT a tf_side. shadow_weekly venia marcando shadow_beats_raw=false de forma sostenida (W41-W44) porque desde que aparecieron TF nuevos en el bus (3m/15m/29m, ~2026-10-29) raw_indicator los incluye pero shadow (criterio v3) no, asi que shadow dejo de ser un subconjunto distinto de raw -- en las semanas donde el criterio v3 cubre todo el universo clasico (W36-W43, antes de que 3m/15m/29m tuvieran muestra) shadow_n era literalmente igual a raw_n (comparacion trivial, nunca puede batir a algo idéntico a si mismo); en W44 (con los TF nuevos ya con muestra) raw_expR=0.027 > shadow_expR=0.01 porque las senales nuevas que shadow excluye rinden bien y raw si las cuenta. De los tres TF nuevos, 3m/RETEST/LONG (n=764, survives_fdr10=true, CI90=[0.008,0.141]) y 3m/RETEST/SHORT (n=738, survives_fdr10=true, CI90=[0.04,0.177]) cumplen HOY el mismo estandar que uso la revision v1->v2 para sumar 2m LONG/5m SHORT (FDR 10% + cross_instrument verdict=universal, spread 0.323 y 0.327 respectivamente) -- se agregan. 15m (survives_fdr10=false en ambos lados) y 29m (survives_fdr10=true en SHORT pero cross_instrument=instrument-specific, spread 0.916, y sin una sola semana ISO cerrada de historial, todo su n vive en W44) NO cumplen el estandar todavia -- quedan fuera de v4, igual que 2m LONG/5m SHORT se quedaron fuera de v1 hasta madurar. Ver reviews/2026-week-44.md para el detalle. Historia v1/v2/v3 abajo. REVISION 2026-10-31 (v2->v3): se quita el filtro por veredicto Session Analyst. Con n=24k cruzados, AVOID rinde E[R] +0.022 (mejor que GO +0.005) y WAIT es el mejor (+0.043, CI90 limpio, estable desde 2026-09-11); excluir AVOID dejaba la sombra en +0.036 contra +0.038 del indicador crudo, o sea el filtro restaba. El veredicto SA es un plan de sesion para el trader, no un filtro de senales scalp: no volver a excluir por SA salvo que session_analyst_cross muestre AVOID con CI90 negativo durante 3 semanas. Historia v1/v2 abajo. kind=RETEST (prioridad 1; INV no tiene ningun segmento con survives_fdr10=true todavia). REVISION SEMANAL 2026-09-27 (v1->v2): v1 (2026-09-20) limitaba tf_side a 4 segmentos (1/LONG, 1/SHORT, 2/SHORT, 5/LONG) porque 2m LONG y 5m SHORT todavia cruzaban/rozaban cero en ese momento. Desde entonces segment_significance certifico ambos de forma sostenida durante varias corridas seguidas (2m LONG desde 2026-09-18, 5m SHORT desde antes) sin ninguna reversion, y hoy los 6 segmentos RETEST (1m/2m/5m x LONG/SHORT) tienen survives_fdr10=true con CI90 que no cruza cero -- ver segment_significance de hoy. Se amplia tf_side a los 6 segmentos certificados; la justificacion vieja de v1 (excluir 2m LONG/5m SHORT por CI90 rozando cero) ya no la sostiene el dato, quedaba pendiente de esta revision semanal desde 2026-09-24 (ver playbook buy-retest.md, historico). Se excluyen senales del dia/sesion en un instrumento con veredicto Session Analyst=AVOID: avoid_vs_rest_ci90.AVOID no es significativo (p_mean_le_0 alto) mientras GO y WAIT si lo son (session_analyst_cross). SL/objetivo = el mismo del indicador (3 capas); el SL estructural de experiments.json (sl-retest-wick) SE APLICO en TradingView el 2026-09-26 pero el feed sigue registrando el 3-capas como rMultiple (el SL real ya cambio, la medicion paralela sigue corriendo en sl_origin_vs_layer) -- no se incorpora a la sombra hasta que haya muestra post-cambio suficiente para decidir si usar rOrig en vez de rMultiple."
  },
  "shadow": {
    "n": 6064,
    "wrTP1": 51.9,
    "nSL": 2592,
    "nTO": 326,
    "expR": 0.144,
    "pf": 1.32,
    "expRnet": 0.092,
    "pfNet": 1.2,
    "mfe_p25": 29.0,
    "mfe_p50": 97.0,
    "mfe_p75": 629.25,
    "winnerMAE_p75": 148.75,
    "winnerMAE_p90": 2973.5,
    "loserMFEbeforeSL_p50": 0.0,
    "bars_win_p50": 1.0,
    "bars_loss_p50": 2.0,
    "entryZoneTk_p50": -106.0,
    "revAfterSL_rate": 53.5
  },
  "shadow_ci90": {
    "expR": 0.144,
    "ci90": [
      0.103,
      0.189
    ],
    "p_mean_le_0": 0.0,
    "expRnet": 0.092,
    "ci90net": [
      0.048,
      0.139
    ],
    "p_net_le_0": 0.0,
    "n": 5832,
    "days": 79,
    "ci_method": "day-clustered bootstrap"
  },
  "raw_indicator": {
    "n": 83549,
    "wrTP1": 47.3,
    "nSL": 38671,
    "nTO": 5370,
    "expR": 0.064,
    "pf": 1.13,
    "expRnet": -0.055,
    "pfNet": 0.9,
    "mfe_p25": 10.0,
    "mfe_p50": 25.0,
    "mfe_p75": 62.0,
    "winnerMAE_p75": 19.0,
    "winnerMAE_p90": 58.0,
    "loserMFEbeforeSL_p50": 4.0,
    "bars_win_p50": 2.0,
    "bars_loss_p50": 3.0,
    "entryZoneTk_p50": -20.0,
    "revAfterSL_rate": 37.7
  },
  "raw_indicator_ci90": {
    "expR": 0.064,
    "ci90": [
      0.045,
      0.081
    ],
    "p_mean_le_0": 0.0,
    "expRnet": -0.055,
    "ci90net": [
      -0.077,
      -0.035
    ],
    "p_net_le_0": 1.0,
    "n": 80807,
    "days": 82,
    "ci_method": "day-clustered bootstrap"
  },
  "tier_ap_b_only": {
    "n": 41348,
    "wrTP1": 44.6,
    "nSL": 19924,
    "nTO": 2966,
    "expR": 0.052,
    "pf": 1.1,
    "expRnet": -0.075,
    "pfNet": 0.87,
    "mfe_p25": 10.0,
    "mfe_p50": 22.0,
    "mfe_p75": 53.0,
    "winnerMAE_p75": 15.0,
    "winnerMAE_p90": 38.0,
    "loserMFEbeforeSL_p50": 5.0,
    "bars_win_p50": 2.0,
    "bars_loss_p50": 3.0,
    "entryZoneTk_p50": -17.0,
    "revAfterSL_rate": 34.8
  },
  "tier_ap_b_only_ci90": {
    "expR": 0.052,
    "ci90": [
      0.028,
      0.074
    ],
    "p_mean_le_0": 0.0,
    "expRnet": -0.075,
    "ci90net": [
      -0.099,
      -0.052
    ],
    "p_net_le_0": 1.0,
    "n": 39993,
    "days": 81,
    "ci_method": "day-clustered bootstrap"
  },
  "note": "compara el conjunto de reglas condicionales (shadow) contra (a) el indicador crudo (todo RETEST) y (b) RETEST tier A+/B solo. Gate peldano 0->1 de execution-ladder.md: shadow debe batir a raw_indicator en E[R] durante 3 semanas seguidas, n>=60 en el segmento objetivo. bootstrap_er_ci requiere n>=8, si no devuelve null."
}
```

## Modo sombra por semana (gate: shadow_beats_raw 3 semanas seguidas, n>=60)
```json
{
  "2026-W36": {
    "shadow_n": 96,
    "shadow_expR": -0.018,
    "raw_n": 3136,
    "raw_expR": -0.027,
    "shadow_beats_raw": true
  },
  "2026-W37": {
    "shadow_n": 221,
    "shadow_expR": 0.118,
    "raw_n": 5248,
    "raw_expR": 0.07,
    "shadow_beats_raw": true
  },
  "2026-W38": {
    "shadow_n": 177,
    "shadow_expR": 0.093,
    "raw_n": 4807,
    "raw_expR": 0.091,
    "shadow_beats_raw": true
  },
  "2026-W39": {
    "shadow_n": 206,
    "shadow_expR": 0.069,
    "raw_n": 5227,
    "raw_expR": 0.051,
    "shadow_beats_raw": true
  },
  "2026-W40": {
    "shadow_n": 233,
    "shadow_expR": 0.022,
    "raw_n": 5223,
    "raw_expR": 0.016,
    "shadow_beats_raw": true
  },
  "2026-W41": {
    "shadow_n": 172,
    "shadow_expR": 0.075,
    "raw_n": 5084,
    "raw_expR": 0.057,
    "shadow_beats_raw": true
  },
  "2026-W42": {
    "shadow_n": 181,
    "shadow_expR": 0.124,
    "raw_n": 4993,
    "raw_expR": 0.05,
    "shadow_beats_raw": true
  },
  "2026-W43": {
    "shadow_n": 234,
    "shadow_expR": -0.001,
    "raw_n": 4609,
    "raw_expR": -0.005,
    "shadow_beats_raw": true
  },
  "2026-W44": {
    "shadow_n": 978,
    "shadow_expR": 0.073,
    "raw_n": 10312,
    "raw_expR": 0.027,
    "shadow_beats_raw": true
  },
  "2026-W45": {
    "shadow_n": 854,
    "shadow_expR": 0.257,
    "raw_n": 7899,
    "raw_expR": 0.121,
    "shadow_beats_raw": true
  },
  "2026-W46": {
    "shadow_n": 785,
    "shadow_expR": 0.092,
    "raw_n": 8345,
    "raw_expR": 0.092,
    "shadow_beats_raw": false
  },
  "2026-W47": {
    "shadow_n": 1116,
    "shadow_expR": 0.227,
    "raw_n": 10060,
    "raw_expR": 0.097,
    "shadow_beats_raw": true
  },
  "2026-W48": {
    "shadow_n": 811,
    "shadow_expR": 0.195,
    "raw_n": 8606,
    "raw_expR": 0.089,
    "shadow_beats_raw": true
  }
}
```

## Modo sombra · candidato NET (no activo, ver reviews/2026-week-46.md)
```json
{
  "rule": {
    "version": "net-candidate",
    "definedAt": "2026-11-29",
    "criteria": {
      "kind": [
        "RETEST"
      ],
      "tf_side": [
        "15/LONG",
        "15/SHORT",
        "5/SHORT"
      ],
      "excludeSaVerdict": []
    },
    "rationale": "Candidato NO activo (no sustituye SHADOW_RULES_V1): mismo estandar FDR10 + cross_instrument=universal que v1-v4, pero sobre significancia NETA de costes en vez de bruta. Se añade para decidir informado en revision semanal si se promueve. Ver reviews/2026-week-46.md."
  },
  "shadow": {
    "n": 7760,
    "wrTP1": 51.8,
    "nSL": 3341,
    "nTO": 398,
    "expR": 0.142,
    "pf": 1.32,
    "expRnet": 0.091,
    "pfNet": 1.19,
    "mfe_p25": 31.0,
    "mfe_p50": 103.0,
    "mfe_p75": 668.5,
    "winnerMAE_p75": 181.0,
    "winnerMAE_p90": 3225.0,
    "loserMFEbeforeSL_p50": 0.0,
    "bars_win_p50": 1.0,
    "bars_loss_p50": 1.0,
    "entryZoneTk_p50": -121.0,
    "revAfterSL_rate": 54.8
  },
  "shadow_ci90": {
    "expR": 0.142,
    "ci90": [
      0.111,
      0.173
    ],
    "p_mean_le_0": 0.0,
    "expRnet": 0.091,
    "ci90net": [
      0.058,
      0.125
    ],
    "p_net_le_0": 0.0,
    "n": 7467,
    "days": 79,
    "ci_method": "day-clustered bootstrap"
  },
  "raw_indicator": {
    "n": 83549,
    "wrTP1": 47.3,
    "nSL": 38671,
    "nTO": 5370,
    "expR": 0.064,
    "pf": 1.13,
    "expRnet": -0.055,
    "pfNet": 0.9,
    "mfe_p25": 10.0,
    "mfe_p50": 25.0,
    "mfe_p75": 62.0,
    "winnerMAE_p75": 19.0,
    "winnerMAE_p90": 58.0,
    "loserMFEbeforeSL_p50": 4.0,
    "bars_win_p50": 2.0,
    "bars_loss_p50": 3.0,
    "entryZoneTk_p50": -20.0,
    "revAfterSL_rate": 37.7
  },
  "raw_indicator_ci90": {
    "expR": 0.064,
    "ci90": [
      0.045,
      0.081
    ],
    "p_mean_le_0": 0.0,
    "expRnet": -0.055,
    "ci90net": [
      -0.077,
      -0.035
    ],
    "p_net_le_0": 1.0,
    "n": 80807,
    "days": 82,
    "ci_method": "day-clustered bootstrap"
  },
  "tier_ap_b_only": {
    "n": 41348,
    "wrTP1": 44.6,
    "nSL": 19924,
    "nTO": 2966,
    "expR": 0.052,
    "pf": 1.1,
    "expRnet": -0.075,
    "pfNet": 0.87,
    "mfe_p25": 10.0,
    "mfe_p50": 22.0,
    "mfe_p75": 53.0,
    "winnerMAE_p75": 15.0,
    "winnerMAE_p90": 38.0,
    "loserMFEbeforeSL_p50": 5.0,
    "bars_win_p50": 2.0,
    "bars_loss_p50": 3.0,
    "entryZoneTk_p50": -17.0,
    "revAfterSL_rate": 34.8
  },
  "tier_ap_b_only_ci90": {
    "expR": 0.052,
    "ci90": [
      0.028,
      0.074
    ],
    "p_mean_le_0": 0.0,
    "expRnet": -0.075,
    "ci90net": [
      -0.099,
      -0.052
    ],
    "p_net_le_0": 1.0,
    "n": 39993,
    "days": 81,
    "ci_method": "day-clustered bootstrap"
  },
  "note": "compara el conjunto de reglas condicionales (shadow) contra (a) el indicador crudo (todo RETEST) y (b) RETEST tier A+/B solo. Gate peldano 0->1 de execution-ladder.md: shadow debe batir a raw_indicator en E[R] durante 3 semanas seguidas, n>=60 en el segmento objetivo. bootstrap_er_ci requiere n>=8, si no devuelve null."
}
```

## Modo sombra · candidato NET por semana (no activo)
```json
{
  "2026-W36": {
    "shadow_n": 96,
    "shadow_expR": -0.018,
    "raw_n": 3136,
    "raw_expR": -0.027,
    "shadow_beats_raw": true
  },
  "2026-W37": {
    "shadow_n": 221,
    "shadow_expR": 0.118,
    "raw_n": 5248,
    "raw_expR": 0.07,
    "shadow_beats_raw": true
  },
  "2026-W38": {
    "shadow_n": 177,
    "shadow_expR": 0.093,
    "raw_n": 4807,
    "raw_expR": 0.091,
    "shadow_beats_raw": true
  },
  "2026-W39": {
    "shadow_n": 206,
    "shadow_expR": 0.069,
    "raw_n": 5227,
    "raw_expR": 0.051,
    "shadow_beats_raw": true
  },
  "2026-W40": {
    "shadow_n": 233,
    "shadow_expR": 0.022,
    "raw_n": 5223,
    "raw_expR": 0.016,
    "shadow_beats_raw": true
  },
  "2026-W41": {
    "shadow_n": 172,
    "shadow_expR": 0.075,
    "raw_n": 5084,
    "raw_expR": 0.057,
    "shadow_beats_raw": true
  },
  "2026-W42": {
    "shadow_n": 181,
    "shadow_expR": 0.124,
    "raw_n": 4993,
    "raw_expR": 0.05,
    "shadow_beats_raw": true
  },
  "2026-W43": {
    "shadow_n": 234,
    "shadow_expR": -0.001,
    "raw_n": 4609,
    "raw_expR": -0.005,
    "shadow_beats_raw": true
  },
  "2026-W44": {
    "shadow_n": 1264,
    "shadow_expR": 0.065,
    "raw_n": 10312,
    "raw_expR": 0.027,
    "shadow_beats_raw": true
  },
  "2026-W45": {
    "shadow_n": 1190,
    "shadow_expR": 0.224,
    "raw_n": 7899,
    "raw_expR": 0.121,
    "shadow_beats_raw": true
  },
  "2026-W46": {
    "shadow_n": 1080,
    "shadow_expR": 0.135,
    "raw_n": 8345,
    "raw_expR": 0.092,
    "shadow_beats_raw": true
  },
  "2026-W47": {
    "shadow_n": 1497,
    "shadow_expR": 0.194,
    "raw_n": 10060,
    "raw_expR": 0.097,
    "shadow_beats_raw": true
  },
  "2026-W48": {
    "shadow_n": 1209,
    "shadow_expR": 0.179,
    "raw_n": 8606,
    "raw_expR": 0.089,
    "shadow_beats_raw": true
  }
}
```
