# Playbook · SELL RETEST

Señal: un iFVG bajista ya formado (`kind=RETEST`, `side=SHORT`).
Prioridad 1. Lo reescribe el agente cada corrida; el histórico se acumula abajo.

## Sección viva  (última revisión: 2026-12-27 · n: 100756)

### Nota 2026-12-27 (domingo, REVISIÓN SEMANAL 2026-week-52)
**El hallazgo de proceso de la semana pasada se repitió exactamente como se
advirtió — ver `reviews/2026-week-52.md` hallazgo 1.** La revisión de W51
(nota de abajo) tampoco llegó a `main`; se recuperó hoy a mano desde la
rama huérfana `claude/practical-edison-tjne6d`. `tf=1m` ya lleva **30 días
sin señal nueva** (desde 2026-11-27), segunda semana seguida pidiendo
confirmación de Jesús.

**Trading, SHORT RETEST**: sin cambio de membresía en `segment_significance`
— siguen sobreviviendo FDR10 neto los mismos dos: `15m/RETEST/SHORT`
(n=1845, E[R]neto=0.143, CI90=[0.082,0.21]) y `29m/RETEST/SHORT` (gate,
n=932, E[R]neto=0.111, CI90=[0.044,0.184]). `1m`/`2m` SHORT siguen
perdiendo neto con certeza (CI90net=[-0.098,-0.033] n=18034 y
[-0.093,-0.032] n=8521). **`60m/RETEST/SHORT` ya pasa n=100 (n=119) y
confirma perder con certeza estadística** (E[R]neto=-0.29,
CI90=[-0.425,-0.148]) — se suma como candidato explícito a EVITAR en
Contextos a evitar, aunque el volumen semanal es bajo. Modo sombra v6
(15m ambos lados) perdió su primera semana cerrada bajo la definición
congelada (W52, shadow E[R]=0.105 vs crudo 0.187); el candidato neto
auto-redefinido cambió de criterio otra vez (ahora `15/SHORT`+`5/LONG`,
`15/SHORT` sigue en este playbook). `aligned-shift-detected-2026-10-26`
pasa de 60 días, re-escalado en `reviews/2026-week-52.md`.

### Nota 2026-12-20 (domingo, REVISIÓN SEMANAL 2026-week-51)
**Dos hallazgos de pipeline, no de trading, dominan esta revisión — ver
`reviews/2026-week-51.md` para el detalle completo.** (1) Las revisiones
de W48/W49/W50 nunca llegaron a `main` (vivían en ramas de sesión sin
mergear); se recuperaron hoy completas, incluida la nota del 2026-12-13
de este mismo playbook (antes congelada desde el 2026-11-22). (2)
`tf=1m` lleva **23 días sin señal nueva** (desde 2026-11-27) — el
chequeo `tf_silence_check` se perdió dos veces junto con el trabajo no
mergeado y se restauró hoy por tercera vez. Pendiente confirmar con
Jesús si apagó `tf=1m` a propósito o es un corte real del pipeline.

**Trading, SHORT RETEST**: `15m/RETEST/SHORT` (E[R]neto=0.14
CI90=[0.076,0.21] n=1756) y `29m/RETEST/SHORT` (E[R]neto=0.12
CI90=[0.053,0.194] n=887) siguen siendo los dos segmentos SHORT RETEST
con ventaja neta confirmada (FDR10). **`60m/RETEST/SHORT` es un
candidato nuevo a EVITAR explícito**: E[R]neto=-0.294
CI90=[-0.463,-0.125], n=95 — justo bajo el mínimo de 100 del gate pero
ya con dirección claramente negativa; vigilar hasta n>=100 para
confirmarlo con el mismo rigor que el resto. **Modo sombra: `v5`
(la regla activa, `5/SHORT`+`15/SHORT`) pierde contra el indicador
crudo 3 semanas seguidas (W49 empate/no-bate, W50 pierde, W51 pierde
por el margen más grande de las tres) — el mismo estándar que retiró
v4 en noviembre. Se recomienda retirar v5.** El candidato más amplio en
NETO bate al crudo en W50/W51 pero se redefine solo cada corrida (hoy
salió `15/LONG`+`15/SHORT`, la semana pasada era 5m+15m ambos lados) —
no es una regla fija probada hacia adelante, no se promueve a v6 sin
congelar antes una definición concreta. Causa dominante de SL de la
semana: `stop-en-el-minimo` (46.8%) adelanta a `RR-bajo` (38.6%) con
una brecha más clara que las semanas previas (venían casi empatadas);
una semana no es tendencia, vigilar 2-3 más.

### Nota 2026-12-13 (domingo, REVISIÓN SEMANAL 2026-week-50)
**Huérfanos saltan a 109 (venían de 68 el 2026-12-06, +41 en una semana
vs +0-3/semana de las semanas previas) — vigilar pipeline Pine/ingest.**
**Refinado `sl_basis_retest`/`sl-basis-retest-narrow-2026-11-22` con
~2.5x la muestra del 2026-11-22** (`since_change.by_tf_kind_side_min_stop`,
stop≥0.3 ATR 1m, neto, IC90 por días) — SHORT: **1m delta_net=-0.08
CI90=[-0.105,-0.057] n=9959 (PIERDE)**; **2m delta_net=-0.084
CI90=[-0.115,-0.051] n=5135 (PIERDE)**; **3m delta_net=-0.043
CI90=[-0.074,-0.014] n=4138 — AHORA CONFIRMADO que pierde** (antes
`-0.064 CI90=[-0.107,-0.023] n=2524` el 2026-11-22, ya certificaba pero
con menos de la mitad de este n); **5m delta_net=+0.036
CI90=[-0.002,0.076] n=3984 — SE DEBILITA A SIN-EVIDENCIA** (el
2026-11-22 ganaba al filo con `+0.055 CI90=[0.004,0.106] n=2781`, hoy
el CI90 ya cruza cero — **ya NO se trata como ganador confirmado**);
15m delta_net=+0.002 CI90=[-0.047,0.046] n=1551 (sigue sin evidencia);
**29m delta_net=+0.076 CI90=[0.001,0.147] n=801 — CONFIRMA GANAR por
primera vez** (el 2026-11-22 era `+0.047 CI90=[-0.05,0.133] n=528`, sin
evidencia; hoy el límite inferior cruza a positivo pero muy ajustado,
0.001 — tratar como lectura única, no estable todavía). Conclusión
SHORT: 1m/2m/3m confirmados pierden (los tres ahora), 29m SHORT pasa a
ganador de primera lectura, 5m SHORT pierde su estatus de ganador, 15m
sigue sin evidencia. Propuesta actualizada en
`experiments.json→sl-basis-retest-narrow-2026-11-22` y
`reviews/2026-week-50.md`. **Hallazgo cruzado nuevo con el Session
Analyst**: en NETO `GO` es el peor veredicto con significancia propia
(`expRnet=-0.133 CI90net=[-0.186,-0.074] n=4892`), peor que `AVOID`
(`-0.039 CI90net=[-0.101,0.037]`, cruza cero) y `WAIT`
(`-0.065 CI90net=[-0.089,-0.041]`). Ver Cruce con Session Analyst.
**Shadow v5** (`tf_side=[5/SHORT,15/SHORT]`): `5m/RETEST/SHORT` deja de
sobrevivir FDR10 neto esta semana (`expRnet=0.058 CI90net=[0.014,0.1]
n=5277`, CI no cruza cero pero la corrección FDR sí lo descarta) —
tensión a vigilar, `shadow_weekly.shadow_beats_raw` sigue batiendo al
crudo esta semana (W50✓) pese a eso; no se cambia v5 con una lectura.
`aligned-shift-detected-2026-10-26` sigue sin confirmar (48 días).
Autopsia de SL semanal: `stop-en-el-minimo` (656) adelanta a `RR-bajo`
(643) por primera vez en varias semanas, sin cambio de causa dominante
histórica. Detalle completo en `reviews/2026-week-50.md`.

### Nota 2026-11-22 (domingo, REVISIÓN SEMANAL 2026-week-47)
**Misma corrección que `buy-retest.md`: el SL=mecha-del-retest aplicado
desde 2026-09-26 NO certifica uniforme.** Con el filtro correcto
(`since_change.by_tf_kind_side_min_stop`, stop≥0.3 ATR 1m, neto,
IC90 por días) en SHORT: 1m delta_net=**-0.086**
CI90=[-0.112,-0.061] n=9185 (PIERDE); 2m delta_net=**-0.09**
CI90=[-0.123,-0.052] n=4460 (PIERDE); 3m delta_net=**-0.064**
CI90=[-0.107,-0.023] n=2524 (PIERDE); 5m delta_net=**+0.055**
CI90=[0.004,0.106] n=2781 (GANA); 15m delta_net=**-0.016**
CI90=[-0.092,0.046] n=966 (sin evidencia, cruza cero); 29m
delta_net=+0.047 CI90=[-0.05,0.133] n=528 (sin evidencia). Ver
`buy-retest.md` para el detalle completo y
`experiments.json→sl-basis-retest-narrow-2026-11-22` para la propuesta
de acotar el alcance a 5m (ambos lados) y 15m-LONG. Además:
`segment_significance` NETO (no gross) dice que **sólo 15m/SHORT,
29m/SHORT y 5m/SHORT sobreviven FDR10 en SHORT** (1m/2m SHORT son
perdedores netos ciertos, 3m SHORT inconcluso) — la tabla vieja de
este playbook (gross, "los seis TF certifican") queda superada, ver
Veredicto global. `shadow_rules` v4 no ha batido al crudo en 8 semanas
cerradas seguidas (W40-W47): propuesta de v5 basada en NETO
(5m/SHORT + 15m/SHORT, los únicos SHORT que son `survives_fdr10` neto
Y `cross_instrument=universal`) en `reviews/2026-week-47.md`. Sin
cambio en causa dominante de SL ni en Session Analyst (AVOID/WAIT
siguen con ventaja real, confirmado hoy).

### Nota 2026-11-15 (domingo, REVISIÓN SEMANAL 2026-week-46)
**Hallazgo nuevo de la semana: E[R] NETO de costes (añadido ayer a
`analyze.py`) muestra que 1m y 2m SHORT también son perdedores netos
con significancia.** `segment_significance` neto: 1m/SHORT
E[R]neto=-0.099 CI90net=[-0.131,-0.068] n=13598; 2m/SHORT
E[R]neto=-0.072 CI90net=[-0.111,-0.033] n=5921; 3m/SHORT E[R]neto=0.006
CI90net=[-0.05,0.065] n=2292 (cruza cero); 5m/SHORT E[R]neto=0.034
CI90net=[-0.02,0.091] n=3059 (cruza cero); **15m/SHORT E[R]neto=0.118
CI90net=[0.034,0.238] n=815 — único segmento RETEST de TODO el bus
(LONG o SHORT) que sobrevive FDR10% neto Y pasa `cross_instrument=
universal`**; 29m/SHORT E[R]neto=0.132 CI90net=[0.043,0.236] n=454
(sobrevive FDR10% neto pero `cross_instrument=instrument-specific`).
Con ese único segmento (`15/SHORT`) se construyó hoy un candidato de
`shadow_rules` NETO (no activo, `shadow_rules_net_candidate` en
`analyze.py`/`report.json`) que bate al indicador crudo en las 3
semanas más recientes con muestra (W44, W45, W46-en-curso) — espejo
inverso de `SHADOW_RULES_V1` vigente, que lleva esas mismas 3 semanas
SIN batirlo. Ver `reviews/2026-week-46.md`. SL mecha del retest vs
3-capas (`since_change`) SHORT: 1m 0.031 [0.002,0.064] n=8003 (el más
frágil, límite inferior muy cerca de cero); 2m 0.064 [0.02,0.109]
n=3645; 3m 0.126 [0.053,0.202] n=2034; 5m 0.398 [0.208,0.646] n=2233;
**29m (gate, SHORT) 0.146 [0.038,0.274] n=438, confirma de nuevo**;
único sin certificar: 15m SHORT 0.119 [-0.009,0.269] n=768 (al filo,
cruza cero por poco). W46 (casi cerrada) SHORT: 29m PFneto1.12, 15m
PFneto1.08, 5m PFneto1.13, 3m PFneto0.86 (negativo neto), 2m
PFneto0.72 (negativo neto), 1m PFneto0.84 (negativo neto) — mismo
patrón que LONG: 1m/2m/3m pierden neto, 5m/15m/29m ganan. Sin cambio
de reglas de entrada hoy.

### Nota 2026-11-14
Sábado. Dato nuevo (1m +286, 2m +145, 3m +163, 5m +100, 15m +51, 29m +27;
+772 SHORT). `since_change`: 11/12 RETEST siguen certificando; 29m SHORT
tercera lectura (0.146 [0.038,0.274] n=438) → ya cumple "2-3 lecturas";
1m SHORT 0.031 [**0.002**,0.064] n=8003 — el límite inferior sigue
cayendo hacia 0 (0.006→0.002), **al filo, vigilar**; 15m SHORT sigue sin
certificar (0.12 [-0.011,0.268] n=767). **W46: se confirma la debilidad
del lado SHORT** en TF intermedios mientras LONG sigue sano — 2m SHORT
WR45.1% PF**0.89** E[R]-0.056 n=501 (único segmento RETEST negativo de
la semana), 5m PF1.02, 3m PF1.09, 1m PF1.06 (vs LONG 1.23/1.35/1.29/1.21).
No dispara decaimiento formal (WR no cae >15 pts), pero 2m SHORT lleva
2 de 3 semanas con PF<1 (W44 0.96, W46 0.89). Candidato a revisar en la
revisión semanal de mañana; sin cambio de reglas hoy.

### Nota 2026-11-13
Dato nuevo moderado (1m 13696→13931 +235, 2m 5884→5985 +101, 3m
2062→2218 +156, 5m 3007→3072 +65, 15m 769→792 +23, 29m 440→455 +15;
+595 SHORT). `since_change`: 11/12 RETEST siguen certificando; 29m SHORT
segunda lectura (0.149 [0.034,0.276] n=420, ayer [0.019,0.265]); 3m
SHORT 0.131 [0.057,0.211] n=1917 se afianza; 1m SHORT 0.037
[**0.006**,0.068] n=7789 — límite inferior sigue estrechándose, vigilar;
15m SHORT sigue sin certificar (0.12 [-0.015,0.28] n=718). **Atención
W46 (en curso)**: el lado SHORT rinde claramente peor que el LONG en
TF intermedios — 2m PF1.05, 3m PF1.04, 5m PF1.08 (vs LONG 1.33/1.39/1.49).
No es decaimiento formal (semana sin cerrar, sin alerta del script) pero
si W46 cierra así, 3m/5m SHORT serían candidatos a alerta de decaimiento.
Sin cambio de reglas.

### Nota 2026-11-12
Dato nuevo chico en SHORT (1m 13562→13696 +134, 2m 5833→5884 +51, 3m
1921→2062 +141, 5m 2925→3007 +82, 15m 709→769 +60, 29m 388→440 +52; +520).
Seis TF SHORT siguen `survives_fdr10=true`. **Hallazgo del día:
`29m/RETEST/SHORT` certifica por PRIMERA VEZ en
`sl_origin_vs_layer.since_change`**: delta=+0.134 CI90=[**0.019**,0.265] n=407
(ayer [-0.003,0.274] n=361). Con esto 11/12 segmentos RETEST certifican; sólo
falta `15m/RETEST/SHORT` (0.114 [-0.023,0.277] n=697, empeoró su límite
inferior frente a ayer -0.013). Primera lectura: tratar como a confirmar 2-3
lecturas más. 3m SHORT confirma su segunda lectura (0.11 [0.034,0.19]
n=1786). `retestBar2` (1m SHORT, bus) 0.064 vs 0.029, delta 0.035
CI90=[0.007,0.062] n=10755 — sigue positivo pero el límite inferior se va
estrechando lectura a lectura (0.012→0.008→0.007), vigilar. **Asimetría W46
(en curso)**: mientras LONG está fuerte en todos los TF, SHORT se debilita en
los TF altos — 3m PF1.01, 5m PF1.00, 15m PF1.15, 29m PF1.26 (WR 47-49%); sólo
1m (PF1.34) y 2m (PF1.08) aguantan. No es caída >15 pts de WR (no dispara
decay), pero si W46 cierra así, revisar el domingo si es régimen alcista de la
semana (coherente con SA) o deterioro real del lado corto. **SL post-mortem
W46 RETEST/SHORT** (n_losses=857): `stop-en-el-minimo` 47%, `contra-estructura`
41%, `RR-bajo` 41%, `contra-sesgo` 30% — `contra-sesgo` más alto que en LONG
(13%), consistente con la semana alcista. Sin cambio de reglas.

