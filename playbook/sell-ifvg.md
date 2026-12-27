# Playbook · SELL (iFVG invertido)

Señal: un FVG alcista que se invierte a la baja (`kind=INV`, `side=SHORT`).
Prioridad 2 (monitoreo). Lo reescribe el agente cada corrida; el histórico se acumula abajo.

## Sección viva  (última revisión: 2026-12-27 · n: 100756 bus / ver n propio abajo)

### Nota 2026-12-27 (domingo, REVISIÓN SEMANAL 2026-week-52)
**Contexto de bus (no específico de INV)**: el hallazgo de proceso de la
semana pasada se repitió exactamente como se advirtió — ver
`reviews/2026-week-52.md` hallazgo 1 (la revisión de W51 tampoco llegó a
`main`, se recuperó hoy desde la rama huérfana `claude/practical-edison-tjne6d`).
`tf=1m` ya lleva **30 días sin señal nueva** (desde 2026-11-27), sin
confirmar con Jesús. **Específico de INV**: `sl-inv-fvg-candle1-2026-11-21`
sigue `rejected` — el SL en la vela 1 del FVG sigue perdiendo neto frente
al de 3 capas (n=1396, delta_net=-0.201 CI90=[-0.298,-0.111]); se mantiene
el SL de 3 capas en INV, sin cambios. Este experimento nunca se aplicó en
Pine (medición paralela de `sl_origin_vs_layer`), así que no hay nada que
revertir en TradingView. Sin otros hallazgos nuevos específicos de INV
SHORT esta semana; INV sigue siendo un volumen muy bajo del bus (ver `n`
propio abajo) y prioridad 2 de monitoreo, no de acción.

### Nota 2026-12-20 (domingo, REVISIÓN SEMANAL 2026-week-51)
**Contexto de bus (no específico de INV)**: dos hallazgos de pipeline
dominan esta revisión — ver `reviews/2026-week-51.md`. (1) Las
revisiones de W48/W49/W50 nunca llegaron a `main` (ramas de sesión sin
mergear); se recuperaron hoy completas, incluida la nota del
2026-12-13 de este mismo playbook (antes congelada desde el
2026-11-22). (2) `tf=1m` lleva **23 días sin señal nueva** (desde
2026-11-27, afecta también a `1m/INV`) — `tf_silence_check` se
restauró hoy por tercera vez tras perderse junto con el trabajo no
mergeado. **INV específico**: `sl-inv-fvg-candle1-2026-11-21` sigue
`rejected` — el SL en la vela 1 del FVG sigue rindiendo peor que el de
3 capas (E[R]neto -0.162 vs 0.026, delta_net=-0.187
CI90=[-0.283,-0.098], n=1352, stop≥0.3 ATR 1m). Mantener 3 capas en
INV, no reabrir. `aligned-shift-detected-2026-10-26` sigue sin
confirmar con Jesús (56 días).

### Nota 2026-12-13 (domingo, REVISIÓN SEMANAL 2026-week-50)
**Contexto de bus (no específico de INV)**: `huerfanos` saltó a 109
(+41 desde el 2026-12-06, era 68) — ver `buy-retest.md` y
`reviews/2026-week-50.md` para el detalle a nivel de bus.
`aligned-shift-detected-2026-10-26` sigue **sin confirmar con Jesús 7
semanas después**.

**Reversión importante: `3m/INV/SHORT` PIERDE la certificación que
tenía.** La nota del 2026-11-22 marcaba `3m/INV/SHORT` como
`survives_fdr10=true` NETO con n=31 (E[R]neto=0.234 CI90=[0.06,0.381]),
explícitamente "experimental, vigilar que no sea ruido". Con n casi
duplicado hoy (n=61), el signo se invierte: E[R]neto=**-0.02**
CI90net=[-0.2,0.147] (cruza cero, `survives_fdr10=false`) — confirma
la sospecha de ruido de muestra chica anotada en la propia tabla de
riesgos de hace tres semanas. **Ningún TF de SELL INV certifica FDR
neto hoy** (1m n=494 E[R]neto=0.048 CI90net=[-0.039,0.134]; 2m n=185
E[R]neto=0.104 CI90net=[-0.042,0.256]; 5m n=73 E[R]neto=-0.132
CI90net=[-0.4,0.154] — ninguno certifica).

**SL=vela-1 del FVG (`candle1`) — sigue RECHAZADO, nada que revertir
en Pine** (`changeDate=null`, nunca se aplicó; ver detalle numérico
en `buy-ifvg.md`, medición agregada INV): n=1306, delta_net=**-0.188**
CI90=[-0.288,-0.095]. El SL de INV se mantiene en 3-capas sin cambios.

**Session Analyst cruzado, bus completo**: `GO` es el peor veredicto
en NETO (E[R]neto=**-0.133** CI90net=[-0.186,-0.074], n=4892) — peor
que `AVOID` (-0.039) y `WAIT` (-0.065), contrario a la intuición.
Dentro de INV/SHORT (`by_kind_side_ci90`): `WAIT` sigue siendo la
única rama que certifica en gross (n=493, E[R]=**0.135**
CI90=[0.061,0.201]) pero **no en neto** (CI90net=[-0.041,0.108] cruza
cero) — matiz nuevo que las notas de noviembre no tenían (no existía
el split neto por `kind/side` entonces). `GO`/`AVOID` no certifican en
ningún caso. Decaimiento: ningún TF de INV/SHORT tiene n semanal ≥20
esta semana (máximo 3m n=12) — chequeo automático no aplicable.

### Nota 2026-11-22 (domingo, REVISIÓN SEMANAL 2026-week-47)
**Cierra la pregunta sobre SL=vela-1 del FVG en INV** (ver detalle en
`buy-ifvg.md`, la medición es agregada INV, no separada por side).
Segunda lectura hoy confirma que PIERDE neto: delta_net=**-0.22**
CI90=[-0.322,-0.115] n=1099. `experiments.json→sl-inv-fvg-
candle1-2026-11-21` cierra como **rechazado**. No tocar el SL en INV.
Además, con `segment_significance` en NETO (no gross), **1m/INV/SHORT
ya no certifica** (gross sí, neto E[R]=0.054 CI90net=[-0.042,0.142]
cruza cero) — este playbook se queda sin TF con edge neto confirmado
con muestra decente; `3m/INV/SHORT` certifica NETO (E[R]neto=0.234
CI90=[0.06,0.381]) pero con n=31, apenas sobre el mínimo para
proponer — marcar experimental, vigilar que no sea ruido.

### Nota 2026-11-15 (domingo, REVISIÓN SEMANAL 2026-week-46)
Dato nuevo mínimo (+2). Sin cambio material respecto a ayer. `candle1`
sigue sin certificar por TF/side en `since_change`, mismo diagnóstico
de cola gorda/muestra chica de siempre. INV sigue sin ningún segmento
con `survives_fdr10` neto ni bruto; el hallazgo de la semana (E[R]
neto) es de `kind=RETEST`, no aplica aquí. Ver `reviews/2026-week-46.md`.
Sin cambio de reglas.

### Nota 2026-11-14
Dato nuevo mínimo (+13). 1m/INV/SHORT since_change sin certificar
(0.261 [-0.116,0.705] n=218). La alerta agregada de `candle1` sigue
siendo artefacto de cola gorda. Sin cambio de reglas.

### Nota 2026-11-13
Muestra chica (1m 403, 2m 145, 5m 45). La alerta de `candle1`
"certificando" la produce 5m/INV/SHORT (n=29, delta 68.7 por un
outlier, CI90 [-0.607,206.6]) — ruido de cola gorda, no señal. 2m/INV/SHORT
since_change sigue con delta negativo (-0.233 [-0.456,0.012], n=80),
cerca de cruzar a "peor"; vigilar. Sin cambio de reglas.

### Nota 2026-11-12
Dato nuevo chico; sin cambio de fondo. Segmento INV sigue con muestra baja por TF (salvo 1m), no hay propuestas. `candle1` sigue sin certificar en `sl_origin_vs_layer`.

### Nota 2026-11-11
Dato nuevo mínimo (n total 581→592, +11). Huérfanos estable en 63.
`1m/INV/SHORT` sigue certificando sin interrupción
(`segment_significance` CI90=[0.041,0.237] n=370 E[R]=0.14), sin
cambio de fondo. `candle1` (SL=vela 1 del FVG en INV) sigue sin
certificar (n=1115, CI90 cruza cero) — ver `buy-ifvg.md`, compartido
entre ambos lados. Nada nuevo que reportar en esta señal (prioridad 2,
monitoreo).