### Nota 2026-11-11
Dato nuevo moderado (1m 13358→13560 +202, 2m 5733→5832 +99, 3m
1708→1916 +208, 5m 2825→2922 +97, 15m 651→708 +57, 29m 354→386 +32;
+695 en total). Huérfanos estable en 63 (sano). Los seis TF SHORT
siguen `survives_fdr10=true` sin excepción. **Hallazgo del día:
`3m/RETEST/SHORT` certifica por primera vez en
`sl_origin_vs_layer.since_change`** — delta=**+0.086**
CI90=[**0.012**,0.174] n=1670 (ayer [-0.012,0.167] n=1490, al filo
negativo) — con esto 10/12 segmentos RETEST del bus certifican ya de
forma limpia (antes 9/12; el otro hallazgo de hoy es
`29m/RETEST/LONG`, ver `buy-retest.md`). El límite inferior (0.012) es
todavía ajustado — mismo patrón de "cruce justo en el filo" que ya se
revirtió una vez en `1m/RETEST/LONG` el 2026-10-20, así que se trata
como **hallazgo a confirmar 1-2 lecturas más, no como certificación
definitiva**. `15m` y `29m` SHORT siguen sin certificar pero ambos
mejoran su límite inferior frente a ayer (15m CI90=[**-0.013**,0.311]
n=647, antes [-0.008,0.354] n=596 — leve retroceso en el límite
inferior pero sigue sin cruzar claramente, dentro de ruido; 29m
CI90=[**-0.003**,0.274] n=361, antes [-0.052,0.236] n=329 — el más
cerca de certificar ahora). **Gate**: comparte con `buy-retest.md` —
`29m/RETEST/LONG` (el segmento objetivo) tiene hoy su 2ª lectura
consecutiva confirmando (ver `buy-retest.md`); `29m/RETEST/SHORT`
(n=386, E[R]=0.194, PF=1.43) sigue cumpliendo el chequeo agregado por
su cuenta pero no es el segmento objetivo del gate. **SL post-mortem**:
sin causa nueva, `chop` en W46 (15.5%, n_losses=1332 agregado
LONG+SHORT) en línea con la media histórica. **Session Analyst**: `GO`
en SHORT sigue sin ventaja y con lectura negativa (E[R]=**-0.043**
CI90=[-0.096,0.006] n=1257, sin cambio); `AVOID` (n=1650 E[R]=0.113
CI90=[0.055,0.168]) y `WAIT` (n=12830 E[R]=0.065 CI90=[0.048,0.083])
siguen certificando positivo. Resto sin cambio de fondo frente a ayer.

### Nota 2026-11-10
Dato nuevo moderado (1m 13142→13358 +216, 2m 5642→5733 +91, 3m
1601→1708 +107, 5m 2774→2825 +51, 15m 589→651 +62, 29m 329→354 +25;
+552 en total). Huérfanos estable en 63. Los seis TF SHORT siguen
`survives_fdr10=true` sin excepción, sin cambio de fondo. `since_change`
sin reversión en los 3 TF SHORT clásicos (1m delta=0.038
CI90=[0.005,0.073] n=7333; 2m delta=0.075 CI90=[0.03,0.123] n=3300;
5m delta=0.389 CI90=[0.18,0.649] n=1894); **3m/15m/29m SHORT siguen
sin certificar pero los tres se acercan a cero por el lado positivo
desde abajo** (3m CI90=[-0.012,0.167] n=1490, antes [-0.013,0.178];
15m CI90=[**-0.008**,0.354] n=596, antes [-0.025,0.37], el más cerca
de certificar; 29m CI90=[-0.052,0.236] n=329, antes [-0.104,0.207]) —
mismo patrón de recuperación lenta visto en `buy-retest.md`, no se
promueve ninguno todavía, vigilar. **Gate**: comparte con
`buy-retest.md` — hoy `29m/RETEST/LONG` (el objetivo del gate)
certificó por primera vez en `sl_origin_vs_layer.since_change` (ver
`buy-retest.md` Nota de hoy); `29m/RETEST/SHORT` (n=340, E[R]=0.212,
PF=1.48) sigue cumpliendo el chequeo agregado por su cuenta pero no es
el segmento objetivo. **SL post-mortem**: la alerta de ayer sobre
`chop` en W46 (36%, n_losses=50) se disolvió con más muestra — hoy
14.8% con n_losses=738, confirma ruido de muestra chica, no causa
nueva. **Session Analyst**: `GO` en SHORT sigue sin ventaja y con
lectura que se inclina a negativa (E[R]=**-0.043**
CI90=[-0.096,0.006], n=1257, sin señales GO SHORT nuevas hoy — mismo
número que ayer); `AVOID` y `WAIT` siguen certificando positivo. Resto
sin cambio de fondo frente a ayer.

### Nota 2026-11-09
Dato nuevo moderado (1m 13100→13142, 2m 5620→5642, 3m 1580→1601, 5m
2697→2774, 15m 554→589, 29m 320→329; +209 en total). Huérfanos
estable en 63. **`sl_origin_vs_layer.since_change`** sin reversión:
los 3 TF SHORT clásicos confirmados ayer siguen confirmando (1m
delta=0.045 CI90=[0.013,0.079] n=7144; 2m delta=0.077
CI90=[0.028,0.124] n=3219; 5m delta=0.394 CI90=[0.18,0.668] n=1845);
3m/15m/29m SHORT siguen sin certificar (CI90 cruza cero en los tres),
misma asimetría LONG/SHORT que viene documentándose, no es nueva.
**Gate**: comparte con `buy-retest.md` — `29m/RETEST/LONG` sigue
siendo el segmento objetivo del gate (E[R] histórico más alto); `W45`
cerró con `ok=true`, primera semana cerrada que cumple el estándar,
faltan 2 más para `weeklyStable3`. `29m/RETEST/SHORT` sigue cumpliendo
el chequeo agregado por su cuenta (n=329, E[R]=0.203) pero no es el
`best` del gate hoy. **Modo sombra**: mismo alerta que `buy-retest.md`
— 3 semanas cerradas (W43-W45) sin batir al crudo, explicado por la
exclusión de 15m/29m en `shadow_rules` v4, no por degradación real; se
revisa el domingo 2026-11-15 si alguno de los dos TF ya califica para
v5. **SL post-mortem**: `chop` subió a 36% en la semana parcial W46
(n_losses=50, muestra muy chica, se vigila sin declarar causa
dominante nueva). `15m/RETEST/SHORT` sigue siendo `instrument-specific`
en `cross_instrument` (spread 0.52, todos los símbolos con E[R]
positivo salvo ETHUSDT ligeramente negativo [-0.042, n=120]) — no se
generaliza como regla universal. Resto sin cambio frente a ayer (Session Analyst AVOID/WAIT
por encima de GO en SHORT también).

### Nota 2026-11-08 (domingo, REVISIÓN SEMANAL 2026-week-45)
Dato nuevo chico en los seis TF SHORT (1m 12989→13100 +111, 2m
5572→5620 +48, 3m 1545→1580 +35, 5m 2622→2697 +75, 15m 537→554 +17,
29m 296→320 +24). Huérfanos estable en 62. Revisión semanal completa
en `reviews/2026-week-45.md`. **Hallazgo 1 (comparte con
`buy-retest.md`): `sl_origin_vs_layer.since_change` confirma hoy los 3
TF SHORT clásicos sin reversión (1m delta=0.046 CI90=[0.013,0.08]
n=7104; 2m delta=0.078 CI90=[0.028,0.124] n=3198; 5m delta=**0.407**
CI90=[0.184,0.711] n=1784, el efecto más grande del bus) — 3m/15m/29m
SHORT siguen sin certificar `since_change` (CI90 cruza cero en los
tres: 3m 0.079 [-0.013,0.178] n=1370; 15m 0.161 [-0.025,0.37] n=505;
29m 0.037 [-0.104,0.207] n=296), a diferencia del lado LONG donde 3m y
15m sí certifican (ver `buy-retest.md`) — asimetría de lado que se
mantiene, se trata como evidencia todavía insuficiente en SHORT, no
como reversión. Se formaliza el estado del experimento
`sl-retest-wick-2026-09-03` (8/12 segmentos RETEST confirmados en la
práctica, `verdict` mecánico permanece `flat` por mismatch de método
ya documentado — ver `experiments.json` y `buy-retest.md`). **Hallazgo
2 (corrige una regla, comparte mejora de método): se agregó
`by_kind_side_ci90` a `session_analyst_cross()` en `analyze.py` —
en `RETEST/SHORT` el orden `AVOID > WAIT > GO` que este playbook venía
documentando sin CI90 propio desde hace más de una semana ahora
certifica con intervalo real: `AVOID` E[R]=**0.098**
CI90=[0.042,0.155] n=1513 (certifica); `WAIT` E[R]=0.064
CI90=[0.046,0.083] n=12131 (certifica); `GO` E[R]=**-0.043**
CI90=[-0.096,0.006] n=1257 (NO certifica, se inclina a negativo,
p_mean_le_0=0.927)** — confirma con un CI90 propio lo que las lecturas
congeladas previas ya venían sugiriendo. `gate.segment` pasa de
`29m/RETEST/SHORT` (vigente desde el 10-30) a **`29m/RETEST/LONG`**
hoy — el `best` del gate elige el E[R] histórico más alto entre los
candidatos que pasan el chequeo agregado, y hoy LONG (E[R]=0.321)
supera a SHORT (E[R]=0.208); `29m/RETEST/SHORT` sigue cumpliendo el
chequeo agregado por su cuenta (n=320, WR53.1%, E[R]=0.208, PF=1.47,
`survives_fdr10=true`), sólo deja de ser el "mejor" del día. `decay_
weekly_by_segment` de W45 (hoy, sin cerrar) es la mejor semana vista en
los seis TF SHORT (ver Decaimiento). Modo sombra: `shadow_rules` v4
se mantiene, `15m/RETEST/SHORT` certifica FDR hoy (CI90=[0.066,0.303]
n=537) pero su `cross_instrument.verdict` es `instrument-specific`
(spread 0.529) — no cumple el estándar de inclusión todavía, igual que
`29m` (ambos lados, spread 0.712/0.641).

### Nota 2026-11-07
Sábado, dato nuevo chico en los seis TF SHORT (1m 12758→13089 +331,
2m 5510→5618 +108, 3m 1418→1576 +158, 5m 2540→2611 +71, 15m 491→530
+39, 29m 288→308 +20). Huérfanos 62→62 (sin cambio, sano).
`29m/RETEST/SHORT` sigue certificando FDR (`segment_significance`
CI90=[0.074,0.343] `survives_fdr10=true`, n=297, E[R]=0.208, PF=1.47;
ayer n=283, E[R]=0.214) — prácticamente plano, sigue por debajo de
LONG (0.307 vs 0.208), así que el gate del bus sigue apuntando a
`29m/RETEST/LONG` (ver `buy-retest.md`). `sl_origin_vs_layer.since_change`:
`29m/RETEST/SHORT` casi sin cambio (delta 0.044→0.047,
CI90=[-0.093,0.213] n=288, ayer n=274) sigue sin certificar ni
revertir; `3m/RETEST/SHORT` también casi sin cambio (delta 0.082→0.079,
CI90=[-0.013,0.178] n=1370, ayer n=1251) — sigue al filo, el límite
inferior todavía no cruza a positivo. A nivel de bus el hallazgo más
fuerte sigue siendo `sl_origin_vs_layer.by_basis.retestBar2` (mecha
vela retest + anterior, 1m SHORT): E[R] 0.067 vs 0.024 del SL de 3
capas, delta 0.043 CI90=[0.014,0.07] n=10241 (ayer n=9972, delta
0.042) — una confirmación más, candidato de la revisión semanal junto
con `retestBar` (ver `experiments.json`, experimento
`sl-retest-wick-2026-09-03`). Resto sin cambios de fondo (Session
Analyst, scoreboard de predicciones, modo sombra: 3 semanas cerradas
sin batir al crudo) — ver `buy-retest.md` para el detalle compartido,
incluida la nota operativa sobre la resincronización de `main` con
`origin/main` tras otra reescritura de historial remota.

### Nota 2026-11-06
Viernes, dato nuevo chico en los seis TF SHORT (1m 12472→12758 +286,
2m 5405→5510 +105, 3m 1286→1418 +132, 5m 2486→2540 +54, 15m 464→491
+27, 29m 267→288 +21). Huérfanos 62→62 (sin cambio, sano).
`29m/RETEST/SHORT` sigue certificando FDR (`segment_significance`
CI90=[0.076,0.361] `survives_fdr10=true`, n=283, E[R]=0.214, PF=1.48)
y sigue por debajo de LONG (0.342 vs 0.214), así que el gate del bus
sigue apuntando a `29m/RETEST/LONG` (ver `buy-retest.md`).
`sl_origin_vs_layer.since_change`: `29m/RETEST/SHORT` se mueve más al
filo (delta 0.098→0.044, CI90=[-0.108,0.218] n=274, ayer n=257) — sigue
sin revertir por debajo de cero, dentro del ruido esperado para su
tamaño de muestra; `3m/RETEST/SHORT` en cambio se acerca a certificar
(delta 0.017→0.082, CI90=[-0.017,0.189] n=1251, ayer n=1141) — el
límite inferior ya casi no cruza cero, vigilar. A nivel de bus el
hallazgo más fuerte sigue siendo `sl_origin_vs_layer.by_basis.retestBar2`
(mecha vela retest + anterior, 1m SHORT): E[R] 0.065 vs 0.023 del SL de
3 capas, delta **0.042** CI90=[0.015,0.07] n=9972 (ayer n=9714, delta
0.041 → prácticamente igual, una confirmación más) — candidato de la revisión semanal
junto con `retestBar` (ver `experiments.json`, experimento
`sl-retest-wick-2026-09-03`). **Nota importante hoy**: en `since_change`,
`1m/RETEST/LONG` (el hermano de este TF, no este segmento) **mantiene**
por segundo día la certificación tras el cruce del jueves — ver el
detalle completo en `buy-retest.md`, sigue siendo el hallazgo más
accionable del día para todo el bus RETEST. Resto sin cambios de fondo
(Session Analyst, scoreboard de predicciones, modo sombra: 3 semanas
cerradas sin batir al crudo) — ver `buy-retest.md` para el detalle
compartido.

### Nota 2026-11-05
Jueves, dato nuevo chico en los seis TF SHORT (1m 12292→12472 +180,
2m 5341→5405 +64, 3m 1140→1286 +146, 5m 2429→2486 +57, 15m 431→464
+33, 29m 241→267 +26). `29m/RETEST/SHORT` sigue certificando FDR
(`segment_significance` CI90=[0.035,0.303] `survives_fdr10=true`,
n=265, E[R]=0.165, PF=1.37) pero sigue por debajo de LONG (0.28 vs
0.165), así que el gate del bus sigue apuntando a `29m/RETEST/LONG`
(ver `buy-retest.md`). `sl_origin_vs_layer.since_change` en 29m SHORT
se mueve ligeramente a la baja (delta 0.11→0.098, CI90=[-0.047,0.275]
n=257, ayer n=235) y 3m SHORT igual (delta 0.046→0.017,
CI90=[-0.066,0.1] n=1141, ayer n=1006) — ambos siguen al filo cruzando
cero, dentro del ruido esperado para su tamaño de muestra, sin revertir
ni certificar. A nivel de bus el hallazgo más fuerte sigue siendo
`sl_origin_vs_layer.by_basis.retestBar2` (mecha vela retest + anterior,
1m SHORT): E[R] 0.062 vs 0.021 del SL de 3 capas, delta **0.041**
CI90=[0.014,0.068] n=9714 (ayer n=9561, delta 0.04) — estable, candidato
de la revisión semanal junto con `retestBar` (ver `experiments.json`,
experimento `sl-retest-wick-2026-09-03`). **Nota importante hoy**: en
`since_change`, `1m/RETEST/LONG` (el hermano de este TF, no este
segmento) volvió a cruzar a positivo tras estar al filo — ver el detalle
completo en `buy-retest.md`, es el hallazgo más accionable del día para
todo el bus RETEST. Huérfanos 61→62 (+1, ruido normal). Resto sin
cambios de fondo (Session Analyst, scoreboard de predicciones) — ver
`buy-retest.md` para el detalle compartido.

### Nota 2026-11-04
Miércoles, dato nuevo chico en los seis TF SHORT (1m 11755→12292 +537,
2m 5107→5341 +234, 3m 934→1140 +206, 5m 2284→2429 +145, 15m 367→431
+64, 29m 199→241 +42). `29m/RETEST/SHORT` **mantiene** la certificación
FDR de ayer (`segment_significance` CI90=[0.034,0.313]
`survives_fdr10=true`, n=240, E[R]=0.17, PF=1.38); igual que en
`buy-retest.md`, LONG sigue siendo el "mejor" del par (E[R] 0.227 >
0.17) así que el gate del bus sigue apuntando a LONG, no a este
segmento. `sl_origin_vs_layer.since_change`
en 29m SHORT se mantiene al filo (delta=0.11 CI90=[-0.042,0.296]
n=235, ayer n=193 CI90=[-0.027,0.375]) — mismo estado, muestra todavía
chica para un TF de ~1 semana de vida; 3m/RETEST/SHORT también sigue
al filo (delta=0.046 CI90=[-0.042,0.13] n=1006, ayer n=814
CI90=[-0.033,0.167]) — ninguno de los dos revierte ni certifica, se
sigue vigilando sin tocar nada. A nivel de bus el hallazgo más fuerte
de la corrida sigue siendo `sl_origin_vs_layer.by_basis.retestBar2`
(mecha vela retest + anterior, 1m SHORT): E[R] 0.059 vs 0.02 del SL de
3 capas, delta **0.04** CI90=[0.012,0.067] n=9561 (ayer n=8758, delta
0.041 — prácticamente igual) — sigue certificando limpio, candidato de
la revisión semanal junto con `retestBar` (ver `buy-retest.md` y
`experiments.json`, experimento `sl-retest-wick-2026-09-03`). Huérfanos
subieron a 61 (+4 desde ayer) — dentro de ruido normal, se vigila si
sigue la tendencia al alza. Resto del bus sin cambios de fondo frente
a ayer (Session Analyst: `GO` peor E[R]=-0.016 cruza cero, `AVOID`
0.078 CI90=[0.035,0.118], `WAIT` 0.051 CI90=[0.039,0.063] — mismo
orden, sin acción; scoreboard de predicciones sigue 0% de acierto de
dirección n=6) — ver `buy-retest.md` para el detalle completo.

### Nota 2026-11-03
Martes, dato nuevo chico en los seis TF SHORT (1m 11371→11755 +384,
2m 4940→5107 +167, 3m 771→934 +163, 5m 2195→2284 +89, 15m 305→367 +62,
29m 178→199 +21). **`29m/RETEST/SHORT` recupera hoy la certificación
FDR** que había perdido ayer — `segment_significance` pasa de
CI90=[-0.021,0.254] (no certificaba) a CI90=[0.023,0.302]
`survives_fdr10=true` (n=198, E[R]=0.163, PF=1.37); `29m/RETEST/LONG`
también recupera FDR hoy (CI90=[0.077,0.443] n=155, ver
`buy-retest.md`) — ambos lados vuelven a certificar el mismo día que
ambos la habían perdido, lo que confirma el diagnóstico de ayer: con
~1 semana de vida, 20-30 pares bastan para voltear el signo en
cualquier dirección, todavía no es régimen estable. En el chequeo
numérico agregado del gate, `29m/RETEST/LONG` sigue siendo el "mejor"
(E[R] 0.254 > 0.163 de SHORT) así que el gate del bus sigue apuntando
a LONG, no a este segmento — ninguno de los dos cumple el gate
completo (`weeklyStable3`=false, W44 se quedó a 0.01 de PF 1.3;
`slCauseMitigated`=false). `sl_origin_vs_layer.since_change` en 29m
SHORT se enfría un poco hoy: delta=0.149 CI90=[-0.027,0.375] n=193,
cruza a "al filo" (no certifica), viniendo de certificar ayer — la
fragilidad sigue siendo de significancia direccional/muestra chica, no
del experimento de SL en sí (3m/RETEST/SHORT también queda al filo,
delta=0.064 CI90=[-0.033,0.167] n=814). Resto del bus sin cambios de
fondo frente a ayer — ver `buy-retest.md` para el estado completo de
`sl_basis_retest` (hoy 1m/RETEST/LONG es el que pierde certificación) y
las alertas de Session Analyst/método.