### Nota 2026-11-10
Dato nuevo mínimo (n total 574→581, +7). Huérfanos estable en 63.
`1m/INV/SHORT` sigue certificando sin interrupción
(`segment_significance` CI90=[0.043,0.231] n=362 E[R]=0.138), sin
cambio de fondo. `candle1` (SL=vela 1 del FVG en INV) sigue sin
certificar (n=1094, CI90 cruza cero) — ver `buy-ifvg.md`, compartido
entre ambos lados. Nada nuevo que reportar en esta señal (prioridad 2,
monitoreo).

### Nota 2026-11-09
Dato nuevo mínimo (n total 568→574). Huérfanos estable en 63.
`1m/INV/SHORT` sigue certificando sin interrupción
(`segment_significance` CI90=[0.031,0.224] n=356 E[R]=0.13), sin
cambio de fondo frente a ayer. Nada nuevo que reportar en esta señal
(prioridad 2, monitoreo).

### Nota 2026-11-08 (domingo, REVISIÓN SEMANAL 2026-week-45)
Dato nuevo mínimo (sin cambio en los seis TF). Huérfanos estable en
62. `1m/INV/SHORT` sigue certificando sin interrupción
(`segment_significance` CI90=[0.027,0.228] n=353 E[R]=0.131 PF=1.31),
quinto día consecutivo con margen estable. Se actualizan hoy las
tablas de "Veredicto global"/"Reglas condicionales" de esta sección,
que habían quedado desactualizadas frente a las notas diarias
(reflejan ahora los mismos números que las notas recientes ya
documentaban). Mejora de método compartida con los otros tres
playbooks: se agregó `by_kind_side_ci90` a `session_analyst_cross()`
en `analyze.py` — con intervalo real, `INV/SHORT` confirma: `WAIT`
certifica positivo (E[R]=**0.142** CI90=[0.033,0.258] n=307,
p_mean_le_0=0.013); `GO` (E[R]=0.123 CI90=[-0.122,0.362] n=30) y
`AVOID` (E[R]=-0.059 CI90=[-0.303,0.189] n=44) no certifican, ambos
con n todavía chico. El orden puntual (`GO > WAIT >> AVOID`) que este
playbook documentaba sin CI90 se mantiene en el punto estimado, pero
sólo `WAIT` tiene ventaja estadísticamente real hoy. Sin cambio de
veredicto: EVITAR/monitoreo, con `1m/INV/SHORT` para vigilar de cerca.

### Nota 2026-11-07
Sábado, dato chico (1m 364→372 +8, 2m 134→136 +2, 3m 13→16 +3, 5m
41→41 sin cambio, 15m sin cambio en 1, 29m sin cambio en 2).
`1m/INV/SHORT` se afirma por cuarto día seguido: el límite inferior
del CI90 se mantiene estable (`segment_significance` CI90=[0.027,0.228],
n=353, E[R]=0.131, PF=1.31; ayer CI90=[0.026,0.23] n=345, E[R]=0.127) —
margen claro y estable, ya no es "al filo". 2m/3m/5m/15m/29m siguen
sin certificar. Huérfanos 62→62 (sin cambio, sano). Veredicto sin
cambio de fondo: EVITAR/monitoreo, con `1m/INV/SHORT` para vigilar de
cerca.

### Nota 2026-11-06
Viernes, dato chico (1m 360→364 +4, 2m 131→134 +3, 3m 10→13 +3, 5m
39→41 +2, 15m sin cambio en 1, 29m sin cambio en 2). `1m/INV/SHORT`
**se afirma por tercer día**: el límite inferior del CI90 sube de
0.019 a 0.026 (`segment_significance` CI90=[0.026,0.23], n=345,
E[R]=0.127, PF=1.3; ayer CI90=[0.019,0.225] n=341, E[R]=0.122) —
margen cada vez más claro. 2m/3m/5m/15m/29m siguen sin certificar.
Huérfanos 62→62 (sin cambio, sano). Veredicto sin cambio de fondo:
EVITAR/monitoreo, con `1m/INV/SHORT` para vigilar de cerca.

### Nota 2026-11-05
Jueves, dato chico (1m 353→360 +7, 2m 130→131 +1, 3m 8→10 +2, 5m
38→39 +1, 15m sin cambio en 1, 29m sin cambio en 2). `1m/INV/SHORT`
**se afirma por segundo día**: ya no está tan "al filo" — el límite
inferior del CI90 sube de 0.003 a 0.019 (`segment_significance`
CI90=[0.019,0.225], n=341, E[R]=0.122, PF=1.29; ayer CI90=[0.003,0.208]
n=334, E[R]=0.106) — margen más claro, se mantiene como "vigilar, cada
vez más sólido" en vez de "al filo".
2m/3m/5m/15m/29m siguen sin certificar. Huérfanos 61→62 (+1, ruido
normal). Veredicto sin cambio de fondo: EVITAR/monitoreo, con
`1m/INV/SHORT` para vigilar de cerca.

### Nota 2026-11-04
Miércoles, dato casi nulo (1m 342→353 +11, 2m 125→130 +5, 3m 7→8 +1,
5m 36→38 +2, 15m/29m sin cambio en 1/1). `1m/INV/SHORT` sigue
certificando, pero sigue al filo del cero como ayer
(`segment_significance` CI90=[0.003,0.208] n=334, E[R]=0.106,
PF=1.25) — el límite inferior se mueve de -0.002 a 0.003, cruza a
positivo por primera vez pero por muy poco, se mantiene como "vigilar,
no confirmado" hasta que el margen sea más claro. Resto sin cambio
(2m/3m/5m/15m/29m siguen sin certificar). Veredicto sin cambio de
fondo: EVITAR/monitoreo, con `1m/INV/SHORT` para vigilar de cerca.

### Nota 2026-11-03
Martes, dato casi nulo (1m 329→342 +13, 2m 120→125 +5, 3m 5→7 +2, 5m
33→36 +3, 15m/29m sin cambio en 1/1). **Primera vez que un segmento
INV/SHORT marca `survives_fdr10=true`**: `1m/INV/SHORT` hoy
CI90=[-0.002,0.205] n=323, E[R]=0.105, PF=1.24 — al filo del cero (el
límite inferior casi toca cero), no tratar todavía como señal
confirmada con esta muestra, sólo anotar que empezó a aparecer y
vigilar si se sostiene con más dato. Resto sin cambio (2m/3m/5m/15m/29m
siguen sin certificar). Veredicto sin cambio de fondo:
EVITAR/monitoreo, con `1m/INV/SHORT` para vigilar de cerca desde hoy.

### Nota 2026-11-02
Lunes, dato casi nulo (1m 329, 2m 120, 3m 5, 15m 1, 29m 1 — todos sin
cambio; 5m 33→33 tampoco se movió hoy). INV sigue sin ningún segmento
con `survives_fdr10=true`; sin novedad que cambie el veredicto
EVITAR/monitoreo de esta señal.

### Nota 2026-11-01
Domingo, corrida muy temprana (01:15 UTC). Casi sin dato nuevo:
1m 329 (sin cambio), 2m 120 (sin cambio), 3m 5 (sin cambio), 15m 1 (sin
cambio), 5m 33 (+1). **Aparece `29m/INV/SHORT` por primera vez, n=1**
(testimonial, PF=99 artefacto de un único trade ganador — mismo caso
que `15m/INV/SHORT` ayer, sin peso hasta que haya varias docenas de
muestras). Sin lectura nueva de fondo: ningún TF certifica FDR, el
orden Session Analyst GO > WAIT >> AVOID se mantiene (sin dato nuevo
para recalcularlo). Ver `reviews/2026-week-44.md` para los hallazgos
de todo el bus (modo sombra, cambio de `aligned`, SL-mecha), que son
de `kind=RETEST` y no mueven nada aquí. Huérfanos estable.