### Nota 2026-11-02
Lunes, dato nuevo chico en los seis TF SHORT (1m 11364→11371 +7, 2m
4935→4940 +5, 3m 746→771 +25, 5m 2156→2195 +39, 15m 288→305 +17, 29m
169→178 +9). **Hallazgo del día: `29m/RETEST/SHORT` PERDIÓ hoy la
certificación FDR que tenía ayer** — `segment_significance` pasa de
CI90=[0.03,0.316] (certificaba) a CI90=[-0.021,0.254] (vuelve a cruzar
cero, `survives_fdr10=false`) con sólo +9 pares nuevos; el E[R] del
segmento también bajó (0.169→0.116, PF 1.39→1.26). Es justo la
advertencia que se dejó ayer ("muestra demasiado chica para leerlo
como régimen") cumpliéndose: con un TF que lleva pocos días de vida,
9 operaciones bastan para voltear el signo de la significancia. `29m
/RETEST/LONG` tampoco certifica (CI90=[-0.019,0.344]), así que **hoy
ningún lado de 29m certifica FDR** — la asimetría de lado que se vio
el 31-oct ya no es una asimetría, es ruido de ambos lados. Pese a
eso, en el chequeo numérico agregado (n/PF/WR, no FDR) `29m/RETEST/
LONG` (n=122, WR 55.7%, PF 1.35) ahora supera a `29m/RETEST/SHORT`
(n=178, WR 54.5%, PF 1.26) — por eso el gate del bus (`report.json.gate`)
apunta hoy a LONG en vez de SHORT como near-miss; ninguno de los dos
cumple el gate completo (faltan 3 semanas cerradas estables y mitigar
la causa de SL dominante). `sl_origin_vs_layer` en 29m SHORT sigue
fuerte y sin cruzar cero (delta 0.234 CI90=[0.052,0.486], n=172) —
la fragilidad es de significancia direccional (E[R] agregado), no del
experimento de SL. Resto del bus sin cambios de fondo respecto a
ayer; ver `buy-retest.md` para el estado del candidato `sl_basis_retest`
y las alertas de causa de SL (ruido de muestra en W45, n=26 pérdidas).

### Nota 2026-11-01
Domingo, corrida muy temprana (01:15 UTC, cierra W44). Dato nuevo
chico en los seis TF SHORT (1m 11350→11364 +14, 2m 4931→4935 +4, 3m
742→746 +4, 5m 2106→2156 +50, 15m 263→288 +25, 29m 161→169 +8).
**Decisión principal de hoy (domingo): la racha de 4 semanas perdiendo
contra el crudo (W41-W44) era un artefacto de alcance, no una
reversión real, y se corrigió en esta misma corrida.** `shadow_rules`
v3 (de ayer) fijaba `tf_side` a los 6 segmentos clásicos (1/2/5m); eso
era el 100% del universo RETEST hasta que 3m/15m/29m sumaron muestra
real (~10-29), momento desde el cual `raw_indicator` los cuenta y
`shadow` no — la brecha era por construcción, no por degradación de
la regla. Hoy 3m/RETEST certifica FDR en ambos lados (LONG
CI90=[0.008,0.141] n=764; SHORT CI90=[0.04,0.177] n=738, ambos
`verdict=universal` en cross_instrument) con el mismo estándar que
promovió 2m/5m en 2026-09-27 — se sube `shadow_rules` a **v4**
(agrega 3m LONG/SHORT). Resultado: W44 cierra shadow_n=9255 (subió de
7737) shadow E[R]=**0.023** vs raw E[R]=0.027 n=10088 — brecha de
-0.004, mucho más chica que la de -0.017 antes del cambio, pero sigue
sin batir a raw. **`29m/RETEST/SHORT` queda deliberadamente FUERA de
v4** aunque certifica FDR (CI90=[0.023,0.314] n=168): en
`cross_instrument` sale `instrument-specific` (spread 0.916, ver
Consistencia entre instrumentos), sin una sola semana ISO cerrada de
historial — no cumple el mismo estándar que sí cumplió 3m. 15m tampoco
(no certifica FDR en ningún lado). Detalle completo en
`reviews/2026-week-44.md`. **`29m/RETEST/SHORT` sigue siendo el near-miss del gate** (n=169,
WR56.8%, E[R]=0.169, PF=1.39, cumple el chequeo numérico agregado
completo) pero sin `weeklyStable3` (el TF no existía en W41-W43) ni
`slCauseMitigated` — sin cambio respecto a ayer, sigue sin ser señal
real de subir de peldaño. `sl_basis_retest` since_change: 1m
(delta=0.043 CI90=[0.008,0.077] n=5607) y 2m (delta=0.052
CI90=[0.005,0.1] n=2582) quedan clavados en el mismo n que ayer, sin
lectura independiente nueva; **5m SÍ tiene lectura nueva y se
fortalece** (delta 0.107→**0.172** CI90=[0.062,0.3], n=1262→1304);
3m sigue "al filo" sin cambio (delta=0.102 CI90=[-0.002,0.213] n=653,
límite inferior sigue casi en cero); 29m delta=0.237
CI90=[0.045,0.494] n=163, certifica con margen. Cruce con Session
Analyst (con mucho más dato por sincronización de `session-analyst-bus`,
igual que en `buy-retest.md`): `AVOID` n=920 E[R]=**0.093**, `GO`
n=1265 E[R]=**-0.032**, `WAIT` n=10750 E[R]=**0.058** — mismo orden
que ayer (`AVOID`>`WAIT`>>`GO`, `GO` negativo), consistente con el
hallazgo de bus de hoy de que `GO` es el único veredicto que no se
distingue de cero o negativo (ver revisión semanal). Autopsia de SL
sin cambio de causa dominante propia de SHORT. Huérfanos estable en
54, pendientes en 9.

### Nota 2026-10-31
Sábado, corrida diaria normal, dato nuevo en los seis TF SHORT (1m
n=10915→11350 +435, 2m n=4760→4931 +171, 3m n=627→742 +115, 5m
n=2005→2106 +101, 15m n=234→263 +29, 29m n=149→161 +12). **Hallazgo
principal del día, compartido a nivel de alerta de bus: el gate de
ejecución señala por primera vez un near-miss en `29m/RETEST/SHORT`**
(n=161, WR57.1%, E[R]=0.175, PF=1.41, `survives_fdr10=true`
CI90=[0.03,0.316]) — cumple el chequeo numérico agregado completo
(n≥100, E[R]>0, PF≥1.3, WR≥50) pero el gate real exige además
`weeklyStable3` y `slCauseMitigated`, y ninguno de los dos se cumple:
`weeklyDetail` da `null`/`ok=false` para W41, W42 y W43 porque este TF
literalmente no existía entonces (aparece hace ~2 semanas, todo su `n`
vive dentro de W44 todavía en curso — ver Decaimiento). Es un near-miss
del chequeo agregado puro, no un indicio real de estar cerca de subir
de peldaño; hace falta historial semanal que hoy no existe. Importante
no sobre-reaccionar: este mismo TF en `managed_vs_naive` es el peor del
bus hoy (delta=**-0.303**, naive 0.175 vs managed -0.128, n=161) —
la escalera de gestión destruye el edge en este segmento con la
muestra actual, así que si algún día se arma un ticket aquí debe ser
con ejecución simple, no con la escalera. **Segundo hallazgo: se rompe
la racha de Session Analyst=AVOID sin dato nuevo** — tras más de una
semana congelado en n=873, `AVOID` específico de `RETEST/SHORT` crece a
n=1253 (+380) y el orden `AVOID > WAIT > GO` no sólo se mantiene sino
que se refuerza con la muestra nueva (AVOID E[R]=**0.085**, WAIT
E[R]=0.047, GO E[R]=0.022) — sigue sin generalizar la hipótesis de
`agent-instructions.md` (que sí aplica en LONG, ver `buy-retest.md`),
y ahora con una confirmación real, no sólo con dato congelado. **SL de
3 capas vs mecha del retest**: 3m/RETEST/SHORT sigue sin certificar
pero se acerca (delta=0.102 CI90=[-0.002,0.213] n=653, antes
delta=0.066 CI90=[-0.095,0.233] n=378 — el límite inferior casi toca
cero, vigilar si cruza con más muestra); 1m/2m/5m SHORT siguen
certificando limpio y estables (1m delta=0.043 CI90=[0.008,0.077]
n=5607; 2m delta=0.052 CI90=[0.005,0.1] n=2582; 5m delta=0.107
CI90=[0.023,0.202] n=1262). `walk_forward` OOS (compartido con LONG)
se mantiene en **0.039** (testN=14792, testWeeks W43/W44,
`model_oos_brier`=0.2371), en línea con el E[R] global del bus
(0.039 CI90=[0.031,0.049] n=47765) — sin señal de degradación.
**Modo sombra**: W44 (todavía EN CURSO, cierra mañana domingo) crece a
shadow_n=7227 raw_n=9903, shadow E[R]=0.006 vs raw E[R]=0.026,
`shadow_beats_raw=false` — si cierra así mañana sería la CUARTA semana
CERRADA consecutiva perdiendo contra el crudo (W41/W42/W43 ya
cerradas en falso), pero hoy sábado la semana sigue abierta, no se
puede dar aún como confirmada; se decide formalmente en la revisión
semanal de mañana. Autopsia de SL sin cambio de causa dominante propia
de SHORT (`RR-bajo` sigue primero, `stop-en-el-minimo` adelanta por un
pelo a `contra-estructura` en el acumulado histórico, dentro del ruido
ya documentado). El salto de `contra-sesgo` a 25.4% de las pérdidas de
la semana (alerta de bus) sigue siendo el mismo cambio de dato del
`aligned` field desde 2026-10-26 ya diagnosticado, no una causa nueva
— y en este lado SHORT el grupo `aligned=0` sigue rindiendo claramente
mejor (E[R]=0.096 n=1513 vs `aligned=1` E[R]=0.038 n=18040), más
limpio que en LONG. Nota de método: el propio scoreboard de
predicciones del agente da sólo 16.7% de acierto de dirección
(MAE=0.267, n=6) — motivo para seguir marcando todo lo de arriba como
observación, no como propuesta firme, hasta la revisión semanal.
Huérfanos estable en 54, pendientes en 47. Dos notas de continuidad se
añadieron hoy a `experiments.json` (sl_basis_retest y el cambio de
`aligned` del 26-oct) con las cifras de esta corrida.

### Nota 2026-10-30
Viernes, dato nuevo en los seis TF SHORT (1m n=10558→10915, 2m
n=4589→4760, 3m n=412→627, 5m n=1900→2005, 15m n=0→234 nuevo en este
corte, **29m aparece con n=149**). Ver `buy-retest.md` para el hallazgo
compartido del día (el salto de `aligned=0`/"contra-sesgo" desde el
26-oct en todos los símbolos, confirmado como real y además favorable
en E[R], no una causa a mitigar). **Hallazgo propio de hoy: el gate de
ejecución apunta por primera vez a un segmento SHORT** —
`29m/RETEST/SHORT` (n=149, WR58.4%, E[R]=0.182, PF1.44) desplaza a
`3m/RETEST/LONG` como `best` del chequeo agregado, pero
`fullyReady=false` (sin historial semanal, TF de 3 días de vida) — es
un near-miss, no un ascenso. `3m/RETEST/SHORT` sigue sano y estable
(n=627, WR54.1%, E[R]=0.117, PF1.26) pero con menor E[R] que el nuevo
29m, por eso deja de ser el que más se acerca. **Hallazgo 2 (modo
sombra): racha de 4 semanas CERRADAS seguidas sin batir al indicador
crudo** (`shadow_beats_raw=false` en W41, W42, W43 y ahora también
W44), que el agente detecta automáticamente desde la corrida de ayer.
Explicación con el dato de hoy: `shadowRules` (v2, 2026-09-27) ya cubre
los 6 segmentos RETEST de 1m/2m/5m LONG+SHORT casi completos — sólo
excluye señales con veredicto Session Analyst=AVOID y los TF nuevos
(3m/15m/29m aún no están en la regla). Como la regla ya no filtra casi
nada del universo RETEST clásico, el margen contra "crudo" se redujo a
ruido de semana a semana; no es que la sombra haya empeorado, es que
dejó de ser selectiva. No se propone ampliar ni recortar `shadowRules`
hoy (eso es para la revisión semanal del domingo, con `segment_significance`
de los TF nuevos todavía sin 3+ semanas de historia). Autopsia de SL sin
cambio de causa dominante propia de SHORT (`RR-bajo` sigue primero).
Huérfanos estable en 54. Mismo incidente de "forced update" en `git
pull` que en `buy-retest.md`, resuelto igual (reset a `origin/main`, sin
pérdida de datos).

### Nota 2026-10-29
Jueves, corrida diaria normal, dato nuevo real en los cuatro TF SHORT
(1m n=9429→10558, 2m n=4105→4589, 5m n=1567→1900; **3m aparece con
muestra relevante por primera vez en este playbook, n=412**). Ver
`buy-retest.md` para el detalle completo de dos hallazgos compartidos
a nivel de bus: (1) **el gate de ejecución cambia de segmento**, de
`5m/RETEST/LONG` a `3m/RETEST/LONG` (5m LONG cae a PF=1.22, bajo el
umbral) — sigue sin apuntar nunca a un segmento SHORT, no cambia nada
aquí directamente; (2) **bug de pipeline en `sl_origin_vs_layer`**:
BTCUSDT/ETHUSDT (símbolos nuevos, no documentados en
`agent-instructions.md`) entran con `slOrigTk=1` mal calculado — en
este playbook el efecto es menor que en 5m LONG (los números SHORT de
abajo parecen sanos, sin blow-up visible), pero conviene vigilar si
aparece. Específico de SHORT: **3m/RETEST/SHORT (n=412, WR56.1%,
E[R]=0.169, PF=1.4, `survives_fdr10=true`) entra al Veredicto global**
con buen numero, pero el SL-mecha-de-retest (`sl_origin_vs_layer`) NO
certifica todavía en 3m SHORT (delta=0.066 CI90=[-0.095,0.233], cruza
cero, n=378) — a diferencia de 3m LONG que sí certifica; no generalizar
el cambio de SL a 3m SHORT todavía. `managed_vs_naive`: 3m SHORT se
suma a la lista de segmentos donde la escalera resta (delta=-0.06,
n=408) — ya son tres (3m LONG, 5m LONG, 3m SHORT), 5m SHORT sigue
positivo (delta=+0.015). Cruce con Session Analyst: **sin pares SA
nuevos en este segmento por SÉPTIMO día seguido** (AVOID n=873
E[R]=0.068, GO n=1586 E[R]=0.037, WAIT n=6494 E[R]=0.054 — GO y WAIT
crecieron de muestra en el agregado del bus, pero el corte específico
RETEST/SHORT con verdict SA sigue sin par nuevo); el orden
`AVOID > WAIT > GO` se mantiene, sigue siendo el hallazgo que NO
generaliza la hipótesis de `agent-instructions.md` (que sí se confirma
en LONG). `walk_forward` global (compartido con LONG, no hay split por
side) sube de 0.028 a 0.055. Autopsia de SL sin cambio de causa
dominante (`RR-bajo` sigue claro primer lugar, 38.1%). Huérfanos sube a
54 (+8), ver `buy-retest.md`.

### Nota 2026-10-28
Miércoles, **sin dato nuevo real** (ver `buy-retest.md` para el detalle
completo del corte de pipeline) — último commit de `signals`/`outcomes`
del bus es 2026-10-26T13:31Z, ~36h sin archivo nuevo, cubre todo el
martes 2026-10-27. El movimiento de hoy en este segmento (+1/+5/+0 en
1m/2m/5m, n=9430/4110/1567) es sólo pendientes del 10-26 resolviéndose
(TIMEOUT a 24h o emparejamiento tardío), no señales nuevas. Verificado
en `session-analyst-bus/live/health.json` que el mercado sigue activo
con normalidad — aísla el fallo a la cadena alerta→Netlify→git
específica de Scalp CC. Session Analyst en SHORT: el orden
`AVOID > WAIT > GO` sigue idéntico a ayer (séptimo día sin pares SA
nuevos para SHORT). Modo sombra sin cambio (W44 sigue igual, sin dato
nuevo para cerrarla). Huérfanos estable en 46.

### Nota 2026-10-27
Martes, corrida diaria normal. Dato nuevo moderado (+167/+100/+33 en
1m/2m/5m, n=9429/4105/1567) — algo más de volumen que el lado LONG,
igual que ayer. Números agregados prácticamente idénticos a los de
ayer en los tres TF, sin decaimiento. `sl_basis_retest` (`since_change`)
pasa su primer mes completo (2026-09-26→2026-10-27) con los 6/6
segmentos RETEST todavía certificando limpio sin una sola reversión en
31 días (1m delta=0.075 CI90=[0.024,0.125] n=4350; 2m delta=0.107
CI90=[0.035,0.176] n=1977; 5m delta=0.14 CI90=[0.043,0.251] n=804).
Modo sombra: sigue en 3 semanas CERRADAS seguidas sin batir al
indicador crudo (W41/W42/W43, sin desglose por side) — **W44 crece a
n=621 con `shadow_beats_raw=false`**, si cierra así sería la cuarta
semana consecutiva perdiendo contra el crudo (detalle compartido con
`buy-retest.md`). Session Analyst en SHORT: el orden
`AVOID > WAIT > GO` llega a su **SEXTO día seguido** (AVOID=0.068,
WAIT=0.041, GO=0.035, los tres números IDÉNTICOS a ayer — sin pares SA
nuevos para SHORT en 6 días). Huérfanos estable en 46, pendientes en
37.

### Nota 2026-10-26
Lunes, corrida diaria normal. Dato nuevo chico (+79/+42/+30 en
1m/2m/5m, n=9262/4005/1534) — algo más de volumen que el lado LONG,
normal de lunes. El viernes 2026-10-23 se recuperó sólo parcialmente
(9 señales de ~50-90 esperadas, detalle en `buy-retest.md`). **MODO
SOMBRA dispara su alerta permanente por primera vez** (3 semanas
CERRADAS seguidas sin batir al indicador crudo: W41/W42/W43) — sin
desglose por side, no baja de peldaño 1, ver `buy-retest.md` para el
detalle completo. El orden del Session Analyst en SHORT llega a su
**QUINTO día seguido** en `AVOID > WAIT > GO` (AVOID=0.068, WAIT=0.041,
GO=0.035, los tres números idénticos a ayer — sin pares SA nuevos para
SHORT hoy tampoco). Hito de método: `sl_basis_retest` cumple hoy ~1 mes
desde el cambio (2026-09-26) con los 6/6 segmentos RETEST (3 LONG + 3
SHORT) certificando limpio sin una sola reversión; documentado hoy en
`experiments.json` que el efecto no generaliza a INV (ver Gestión).
Huérfanos sube a 46 (segunda corrida seguida con +1, dentro de ruido
normal por ahora).

### Nota 2026-10-25
Domingo, revisión semanal (`reviews/2026-week-43.md`). **Sin pares
nuevos desde ayer** — n idéntico en los tres TF (1m=9183, 2m=3963,
5m=1504). Falta por completo el viernes 2026-10-23 (ningún
`signals`/`outcomes` de ese día llegó al bus), corte específico del
pipeline de ingestión de Scalp CC — detalle en `buy-retest.md` y en la
revisión semanal hallazgo 1. Dos decisiones de la revisión semanal
aplican igual a este lado SHORT: (1) `sl_basis_retest` llega a su sexto
día de 6/6 segmentos limpios, con **5m SHORT dejando de estar al
filo** — sube la confianza documentada a "aplicado, 6/6 certifican de
forma sostenida" (ver Gestión). (2) El modo sombra completa 3 semanas
cerradas seguidas sin batir al crudo — se añadió una alerta permanente
nueva a `analyze.py` (ver `buy-retest.md`, sin desglose por side). El
orden del Session Analyst en SHORT se mantiene **AVOID > WAIT > GO**
por CUARTO día seguido (AVOID=0.068, sin pares nuevos desde hace 4
días; WAIT=0.041; GO=0.035) — cuatro lecturas seguidas en la misma
dirección, ver Cruce con Session Analyst. Sin incidentes de pipeline en
el emparejamiento: huérfanos estable en 45, pendientes en 0.

### Veredicto global
**Razonado en NETO de costes — la tabla de gross de abajo es solo
referencia.** 1m n=18034 E[R]neto=**-0.065** CI90net=[-0.098,-0.033]
`survives_fdr10=false` — **PIERDE neto con certeza** (p_net_le_0=1.0);
2m n=8299 E[R]neto=**-0.064** CI90net=[-0.095,-0.034]
`survives_fdr10=false` — **PIERDE neto** (p_net_le_0=0.999); 3m n=5382
E[R]neto≈**0.004** CI90net=[-0.034,0.041] `survives_fdr10=false` — sin
edge neto confirmado (cruza cero); 5m n=5277 E[R]neto=**0.058**
CI90net=[0.014,0.1] `survives_fdr10=false` — CI90 no cruza cero pero
**ya NO sobrevive FDR10 neto esta semana** (hallazgo nuevo, era `true`
el 2026-11-22); **15m n=1675 E[R]neto=**0.139** CI90net=[0.071,0.211]
`survives_fdr10=true`**; **29m n=848 E[R]neto=**0.116**
CI90net=[0.046,0.195] `survives_fdr10=true`**. **15m y 29m SHORT
siguen con edge NETO real tras FDR; 5m SHORT pierde esa condición esta
semana** (vigilar, no forzar un cambio de `shadow_rules` con una sola
lectura). Gross de referencia: 1m WR45.0% E[R]=0.056 PF=1.11; 2m
WR47.3% E[R]=0.04 PF=1.08; 3m WR51.9% E[R]=0.099 PF=1.22; 5m WR51.0%
E[R]=0.112 PF=1.25; 15m WR52.4% E[R]=0.18 PF=1.4; 29m WR48.3%
E[R]=0.156 PF=1.33. `gate.segment` sigue en `29m/RETEST/LONG` — `29m/
RETEST/SHORT` también tiene edge neto real por su cuenta (E[R]net
0.116, PFneto ok) pero no es el segmento oficial del gate; ninguno de
los dos tiene `fullyReady=true`. Escalera de ejecución: sigue en
peldaño 1 (Sombra).

### Reglas condicionales (IF contexto ENTONCES acción)

| # | SI | ENTONCES | n | efecto | confianza |
|---|----|----------|---|--------|-----------|
| 1 | `tf=1m` | **EVITAR — pierde neto con certeza estadística** | 18034 | E[R]neto=**-0.065** CI90net=[-0.098,-0.033] | alta |
| 2 | `tf=2m` | **EVITAR — pierde neto con certeza estadística** | 8299 | E[R]neto=**-0.064** CI90net=[-0.095,-0.034] | alta |
| 2b | `tf=3m` | sin edge neto confirmado — no hay base para tomar ni evitar | 5382 | E[R]neto≈**0.004** CI90net=[-0.034,0.041] | baja |
| 3 | `tf=5m` | **ya NO `survives_fdr10` neto esta semana** (CI90 no cruza cero pero no sobrevive FDR) — degradar de "tomar" a "sin edge confirmado tras corrección" | 5277 | E[R]neto=**0.058** CI90net=[0.014,0.1] | baja (bajó de alta) |
| 3b | `tf=15m` (`survives_fdr10=true` NETO, `cross_instrument=universal`) | **TOMAR — edge neto real tras FDR** | 1675 | E[R]neto=**0.139** CI90net=[0.071,0.211] | alta |
| 3c | `tf=29m` (`survives_fdr10=true` NETO, `instrument-specific`) | TOMAR — edge neto real, no generalizar a todos los símbolos | 848 | E[R]neto=**0.116** CI90net=[0.046,0.195] | alta la señal, moderada por instrument-specific |
| 4 | `tier=A+` | **evitar** — WR muy bajo | 2500 | WR 24.2% E[R]neto=**-0.057** PFneto=0.92 | alta |
| 5 | `tier=B` vs `tier=C` | C sigue mejor en neto | 17406 (B) / 21545 (C) | B E[R]neto=**-0.051** PFneto=0.9; C E[R]neto=**-0.001** PFneto=1.0 | moderada |
| 6 | símbolo (`cross_instrument`) | ver filas 3b/3c — 15m universal, 29m instrument-specific; 5m ya no aplica (perdió FDR) | — | — | moderada |
| 7 | `sa_verdict` (Session Analyst, bus completo, NETO) | **los tres veredictos pierden neto; `GO` pierde con más certeza que `AVOID`/`WAIT`** (hallazgo nuevo de hoy) | 6090 (AVOID) / 44791 (WAIT) / 4892 (GO) | AVOID E[R]neto=-0.039 (cruza cero); WAIT E[R]neto=**-0.065**; **GO E[R]neto=-0.133 CI90net=[-0.186,-0.074]** | alta para el orden GO peor |
| 8 | subir `rr1` mínimo (candidato `sc_min_rr`) en SHORT | **cerrado `rejected_oos` desde 2026-10-09** — no reabrir sin evidencia nueva desde cero | — | ver `experiments.json` | cerrado |
| 9 | `tf=15m/29m` + gestión con escalera/parciales | **evitar la escalera, usar mercado simple** — ambos TF siguen con `managed_vs_naive` negativo | 1675(15m)/848(29m) | delta: 15m=**-0.112**, 29m=**-0.184** | alta |
| 10 | gate numérico puro | `29m/RETEST/SHORT` tiene edge neto real por su cuenta pero `gate.segment` sigue en `29m/RETEST/LONG`; `fullyReady=false` en ambos | 848 | E[R]neto=0.116 | alta el número, nula la confianza del gate completo |
| 11 | `tf=5m` + gestión con escalera/parciales | leve negativo, usar mercado simple | 5276 | naive E[R]=0.112 vs managed E[R]=0.105, delta=**-0.007** | moderada |
| 12 | SL=mecha-del-retest en `tf=1m/2m/3m` SHORT | **CONFIRMADO que PIERDE neto, 3m se suma hoy** (antes certificaba con menos muestra, hoy confirmado con el doble) — ver Nota 2026-12-13 y Gestión | 9959(1m)/5135(2m)/4138(3m) | delta_net 1m=**-0.08**, 2m=**-0.084**, 3m=**-0.043** | alta |
| 13 | SL=mecha-del-retest en `tf=5m` SHORT | **SE DEBILITA A SIN-EVIDENCIA** (antes ganaba al filo, hoy CI90 cruza cero) — ya NO se trata como ganador confirmado | 3984 | delta_net=**+0.036** CI90=[-0.002,0.076] | baja (bajó de alta) |
| 14 | SL=mecha-del-retest en `tf=29m` SHORT | **CONFIRMA GANAR por primera vez** (lectura única, límite inferior muy ajustado) | 801 | delta_net=**+0.076** CI90=[0.001,0.147] | moderada (primera lectura) |
| 15 | SL=mecha-del-retest en `tf=15m` SHORT | sin evidencia en ninguna dirección | 1551 | delta_net=+0.002 (cruza cero) | baja |

### Entrada
- Óptima: _pendiente_ — `entryZoneTk` sigue sin dar señal clara de
  calidad de entrada en este segmento.

### Gestión
- **Escalera + parciales (`managed_vs_naive`)**: 1m n=18028
  delta=**+0.113** (ayuda, pero el segmento ya se evita por E[R] neto
  negativo); 2m n=8299 delta=**+0.095** (mismo caso); 3m n=5382
  delta=**-0.012**; 5m n=5276 delta=**-0.007**; 15m n=1675
  delta=**-0.112**; 29m n=848 delta=**-0.184**. Regla sin cambio:
  escalera en 1m/2m SHORT (uso teórico, ya evitados por E[R]),
  **mercado simple en 3m/5m/15m/29m SHORT**.
- **SL de 3 capas vs SL = mecha del retest — refinado 2026-12-13 con
  ~2.5x la muestra del 2026-11-22.** Con el filtro correcto
  (`since_change.by_tf_kind_side_min_stop`): **1m delta_net=-0.08
  CI90=[-0.105,-0.057] n=9959 (PIERDE)**; **2m delta_net=-0.084
  CI90=[-0.115,-0.051] n=5135 (PIERDE)**; **3m delta_net=-0.043
  CI90=[-0.074,-0.014] n=4138 — AHORA CONFIRMADO que PIERDE** (ya
  certificaba el 2026-11-22 pero con menos de la mitad de este n); 5m
  delta_net=**+0.036** CI90=[-0.002,0.076] n=3984 — **SE DEBILITA A
  SIN-EVIDENCIA** (ganaba al filo el 2026-11-22 con
  `+0.055 CI90=[0.004,0.106] n=2781`, hoy el CI90 ya cruza cero, **ya
  NO se incluye como ganador**); 15m delta_net=+0.002
  CI90=[-0.047,0.046] n=1551 (sin evidencia, sin cambio); **29m
  delta_net=+0.076 CI90=[0.001,0.147] n=801 — CONFIRMA GANAR por
  primera vez** (el límite inferior apenas cruza a positivo, tratar
  como lectura única). Mismo patrón que LONG en 1m/2m/3m (pierden, los
  tres confirmados); a diferencia de LONG, en SHORT el tramo que gana
  se reduce a 29m (nuevo) y 15m sigue sin evidencia, mientras 5m pierde
  su estatus de ganador. Propuesta actualizada en
  `experiments.json→sl-basis-retest-narrow-2026-11-22` y
  `reviews/2026-week-50.md`. El `verdict` mecánico sigue `flat`
  (mismatch PERMANENTE) — la evidencia real vive en
  `by_tf_kind_side_min_stop`.
- **Modo sombra (`shadow_rules` v5, vigente desde 2026-11-22)**: `v5 =
  {kind: RETEST, tf_side: [5/SHORT, 15/SHORT]}`. **Tensión nueva de
  hoy: `5m/RETEST/SHORT` deja de sobrevivir FDR10 neto esta semana**
  (`expRnet=0.058 CI90net=[0.014,0.1] n=5277`, CI90 no cruza cero pero
  la corrección FDR sí lo descarta) — uno de los dos segmentos que
  definen v5 pierde su justificación estadística original, aunque
  `shadow_weekly.shadow_beats_raw` siga en `true` esta semana (W50). No
  se cambia v5 todavía con una sola lectura débil; vigilar 1-2 semanas
  más antes de decidir si hay que sacar 5m/SHORT de v5 (ver
  `buy-retest.md` para el historial completo de `shadow_weekly`:
  W44✓/W45✓/W46✗/W47✓/W48✓/W49✗/W50✓, sin racha de 3 reciente). Sigue
  en peldaño 1 (Sombra).
- Objetivo / Parcial 1 / trailing: _pendiente_.

### Contextos a evitar
- **`tf=1m/2m` SHORT: evitar de plano** — pierden neto con certeza
  estadística (ver Veredicto global). `tf=3m` sin edge neto confirmado.
  `tf=5m` degradado esta semana a "sin edge confirmado tras FDR" (ya no
  "tomar").
- Autopsia de SL de la semana (bus, n_losses=1691): `stop-en-el-minimo`
  (656) adelanta a `RR-bajo` (643) por primera vez en varias semanas;
  histórico completo del bus sigue con `RR-bajo` primero — cambio de
  orden semanal dentro de ruido esperable. El SL estructural ataca
  `RR-bajo` pero sigue sin ser mitigación uniforme — en SHORT gana neto
  sólo en 29m (primera lectura), pierde en 1m/2m/3m (los tres
  confirmados), sin evidencia en 5m/15m.
- `tf=15m/29m` SHORT: evitar la gestión con escalera/parciales (deltas
  -0.112 y -0.184) — usar mercado simple si se opera este corte.
- `sa_verdict=GO`: hallazgo nuevo de hoy — en NETO pierde con más
  certeza que `AVOID`/`WAIT`, no sólo "sin ventaja" — ver Cruce con
  Session Analyst.
- `aligned=0` (contra-sesgo): sigue sin confirmar con Jesús si el salto
  de 2026-10-26 fue un cambio de input intencional — 48 días abierto.

### Cruce con Session Analyst
**Hallazgo nuevo 2026-12-13: en NETO, `GO` es el peor veredicto con
significancia propia.** Cifras de hoy a nivel de bus
(`session_analyst_cross.by_verdict_ci90`): `AVOID` n=6090 E[R]=0.085
CI90=[0.025,0.159] (certifica en bruto) pero E[R]neto=**-0.039**
CI90net=[-0.101,0.037] (cruza cero, no certifica en neto); `WAIT`
n=44791 E[R]=0.069 CI90=[0.046,0.091] (certifica en bruto) y
E[R]neto=**-0.065** CI90net=[-0.089,-0.041] (pierde neto con certeza,
el que menos pierde); **`GO` n=4892 E[R]=0.014 CI90=[-0.038,0.07] (NO
certifica en bruto) y E[R]neto=**-0.133** CI90net=[-0.186,-0.074] —
pierde neto con la mayor certeza de los tres**. La hipótesis original
de `agent-instructions.md` ("AVOID rinde peor") sigue sin aplicar en
bruto; en neto el matiz cambia a "los tres pierden, GO pierde más". No
se toca `shadow_rules` por veredicto SA. **Resuelto 2026-10-31 sigue
sin reabrirse** en el sentido de excluir señales por veredicto.

### Decaimiento
Ningún TF SHORT cruza el umbral automático de decaimiento agregado
del bus (se revisó programáticamente hoy, ninguno lo cruza). **Por
segmento** (`decay_weekly_by_segment`, RETEST/SHORT, W49 vs W50
cerrando esta noche): 2m n=234 (W49 137) WR45.3% E[R]net**-0.123**
(W49 -0.153, sigue negativo); 3m n=667 (W49 571) WR46.3%
E[R]net**-0.106** (W49 0.073, empeora fuerte); 5m n=380 (W49 411)
WR43.7% E[R]net**-0.135** (W49 0.075, empeora fuerte); **15m n=125
(W49 159) WR51.2% E[R]net0.076 PFneto1.17 (W49 0.048, mejora, el TF
SHORT más estable)**; **29m n=49 (W49 92) WR44.9% E[R]net**0.184**
PFneto1.4 (W49 0.003, mejora fuerte pero n muy chico)**. Semana más
floja que W49 en 2m/3m/5m SHORT, igual que en LONG — patrón
generalizado del bus esta semana, no un fallo de un segmento
concreto; 15m y 29m SHORT (los dos con edge neto FDR real) son los que
mejor resisten. Ver tabla completa en `reviews/2026-week-50.md` y
`buy-retest.md` para la contraparte LONG.

## Histórico de cambios
- 2026-12-13 (domingo, REVISIÓN SEMANAL 2026-week-50): huérfanos saltan
  a 109 (+41/semana, pipeline a vigilar). `sl_basis_retest` refinado:
  3m SHORT se confirma pierde (con el doble de muestra); 5m SHORT se
  debilita de "gana al filo" a "sin evidencia" (ya no se incluye como
  ganador); 29m SHORT confirma ganar por primera vez (lectura única,
  CI90 muy ajustado). `5m/RETEST/SHORT` deja de sobrevivir FDR10 neto
  (tensión con `shadow_rules` v5, que lo incluye) — vigilar, no se
  cambia v5 todavía. Hallazgo nuevo: en NETO, Session Analyst `GO` es
  el veredicto que pierde con más certeza. `aligned-shift-detected`
  sigue sin confirmar (48 días). Detalle en `reviews/2026-week-50.md`.
- 2026-11-13: nota diaria añadida; sin cambio de reglas.
- 2026-11-12: nota diaria añadida (n=25858); sin cambio de reglas.
- 2026-10-31 (sábado): dato nuevo en los seis TF SHORT (1m+435, 2m+171,
  3m+115, 5m+101, 15m+29, 29m+12). **El gate de ejecución apunta por
  primera vez a un segmento SHORT**: `29m/RETEST/SHORT` (n=161,
  WR57.1%, E[R]=0.175, PF=1.41) cumple el chequeo agregado pero NO el
  gate completo (`weeklyStable3=false` por falta de historial semanal,
  `slCauseMitigated=false`) — near-miss del chequeo puro, no ascenso de
  peldaño; además su gestión con escalera es la peor delta del bus hoy
  (-0.303), usar mercado simple si se opera. Se rompe la racha de
  Session Analyst=AVOID congelado (+380 pares nuevos tras más de una
  semana sin dato) y el orden AVOID>WAIT>GO se reconfirma con muestra
  fresca (0.085/0.047/0.022). `sl_basis_retest`: 3m SHORT sigue sin
  certificar pero el CI90 ya casi no cruza cero (límite inferior
  -0.002, antes -0.095); 1m/2m/5m siguen limpios y estables.
  `walk_forward` OOS se mantiene en 0.039, sin degradación. Modo
  sombra W44 (en curso, cierra mañana) sigue perdiendo contra el crudo
  — si cierra así sería la cuarta semana cerrada consecutiva, se
  decide en la revisión semanal de mañana. Sin cambio de causa
  dominante de SL, sin decaimiento >15pts. Huérfanos estable en 54,
  pendientes en 47.
- 2026-10-29 (jueves): corrida normal, dato nuevo real en los cuatro TF
  (1m+1129, 2m+484, 5m+333; 3m entra al radar con n=412). Gate de
  ejecución cambia de segmento a nivel de bus (5m LONG→3m LONG, ver
  `buy-retest.md`) — sigue sin apuntar nunca a SHORT. 3m/RETEST/SHORT
  entra fuerte (WR56.1% E[R]0.169 PF1.4, `survives_fdr10=true`) pero el
  SL-mecha-de-retest NO certifica todavía en 3m SHORT (CI90 cruza cero,
  a diferencia de 3m LONG); `managed_vs_naive` también resta en 3m
  SHORT (delta=-0.06), tercer segmento del bus (junto a 3m/5m LONG)
  donde conviene mercado simple. Cruce con Session Analyst: séptimo día
  seguido sin pares SA nuevos en este corte específico, orden
  AVOID>WAIT>GO sin cambio (sigue siendo el hallazgo que NO generaliza
  la hipótesis de AVOID peor, confirmada sólo en LONG). `walk_forward`
  (compartido) sube de 0.028 a 0.055. Sin decaimiento, sin cambio de
  causa dominante de SL. Huérfanos sube a 54 (+8, ver `buy-retest.md`).
- 2026-10-28 (miércoles): **sin dato nuevo real**, ~36h sin commit de
  `signals`/`outcomes` (último 2026-10-26T13:31Z) — ver `buy-retest.md`
  para el detalle del corte, confirmado sano el pipeline hermano.
  +1/+5/+0 son pendientes del 10-26, no señales nuevas. Huérfanos
  estable en 46.
- 2026-10-27 (martes): dato nuevo moderado (+167/+100/+33 en
  1m/2m/5m), algo más que LONG igual que ayer, números prácticamente
  idénticos a ayer en los tres TF, sin decaimiento. `since_change` de
  `sl_basis_retest` pasa su primer mes completo (2026-09-26→2026-10-27)
  con los 6/6 segmentos RETEST todavía certificando limpio, sin una
  sola reversión en 31 días. Modo sombra: W44 crece a n=621 con
  `shadow_beats_raw=false` — si cierra así sería la cuarta semana
  consecutiva perdiendo contra el crudo (detalle en `buy-retest.md`).
  Session Analyst en SHORT: `AVOID > WAIT > GO` llega a su SEXTO día
  seguido sin pares nuevos. Huérfanos estable en 46, pendientes en 37.
- 2026-10-26 (lunes): dato nuevo chico (+79/+42/+30 en 1m/2m/5m),
  algo más que el lado LONG. Viernes 2026-10-23 recuperado sólo
  parcialmente (9 señales de ~50-90 esperadas). **MODO SOMBRA dispara
  su alerta permanente por primera vez** (3 semanas CERRADAS seguidas
  sin batir al crudo, ver `buy-retest.md`). Session Analyst: AVOID >
  WAIT > GO llega a su QUINTO día seguido sin pares nuevos. `W43` ya
  cierra del todo en los tres TF SHORT: 1m y 5m casi breakeven, 2m en
  verde claro (mejora fuerte sobre el rojo de W42) — a diferencia del
  gate LONG (5m), que cierra la semana en rojo franco, SHORT cierra
  plano/mixto. `sl_basis_retest` cumple ~1 mes desde el cambio con los
  6/6 segmentos certificando limpio sin reversión; documentado en
  `experiments.json` que no generaliza a INV. Huérfanos sube a 46.
- 2026-10-25 (domingo, REVISIÓN SEMANAL): sin pares nuevos desde
  ayer — falta por completo el viernes 2026-10-23, corte de pipeline
  (ver `buy-retest.md` y `reviews/2026-week-43.md` hallazgo 1). W43
  cierra en SHORT con los tres TF en verde o casi breakeven (1m casi
  breakeven, 2m y 5m positivos), con la reserva del hueco de muestra.
  Session Analyst: el orden AVOID>WAIT>GO en este segmento completa su
  CUARTO día seguido sin pares nuevos en AVOID. Dos decisiones de la
  revisión semanal (iguales a `buy-retest.md`): `sl_basis_retest` sube
  a "aplicado, 6/6 certifican de forma sostenida" (5m SHORT deja de
  estar al filo); el modo sombra completa 3 semanas cerradas seguidas
  sin batir al crudo, con alerta nueva añadida a `analyze.py`. Sin
  incidentes de pipeline en el emparejamiento: huérfanos estable en 45,
  pendientes en 0.
- 2026-10-24 (sábado): sexto día de dato real de W43, cierre de la
  sesión del viernes. **Hito: 5m/RETEST/SHORT certifica FDR por
  primera vez con margen real** (CI90 [-0.001,0.112]→**[0.012,0.123]**,
  p_mean_le_0 0.053→0.025) — ya no es el más frágil de los 6 segmentos
  RETEST, los 6 certifican con margen claro. Los tres TF SHORT mejoran
  o se sostienen en W43: 1m casi llega a breakeven (E[R]-0.046→-0.006),
  2m sostiene su racha en verde por quinto día (E[R]+0.059), 5m
  **cruza de vuelta a positivo** (E[R]-0.11→+0.013). Session Analyst:
  el orden AVOID>WAIT>GO se sostiene por TERCER día seguido
  (AVOID=0.068 sin pares nuevos, GO sube de 0.012 a 0.035) — empieza a
  dejar de ser ruido, sin cambiar la regla. `since_change` de
  `sl_basis_retest` suma su quinto día consecutivo de 6/6 limpio (n
  sube a 17781, bus completo). Sin incidentes de pipeline: huérfanos
  estable en 45 (+1), pendientes vuelve a 0.
- 2026-10-23 (viernes): quinto día seguido de dato real de W43. Giro
  nuevo: **1m/RETEST/SHORT cruza a negativo** (E[R]+0.003→-0.046,
  n575→808) justo cuando 1m/RETEST/LONG mejora fuerte (ver
  `buy-retest.md`) — primera vez esta semana que 1m está en rojo en
  SHORT. 2m sostiene su recuperación por cuarto día (E[R]+0.041,
  n=371); 5m sigue hundido sin cambio (E[R]-0.11, n=157).
  `segment_significance` de 5m SHORT sigue pegado a cero sin empeorar
  más. `since_change` de `sl_basis_retest` suma su cuarto día
  consecutivo de 6/6 limpio (n sube a 17191, bus completo). Session
  Analyst: el orden AVOID>WAIT>GO se repite por segundo día seguido
  (AVOID sin pares nuevos por el apagón de ~8h del motor fusionado del
  sibling, GO cae fuerte a 0.012) — dos lecturas seguidas empiezan a
  pesar más que ruido de un día, sin cambiar la regla todavía. Sin
  incidentes de pipeline: huérfanos estable en 44, pendientes sube de 0
  a 22 (normal).
- 2026-10-22 (jueves): `segment_significance` de 5m SHORT vuelve a
  rozar cero (CI90 [0.003,0.118]→[-0.001,0.117]), revirtiendo la mejora
  de ayer — causa: W43 profundiza su rojo en 5m SHORT (n62→127,
  E[R]-0.184→-0.105). `since_change` sigue reforzando en los 3 TF
  (tercer día de 6/6 limpio) a pesar de eso. Session Analyst: el orden
  se invierte a AVOID>WAIT>GO (AVOID el más alto hoy) — contradice la
  hipótesis de `agent-instructions.md`, muestra chica, tratar como
  ruido de orden hasta 2-3 lecturas seguidas. 2m SHORT sostiene su
  recuperación por tercer día. Sin incidentes de pipeline.
- 2026-10-21 (miércoles): `segment_significance` de 5m SHORT deja de
  rozar cero (CI90 [-0.001,0.116]→[0.003,0.118]). `since_change` sigue
  reforzando en los 3 TF, los 6/6 segmentos RETEST completan su segundo
  día consecutivo confirmando limpio. Session Analyst: el orden
  GO>AVOID>WAIT se sostiene por segundo día. `decay_weekly_by_segment`
  de W43 (3 días ya) confirma el patrón mixto: 1m y 2m SHORT mejoran
  (1m PF 1.1→1.21, 2m vuelve a positivo PF0.89→1.09) mientras 5m SHORT
  se da vuelta a rojo (PF1.27→0.66) — misma rotación LONG/SHORT que el
  10-13, no régimen nuevo. Modo sombra W43 sigue perdiendo con más
  muestra. Sin incidentes de pipeline.
- 2026-10-20 (martes): **hito del experimento `sl_basis_retest`: 5m
  SHORT certifica limpio por primera vez** en `since_change`
  (CI90 pasa de [-0.005,0.299] a [0.004,0.286], n=541→586) — con esto
  **los 6 de 6 segmentos RETEST del bus certifican limpio
  post-cambio**, a documentar en la revisión semanal del domingo.
  También se rompe el orden invertido del Session Analyst en SHORT:
  tras 3 días con AVOID>GO, hoy GO (0.062) vuelve a superar a AVOID
  (0.059) — muestra chica, en observación. `2m/RETEST/SHORT` recibió
  dato nuevo otra vez y W43 abre en verde (único segmento SHORT que no
  abre en rojo esta semana). Sin incidentes de pipeline.
- 2026-10-19 (lunes): dato ligero post fin de semana. `2m/RETEST/SHORT`
  no tuvo ni un solo par nuevo resuelto hoy (n=3441 idéntico en todas
  sus métricas) — sigue siendo el punto a vigilar de W42 en rojo, sin
  nueva evidencia todavía. El orden invertido del Session Analyst en
  SHORT (AVOID>GO) se sostiene por tercer día, también sin trades
  nuevos. `since_change` de `sl_basis_retest` sin cambio de fondo,
  5m SHORT sigue al filo (CI90=[-0.005,0.299]). Mismo incidente de
  infraestructura git documentado en `buy-retest.md` (origin/main
  reescrito, resuelto con clon nuevo, sin pérdida de datos). Sin
  incidentes en el pipeline de señales: `huérfanos` estable en 44.
- 2026-10-18 (domingo, REVISIÓN SEMANAL): ver `reviews/2026-week-42.md`
  para el detalle completo. Con W42 cerrada por completo, **confirma la
  primera semana roja de `2m/RETEST/SHORT`** (E[R]=-0.053, PF0.89,
  n=401, tras W38-W41 todas positivas) — WR sube (47.9%), es el PF lo
  que cae por primera vez; segmento a vigilar en W43. El orden
  invertido del Session Analyst en SHORT (AVOID>GO) se sostiene un
  segundo día (AVOID=0.062 sin cambio, GO sube a 0.056 sin recuperar el
  primer lugar) — se mantiene en observación, sin tocar `shadow_rules`.
  `5m/RETEST/SHORT` recupera fuerza con la semana cerrada (E[R]=0.131,
  PF1.28). `since_change` de `sl_basis_retest` sin cambio de fondo:
  sigue 5/6 segmentos certificando (5m SHORT al filo, CI90=[-0.003,0.29]).
  Autopsia de SL: mismo orden de causas (RR-bajo 36.2%). Sin
  incidentes de pipeline: `huérfanos` estable en 44.
- 2026-10-17 (sábado): **anomalía nueva**: el orden del Session Analyst
  en RETEST/SHORT se invierte por primera vez — AVOID (E[R]=0.062)
  supera a GO (E[R]=0.049, bajó de 0.063), que a su vez sigue sobre
  WAIT (0.042). No es estadísticamente confirmado con esta muestra
  (n=771/695), pero es un cambio de orden, no sólo de margen — elevado
  a vigilar de cerca para la revisión semanal de mañana. `2m/RETEST/SHORT`
  cierra su semana W42 completa en rojo (E[R]=-0.07, n=370) tras 3
  semanas seguidas positivas — único punto débil real del lado SHORT.
  `since_change` de `sl_basis_retest`: `2m/RETEST/SHORT` certifica
  limpio por primera vez (delta=+0.098 CI90=[0.007,0.194] n=1326); con
  esto 5 de los 6 segmentos RETEST del bus ya confirman post-cambio,
  sólo falta 5m SHORT. Salto grande de dato por el fin de semana largo
  (+1425 pares en todo el bus). Sin incidentes de pipeline.
- 2026-10-16 (viernes): `git pull` encontró `HEAD` detached, resuelto
  con `git checkout main && git pull` sin pérdida de datos (16 commits
  fast-forward). La reversión de `5m/RETEST/SHORT` documentada ayer
  **se confirma con más muestra, no era ruido**: `survives_fdr10`
  certifica por segundo día (CI90=[0.01,0.137], límite inferior sube)
  y su `decay_weekly` W42 sigue subiendo (0.103→**0.116**, PF 1.24).
  `2m/RETEST/SHORT` sigue siendo la excepción que no revierte, W42
  prácticamente igual a ayer (-0.06 vs -0.058). Corrección de una
  lectura anterior: `tier=A+` en SHORT decía "sigue positivo" pero el
  valor ya era negativo (-0.003); hoy se vuelve claramente negativo
  (-0.031, n=848) y converge con LONG — ya no hay ninguna rama de tier
  A+ positiva en RETEST. La contradicción Session Analyst AVOID>WAIT
  persiste, pero el margen de GO sobre AVOID casi desaparece (0.063 vs
  0.062, ayer 0.077 vs 0.062) — vigilar en la revisión semanal del
  domingo si GO y AVOID terminan empatados o invierten el orden.
  `since_change` del experimento `sl_basis_retest`: 5m SHORT mejora
  bastante (delta 0.013→0.049) aunque sigue sin cruzar cero; 1m sigue
  confirmando limpio. `huérfanos` estable en 44.
- 2026-10-15 (jueves): `git pull` limpio, sin incidentes. Reversión
  parcial del debilitamiento SHORT que venía documentándose desde el
  10-13: `5m/RETEST/SHORT` recupera `survives_fdr10` (CI90=[0.008,0.138],
  al filo) y su `decay_weekly` de W42 cruza de E[R]=-0.194 (n=63) a
  **+0.103** (n=110) con casi el doble de muestra — la lectura negativa
  de los últimos 2 días era sobrestimada por n chico, mismo patrón de
  método que hoy también se ve en el gate de `buy-retest.md` (sólo que
  ahí revirtió hacia negativo). `2m/RETEST/SHORT` es la excepción que NO
  revierte: sigue en rojo (n=261 E[R]=-0.058, ayer n=136 -0.125), segunda
  semana parcial seguida negativa para este TF específico — es el único
  punto débil real que queda del debilitamiento SHORT de esta semana.
  `since_change` de `sl_basis_retest` sin cambio de fondo (sólo 1m SHORT
  confirma limpio). Modo sombra W42 pierde su ventaja sobre el crudo con
  más muestra (ver `buy-retest.md`). Contradicción AVOID>WAIT de Session
  Analyst sin cambio. `huérfanos` estable en 44.
- 2026-10-14 (miércoles, CPI 13:30 UTC): el debilitamiento SHORT de ayer
  **se confirma, no se revierte**, con mucha más muestra: 2m/RETEST/SHORT
  (n=136, E[R]=-0.125) y 5m/RETEST/SHORT (n=63, E[R]=-0.194) siguen
  negativos en W42 parcial; 1m sigue siendo la única excepción positiva.
  `5m/RETEST/SHORT` sigue sin `survives_fdr10` por segundo día
  (CI90=[-0.009,0.112]). `since_change` de `sl_basis_retest` en SHORT sin
  cambio de fondo (sólo 1m confirma limpio), mientras LONG mejoró mucho
  en la misma métrica hoy (ver `buy-retest.md`) — la divergencia LONG/SHORT
  del experimento se amplía. Contradicción AVOID>WAIT de Session Analyst
  sin cambio. `git pull` sin incidente de divergencia esta vez.
- 2026-10-13 (martes): **`5m/RETEST/SHORT` pierde la significancia FDR
  por primera vez** (CI90=[-0.007,0.121], p=0.07) tras varias corridas
  bajando el límite inferior. El `rr1_threshold_cut_oos` baseline se
  debilita en los 3 TF SHORT con la ventana nueva [W41,W42], al revés que
  LONG en la misma ventana (ver `buy-retest.md`). W42 (parcial, n chico)
  abre con 2m y 5m SHORT en negativo. La contradicción AVOID>WAIT de
  Session Analyst persiste sin cambio (0 señales AVOID-SHORT nuevas).
  Mismo incidente de reescritura de `origin/main` que `buy-retest.md`,
  resuelto igual.
- 2026-10-11 (domingo, REVISIÓN SEMANAL): se retira la alerta `SIGID`
  (fix de emparejamiento en `analyze.py`, ver `buy-retest.md` para el
  detalle) — recupera pares sin dato nuevo real, `huérfanos` 40→44.
  Hallazgo propio de SHORT hoy: en `RETEST/SHORT`, el cruce con Session
  Analyst muestra por primera vez `AVOID` (E[R]=0.062, n=767) por encima
  de `WAIT` (E[R]=0.044, n=4048) — contradice la parte "AVOID es el
  peor" de la hipótesis, específico de SHORT (en LONG AVOID es negativo,
  ver `buy-retest.md`); se deja como hallazgo a vigilar, no se toca
  `shadow_rules`. `segment_significance` de 5m SHORT sigue certificando
  pero cada vez más al filo (CI90 inferior bajando hacia cero). El
  hallazgo central de la revisión semanal (gate de 5m/RETEST/LONG, modo
  sombra rompiendo su racha) es de `buy-retest.md`, no aplica a SHORT.
  Ver `reviews/2026-week-41.md` para el detalle completo.
- 2026-10-10 (sábado): sin novedad propia de SHORT — el hallazgo del día
  (gate de `5m/RETEST/LONG`, recuperación de `1m/RETEST/LONG`) es de
  `buy-retest.md`. SHORT crece poco (+60/+31/+6) y se mantiene estable
  en los 3 TF, sin cambio de lectura en ninguna regla. `rr1_threshold_cut_oos`
  de 2m SHORT sigue significativo pero el CI90 se acerca más a cero que
  ayer (p 0.027, antes más bajo) — vigilar sin alarma todavía.
- 2026-10-09 (viernes): `origin/main` llegó con el historial git
  reescrito — ver nota completa en `buy-retest.md`, sin pérdida de
  contenido. Dato nuevo +192/+85/+38 en 1m/2m/5m. **Hallazgo más
  importante (compartido con `buy-retest.md`): con la ventana OOS ya
  evaluable en los 3 TF SHORT, ningún corte de `rr1` mejora nada** —
  `1m` y `2m` SHORT, que se veían bien in-sample en el experimento
  `proposed` `sc-min-rr-cut-2026-09-20`, pierden significancia OOS con
  cualquier corte. Recomendación: marcar ese experimento `rejected_oos`.
  `2m/RETEST/SHORT` sigue siendo el baseline SHORT más fuerte (OOS
  E[R]=0.087, confirma), `1m` sigue al filo (E[R]=0.041, límite inferior
  casi en cero), `5m` sigue sin significancia (n chico). SHORT sigue sano
  en `decay_weekly_by_segment` en los tres TF (W40 y W41 positivos).
  Nuevo detalle menor: en `2m/RETEST/SHORT` aparecen dos símbolos
  ligeramente negativos por primera vez (ES, CL) sin cambiar el veredicto
  `universal` — vigilar si se aíslan con más muestra.