### Nota 2026-10-31
Sábado, dato nuevo chico (1m 318→329 +11, 2m 119→120 +1, 5m 30→32 +2,
3m 4→5 +1) y **aparece 15m/INV/SHORT por primera vez con n=1**
(testimonial, PF=99 es artefacto de un único trade ganador, no una
señal real, sin peso). Sin cambio de fondo: ningún TF certifica FDR hoy
(1m expR=0.084 CI90=[-0.024,0.185] n=310; 2m expR=0.124
CI90=[-0.065,0.329] n=116; 5m expR=0.201 CI90=[-0.204,0.59] n=30 —
los tres siguen `survives_fdr10=false`), este playbook sigue sin un
solo segmento con edge estadísticamente confirmado, a diferencia de
varios TF de `kind=RETEST` (ver `buy-retest.md`/`sell-retest.md`).
`since_change` de `sl_basis_retest` (medición paralela, NO aplicado a
INV) en `1m/INV/SHORT` sigue sin certificar en ninguna dirección
(delta=-0.164 CI90=[-0.396,0.066] n=148, cruza cero igual que ayer) —
confirma, con un corte ligeramente distinto de muestra por exclusión de
geometría inválida, que no hay evidencia de que el SL-mecha del retest
ayude ni perjudique aquí; sigue sin extenderse a `kind=INV`. El hallazgo
grande del día en todo el bus (SL-basis `retestBar` bate de forma clara
al de 3 capas con n=29603, y el salto de la causa `contra-sesgo` a
25.4% de las pérdidas de la semana) es enteramente de `kind=RETEST` y
del campo `aligned` — no mueve nada en este playbook de INV/SHORT.
Cruce con Session Analyst: `AVOID` n=37 (+5) E[R]=**-0.271** WR35.1%;
`GO` n=30 (sin cambio) E[R]=**0.208** WR60.0%; `WAIT` n=213 (+16)
E[R]=**0.127** WR49.8% — orden GO > WAIT >> AVOID sin cambio, sigue
siendo la lectura más alineada con la hipótesis "AVOID rinde peor" de
los cuatro playbooks. `managed_vs_naive`: escalera sigue ayudando con
fuerza en 1m (delta=+0.189, n=310) y 2m (delta=+0.153, n=116) y 5m
(delta=+0.093, n=30); 3m (n=5, delta=-0.185) sigue demasiado chico para
pesar. Nota de método: el track record de pronóstico propio del agente
sigue siendo malo (MAE=0.267, acierto de dirección 16.7%, n=6) — se
mantiene la postura conservadora de no proponer nada nuevo desde este
playbook de prioridad 2.

### Nota 2026-10-30
Viernes, dato nuevo chico en 1m/2m/5m (n=318/119/30, +22 vs ayer en
total), 3m sigue en n=4 (sin peso). Sin cambio de fondo ni de causa
dominante. Ver `buy-retest.md`/`sell-retest.md` para el hallazgo grande
del día (salto de `aligned=0`, TF 29m nuevo, gate saltando a
`29m/RETEST/SHORT`) — todo específico de `kind=RETEST`, este playbook
de INV/SHORT (prioridad 2) no tiene muestra en 29m. Huérfanos estable
en 54.

### Nota 2026-10-29
Jueves, lote grande de dato atrasado llega de golpe (ver `buy-retest.md`
para el detalle del backlog del bus). **+41 pares nuevos en este
playbook**: 1m 281→309 (+28), 2m 104→113 (+9), 5m 23→26 (+3), y
aparece por primera vez `3m/INV/SHORT` con n=1 (testimonial, sin
veredicto). **Hallazgo del día — reversión del `since_change` de
`sl_basis_retest` en `1m/INV/SHORT`**: tras tres lecturas seguidas
confirmando NEGATIVO (mover el SL a la mecha perjudicaría en este
segmento), con el dato nuevo de hoy el CI90 VUELVE A CRUZAR CERO
(delta -0.288→**-0.173**, CI90=[-0.513,-0.065]→**[-0.435,0.087]**,
n132→160) — PIERDE la certificación negativa que sostenía desde el
2026-10-26. No se trata como una reversión real todavía (una sola
lectura tras tres confirmando, n sigue moderado): se baja de "confirma
negativo" a "vigilar, perdió significancia con el lote grande de hoy",
sin cambiar la recomendación de no extender `sl-retest-wick` a INV
(sigue sin evidencia de que ayude tampoco). Ningún TF de este playbook
certifica FDR hoy (1m CI90=[-0.034,0.184] n=292; antes CI90=[-0.034,0.196]
n=264 — prácticamente sin cambio). Cruce con Session Analyst: orden
GO > WAIT >> AVOID se mantiene (GO n=30 E[R]=0.208, WAIT n=197
E[R]=0.137, AVOID n=32 E[R]=-0.247, todos con pares nuevos hoy).

### Nota 2026-10-28
Miércoles, **cero pares nuevos en este playbook, y cero en todo el bus**
(ver `buy-retest.md` para el detalle completo) — ~36h sin commit de
`signals`/`outcomes` (último 2026-10-26T13:31Z), confirmado sano el
pipeline hermano. 1m/2m/5m sin cambio de n (281/104/23). Todas las
cifras idénticas a ayer porque no hay muestra que las mueva.

### Nota 2026-10-27
Martes, corrida diaria normal. +5 pares nuevos, chico y normal
(1m=281 +3, 2m=104 +2, 5m=23 sin cambio). `since_change` de
`sl_basis_retest` en `1m/INV/SHORT` sigue confirmando NEGATIVO con el
dato nuevo (delta -0.305→**-0.288** CI90=[-0.538,-0.08]→**[-0.513,-0.065]**,
n129→132) — tercera lectura seguida reforzando que el cambio de SL
estructural NO debe extenderse a INV (sigue sólo `kind=RETEST`).
Cruce con Session Analyst sin pares nuevos en ningún verdict
(AVOID/GO/WAIT idénticos a ayer).

### Nota 2026-10-26
Lunes, corrida diaria normal. +2 pares nuevos, chico y normal
(1m=278 +1, 2m=102 +1, 5m=23 sin cambio). Dos hallazgos compartidos con
el resto del bus, sin acción específica aquí: (1) el modo sombra
dispara hoy su alerta de 3 semanas cerradas sin batir al crudo (no
aplica a INV, fuera de `shadowRules`); (2) el viernes 2026-10-23 se
recuperó sólo parcialmente (9 señales de ~50-90 esperadas). Dato de
método: `since_change` de `sl_basis_retest` en `1m/INV/SHORT` sigue
confirmando NEGATIVO con el par nuevo (delta -0.284→**-0.305**
CI90=[-0.51,-0.06]→**[-0.538,-0.08]**, n128→129) — refuerza, con una
lectura más, que el cambio de SL estructural NO debe extenderse a INV
(el scope de `sl-retest-wick-2026-09-03` sigue siendo sólo
`kind=RETEST`, documentado hoy en `experiments.json`). Contraste con
`buy-ifvg.md`, donde el mismo corte en INV/LONG da signo positivo —
confirma que el efecto es específico de lado, no generalizable.

### Nota 2026-10-25
Domingo, revisión semanal (`reviews/2026-week-43.md`). **Sin pares
nuevos desde ayer** en ningún TF (1m=277, 2m=101, 5m=23, sin cambio).
Falta por completo el viernes 2026-10-23 en todo el bus — ver
`buy-retest.md` y la revisión semanal hallazgo 1 para el detalle del
pipeline; no es específico de este playbook. Gate de ejecución sin
cambio: INV sigue fuera de `shadowRules`. Las decisiones de la revisión
semanal (confianza de `sl_basis_retest`, alerta de racha del modo
sombra) son específicas de `kind=RETEST` y no aplican a este playbook.
Ningún candidato con n≥20 para proponer cambio de input.

### Veredicto global
**Actualizado 2026-12-13.** `segment_significance` neto (INV/SHORT):
1m n=494 E[R]neto=**0.048** CI90net=[-0.039,0.134] sin certificar; 2m
n=185 E[R]neto=**0.104** CI90net=[-0.042,0.256] sin certificar; **3m
n=61 E[R]neto=**-0.02** CI90net=[-0.2,0.147] — PIERDE la
certificación `survives_fdr10=true` que tenía el 2026-11-22 con n=31
(E[R]neto=0.234); con n casi duplicado el signo se invierte, confirma
que era ruido de muestra chica**; 5m n=73 E[R]neto=**-0.132**
CI90net=[-0.4,0.154] sin certificar. **Ningún TF de SELL INV tiene
edge neto confirmado tras FDR hoy.** Gross de referencia: 1m WR48.1%
E[R]=0.153 PF=1.38; 2m WR53.2% E[R]=0.184 PF=1.5; 3m WR64.5%
E[R]=0.027 PF=1.08; 5m WR46.1% E[R]=-0.09 PF=0.82. **SL=vela-1 del FVG
(`candle1`) — sigue RECHAZADO, nada que revertir en Pine**
(`changeDate=null`, nunca se aplicó): n=1306, delta_net=**-0.188**
CI90=[-0.288,-0.095] (agregado INV, ver `buy-ifvg.md`). El SL de INV
se mantiene en 3-capas sin cambios.