- 2026-10-08 (jueves): `git pull` sin incidente real (ver
  `buy-retest.md`). Dato nuevo +300/+129/+49 en 1m/2m/5m. **Hallazgo
  más importante: en la ventana OOS (W40+W41), SHORT aguanta mejor que
  LONG** — `2m/RETEST/SHORT` sigue significativo OOS (E[R]=0.101,
  CI90=[0.035,0.169]), mientras que en `buy-retest.md` el equivalente
  LONG de 1m ya es negativo con significancia. Ningún corte de `rr1`
  mejora la significancia de ningún TF SHORT — se mantiene la decisión
  de no proponer `sc_min_rr` al alza, ahora con evidencia simétrica en
  ambos lados. Segundo hallazgo: `sl_origin_vs_layer.since_change` ahora
  confirma limpio en `1m/RETEST/SHORT` por primera vez (delta=+0.084,
  CI90=[0.008,0.158]), antes plano — sube a 4 de 6 segmentos RETEST
  confirmando el cambio de SL aplicado el 09-26 (contando los 2 LONG de
  `buy-retest.md`). Cruce con Session Analyst: la hipótesis "AVOID peor"
  sigue sin confirmarse limpio para SHORT específicamente (AVOID≈WAIT,
  0.057 vs 0.06) aunque sí se sostiene en el agregado global. Los tres
  TF SHORT están sanos en `decay_weekly_by_segment` (W40 y W41 positivos
  en los tres) — contraste claro con el decaimiento real de
  1m/RETEST/LONG.
- 2026-10-07 (miércoles): `git pull` limpio. Dato nuevo +62/+30/+10 en
  1m/2m/5m. **Hallazgo nuevo más importante (compartido con
  `buy-retest.md`): `rr1_threshold_cut_oos` contra la ventana OOS actual
  ([W40,W41]) muestra que NINGÚN segmento SHORT confirma positivo** —
  `2m/RETEST/SHORT` (el único baseline que certifica, E[R]=0.082) se
  EMPEORA con el corte en todos los escalones (hasta -0.03), `1m SHORT`
  cae a plano/negativo, `5m SHORT` sigue sin salir de cero con muestra
  chica. Es la segunda ventana OOS consecutiva sin replicar la racha
  in-sample. El hallazgo más fuerte del día está en LONG
  (`2m/RETEST/LONG` sale negativo con significancia real, ver
  `buy-retest.md`/`experiments.json`). **Decisión compartida: no
  proponer `sc_min_rr`/`sc_aplus_rr` mientras esto se sostenga.** Sin
  cambio de fondo en `sl_basis_retest` (sigue `flat`, ningún TF SHORT
  confirma limpio post-cambio pero tampoco negativo). `decay_weekly` por
  segmento: 1m/2m SHORT siguen mejor que LONG en W41, 5m SHORT sigue en
  negativo (-0.062, mejorando vs -0.171 de ayer) con muestra todavía
  chica (n=78). `huérfanos` estable en 40.
- 2026-10-06 (martes): incidente de repo (ver `buy-retest.md` para el
  detalle de la divergencia de 50 commits y su resolución sin pérdida).
  Dato nuevo sólido (+335/+151/+69 en 1m/2m/5m). **Hallazgo propio de
  SHORT:** mientras `buy-retest.md` reporta 3 semanas consecutivas de
  deterioro en 1m/2m LONG, **1m y 2m/RETEST/SHORT MEJORAN en la semana en
  curso (W41)** (1m 0.028→0.087, 2m 0.111→0.087) — la caída de E[R] de
  esta semana parece concentrada en LONG, no es un problema general del
  indicador. La excepción es **5m/RETEST/SHORT, que cae a E[R]=-0.171**
  en W41 (n=68, muestra chica, tratar como ruido hasta que crezca) y es
  la primera vez que `segment_significance` de 5m SHORT se acerca a
  cruzar cero (p=0.051). El verdict agregado del experimento
  `sl_basis_retest` bajó a `flat` (ver `buy-retest.md`) — sin cambio
  específico para SHORT, sigue sin confirmar limpio en ningún TF SHORT
  pero tampoco negativo. `huérfanos` estable en 40.
- 2026-10-05 (lunes): primer dato real del cron desde el 10-02
  (+15/+1/+0 en 1m/2m/5m). Sin hallazgos nuevos propios de SHORT — el
  `GATE` nuevo de `report.alerts` y las alertas `MUESTRA` de hoy aplican
  al bus completo / a `5m/RETEST/LONG` específicamente, ver
  `buy-retest.md` para el detalle. SHORT sigue sin inestabilidad semanal
  marcada en 5m (a diferencia de LONG). `huérfanos` estable en 40.