### Reglas condicionales (IF contexto ENTONCES acción)

| # | SI | ENTONCES | n | efecto | confianza |
|---|----|----------|---|--------|-----------|
| 1 | `tf=1m` | sin edge neto confirmado — no proponer cambio todavía | 494 | E[R]neto=**0.048** CI90net=[-0.039,0.134] | baja |
| 2 | `tf=2m` | sin edge confirmado | 185 | E[R]neto=**0.104** CI90net=[-0.042,0.256] | baja |
| 2b | `tf=3m` | **REVERTIDO** — certificaba NETO el 2026-11-22 (n=31), con n=61 se invierte a negativo y ya no certifica; era ruido, no propuesta | 61 | E[R]neto=**-0.02** CI90net=[-0.2,0.147] | baja (reversión confirmada) |
| 3 | `tf=5m` | sin edge confirmado, al filo negativo | 73 | E[R]neto=**-0.132** CI90net=[-0.4,0.154] | baja |
| 4 | mover SL a vela 1 del FVG (`candle1`, INV) | **RECHAZADO** — pierde neto confirmado; `changeDate=null`, nunca aplicado en Pine, nada que revertir | 1306 (INV agregado) | delta_net=**-0.188** CI90=[-0.288,-0.095] | alta (confirmado negativo) |
| 5 | `sa_verdict=WAIT` (Session Analyst, INV/SHORT) | certifica en **gross** (n=493) pero **no en neto** (CI90net cruza cero) — no tratar como ventaja neta confirmada | 493 | E[R]=0.135 CI90=[0.061,0.201]; E[R]neto=0.038 CI90net=[-0.041,0.108] | baja-moderada |
| 6 | `aligned=0` (cambio de dato desde 2026-10-26) | rinde mejor que `aligned=1` (0.109 vs 0.037 neto) pero **sin confirmar causa con Jesús 7 semanas después** | 27 vs 846 | E[R]neto **0.109** vs **0.037** | baja — n chico, causa desconocida |

### Entrada
- Óptima: _pendiente_ — `entryZoneTk` insuficiente todavía.

### Gestión
- **Escalera + parciales (`managed_vs_naive`, bruto)**: 1m n=494
  delta=**+0.149**; 2m n=185 delta=**+0.157**; 3m n=61
  delta=**+0.254**; 5m n=73 delta=**+0.087**. Sigue ayudando en los
  cuatro TF en bruto; sin validación neta propia todavía.
- **SL de 3 capas vs SL = vela 1 del FVG**: sigue RECHAZADO (ver
  Veredicto global) — nada que revertir en Pine, `changeDate=null`.
  No tocar.
- Objetivo / Parcial 1 / trailing: _pendiente_.

### Contextos a evitar
- Autopsia de SL (INV/SHORT): sin cambio de orden de causas dominantes
  (`RR-bajo`/`contra-estructura`/`stop-en-el-minimo` siguen primeras).
- Por tier (`by_kindside_tier`): `tier=B` n=288 E[R]neto=**0.068** vs
  `tier=C` n=585 E[R]neto=**0.026** — tier B algo mejor, ninguno
  certifica FDR.
- Por `nearEdge` (`by_kindside_edge`): `edge=0` n=295 E[R]neto=**-0.016**
  es la peor rama; `edge=1` n=52 E[R]neto=**0.195** la mejor (n chico);
  `edge=-1` n=526 E[R]neto=**0.054**.