- 2026-10-04 (domingo, REVISIÓN SEMANAL): sin dato nuevo real (ver "Nota
  de proceso"). Con W40 cerrada, `since_change` confirma que ningún TF
  SHORT sale negativo, pero tampoco ninguno confirma limpio post-cambio
  todavía (los 3 quedan "plano") — ver `buy-retest.md` → Histórico de
  cambios de hoy y `reviews/2026-week-40.md` para el detalle completo
  (incluye la baja de confianza del "cambio del mes" y la confirmación
  del gate 0→1 de modo sombra, ambos a nivel de todo el bus RETEST). Sin
  reversión en ningún segmento SHORT. `huérfanos` estable en 40.
- 2026-10-03 (sábado): **corrección metodológica, no sólo dato nuevo** —
  ver `buy-retest.md` → Histórico de cambios de hoy para el detalle
  completo (`sl_origin_vs_layer.since_change` agregado a `analyze.py`,
  corrige la lectura confundida con régimen de mercado de
  `prediction_scoreboard` que venía usándose desde el 09-29). Para SHORT
  específicamente: con la métrica correcta ningún TF sale negativo
  post-cambio (1m +0.055, 2m +0.025, 5m +0.075, los tres con CI90 cruzando
  cero — plano, no negativo). Se retira la narrativa de "SHORT se debilita
  día a día" de las notas del 10-01/10-02: era la misma confusión de
  régimen, sólo que en dirección contraria al de LONG. No se propone
  revertir nada mañana. Aparte de esto: dato nuevo +91/+35/+29 en
  1m/2m/5m; los tres TF siguen `survives_fdr10=true`; nuevo hallazgo —
  Session Analyst `AVOID` NO confirma la hipótesis en SHORT específicamente
  (E[R]=+0.056, positivo) a diferencia de LONG, ver "Cruce con Session
  Analyst".
- 2026-10-02 (viernes): `git pull` limpio (fast-forward). Dato nuevo
  sólido (+197/+103/+32 en 1m/2m/5m), los tres TF siguen certificando
  FDR (5m con el CI90 acercándose a cero, vigilar). **Cambio de patrón en
  el experimento `sl_basis_retest`**: el lado SHORT, que venía
  confirmando con claridad, se debilita en los tres TF con `afterN` ya
  grande — 1m pasa de +0.081 a +0.003 (casi plano), 2m de +0.061 a
  +0.038 (sigue positivo pero más débil), 5m de -0.072 a -0.139 (empeora).
  `decay_weekly_by_segment` W40 confirma que 5m SHORT se dio vuelta a
  negativo esta semana (era positivo la semana pasada), simétrico al
  giro de 5m LONG a positivo en `buy-retest.md`. Sólo 2m SHORT sigue
  confirmando con claridad hoy; ya no es correcto describir "SHORT
  mejora" como un bloque de 3 TF. No cambia la recomendación de esperar
  al domingo 2026-10-04 para la decisión formal, pero el desglose fino
  por TF importa más que ayer.
- 2026-10-01 (jueves): `git pull` limpio. Dato nuevo solido (+246/+145/+41
  en 1m/2m/5m), los tres TF siguen certificando FDR sin cambio. Ver
  `buy-retest.md` para el hallazgo de pipeline del dia (colisiones de
  sigId, nueva funcion `sigid_collision_report()` en `analyze.py`) y el
  hallazgo de gestion: los 3 segmentos SHORT de `sl_basis_retest`
  confirman la direccion predicha (salvo 5m SHORT, que todavia no
  confirma con afterN=167) mientras los 3 LONG se revierten -- ver
  `decay_weekly_by_segment` W40, que muestra los tres TF SHORT mejorando
  esta semana. Se propondra mantener la mecha del retest en SHORT (y
  revertir en LONG) en la revision semanal del domingo 2026-10-04.
- 2026-09-30 (miércoles): cuarto día real bajo el SL estructural nuevo.
  `git pull` con historia divergente sin ancestro común en `origin/main`
  (ver `buy-retest.md` para el incidente y su resolución). **Los tres TF
  certifican `survives_fdr10` simultáneamente por primera vez en varios
  días** (5m recupera el criterio que perdió ayer). En el experimento de
  SL, 1m y 2m SHORT siguen confirmando la dirección predicha cuarto día
  seguido con `afterN` ya en 800/318 — los únicos 2 de los 6 segmentos
  del bus que confirman. **5m SHORT sigue sin confirmar**
  (`realDeltaER=-0.086` vs +0.567 predicho, n=114) aunque mejora un poco
  frente a ayer (-0.277); `decay_weekly_by_segment` W40 pasa de
  E[R]=-0.197 a +0.011 (ya no claramente negativo, pero lejos de
  confirmar la mejora) — mismo TF, señal mixta hoy en vez de
  uniformemente negativa. Ver `buy-retest.md` para la recomendación
  conjunta: si el patrón se sostiene el resto de la semana, la revisión
  semanal del domingo 2026-10-04 propondrá mantener la mecha del retest
  sólo en 1m/2m SHORT y revertir en el resto (LONG completo + 5m SHORT).
  Resto de reglas (tier, cross-instrument, Session Analyst) sin cambios
  de fondo.
- 2026-09-29 (martes): tercer día real bajo el SL estructural nuevo.
  **Con `afterN` agregado saltando de 89 a 999, 1m SHORT (n=454,
  realDeltaER=+0.16) y 2m SHORT (n=164, realDeltaER=+0.354) CONFIRMAN
  la dirección predicha** — son los únicos 2 de los 6 segmentos
  propuestos que aciertan dirección, y lo hacen con muestra ya no
  trivial. Corroborado por un ángulo independiente: `decay_weekly_by_segment`
  W40 (parcial, bajo el SL nuevo) da E[R]=+0.159 en 1m SHORT y +0.429 en
  2m SHORT, ambos muy por encima de la semana cerrada previa. **Pero 5m
  SHORT revierte con fuerza en los tres ángulos a la vez**:
  `realDeltaER=-0.277` (vs +0.567 predicho) en `prediction_scoreboard`,
  `segment_significance` PIERDE `survives_fdr10` hoy (CI90 cruza cero) y
  `decay_weekly_by_segment` W40 da E[R]=-0.197 PF=0.67 — la señal más
  clara y consistente de debilidad de todo el bus hoy, aunque con n
  todavía chico (39-55) por ser el TF de menor frecuencia. Ver
  `buy-retest.md` para el contraste con el lado LONG (los 3 TF LONG
  también revierten) y la decisión de no tocar el SL todavía. Resto de
  reglas (tier, Session Analyst) sin cambios de fondo salvo tier=B que
  pasa de casi-cero a positivo (+0.045, n=3367).
- 2026-09-28 (lunes): primer día hábil con dato nuevo genuino — la
  debilidad del viernes en los tres TF SHORT (1m con CI90 cruzando cero
  por primera vez) se recupera del todo, era ruido de fin de semana con
  dato viejo, no un cambio de régimen. **Bug encontrado y arreglado en
  `analyze.py`** (mismo fix que `buy-retest.md`): `eval_experiments()`
  nunca evaluaba experimentos `applied`. Primer resultado real
  antes/después del SL estructural (aplicado el sábado): **1m SHORT
  (n=33) sale con `realDeltaER=+0.567`, 4x lo predicho** — a favor en
  dirección pero con una magnitud demasiado grande para confiar con
  n=33 en un solo día, mientras 1m LONG (ver `buy-retest.md`) salió en
  dirección contraria el mismo día — el verdict agregado `confirmed` no
  se toma como definitivo todavía, se sigue vigilando por segmento.
  1m/RETEST/SHORT revisa levemente al alza su E[R] de 2026-W39 (dedup
  habitual, de -0.021 a -0.005, sigue siendo la primera semana no
  positiva del segmento pero menos marcada). Resto sin cambios de fondo.
- 2026-09-27 (domingo, REVISIÓN SEMANAL): `git pull` limpio. Fin de
  semana sin sesión CME nueva (n 6896→6897, +1). Tres decisiones de la
  revisión semanal (detalle en `reviews/2026-week-39.md`): (1) **el SL
  estructural se aplicó ayer en TradingView**, incluidos los 3 TF SHORT
  de este playbook — deja de ser propuesta; (2) **mejora permanente
  `rr1_threshold_cut_oos`**: hallazgo específico de este playbook, **2m
  SHORT se revierte fuera de muestra** (el patrón in-sample de 3+
  lecturas consistentes no sobrevive el test set aislado — el corte de
  `rr1` da E[R] negativo en las 4 lecturas), se retira como candidato de
  `sc_min_rr`; 1m SHORT queda direccionalmente a favor pero sin
  certificar (CI90 cruza cero, falta potencia); (3) `SHADOW_RULES_V1`
  actualizado a v2 (sin cambio para los TF SHORT, ya estaban incluidos en
  v1). Hallazgo de decaimiento: **1m/RETEST/SHORT cerró su primera semana
  con E[R] negativo desde que existe el bus** (W39: E[R]=-0.021, PF=0.96)
  sin caída de WR correspondiente — primera reversión de signo semanal de
  un segmento RETEST certificado en todo el bus, vigilar el cierre de
  2026-W40. La debilidad de los tres TF SHORT notada ayer sigue sin
  poder confirmarse ni descartarse por falta de dato nuevo (fin de
  semana) — el chequeo real llega mañana lunes, junto con los primeros
  trades con el SL nuevo ya aplicado.
- 2026-09-26 (sábado): **hallazgo principal del playbook**: los tres TF
  de SELL RETEST se debilitaron a la vez con el dato completo de
  2026-09-25 — 1m SHORT es el más afectado: su CI90 de E[R] cruza cero
  por primera vez ([-0.001,0.062]) aunque el flag `survives_fdr10` siga
  en `true`; por la regla compuesta de `agent-instructions.md` (FDR Y
  CI90 fuera de cero) esto significa que 1m SHORT deja de tratarse como
  certificado hoy, primera vez que pasa en este playbook. 2m y 5m SHORT
  también se debilitan (límites inferiores del CI90 bajan bastante) pero
  siguen sosteniendo el criterio completo. Sin indicio de problema de
  pipeline (`orphan_outcomes` estable 36→37) — se lee como una sesión de
  viernes floja para SHORT, no un cambio de régimen, pero se marca para
  vigilar la próxima corrida antes de decidir. La gestión con escalera
  (`managed_vs_naive`) y el SL estructural (`sl_origin_vs_layer`) NO
  comparten la debilidad — ambos siguen intactos o mejor que ayer en los
  tres TF, lo cual sugiere que el movimiento es del E[R] crudo/gestión
  ingenua, no de la señal en sí. `WAIT` en el cruce con Session Analyst
  volvió a terreno negativo (tercer vaivén en pocos días) — tratarlo
  como ruidoso, no como tendencia. Mismo incidente de repo que
  `buy-retest.md` (merge en vez de reset, ver ahí el detalle). Sin
  cambios en la propuesta de SL estructural ni en el gate de ejecución.
  Pendiente para la revisión semanal de MAÑANA domingo 2026-09-27: el
  criterio desactualizado del modo sombra Y ahora también confirmar si
  la debilidad de hoy en 1m/2m/5m SHORT persiste con el dato del fin de
  semana/lunes antes de tratarla como algo más que ruido de un día.
- 2026-09-25 (viernes): `git pull` con "forced update" habitual en
  `origin/main` (shallow clone, sin pérdida). Dato nuevo parejo
  (+302/+149/+45 en 1m/2m/5m). **5m SHORT suma su TERCERA lectura
  seguida con CI90 fuera de cero** (deja de tratarse como frágil, dos
  confirmaciones independientes desde el 09-23). 2m SHORT se fortalece
  bastante en `segment_significance` (límite inferior del CI90
  0.023→0.038) y en el SL estructural (delta 0.138→0.16, tercer día
  seguido sosteniendo su graduación del 09-23). El cruce con Session
  Analyst tiene un movimiento a vigilar: `WAIT` cruza a E[R] positivo
  (+0.013) por primera vez en varias corridas, aunque sigue muy por
  debajo de `GO` (+0.24) — no cambia el orden "GO mejor, WAIT peor" de
  este playbook. Sin cambios en la propuesta de SL estructural (6
  segmentos RETEST, sigue `proposed` sin `changeDate`) ni en el gate de
  ejecución (sigue en asesoría). El criterio del modo sombra que excluye
  `2m LONG`/`5m SHORT` sigue con la justificación desactualizada
  anotada ayer — pendiente para el domingo 2026-09-27.
- 2026-09-24 (jueves): dato nuevo parejo (+252/+109/+35 en 1m/2m/5m).
  Día de confirmación: los tres TF siguen certificando FDR sin
  reversiones, **5m SHORT suma su segunda lectura seguida con CI90
  fuera de cero** (deja de ser el hallazgo de un solo día del 09-23).
  El SL estructural se mantiene sólido en los tres TF, sin cambios en
  la propuesta de 6 segmentos. Hallazgo de método (ver detalle en
  `buy-retest.md`): el criterio del modo sombra que excluye a `2m LONG`
  y `5m SHORT` de la lista de segmentos elegibles quedó desactualizado
  frente a `segment_significance` de hoy — anotado para revisar en la
  revisión semanal del domingo 2026-09-27, no se cambia hoy. Autopsia
  de SL y cruce con Session Analyst sin cambios de orden. Sin cambios
  en el gate de ejecución (el segmento objetivo sigue siendo
  5m/RETEST/LONG, ver `buy-retest.md`).
- 2026-09-23 (miércoles): dato nuevo parejo (+228/+93/+43 en
  1m/2m/5m). **Hallazgo principal del playbook: `5m/RETEST/SHORT` deja
  de estar "al filo" y certifica de verdad** — el límite inferior del
  CI90 de E[R] cruza por encima de cero por primera vez (-0.001→0.012),
  cumpliendo el criterio compuesto completo (`survives_fdr10=true` Y
  CI90 que no cruza 0) que hasta ayer le faltaba. Tratar como lectura
  nueva y frágil (una sola confirmación) antes de generalizarla igual
  que 1m/2m. **Segundo hallazgo: el SL estructural en 2m SHORT también
  certifica con margen claro por primera vez** (CI90 límite inferior
  0.057→0.051 pero el delta se sostiene muy por encima del umbral de
  graduación) — se gradúa a la propuesta formal de `experiments.json`,
  que pasa de 5 a 6 segmentos junto con `buy-retest.md`. Con esto, los
  tres TF de SELL RETEST certifican FDR con CI90 fuera de cero
  simultáneamente por primera vez en este playbook. Autopsia de SL y
  cruce con Session Analyst sin cambios de orden. Sin cambios en el gate
  de ejecución (el segmento objetivo sigue siendo 5m/RETEST/LONG, ver
  `buy-retest.md`).
- 2026-09-23 (miércoles): dato nuevo parejo (+228/+93/+43 en
  1m/2m/5m). **Hallazgo principal del playbook: `5m/RETEST/SHORT` deja
  de estar "al filo" y certifica de verdad** — el límite inferior del
  CI90 de E[R] cruza por encima de cero por primera vez (-0.001→0.012),
  cumpliendo el criterio compuesto completo (`survives_fdr10=true` Y
  CI90 que no cruza 0) que hasta ayer le faltaba. Tratar como lectura
  nueva y frágil (una sola confirmación) antes de generalizarla igual
  que 1m/2m. **Segundo hallazgo: el SL estructural en 2m SHORT también
  certifica con margen claro por primera vez** (CI90 límite inferior
  0.057→0.051 pero el delta se sostiene muy por encima del umbral de
  graduación) — se gradúa a la propuesta formal de `experiments.json`,
  que pasa de 5 a 6 segmentos junto con `buy-retest.md`. Con esto, los
  tres TF de SELL RETEST certifican FDR con CI90 fuera de cero
  simultáneamente por primera vez en este playbook. Autopsia de SL y
  cruce con Session Analyst sin cambios de orden. Sin cambios en el gate
  de ejecución (el segmento objetivo sigue siendo 5m/RETEST/LONG, ver
  `buy-retest.md`).
- 2026-09-22 (martes): salto de dato grande y genuino (+1027 outcomes en
  todo el bus; +192/+74/+17 en 1m/2m/5m de este playbook). 1m y 2m
  siguen certificando FDR sin cambios de fondo (octava/undécima lectura).
  **5m marca `survives_fdr10=true` por primera vez pero con CI90 que
  todavía toca cero por abajo (-0.001)** — no se trata como certificación
  real hasta que el límite inferior quede claramente por encima de cero.
  El SL estructural en 2m SHORT tiene su mejor lectura hasta ahora
  (límite inferior del CI90 0.04→0.057) pero sigue sin alcanzar el
  umbral de graduación que ya cruzaron 1m LONG/SHORT, 2m LONG y 5m
  LONG/SHORT. Sin cambios en la propuesta formal de `experiments.json`.
- 2026-09-21 (lunes, primer día hábil con dato nuevo genuino tras el fin
  de semana, +10 pares en este playbook — volumen SHORT bajo hoy frente
  a LONG): mismo incidente de repo inofensivo de siempre. 1m suma su
  séptima lectura FDR seguida (n=2949, CI90=[0.021,0.098]) y 2m su
- 2026-09-22 (martes): salto de dato grande y genuino (+1027 outcomes en
  todo el bus; +192/+74/+17 en 1m/2m/5m de este playbook). 1m y 2m
  siguen certificando FDR sin cambios de fondo (octava/undécima lectura).
  **5m marca `survives_fdr10=true` por primera vez pero con CI90 que
  todavía toca cero por abajo (-0.001)** — no se trata como certificación
  real hasta que el límite inferior quede claramente por encima de cero.
  El SL estructural en 2m SHORT tiene su mejor lectura hasta ahora
  (límite inferior del CI90 0.04→0.057) pero sigue sin alcanzar el
  umbral de graduación que ya cruzaron 1m LONG/SHORT, 2m LONG y 5m
  LONG/SHORT. Sin cambios en la propuesta formal de `experiments.json`.
- 2026-09-21 (lunes, primer día hábil con dato nuevo genuino tras el fin
  de semana, +10 pares en este playbook — volumen SHORT bajo hoy frente
  a LONG): mismo incidente de repo inofensivo de siempre. 1m suma su
  séptima lectura FDR seguida (n=2949, CI90=[0.021,0.098]) y 2m su
  décima (n=1277, CI90=[0.016,0.128]), ambos sin sobresaltos. El SL
  estructural en los tres TF SHORT se mantiene sin reversión pero sin
  ningún ascenso de estado: **2m SHORT sigue sin alcanzar el umbral
  para promoverse** (delta 0.134, CI90 límite inferior prácticamente
  igual, 0.039→0.04) — a diferencia de **2m LONG, que sí se graduó hoy a
  candidato de la propuesta formal tras su tercera lectura consecutiva**
  (ver `buy-retest.md`); la asimetría LONG/SHORT en este experimento se
  mantiene. El patrón "CL se diluye en 1m SHORT" sigue mejorando cuarto
  día seguido (E[R] -0.517→-0.122→-0.029). Autopsia de SL y cruce con
  Session Analyst sin cambios de orden. Modo sombra suma su segundo día
  seguido batiendo al indicador crudo. Sin cambios de estado en el gate
  de ejecución ni en el experimento de SL (`proposed`, sin
  `changeDate`).
- 2026-09-20 (domingo, REVISIÓN SEMANAL, cierre de 2026-W38): primer fin
  de semana sin ningún archivo `signals/outcomes` nuevo (ver
  `buy-retest.md` para el detalle) — los +15 pares de este playbook son
  TIMEOUT forzado, sin trade real nuevo. Todas las métricas de outcome
  real quedan idénticas a ayer. Mejora permanente en `analyze.py`:
  primer borrador de `shadow_rules` (ver `buy-retest.md` y
  `reviews/2026-week-38.md`), que incluye los dos segmentos SHORT de
  este playbook que certifican FDR (1m y 2m). Revisión semanal completa
  de 2026-W38 en `reviews/2026-week-38.md`: sin cambios de dirección en
  ninguna regla condicional de este playbook.
- 2026-09-19 (sábado): mismo patrón de "forced update" en `origin/main`
  (verificado sin pérdida). Salto de dato grande (n 4498→4937, +439; el
  bus asentó de una vez los archivos de 2026-09-18). **Hallazgo más
  importante: el patrón "CL rinde mal en SELL RETEST 1m" que se venía
  endureciendo desde el 09-11 queda revertido** — con n casi
  cuatriplicado (96→271) el efecto se diluyó del todo (E[R]
  -0.517→-0.122) y `cross_instrument` pasa de `instrument-specific` a
  `universal` por primera vez; se retira la regla condicional candidata
  "evitar CL en 1m SHORT". El SL estructural en 2m SHORT tiene su mejor
  lectura hasta ahora (CI90 límite inferior 0.031→0.039) pero se
  mantiene un día más antes de promoverlo. 1m y 2m siguen certificando
  FDR sin sobresaltos (quinta y octava lectura seguida). En el cruce con
  Session Analyst, `WAIT` cruza a E[R] negativo por primera vez
  (+0.021→-0.009) — el patrón "GO mejor, WAIT peor" de SELL RETEST se
  acentúa, en contraste directo con `buy-retest.md` donde `WAIT` sigue
  siendo la mejor rama. Sin cambios de estado en el experimento de SL
  (`proposed`, sin `changeDate`).
- 2026-09-18 (viernes): mismo incidente de repo que `buy-retest.md`
  (`origin/main` reescrito río arriba, verificado sin pérdida). n
  4294→4498 (+204; 1m+109, 2m+49, 5m+46). **1m suma su cuarta
  confirmación FDR seguida** y 2m su séptima; 5m retrocede un paso en
  vez de acercarse a certificar (CI90 límite inferior -0.009→-0.013). El
  SL estructural sube en los tres TF: 1m a su undécima confirmación
  (delta 0.143→0.155), 2m a su mejor lectura hasta ahora (límite
  inferior del CI90 0.012→0.031, sigue sin promoverse) y 5m estable como
  el efecto más grande. **Hallazgo del día**: el patrón "CL rinde mal en
  SELL RETEST" se confirma con más fuerza en 1m (n casi se duplica,
  E[R] empeora a -0.517) pero se diluye en 2m/5m al crecer la muestra
  (ambos pasan a verdict `universal`) — la regla condicional candidata
  debe restringirse a 1m, no generalizarse a los tres TF como se venía
  sugiriendo. En el cruce con Session Analyst, `WAIT` retrocede de
  +0.038 a +0.021 mientras en `buy-retest.md` su rama `WAIT` vuelve a
  ser claramente la mejor — el patrón opuesto entre LONG y SHORT se
  reafirma tras el acercamiento pasajero de ayer. Sin cambios de estado
  en el experimento de SL (`proposed`, sin `changeDate`).
- 2026-09-17 (jueves): mismo incidente inofensivo de repo que
  `buy-retest.md` (HEAD detached, resuelto sin pérdida). Salto de dato
  grande (n 4022→4294, +272). **1m/RETEST/SHORT suma su TERCERA
  confirmación FDR seguida** y 2m su SEXTA; 5m mejora y se acerca a
  certificar por primera vez (CI90 límite inferior -0.033→-0.009). El SL
  estructural en 1m sube a su décima confirmación (delta 0.127→0.143).
  **Hallazgo del día**: la rama `WAIT` del cruce con Session Analyst
  cruza a E[R] positivo por primera vez (-0.023→+0.038, con +207 pares
  nuevos) — el patrón "GO mejor, WAIT peor" de SELL RETEST se mantiene en
  orden relativo pero se modera en términos absolutos, en paralelo a que
  `buy-retest.md` reporta hoy que su rama `AVOID` cruza a negativo por
  primera vez. A nivel global, `GO` certifica con significancia por
  primera vez junto a `WAIT` (ver `report.alerts` y `buy-retest.md`).
  `nearEdge=1` deja de estar congelado y sube fuerte con 6 señales
  nuevas. Sin cambios de estado en el experimento de SL (`proposed`, sin
  `changeDate`).
- 2026-09-16 (miércoles): "forced update" habitual de `origin/main`
  (shallow clone, sin pérdida). Dato nuevo moderado (n 3889→4022, +133).
  **1m/RETEST/SHORT sostiene `survives_fdr10=true` por SEGUNDO día
  seguido** — primera confirmación independiente de la certificación
  fresca de ayer; 2m suma su quinto día seguido certificando. El SL
  estructural en 2m SHORT sostiene su certificación "al filo" por segundo
  día (delta 0.117, límite inferior 0.011) sin fortalecerse todavía.
  Curiosidad de dato: CL tuvo CERO trades nuevos hoy en los tres TF de
  este playbook (cifras de `cross_instrument` idénticas a ayer) —
  probablemente solo ausencia de señales ese día, no un problema de
  pipeline (otros símbolos sí crecieron). Nada más accionable nuevo: día
  de confirmación, sin sorpresas de signo en ninguna métrica.
- 2026-09-15 (martes): otro "forced update" de `origin/main` al inicio
  (mismo patrón inofensivo de otras corridas). Salto de dato grande y
  genuino (n 3484→3889, +405). **Hallazgo más accionable del bus hoy:
  1m/RETEST/SHORT certifica `survives_fdr10=true` por primera vez**
  (CI90=[0.014,0.101]), a la vez que 2m sostiene su cuarta certificación
  seguida — primera vez que dos TF de este playbook certifican FDR
  simultáneamente. El SL estructural en 2m SHORT certifica por primera
  vez también (CI90=[0.014,0.223]) pero al filo, se trata como candidato
  débil, no se suma a la propuesta formal todavía. Nuevo patrón
  documentado: CL rinde mal en SELL RETEST en 1m, 2m y 5m a la vez
  (candidato a regla condicional cuando crezca la muestra en 2m/5m). Se
  confirma que el cruce con Session Analyst en SHORT es opuesto al de
  LONG (GO mejor, WAIT peor) — ver nota global en `buy-retest.md`.
- 2026-09-14 (lunes): `git pull` limpio. Salto de muestra chico (n
  3419→3484, +65), como en `buy-retest.md`. **`2m/RETEST/SHORT` sostiene
  `survives_fdr10=true` por TERCER día seguido** — sigue siendo la
  certificación FDR más duradera del bus. El SL estructural en 1m y 5m
  SHORT (propuestos ayer en la revisión semanal) se mantienen estables
  sin retroceso. Único movimiento de dato nuevo relevante del día: el
  cruce con Session Analyst en la rama `GO` de este segmento creció de
  n=76 a n=101 (+25) con E[R] subiendo de +0.193 a +0.304 — es el único
  lugar del cruce SA↔scalp de todo el bus (LONG y SHORT) que recibió
  señales nuevas hoy.

- 2026-09-13 (domingo, REVISIÓN SEMANAL): n 3227→3419 (+192; 1m+125,
  2m+53, 5m+14). Incidente menor de repo, ver `buy-retest.md`.
  **2m/RETEST/SHORT sostiene `survives_fdr10=true` por segundo día
  seguido** (CI90=[0.037,0.173]) — sigue siendo el segmento SHORT más
  confiable del bus. 1m pierde el "casi certifica" de ayer (CI90 vuelve a
  cruzar cero, [-0.008,0.087]). El SL estructural en 1m SHORT mejora de
  nuevo (delta 0.139→0.143, límite inferior del CI90 sube a 0.037) y se
  incluye en la propuesta formal de la revisión semanal de hoy (junto a
  1m LONG y 5m LONG/SHORT, ver `experiments.json` y
  `reviews/2026-week-37.md`); 2m SHORT queda fuera. `nearEdge=-1` deja de
  cambiar de signo por primera vez en 7 corridas. La autopsia de SL
  mantiene el mismo orden de causas por primera vez en varios días
  (RR-bajo > stop-en-el-mínimo > contra-estructura).
- 2026-09-12 (sábado, última corrida antes de la revisión semanal de
  mañana): n 2717→3227 (+510; 1m+337, 2m+119, 5m+54), sin incidentes de
  repo. **Hallazgo más accionable del bus hoy**: `segment_significance`
  de **2m/RETEST/SHORT certifica con `survives_fdr10=true`** por primera
  vez (CI90=[0.04,0.18], n=893) — segundo segmento de todo el dataset en
  lograrlo y el primero con muestra grande y usable (el otro, 5m/INV/LONG,
  tiene n=10). 1m queda al borde (CI90=[0.001,0.095], no cruza cero mas
  no sobrevive FDR). `sl_origin_vs_layer` en 1m SHORT deja de estar "al
  filo" (límite inferior del CI90 sube de 0.003 a 0.022); `tier=B` se da
  vuelta a positivo por primera vez en varios días. El cruce con Session
  Analyst (GO mejor, AVOID negativo) se sostiene por segundo día seguido
  sin revertirse — primera vez que no cambia de dirección de una corrida
  a otra.
- 2026-09-11 (viernes): n 2100→2717 (+617; 1m+389, 2m+177, 5m+51). Mismo
  incidente de repo que `buy-retest.md` (historia de `origin/main`
  reescrita, resuelto sin pérdida de datos). **`sl_origin_vs_layer` en 2m
  SHORT pierde la certificación "al filo" de ayer** (CI90 vuelve a cruzar
  cero) mientras 1m SHORT queda a un paso de perderla también (límite
  inferior baja a 0.003); 5m SHORT sigue siendo la lectura más sólida. El
  hallazgo más fuerte del bus de ayer (`AVOID` mejor que `GO` en Session
  Analyst) **se revierte casi por completo** en este segmento: `GO` pasa
  de E[R]=-0.221 a +0.193 y `AVOID` de +0.067 a -0.034 — la relación
  SA↔resultado-scalp queda oficialmente marcada como inestable, no como
  regla explotable (ver Cruce con Session Analyst arriba). `nearEdge=-1`
  cambia de signo por tercera vez en 5 corridas.
- 2026-09-11 (viernes): n 2100→2717 (+617; 1m+389, 2m+177, 5m+51). Mismo
  incidente de repo que `buy-retest.md` (historia de `origin/main`
  reescrita, resuelto sin pérdida de datos). **`sl_origin_vs_layer` en 2m
  SHORT pierde la certificación "al filo" de ayer** (CI90 vuelve a cruzar
  cero) mientras 1m SHORT queda a un paso de perderla también (límite
  inferior baja a 0.003); 5m SHORT sigue siendo la lectura más sólida. El
  hallazgo más fuerte del bus de ayer (`AVOID` mejor que `GO` en Session
  Analyst) **se revierte casi por completo** en este segmento: `GO` pasa
  de E[R]=-0.221 a +0.193 y `AVOID` de +0.067 a -0.034 — la relación
  SA↔resultado-scalp queda oficialmente marcada como inestable, no como
  regla explotable (ver Cruce con Session Analyst arriba). `nearEdge=-1`
  cambia de signo por tercera vez en 5 corridas.
- 2026-09-10 (jueves): salto grande de dato nuevo (+732, n 1368→2100).
  **Reversión de signo simultánea en casi todos los cortes**: los tres TF
  crudos pasaron de negativo a positivo; el gradiente de `nearEdge` que
  llevaba 4 revisiones estable se invirtió por completo (`edge=0` pasó de
  "peor rama, filtrar" a "mejor rama"); `tier=A+` se dio vuelta de
  E[R]≈0 a +0.185. Tratado explícitamente como volatilidad de muestra
  nueva, no como veredicto nuevo — vigilar 1-2 corridas más. En paralelo,
  el SL estructural (`sl_origin_vs_layer`) siguió certificando en los tres
  TF pero con deltas más chicos (2m quedó "al filo" con CI90 límite
  inferior 0.001). El cruce con Session Analyst (AVOID>GO) se mantiene
  fuerte por tercer día y ahora sale en `report.alerts` — candidato a
  formalizar en la revisión semanal del domingo si se sostiene; notable
  que la celda `GO` global quedó con cifras IDÉNTICAS a ayer (cero señales
  nuevas bajo GO en todo el bus pese al salto de +1203 pares totales).
- 2026-09-01: primera escritura con datos reales (n=3, todas GC 1m SHORT
  mismo día, 3/3 SL). Marcado explícitamente como no accionable por tamaño
  de muestra; se deja constancia de la posible correlación con el veredicto
  del Session Analyst para verificar cuando crezca la muestra.
- 2026-09-01 (tarde): refresco a n=5 (WR sube de 0% a 20%, sigue siendo el
  peor segmento). Coincide con el corte `aligned=1` — anotado como posible
  confusión de variables, a revisar cuando la muestra crezca. Hipótesis de
  cruce con Session Analyst se mantiene, sigue sin ser cuantificable.
- 2026-09-02: salto grande de muestra, n=5→123 (85× 1m, 28× 2m, 10× 5m).
  El segmento crudo por TF sigue sin significancia (`survives_fdr10=false`
  en los tres), pero aparece el primer hallazgo accionable real: el corte
  `nearEdge=1` vs `nearEdge=0` separa un E[R]=+0.326 (n=49) de un
  E[R]=-0.158 (n=61) — candidato fuerte para la revisión semanal si se
  sostiene 1-2 semanas más. `tier B` vs `tier C` muestra el mismo patrón
  (probable solape con `nearEdge`, sin confirmar independencia). Autopsia
  de SL: `RR-bajo` y `stop-en-el-minimo` empatados 22/44 como causa
  dominante — ninguna mitigada aún. Se descarta generalizar por símbolo:
  `cross_instrument` marca 1m y 2m como `instrument-specific`. Fix de bug
  en `analyze.py` (`news_context` crasheaba leyendo `market.json` del
  Session Analyst) aplicado hoy, sin impacto en estas métricas.
- 2026-09-02 (corrida formal del agente): salto de muestra n=123→222 (151×
  1m, 53× 2m, 18× 5m). **El 5m certifica por primera vez**
  (`survives_fdr10=true`, CI90=[0.372,1.0], WR 88.9%, E[R]=0.687, PF=7.19,
  n=18) — primer segmento del dataset con confianza estadística real,
  veredicto TOMAR. Se detecta y documenta una **anomalía fuerte**:
  `tier=A+` es el peor resultado del dataset (n=16, WR 6.2%, E[R]=-0.743,
  PF=0.21), aparentemente invertido — selecciona `rr1` alto y
  `nearEdge=-1`, ambos con signo negativo para P(TP1) según el modelo. Se
  recomienda a Jesús auditar la fórmula de tier A+ en Pine; no se propone
  cambio todavía (n<20). `managed_vs_naive` en 2m/SELL pasa a negativo por
  primera vez (delta -0.015, n=53) — vigilar. Autopsia de SL recalculada
  sin el cap de 60 filas que trunca `report.md` (RR-bajo y
  stop-en-el-mínimo empatados 40/94, estable vs revisión previa). Mejora
  permanente en `analyze.py`: se agregan los cortes cruzados
  `by_kindside_edge`/`by_kindside_tier`/`by_kindside_aligned` (pedido
  explícito de la nota anterior) — ya no se aproximan a mano. Además, se
  encontró y corrigió *de nuevo* el bug de `news_context` (el fix de la
  entrada anterior se había perdido: el histórico de git muestra que un
  `git pull` con "forced update" sobre `origin/main` reescribió la rama y
  un commit posterior reintrodujo el código viejo sin querer). Recordatorio
  para corridas futuras: no forzar push sobre `main`; si `git pull` reporta
  "forced update", revisar con cuidado que no se haya perdido trabajo antes
  de continuar.
- 2026-09-04: refresco n=589→687 (1m 356→412, 2m 165→191, 5m 68→84). El
  5m sigue perdiendo E[R] por tercera lectura seguida (0.687→0.088→0.03),
  confirmando que la certificación original (n=18) era varianza de muestra
  chica, no un edge que se está diluyendo con el tiempo. `sl_origin_vs_layer`
  en 1m pierde la certificación que tenía ayer (delta +0.328 CI90 no cruzaba
  cero → hoy delta +0.22 CI90=[-0.056,0.55] sí la cruza) — la propuesta en
  `experiments.json` sigue siendo válida solo para 5m con la muestra de hoy,
  hay que actualizarla antes de la revisión semanal. Primer corte de
  `cross_instrument` en 5m con n suficiente: `instrument-specific`
  (GC muy negativo con n=12, vigilar sin generalizar). Nota de proceso:
  `git pull` volvió a reportar "forced update" sobre `origin/main` al
  inicio de esta corrida — mismo problema recurrente que el 2026-09-02.
  Se verificó que `origin/main` traía todo el trabajo esperado antes de
  resetear la rama local `main` a `origin/main`; sin pérdida de trabajo,
  pero conviene que Jesús revise por qué el bus sigue reescribiendo la
  rama en vez de hacer fast-forward.
- 2026-09-03: salto de muestra fuerte n=222→589 (1m 151→356, 2m 53→165, 5m
  18→68). **El 5m pierde la certificación FDR que tenía** (E[R] 0.687→0.088,
  `survives_fdr10` true→false) — se documenta como lección de método: la
  certificación anterior con n=18 no sobrevivió al crecer la muestra,
  confirma que el piso de n y el FDR están bien calibrados y no hay que
  bajar la guardia con muestras chicas aunque el p-valor parezca bueno. La
  anomalía de `tier=A+` también se corrige: pasó de E[R]=-0.743 (n=16,
  "peor del dataset") a E[R]=+0.04 (n=54, en línea con B/C) — era en buena
  parte ruido de muestra chica; el mismo patrón SÍ persiste con fuerza en
  BUY RETEST (n=13, E[R]=-0.705), que se sigue vigilando por separado. 2m
  se pone negativo en crudo por primera vez (E[R] +0.087→-0.087) pero
  `managed_vs_naive` muestra que la escalera con parciales lo rescata
  (delta +0.111) — se corrige también el dato de la revisión anterior que
  decía que la gestión perdía en 2m (n=53 chico entonces). `cross_instrument`
  confirma `universal` en 1m y 2m — el filtro `nearEdge` generaliza bien
  por símbolo. Mejora permanente en `analyze.py`:
  `sl_post_mortem.causes_by_kind_side` (autopsia de SL por segmento sin cap
  de 60 filas, ya no se recalcula a mano) y corrección del label de alerta
  de `sl_origin_vs_layer` (decía "(2m/5m)" para el basis `retestBar` pero
  el Pine todavía no separa 1m SHORT en `retestBar2`, así que el agregado
  mezclaba los tres TF — el label ahora es neutral y el matiz por TF va en
  la alerta).
- 2026-09-05: **hallazgo de pipeline, no de trading**: se detectó y
  corrigió una pérdida real de datos — el commit `92917b8` había borrado
  1256 de 1280 señales de `signals/2026-09-03.jsonl` bajo el mensaje
  engañoso "heal 24 orphan signal(s)"; restaurado desde `f239309` sin
  pérdida (verificado línea por línea). n saltó de 687 a 772 en SHORT por
  esa restauración, no por señales nuevas. El 5m cruza a negativo por
  primera vez (E[R] 0.687→0.088→0.03→-0.007), confirmando que el "TOMAR"
  original con n=18 era ruido puro. `tier=B` se invirtió
  (E[R]=+0.02→-0.032) al restaurar el día que faltaba — se retira como
  regla activa. `cross_instrument` en 1m volvió de `universal` a
  `instrument-specific` (CL otra vez el peor símbolo). `sl_origin_vs_layer`
  en 1m RECUPERÓ la certificación que había perdido ayer (delta
  +0.22→+0.296, CI90 vuelve a batir cero) — y por primera vez también
  certificó en 1m LONG (ver `buy-retest.md`), así que el experimento
  `sl-retest-wick-2026-09-03` en `experiments.json` se amplió de "solo
  SHORT" a todo RETEST, marcado para confirmar el 2026-09-06 antes de
  tratarlo como asentado. Mejora permanente en `analyze.py`:
  `session_analyst_cross` — primera cuantificación real de la hipótesis
  "AVOID rinde peor" de `agent-instructions.md` (parsea GO/WAIT/AVOID de
  los planes pre-asia/pre-london/pre-ny por símbolo, cruza contra el
  resultado real por fecha+killzone+símbolo). Resultado, con n=885
  agregado de todo kind/side: AVOID rindió MEJOR que GO (E[R] +0.204 vs
  -0.273) — lo opuesto a la hipótesis original. Todavía sin desglose por
  segmento ni prueba de significancia; queda para la próxima revisión
  afinarlo antes de sacar conclusiones.
- 2026-09-06 (revisión semanal, domingo): **el mismo bug de "heal" volvió a
  borrar `signals/2026-09-03.jsonl` una segunda vez** (commit `0cf0a30`,
  deshaciendo el arreglo de ayer); restaurado de nuevo. Sin dato de mercado
  nuevo (CME cerrado el fin de semana) — n=772 y todas las cifras idénticas
  a 2026-09-05, lo que confirma que la recuperación de `sl_origin_vs_layer`
  en 1m/5m SHORT de ayer no era artefacto de la restauración (al restaurar
  hoy de nuevo el mismo archivo, el número no cambió). Mejora permanente en
  `analyze.py`: `file_integrity_check` — detecta automáticamente si algún
  `signals/outcomes/*.jsonl` encoge respecto al máximo visto antes. Ver
  `reviews/2026-week-36.md` para la revisión semanal completa (primera del
  bus).
- 2026-09-07 (lunes, festivo EE.UU. — Globex con volumen reducido):
  **primer día sin repetición del bug de "heal"**, dato genuinamente nuevo.
  n subió de 772 a 796 (465→479 en 1m, 214→221 en 2m, 93→96 en 5m).
  `sl_origin_vs_layer` en 1m SHORT creció de n=219 a n=229 con trades
  nuevos y el delta se mantuvo (+0.296→+0.283, CI90 sigue sin cruzar
  cero) — primera confirmación independiente real, igual que en
  `buy-retest.md`. `tier=B` se mantiene negativo con dato nuevo
  (-0.032→-0.04), confirma que la corrección de ayer no era ruido de la
  restauración. `tier=A+` tuvo su primer cambio de signo en varias
  revisiones (+0.003→-0.015, n=57→58) pero sigue siendo lectura de n
  chico. `decay_weekly` ya reporta una segunda semana (2026-W37, n=26
  todavía chico).
- 2026-09-08 (martes, primer día hábil completo post-feriado): salto de
  muestra grande n=796->1341 (1m 479->831, 2m 221->378, 5m 96->132).
  `sl_origin_vs_layer` en 1m SHORT se hizo MÁS fuerte con dato nuevo
  (delta 0.283->0.417, CI90 [0.2,0.644]); **2m SHORT certifica por
  primera vez** (delta 0.245, CI90 [0.035,0.466], ayer cruzaba cero) — ya
  las tres TF de SHORT certifican el SL estructural. `segment_significance`
  de 2m se revirtió (CI90 pasó de [-0.246,-0.001] a [-0.157,0.029], vuelve
  a cruzar cero) — mismo patrón de reversión por salto de muestra que en
  `buy-retest.md` 2m LONG, ver nota de método ahí. **Hallazgo mayor del
  día**: `session_analyst_cross` gana bootstrap CI90 por veredicto y
  desglose por kind/side (mejora permanente en `analyze.py`) — la
  hipótesis "AVOID rinde peor" de `agent-instructions.md` queda refutada
  con confianza estadística por primera vez (AVOID E[R]=+0.183 CI90 no
  cruza cero n=350; GO E[R]=-0.273 CI90 no cruza cero n=121); nuevo
  chequeo en `material_alerts` para que salga en `report.alerts`. Nota de
  proceso: `git pull` mostró "forced update" de nuevo (rama local vieja);
  resuelto con `git reset --hard origin/main` sin pérdida de trabajo.
- 2026-09-09 (miércoles): día de confirmación, no de dato nuevo (ver
  `buy-retest.md` para el detalle del pipeline) — +27 pares, todos
  TP/TIMEOUT, cero SL nuevos (422/1m, 192/2m, 59/5m idénticos a ayer). La
  mayoría de las métricas coinciden a 2-3 decimales con ayer. La excepción
  es `session_analyst_cross`: el `n_matched` saltó de ~1306 a 1551
  (+245, mucho más que los 69 pares nuevos de todo el bus — el join por
  fecha+killzone+símbolo recuperó cruces de días previos que antes no
  encontraban plan de Session Analyst). Con más muestra el hallazgo se
  sostiene y se afina: `AVOID` E[R]=+0.175 CI90=[0.085,0.267] n=452, `GO`
  E[R]=-0.196 CI90=[-0.301,-0.08] n=219 (CI mucho más angosto que ayer). En
  RETEST/SHORT la celda `GO` pasó de n<5 (no reportable) a n=40
  E[R]=-0.221 — primera vez con muestra útil, mismo sentido que el
  agregado.