- `aligned=0`: cambio de dato sin confirmar con Jesús desde hace 7
  semanas (ver Reglas condicionales #6) — re-escalar directamente.
- `tf=3m`: la lectura "certifica" de hace 3 semanas se revirtió con
  más muestra (ver Veredicto global) — no reabrir sin evidencia nueva
  desde cero.

### Cruce con Session Analyst
**Actualizado 2026-12-13 (`by_kind_side_ci90`, INV/SHORT):** `AVOID`
n=61 E[R]=**0.079** CI90=[-0.215,0.351] (no certifica); `GO` n=38
E[R]=**0.093** CI90=[-0.086,0.265] (no certifica); `WAIT` n=493
E[R]=**0.135** CI90=[0.061,0.201] (certifica en gross,
p_mean_le_0=0.002 — única rama con ventaja gross real) pero **en neto
cruza cero** (E[R]neto=0.038 CI90net=[-0.041,0.108]) — matiz nuevo,
no existía split neto por `kind/side` en las notas de noviembre. Sin
contradicción con el hallazgo bus-wide de hoy (`GO` peor en neto a
nivel de bus) — aquí `GO` tampoco certifica, consistente.

### Decaimiento
`decay_weekly_by_segment` W47-W50: ningún TF de INV/SHORT alcanza
n≥20 en una semana cerrada (máximo esta semana: 3m n=12) — chequeo
automático no aplicable con confianza. Sin alerta de decaimiento.

## Histórico de cambios
- 2026-12-13 (domingo, REVISION SEMANAL 2026-week-50): refresco
  completo con n=93345 (bus). **Hallazgo del día: `3m/INV/SHORT`
  revierte la certificación NETO que tenía desde el 2026-11-22** (n=31
  E[R]neto=+0.234 → n=61 E[R]neto=-0.02, CI90 ahora cruza cero) —
  confirma que era ruido de muestra chica, como ya advertía la nota de
  riesgos de ese experimento. `WAIT` en INV/SHORT certifica en gross
  pero no en neto (matiz nuevo, antes no se calculaba el split neto
  por kind/side). `candle1` sigue RECHAZADO (n=1306,
  delta_net=-0.188) — se aclara que `changeDate=null`, nunca se
  aplicó en Pine, nada que revertir pese a la alerta genérica.
  `aligned-shift-detected-2026-10-26` sigue sin confirmar, 7 semanas
  abierto. Huérfanos del bus suben de forma brusca (+41 en la
  semana) — contexto, no específico de INV.

- 2026-10-31 (sábado): dato nuevo chico (1m+11, 2m+1, 5m+2, 3m+1),
  **aparece 15m/INV/SHORT por primera vez (n=1, testimonial)**. Ningún
  TF certifica FDR — sigue siendo el único playbook de los cuatro sin
  edge confirmado. `since_change` de `sl_basis_retest` en 1m/INV/SHORT
  sin cambio de estado (sigue sin certificar, delta=-0.164 CI90 cruza
  cero). El hallazgo grande del día en todo el bus (SL-basis
  `retestBar` bate de forma clara al de 3 capas, salto de la causa
  `contra-sesgo`) es de `kind=RETEST`/campo `aligned`, no aplica aquí.
  Orden GO > WAIT >> AVOID sin cambio.
- 2026-10-29 (jueves): lote grande de dato atrasado (+41 en este
  playbook: 1m+28, 2m+9, 5m+3), más `3m/INV/SHORT` nuevo (n=1,
  testimonial). **`since_change` de `sl_basis_retest` en 1m/INV/SHORT
  PIERDE la certificación negativa que sostenía desde el 10-26**
  (delta -0.288→-0.173, CI90 vuelve a cruzar cero, n132→160) — una
  sola lectura, se vigila, no se recalifica todavía. Ningún TF certifica
  FDR. Orden GO > WAIT >> AVOID en Session Analyst sin cambio. Sin
  cambios de regla.
- 2026-10-28 (miércoles): **cero pares nuevos**, ~36h sin commit de
  `signals`/`outcomes` en el bus (último 2026-10-26T13:31Z) — ver
  `buy-retest.md`. Pipeline hermano confirmado sano. Todas las cifras
  idénticas a ayer.
- 2026-10-27 (martes): +5 pares nuevos (1m+3, 2m+2), chico y normal,
  +3 pérdidas nuevas (n=162). `since_change` de `sl_basis_retest` en
  `1m/INV/SHORT` suma su TERCERA lectura seguida confirmando negativo
  (delta-0.288, n=132) — refuerza no extender el cambio de SL a INV.
  Cruce con Session Analyst sin pares nuevos en ningún verdict.
- 2026-10-26 (lunes): +2 pares nuevos (1m+1, 2m+1), chico y normal.
  `since_change` de `sl_basis_retest` en `1m/INV/SHORT` se afirma un
  poco en negativo con el par nuevo (delta-0.305, n=129) — refuerza no
  extender el cambio de SL a INV, documentado hoy en
  `experiments.json`. Contraste con `buy-ifvg.md` (INV/LONG da signo
  positivo) — el efecto es específico de lado. Modo sombra dispara hoy
  su alerta de 3 semanas sin batir al crudo (no aplica a INV).
- 2026-10-25 (domingo, REVISIÓN SEMANAL): sin pares nuevos desde
  ayer en ningún TF — falta por completo el viernes 2026-10-23 en todo
  el bus (ver `buy-retest.md` y `reviews/2026-week-43.md`). Sin
  cambios de regla en este playbook (las decisiones de la revisión
  semanal son específicas de RETEST).
- 2026-10-24 (sábado): dato de cierre del viernes (+11 en todo el
  playbook, el más activo en días para 5m con +3). Sin hallazgo
  material nuevo de fondo; ningún TF certifica FDR todavía. `since_change`
  de `sl_basis_retest` en 1m INV/SHORT sigue confirmando negativo pero
  se afloja un poco (delta -0.352→-0.284) — sigue correcto no extender
  el cambio de SL a INV. Orden GO > WAIT >> AVOID sin cambio, sigue
  siendo la lectura más alineada con la hipótesis Session Analyst de
  todo el bus. Sin incidentes de pipeline.
- 2026-10-23 (viernes): dato mínimo (+2 en todo el playbook), sin
  hallazgo material nuevo. `GO` se mantiene el más alto del cruce con
  Session Analyst, sube un poco (n=21, E[R]=0.26). `AVOID` sin pares
  nuevos — el motor fusionado del Session Analyst lleva ~8h sin
  refrescar según su propio plan (ver `buy-retest.md`). Sin incidentes
  de pipeline.
- 2026-10-22 (jueves): dato mínimo (+14 en todo el playbook), sin
  hallazgo material nuevo. `GO` se mantiene el más alto del cruce con
  Session Analyst aunque baja un poco (n=20, E[R]=0.248). Orden
  GO>WAIT>>AVOID sin cambio — contraste notable con la inversión de
  orden de hoy en `sell-retest.md`. Sin incidentes de pipeline.
- 2026-10-21 (miércoles): dato mínimo (+6 en todo el playbook), sin
  hallazgo material nuevo. `GO` se fortalece un poco (n=18,
  E[R]=0.387). Orden GO>WAIT>>AVOID sin cambio. Sin incidentes de
  pipeline.
- 2026-10-20 (martes): dato mínimo (+3 en todo el playbook), sin
  hallazgo material nuevo. Orden GO>WAIT>>AVOID se mantiene (en
  contraste con `sell-retest.md`, donde se invirtió hoy). Sin
  incidentes de pipeline.
- 2026-10-19 (lunes): dato mínimo (+1 en 1m), sin hallazgo material
  nuevo. Session Analyst sin señales nuevas en ningún veredicto, orden
  GO>WAIT>>AVOID sin cambio. Mismo incidente de infraestructura git
  documentado en `buy-retest.md`.
- 2026-10-18 (domingo, REVISIÓN SEMANAL): dato mínimo (+1), sin
  hallazgo material nuevo — ver `reviews/2026-week-42.md`. La reversión
  de `1m/INV/SHORT` se confirma y se fortalece con W42 cerrada
  (n=23, E[R]=0.183, sube de 0.174). Sin incidentes de pipeline.
- 2026-10-17 (sábado): sin hallazgo material nuevo en este playbook,
  dato mínimo (segmento de prioridad 2). La reversión de `1m/INV/SHORT`
  en W41→W42 se confirma con la semana ya cerrada (n=22, E[R]=0.174,
  sin caer). Salto grande de dato en el resto del bus por el fin de
  semana largo. Sin incidentes de pipeline.
- 2026-10-16 (viernes): sin hallazgo material nuevo, dato mínimo. `git
  pull` encontró `HEAD` detached, resuelto con `git checkout main &&
  git pull` sin pérdida de datos. La reversión de `1m/INV/SHORT` en
  W42 que empezaba a verse ayer **se confirma con el doble de muestra**
  (n=10→21, E[R] -0.007→+0.23, ya claramente positivo). `GO` en
  `session_analyst_cross` baja de 0.476 a 0.377 con un par nuevo pero
  sigue siendo el mejor de los tres veredictos. `sl_origin_vs_layer.
  since_change` en 1m INV/SHORT sin cambio de fondo (n=103,
  delta=-0.37, prácticamente igual a ayer) — confirma que está bien no
  extender el SL de mecha del retest a INV.
- 2026-10-15 (jueves): sin hallazgo material nuevo, dato mínimo. `git
  pull` limpio sin incidentes. `sl_origin_vs_layer.since_change` en 1m
  INV/SHORT sigue empeorando con significancia (n=98, delta=-0.373,
  ayer -0.331 n=92) — confirma que está bien no extender el SL de mecha
  del retest a INV.
- 2026-10-14 (miércoles): sin hallazgo material nuevo, dato mínimo.
  `git pull` sin incidente de divergencia. 1m/INV/SHORT W42 parcial
  mejora levemente (n=5→10, E[R] -0.122→-0.007) pero sigue sin cruzar a
  positivo.
- 2026-10-13 (martes): sin hallazgo material nuevo, dato mínimo. Mismo
  incidente de reescritura de `origin/main` que `buy-retest.md`,
  resuelto igual.
- 2026-10-11 (domingo, REVISIÓN SEMANAL): se retira la alerta `SIGID`
  (fix de emparejamiento en `analyze.py`, ver `buy-retest.md`) —
  recupera pares sin dato nuevo real, `huérfanos` 40→44. Sin hallazgo de
  fondo propio: ningún TF certifica FDR todavía, patrón de SL
  (`candle1` perjudica en 1m) y de Session Analyst (AVOID muy negativo,
  la lectura más alineada con la hipótesis de todo el bus) sin cambio.
  Nota cruzada: `sell-retest.md` (RETEST/SHORT) muestra hoy el patrón
  inverso de Session Analyst (AVOID > WAIT) — este playbook (INV/SHORT)
  sigue siendo el más alineado con "AVOID rinde peor", confirma que es
  un efecto de `kind`/side combinado, no sólo de side. Nada que proponer
  para `scalp_command.pine` desde este playbook esta semana (n
  insuficiente en las tres ramas). Ver `reviews/2026-week-41.md`.
- 2026-10-10 (sábado): sin hallazgo nuevo material. 1m/INV/SHORT y
  2m/INV/SHORT confirman la recuperación de W41 que se veía parcial
  ayer (W41 ya con n=39/9, E[R]=+0.133/+0.377). Dato nuevo mínimo
  +4/+1/+0 (1m/2m/5m).
- 2026-10-09 (viernes): `origin/main` llegó con el historial git
  reescrito — ver nota completa en `buy-retest.md`, sin pérdida de
  contenido. Dato +11/+1/+2 en 1m/2m/5m. 1m INV/SHORT vuelve a positivo
  (E[R]=0.028, vs -0.009 ayer) confirmando que el cruce a negativo de
  ayer era ruido de n chico, no tendencia. `decay_weekly_by_segment`
  de 1m también se recupera (W41 E[R]=+0.165 vs W40 -0.059) — ya no hay
  racha negativa de dos semanas en este TF. Sin hallazgo nuevo en
  `sl_origin_vs_layer` (mismo patrón, 1m sigue perjudicado con
  significancia). Nota menor: el conteo absoluto de la causa de SL
  `RR-bajo` bajó de 57 a 56 pese a que n subió — consistente con el
  reordenamiento de pares por la colisión de `sigId` que señala
  `report.alerts`, no una mejora real.
- 2026-10-08 (jueves): `git pull` sin incidente real (ver
  `buy-retest.md`). Dato +8/+2/+0 en 1m/2m/5m. **Hallazgo nuevo
  (compartido con `buy-ifvg.md`): primera lectura con muestra real de
  `sl_origin_vs_layer.since_change` para INV/SHORT — mover el SL a la
  vela 1 del FVG perjudicaría con significancia en 1m** (delta=-0.341,
  CI90=[-0.61,-0.066], `delta_below_zero=true`); 2m inconcluso (CI muy
  ancho). Entre los dos playbooks INV, el cambio sólo ayudaría en 1m
  INV/LONG — conclusión cruzada: no extender el cambio de SL aplicado en
  RETEST a ningún segmento INV. Primera lectura propia del cruce con
  Session Analyst por `kind/side`: `AVOID` sale muy negativo aquí
  (E[R]=-0.447, PF=0.3, n=28) — la confirmación más clara de la
  hipótesis "AVOID rinde peor" de los cuatro playbooks, aunque con n
  todavía chico. 1m INV/SHORT cruza a E[R] ligeramente negativo
  (-0.009), sin significancia, dentro del ruido habitual.
- 2026-10-07 (miércoles): `git pull` limpio. Dato mínimo (+2/+0/+0 en
  1m/2m/5m), normal para INV. 1m cruza de vuelta a E[R]≈0 (-0.002→0.004),
  ruido de n chico, sin cambio de fondo — ningún TF certifica FDR.
  `rr1_threshold_cut_oos` (hallazgo del día en RETEST, ver
  `buy-retest.md`/`sell-retest.md`) no aplica a INV. Sin hallazgos
  propios nuevos hoy.
- 2026-10-06 (martes): incidente de repo del día (ver `buy-retest.md`),
  sin pérdida. Dato nuevo chico (+9/+3/+1 en 1m/2m/5m). 1m vuelve a
  cruzar a E[R] ligeramente negativo (-0.002), dentro del ruido habitual
  de este playbook (sigue sin certificar FDR en ningún TF). Sin cambios
  de fondo ni relación clara con el deterioro de RETEST reportado en
  `buy-retest.md` — muestra demasiado chica para una lectura propia.
- 2026-10-05 (lunes): `git pull` trajo jsonl nuevo real al bus pero cero
  trades nuevos en INV/SHORT (n sin cambio en los tres TF). Sin alerta
  `MUESTRA` en este playbook hoy (sí la tiene `buy-ifvg.md`, ver ahí).
  Sin cambios de fondo.
- 2026-10-04 (domingo, REVISIÓN SEMANAL): sin jsonl nuevo del cron, n sin
  cambio en los tres TF. Sin cambios de fondo en este playbook; foco de la
  revisión semanal en RETEST (ver `buy-retest.md` y
  `reviews/2026-week-40.md`) — gate 0→1 de modo sombra y baja de confianza
  del "cambio del mes" `sl_basis_retest`, ninguno aplica a INV.
- 2026-10-03 (sábado): dato nuevo mínimo (+3/+4/+0 en 1m/2m/5m). Ningún TF
  certifica FDR, sin cambio de fondo. El punto a vigilar (1m/2m INV/SHORT
  negativos en W40) se recupera en ambos TF hoy — se corrige la nota de
  ayer que decía que 2m empeoraba. Ver `buy-retest.md` → Histórico de hoy
  para el hallazgo metodológico del día (no aplica a este playbook).
- 2026-10-02 (viernes): `git pull` limpio (fast-forward). Dato nuevo
  minimo (+7/+5/+1 en 1m/2m/5m). Sigue siendo el playbook con menos edge
  estadistico confirmado de los cuatro. El punto a vigilar de ayer
  (1m/INV/SHORT cayendo en W40) se recupera un poco (WR 32.4%->37.0%,
  E[R] -0.229->-0.112) pero 2m/INV/SHORT empeora (E[R] -0.165->-0.193) --
  2 corridas seguidas con el mismo signo en ambos TF, todavia sin n
  suficiente para tratarlo como decaimiento confirmado. Ver
  `buy-retest.md` para el hallazgo de pipeline (colision de sigId sigue
  creciendo).
- 2026-10-01 (jueves): `git pull` limpio. Dato nuevo minimo (+12/+1/+2 en
  1m/2m/5m). Sigue siendo el playbook con menos edge estadistico
  confirmado de los cuatro (ningun TF certifica FDR hoy). Hallazgo a
  vigilar: `decay_weekly_by_segment` muestra 1m/INV/SHORT cayendo de WR
  50.0% (W39, n=42) a WR 32.4% (W40, n=37, parcial) -- por encima del
  umbral de 15pts, pero n chico y semana sin cerrar, no se trata como
  decaimiento confirmado todavia. Ver `buy-retest.md` para el hallazgo de
  pipeline del dia (colisiones de sigId).
- 2026-09-30 (miércoles): +19 señales INV/SHORT nuevas (13 en 1m, 6 en
  2m), el mayor salto de dato de este playbook en varios días. Sin
  cambios de fondo en las conclusiones: ningún TF certifica FDR,
  `RR-bajo` sigue causa dominante de SL, `AVOID` sigue siendo la peor
  rama de Session Analyst (patrón opuesto al resto del bus, ya
  documentado). 1m cruza a E[R] ligeramente negativo (+0.005→-0.005),
  tercer valor distinto en tres corridas seguidas (+0.046→+0.005→-0.005)
  — sigue dentro del rango de ruido de su CI90 ancho ([-0.148,0.132]),
  no se lee como decaimiento real. El hallazgo grande del día (reversión
  del SL estructural en LONG de RETEST) es de `kind=RETEST` y no aplica
  aquí — ver `buy-retest.md`.
- 2026-09-29 (martes): +13 señales INV/SHORT nuevas (la mayoría en 1m),
  el mayor salto de dato de este playbook en varios días. Sin cambios de
  fondo en las conclusiones: ningún TF certifica FDR, `RR-bajo` sigue
  causa dominante de SL, `AVOID` sigue siendo la peor rama de Session
  Analyst (patrón opuesto al resto del bus, ya documentado). E[R] crudo
  de 1m/2m cae bastante (1m +0.046→+0.005, 2m +0.112→+0.08) pero dentro
  del rango de ruido que ya mostraban sus CI90 anchos — no se lee como
  decaimiento real. `nearEdge=-1` cambia de signo (+0.032→-0.019) con
  n=127, todavía poco fiable. El hallazgo grande del día (reversión del
  SL estructural en el lado LONG y en 5m SHORT de RETEST) no aplica a
  INV — ver `buy-retest.md`/`sell-retest.md`.
- 2026-09-28 (lunes): +2 señales INV/SHORT nuevas (1m). Sin cambios de
  fondo: ningún TF certifica FDR, `tier=B` cruza a E[R] levemente
  negativo (-0.011) mientras `tier=C` se mantiene positivo. El fix de
  `analyze.py` y el hallazgo del SL estructural de hoy (ver
  `buy-retest.md`) son de `kind=RETEST`, no tocan este playbook.
- 2026-09-27 (domingo, REVISIÓN SEMANAL): sin dato nuevo (fin de semana,
  n idéntico a ayer en los tres TF: 134/58/12). La revisión semanal de
  hoy no afecta a este playbook (las tres decisiones — SL estructural
  aplicado, `rr1_threshold_cut_oos`, `SHADOW_RULES_V1` v2 — son todas de
  `kind=RETEST`, ver `buy-retest.md`). Sin cambios de veredicto: ningún
  TF certifica FDR, INV/SHORT sigue siendo el único playbook donde
  "WAIT/GO mejor que AVOID" no se sostiene. Nada accionable nuevo.
- 2026-09-26 (sábado): **confirma la cautela de ayer**: tanto 1m
  INV/SHORT (E[R] +0.072→+0.036) como el cruce con Session Analyst
  (`WAIT` +0.052→-0.01) revirtieron casi por completo el salto positivo
  de la corrida anterior, que ya se había anotado como "una sola
  lectura, no cambio de régimen" — buen ejemplo de método funcionando
  como debería. 2m INV/SHORT sí sostiene su cruce a positivo de ayer
  (E[R] 0.118→0.112, casi sin cambio). Ningún TF certifica FDR. Mismo
  incidente de repo que `buy-retest.md` (merge en vez de reset, sin
  pérdida). Sin propuestas nuevas — n sigue muy por debajo del piso de
  20 en 5m y sin patrón estable en el resto.
- 2026-09-25 (viernes): `git pull` con "forced update" habitual de
  `origin/main` (shallow clone, sin pérdida). **Dato nuevo notable para
  este playbook** (+27, el salto más grande en varias corridas: 1m+15,
  2m+11, 5m+1). 1m y 2m mejoran fuerte en E[R] (1m +0.025→+0.072, 2m
  **cruza a positivo** -0.029→+0.118), y en el cruce con Session
  Analyst **`WAIT` cruza a positivo por primera vez en este playbook**
  (-0.232→+0.052, n=38→57) — hasta ahora este era el único playbook del
  bus sin el patrón "WAIT/GO mejor que AVOID". Con una sola lectura de
  este tamaño, tratar ambos movimientos como candidatos a confirmar, no
  como cambio de régimen todavía — vigilar las próximas 2-3 corridas
  antes de actualizar el veredicto de este playbook. Ningún TF certifica
  FDR todavía (`survives_fdr10=false` en los tres). Sin n suficiente
  para proponer nada en `experiments.json`.
- 2026-09-24 (jueves): dato nuevo mínimo (+5, 1m+3/2m+1/5m+1). Sin
  hallazgos accionables: `sl_origin_vs_layer` en 1m INV/SHORT cambia de
  signo (-0.084→+0.091) con sólo 4 pares nuevos — ruido de muestra
  chica, ambos CI90 cruzan cero, no tratar como giro real. `nearEdge=1`
  aparece por primera vez con n≥5 (n=9, E[R]=+0.69) pero sigue muy por
  debajo de cualquier umbral usable. Cruce con Session Analyst sin dato
  nuevo (AVOID/WAIT idénticos a ayer). Autopsia de SL sin pérdidas
  nuevas en ninguna de las tres causas principales. Sigue sin n
  suficiente en ningún TF para proponer nada en `experiments.json`.
- 2026-09-23 (miércoles): dato nuevo chico otra vez (+9: 1m+4, 2m+0,
  5m+1). Sin hallazgos de fondo nuevos: ninguna rama certifica FDR,
  `sl_origin_vs_layer` sigue sin certificar de forma usable en ningún
  TF (5m es la única con CI90 fuera de cero pero n=8, bajo el piso del
  playbook). Nota menor de método: `AVOID` en el cruce con Session
  Analyst bajó de n=23 a n=22 pese a ser agregado — probablemente
  re-pareo de fecha/sesión, no pérdida de archivo
  (`file_integrity_check` limpio); vigilar si se repite.

## Histórico de cambios
- 2026-11-13: nota diaria añadida; sin cambio de reglas.
- 2026-11-12: nota diaria añadida (n=604); sin cambio de reglas.
- 2026-09-23 (miércoles): dato nuevo chico (+9), sin hallazgos nuevos
  de fondo. Todas las ramas de Session Analyst empeoran un poco (AVOID
  y WAIT ambas más negativas) pero sin significancia — sigue siendo el
  único playbook sin el patrón "WAIT/GO mejor que AVOID". Nota de método:
  el agregado `AVOID` del cruce con Session Analyst bajó de n=23 a n=22
  (un agregado normalmente no encoge) — probablemente re-pareo de
  fecha/sesión, `file_integrity_check` sigue limpio, vigilar si se
  repite. Sin n suficiente en ningún TF para proponer nada en
  `experiments.json`.
- 2026-09-22 (martes): dato nuevo escaso otra vez (n 146→152, +6) pese
  al lote grande que asentó el resto del bus (+1027 outcomes, ver
  `buy-retest.md`) — INV/SHORT sigue siendo la señal de menor volumen
  del indicador. `tier=B` cruza a negativo por primera vez (E[R]
  +0.015→-0.007). `cross_instrument` en 1m se normaliza (spread
  1.126→0.756): el salto de CL de ayer (n=6, E[R]=-0.556) era ruido de
  muestra mínima, confirmado con las 4 señales nuevas (E[R]→-0.186).
  Nada accionable nuevo: sigue siendo prioridad 2, ningún TF certifica
  FDR de forma usable.
- 2026-09-21 (lunes): primer día hábil completo con dato nuevo genuino
  en el resto del bus (+72 pares, ver `buy-retest.md`) que deja este
  playbook exactamente plano (n=146, 96/41/9 por TF, cero señales
  INV/SHORT nuevas) — sin fallo de pipeline, simplemente no hubo señales
  de este tipo hoy. Nada accionable nuevo.
- 2026-09-20 (domingo, revisión semanal): sin archivo de datos nuevo
  (fin de semana); los 37 TIMEOUT forzados de todo el bus cayeron todos
  en RETEST — este playbook queda con n=146 y todas sus métricas
  idénticas a ayer. Ver `reviews/2026-week-38.md` para el cierre de
  semana del bus completo.
- 2026-09-19 (sábado): mismo incidente de repo que `buy-retest.md`
  (`origin/main` reescrito río arriba, sin pérdida). n 135→146 (+11;
  1m+8, 2m+2, 5m+1) — algo más de actividad que el mínimo habitual.
  **2m cruza a negativo** (E[R] +0.017→-0.033) y `tier=B`/`nearEdge=-1`
  ceden fuerte tras varias corridas estables, sin certificar en ningún
  caso (n todavía chico). El SL estructural en 5m tiene su primera
  lectura con CI90 que no cruza cero (`delta_below_zero=true`,
  n=8) — mismo signo que 5m INV/LONG, pero con n=8 sigue siendo ruido,
  no un hallazgo real todavía. `cross_instrument` en 1m sube de spread
  por la aparición de CL con n=6 (artefacto de muestra mínima, no un
  patrón nuevo). Nada accionable nuevo: sigue siendo prioridad 2, ningún
  TF con n suficiente para proponer cambios.
- 2026-09-18 (viernes): mismo incidente de repo que `buy-retest.md`
  (`origin/main` reescrito río arriba, sin pérdida). Día casi sin
  actividad otra vez: n 131→135 (+4, todo en 1m). El vuelco de signo de
  ayer en `sl_origin_vs_layer` 1m se modera (delta -0.193→-0.151, vuelve
  a incluir positivos en el CI90) y el símbolo YM en `cross_instrument`
  también revierte su cruce a negativo de ayer (E[R] -0.012→+0.027) —
  dos lecciones de método el mismo día sobre no fijar giros de una sola
  corrida con n~50-75. Nada accionable nuevo: sigue siendo prioridad 2,
  ningún TF con n suficiente para proponer cambios.
- 2026-09-17 (jueves): mismo incidente inofensivo de repo que
  `buy-retest.md`. Día casi sin actividad otra vez: n 129→131 (+2, todo
  en 1m). **Lección de método del día**: `sl_origin_vs_layer` en 1m se
  dio vuelta de signo completo con un solo par nuevo (delta
  +0.243→-0.193, n=70→71) — con n tan chico un solo trade puede invertir
  la lectura, no tratarla como señal en ninguna dirección. El cruce con
  Session Analyst empeora en ambas ramas (`AVOID` -0.188→-0.333, aunque
  `WAIT` mejora de -0.174 a -0.12) — sigue siendo el único playbook sin
  el patrón agregado "WAIT/GO mejor que AVOID". `cross_instrument` en 1m
  ve a YM cruzar a E[R] negativo por primera vez en varios días. `tier=B`
  cruza a positivo, `tier=C` sostiene su cuarta lectura positiva
  seguida. Nada accionable nuevo.
- 2026-09-16 (miércoles): "forced update" habitual de `origin/main`
  (shallow clone, sin pérdida). Día casi sin actividad: n 128→129 (+1,
  todo en 1m, un solo par ganador/TO). Sin hallazgos nuevos: todas las
  ramas con cero pares nuevos hoy (2m, 5m, `cross_instrument`, SL
  estructural en 2m/5m) quedan exactamente iguales a ayer. `tier=C`
  suma su tercera lectura positiva seguida. Sigue siendo el playbook con
  menos actividad del bus.
- 2026-09-15 (martes): otro "forced update" de `origin/main` al inicio
  (mismo patrón inofensivo de otras corridas). n 121→128 (+7; 1m+5,
  2m+2, 5m sin cambio). Nada fuerte nuevo: `tier=C` sostiene su segunda
  lectura positiva seguida (moderándose un poco), 2m se debilita hacia
  breakeven. Nota de método: el 5m INV/SHORT (n=8) NO certifica FDR hoy,
  a diferencia del 5m INV/LONG de `buy-ifvg.md` que sí lo hace con un
  tamaño de muestra igual de pequeño — ilustra que "certifica" con n<20
  es ruido en cualquier dirección, no tratar ninguno de los dos como
  señal real.
- 2026-09-14 (lunes): `git pull` limpio. n 113→121 (+8; 1m+3, 2m+2,
  5m+3 — primera muestra nueva en 5m INV/SHORT en varios días).
  **Lección de método del día**: con n tan chico en este playbook de
  prioridad 2, unos pocos pares nuevos bastan para dar vuelta señales por
  completo — `nearEdge=1` pasó de E[R]=-0.527 a +0.901 con sólo 5 pares
  nuevos, `tier=C` se dio vuelta a positivo con 8, y `cross_instrument`
  1m cambió de `universal` a `instrument-specific` con sólo 2. Ninguno de
  estos movimientos se trata como señal real; se anotan para que quede
  registro de la volatilidad de este segmento con muestra chica. Nada
  accionable nuevo.
- 2026-09-13 (domingo, REVISIÓN SEMANAL): n 109→113 (+4; 1m+2, 2m+2).
  Incidente menor de repo, ver `buy-retest.md`. 2m se da vuelta a
  positivo por tercera vez consecutiva (E[R] -0.04→+0.044) — sigue sin
  asentarse, n=35 todavía chico. `nearEdge` deja de invertirse por
  primera vez en 3 corridas (misma forma que ayer). `sl_origin_vs_layer`
  en 2m da un salto grande (delta 0.121→0.47) con apenas +2 de muestra —
  tratado como ruido, no como mejora real. Sigue siendo el único playbook
  del bus sin el patrón agregado "AVOID rinde peor" (cruce con Session
  Analyst congelado por tercer día).
- 2026-09-12 (sábado): n 94→109 (+15; 1m+9, 2m+6), sin incidentes de
  repo. 2m se da vuelta a negativo por segunda vez consecutiva (E[R]
  +0.019→-0.04) y `managed_vs_naive` en 2m se da vuelta a positivo
  también por segunda vez consecutiva (-0.021→+0.063) — ambas ramas
  siguen sin asentarse con n todavía chico (33). El cruce con Session
  Analyst queda congelado (cero señales nuevas cruzadas), a diferencia
  del resto del bus donde sí hubo movimiento.
- 2026-09-11 (viernes): n 82→94 (+12; 1m+8, 2m+4). Mismo incidente de
  repo que `buy-retest.md`. 2m se da vuelta a positivo (E[R] -0.14→+0.019)
  y `managed_vs_naive` en 2m cambia de signo (+0.131→-0.021). El cruce con
  Session Analyst se revierte con fuerza: `AVOID` pasa de +0.057 a -0.151
  y `WAIT` de +0.158 a -0.222 — misma reversión que se ve en
  `sell-retest.md`/`buy-retest.md` hoy, confirma que el cruce SA no es
  estable corrida a corrida. `cross_instrument` en 1m pasa de
  `instrument-specific` a `universal` (spread 0.603→0.328), primera vez
  para este segmento.
- 2026-09-10 (jueves): salto de dato mayor que `buy-ifvg.md` (+24 vs +3,
  n 58→82). **Reversión de signo en 1m y 2m** (1m E[R] -0.054→+0.138, 2m
  -0.189→-0.14), mismo patrón de volatilidad por muestra nueva que se ve
  en `sell-retest.md` hoy — no tratar como veredicto nuevo. `tier=B` y
  `tier=C` también se dieron vuelta a positivo. YM concentró buena parte
  del crecimiento en 1m (n 27→40) y lideró la reversión (E[R]
  -0.205→+0.041). Cruce con Session Analyst sigue plano en este segmento
  (AVOID apenas +0.057), a diferencia del hallazgo agregado fuerte del
  resto del bus.
- 2026-09-02 (corrida formal del agente): refresco n=4->9 (1m n=3->8, 5m
  se mantiene n=1). WR 1m sube de 66.7% a 75.0%, E[R] pasa de -0.07 a
  +0.316 - sigue siendo ruido de muestra chica (n=8), nada accionable
  todavía. Concentrado en YM/NQ, mayoría `tier=C`/`nearEdge=0`.
- 2026-09-03: salto de muestra n=9→26 (1m 8→17, 2m 0→6, 5m 1→3 — primeros
  datos 2m). El 1m se mantiene fuerte (E[R]=+0.222, WR 70.6%) y ya casi
  alcanza el piso de n=20 total (por TF sigue chico para `nearEdge`/`tier`
  cruzado). Primer dato de `nearEdge` en INV: el orden es opuesto al de
  RETEST (`edge=-1` es la mejor rama aquí, no la peor) — anotado para no
  confundir los dos playbooks al generalizar. `managed_vs_naive` muestra a
  la escalera ayudando fuerte en 1m (+0.352). Mejora permanente en
  `analyze.py`: `sl_post_mortem.causes_by_kind_side` ya cubre este
  segmento sin necesidad de recalcular a mano.
- 2026-09-04: crecimiento mínimo n=26→28 (1m 17→18, 2m sin cambio en 6,
  5m 3→4). Sin cambios de lectura material — se deja constancia del
  estancamiento momentáneo, nada accionable nuevo.
- 2026-09-05: crecimiento mínimo otra vez n=28→29 (1m 18→19, 2m/5m sin
  cambio). A diferencia de BUY/SELL RETEST (ver sus historiales), este
  playbook no se movió con la restauración de `signals/2026-09-03.jsonl`
  de hoy — su muestra de ese día ya era chica y no dependía del archivo
  dañado. Sin cambios de lectura material.
- 2026-09-06 (revisión semanal, domingo): n sin cambios (29) — sin dato de
  mercado nuevo (fin de semana). El bug de `heal` de `signals/2026-09-03.jsonl`
  se repitió una segunda vez y se restauró de nuevo; se añadió guarda
  permanente en `analyze.py` (`file_integrity_check`). Ver
  `reviews/2026-week-36.md`.
- 2026-09-07 (lunes, festivo EE.UU.): n sin cambios (29) — tercera revisión
  seguida sin ninguna señal INV/SHORT nueva, pese a que otros segmentos
  (INV/LONG, RETEST) sí recibieron dato genuino hoy. Primera lectura de
  `cross_instrument` en este segmento (`instrument-specific`, spread
  0.597, sólo 1m, n por símbolo muy chico). Se deja anotado para preguntar
  a Jesús si hay algo en Pine bloqueando la detección de este lado si el
  estancamiento sigue 1-2 corridas más.
- 2026-09-08 (martes, primer día hábil completo post-feriado): **se rompe
  la racha de 3 revisiones sin señales nuevas** — llegaron 28 de golpe
  (n=29→57: 1m 19→36, 2m 6→16, 5m 4→5); ya no hace falta preguntar a
  Jesús por un posible bloqueo de Pine, al menos por ahora. Casi todas las
  lecturas se invirtieron de signo con el dato nuevo: 1m E[R]
  +0.264→-0.054, `nearEdge` pasó de `edge=-1` mejor a `edge=0` mejor,
  `tier=B`/`tier=C` pasaron de positivos a negativos, `sl_origin_vs_layer`
  1m de -0.318 a -0.018. Lección de método explícita: todas las lecturas
  de este playbook tenían n<20 y eran ruido de muestra chica, igual que
  ya se documentó para `tier=A+` en `buy-retest.md`/`sell-retest.md`.
  Mejora permanente en `analyze.py`: `session_analyst_cross.by_kind_side`
  da su primera lectura aquí (AVOID n=8 E[R]=-0.036, casi plano) — es el
  único segmento que por ahora NO muestra el patrón "AVOID rinde mejor"
  confirmado hoy en `sell-retest.md`, pero n=8 es insuficiente para
  pesar contra el hallazgo agregado.
- 2026-09-09 (miércoles): día de confirmación, sin dato fechado hoy — solo
  +1 par en 1m (TO, sin SL nuevo), 2m/5m sin cambio. Todas las cifras
  coinciden con ayer, incluido el cruce con Session Analyst (el nuevo par
  no matcheó con un plan SA) — este playbook sigue siendo el único que no
  muestra el patrón agregado "AVOID rinde mejor que GO" (ver
  `sell-retest.md`, cuya muestra del cruce sí creció mucho hoy).
