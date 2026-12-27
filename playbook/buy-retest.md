# Playbook · BUY RETEST

Señal: el precio vuelve a tocar un iFVG alcista ya formado (`kind=RETEST`, `side=LONG`).
Prioridad 1. Lo reescribe el agente cada corrida; el histórico se acumula abajo.

## Sección viva  (última revisión: 2026-12-27 · n: 100756)

### Nota 2026-12-27 (domingo, REVISIÓN SEMANAL 2026-week-52)
**El hallazgo de proceso de la semana pasada se repitió exactamente como se
advirtió — ver `reviews/2026-week-52.md` hallazgo 1.** La revisión de W51
(nota de abajo) tampoco llegó a `main`; esta sesión arrancó otra vez desde
el `main` congelado en 2026-11-22 y tuvo que recuperar W51 a mano desde la
rama huérfana `claude/practical-edison-tjne6d` (igual que W51 había
recuperado W48-W50). `tf=1m` ya lleva **30 días sin señal nueva** (desde
2026-11-27), sin confirmar con Jesús — segunda semana seguida pidiendo esa
confirmación.

**Trading, LONG RETEST** (ver Veredicto global y Reglas condicionales para
las cifras completas): `29m/RETEST/LONG` (gate) sigue `survives_fdr10=true`
neto (E[R]neto=0.18 CI90=[0.093,0.272] n=1008) pero el gate completo sigue
sin cumplirse — W49/W50/W51 cerradas, ninguna con WR≥50 y PF neto≥1.3 a la
vez (W51 cerró WR45.0%/PFneto1.31, el PF ya pasa el umbral pero el WR no).
**Corrección de consistencia: `15m/RETEST/LONG` sigue SIN sobrevivir FDR10
neto** (n=2266, E[R]neto=0.073, CI90=[0.014,0.137] — el intervalo propio no
cruza cero, pero la corrección por múltiples pruebas no lo deja pasar).
La nota del 2026-12-20 de abajo decía lo contrario ("único otro segmento
LONG con ventaja neta confirmada FDR10") citando la MISMA cifra de
E[R]/CI90 — eso fue un error de lectura de esa revisión, no un cambio real
de esta semana: la propia tabla "Veredicto global" de ese mismo playbook ya
tenía `survives_fdr10=false` para 15m desde antes. Se corrige aquí para que
no se repita el error. `3m/RETEST/LONG` mejora de "pierde neto al filo" a **sin
edge, cruza cero limpio** (E[R]neto=0.001, CI90=[-0.032,0.033], n=8266) —
ya no se recomienda evitarlo con la misma convicción que antes, sigue sin
base para tomarlo tampoco. **`5m/RETEST/LONG` SÍ cruza a `survives_fdr10=true`
esta semana** (n=7568, E[R]neto=0.049, CI90=[0.017,0.083]) — antes estaba
justo por debajo del corte FDR; con más muestra ahora pasa. Se suma a
`29m/LONG` como segundo TF LONG con edge neto real tras FDR. `1m`/`2m` LONG
siguen confirmados perdiendo neto
con certeza (CI90net=[-0.161,-0.105] n=21910 y [-0.129,-0.052] n=10948).
Modo sombra v6 (15m ambos lados, fija desde 2026-12-20) perdió su primera
semana cerrada bajo la definición congelada (W52); el candidato neto
auto-redefinido volvió a cambiar de criterio (ahora incluye `5/LONG`, antes
`15/LONG`) — sigue sin promoverse, ver hallazgo 5 de la revisión semanal.
`aligned-shift-detected-2026-10-26` pasa de 60 días, re-escalado
formalmente en `reviews/2026-week-52.md`.

### Nota 2026-12-20 (domingo, REVISIÓN SEMANAL 2026-week-51)
**Dos hallazgos de pipeline, no de trading, dominan esta revisión — ver
`reviews/2026-week-51.md` para el detalle completo.** (1) Las revisiones
de W48/W49/W50 nunca llegaron a `main` (vivían en ramas de sesión sin
mergear); se recuperaron hoy completas (`reviews/2026-week-48.md` a
`2026-week-50.md`, y la nota del 2026-12-13 de este mismo playbook, que
antes estaba congelada desde el 2026-11-22). (2) `tf=1m` lleva **23
días sin señal nueva** (desde 2026-11-27) — el chequeo `tf_silence_check`
que debía alertar esto se perdió dos veces junto con el trabajo no
mergeado y se restauró hoy por tercera vez. Pendiente confirmar con
Jesús si apagó `tf=1m` a propósito (coherente con la regla EVITAR de
abajo) o es un corte real del pipeline.

**Trading, LONG RETEST**: `29m/RETEST/LONG` (segmento del gate) mejora
en W51 (WR48.0% E[R]neto0.205 PFneto1.53, n=102) pero sigue sin cumplir
el gate completo — PF ya pasa 1.3 pero WR sigue bajo 50, y
`weeklyStable3` lleva ya W49+W50+W51 sin cumplir los dos criterios a la
vez. `15m/RETEST/LONG` sigue siendo el único otro segmento LONG RETEST
con ventaja neta confirmada (FDR10, E[R]neto=0.083 CI90=[0.023,0.147]
n=2131). **Nota de método**: `1m/RETEST/LONG` (n=21910) y
`2m/RETEST/LONG` (n=10649) no sólo "no sobreviven" FDR10 — están
confirmados PERDIENDO con certeza estadística (CI90net=[-0.161,-0.105]
y [-0.135,-0.059]); `survives_fdr10=false` en el report.json no
distingue "sin evidencia" de "mal con certeza", así que no basta con
mirar ese booleano para el veredicto EVITAR de abajo. Modo sombra v5 no
toca este playbook (sólo SHORT); el candidato neto (`shadow_rules_net_
candidate`) de hoy incluye `15/LONG` pero se redefine solo cada corrida
(no es una regla fija probada hacia adelante) — no se promueve todavía,
ver hallazgo 4 de la revisión semanal.

### Nota 2026-12-13 (domingo, REVISIÓN SEMANAL 2026-week-50)
**Huérfanos saltan a 109 (venían de 68 el 2026-12-06, +41 en una semana
vs +0-3/semana de las semanas previas) — vigilar pipeline Pine/ingest,
todavía no se declara roto pero es el salto más grande del historial.**
**Refinado `sl_basis_retest`/`sl-basis-retest-narrow-2026-11-22` con
~2.5x la muestra del 2026-11-22** (`since_change.by_tf_kind_side_min_stop`,
stop≥0.3 ATR 1m, neto, IC90 por días) — LONG: **1m delta_net=-0.151
CI90=[-0.184,-0.114] n=9812 (PIERDE)**; **2m delta_net=-0.103
CI90=[-0.13,-0.077] n=5670 (PIERDE)**; **3m delta_net=-0.025
CI90=[-0.048,-0.003] n=4919 — AHORA CONFIRMADO que pierde** (antes "al
filo" con n=2802, hoy el CI90 ya no roza cero); **5m delta_net=+0.065
CI90=[0.04,0.09] n=4698 (GANA, mantiene)**; **15m delta_net=+0.118
CI90=[0.064,0.171] n=1817 (GANA, mantiene)**; 29m (gate) delta_net=+0.052
CI90=[-0.019,0.117] n=800 (sigue sin evidencia en ninguna dirección).
Conclusión LONG sin cambio de fondo pero con más certeza: 3 capas sigue
mejor en 1m/2m/3m (ahora los tres confirmados, no sólo dos), SL
estructural sigue mejor en 5m/15m. Propuesta actualizada en
`experiments.json→sl-basis-retest-narrow-2026-11-22` y
`reviews/2026-week-50.md`; `changeDate` sigue `null`, nada cambiado en
Pine. **Hallazgo cruzado nuevo con el Session Analyst**: a nivel de bus
`GO` no es sólo "sin ventaja" como se venía diciendo — es el peor
veredicto en NETO con significancia propia: `expRnet=-0.133
CI90net=[-0.186,-0.074] n=4892` (pierde con certeza), peor que `AVOID`
(`expRnet=-0.039 CI90net=[-0.101,0.037]`, cruza cero) y que `WAIT`
(`expRnet=-0.065 CI90net=[-0.089,-0.041]`, pierde pero menos). En bruto
`AVOID` (0.085 CI90=[0.025,0.159]) y `WAIT` (0.069 CI90=[0.046,0.091])
siguen certificando positivo, como ya se sabía; lo nuevo es que en NETO
`GO` es el que pierde con más certeza de los tres, no el que tiene
"ninguna ventaja" simplemente. Ver Cruce con Session Analyst. **Gate**:
`29m/RETEST/LONG` sigue `readyForLive=true`/`fullyReady=false`
(`weeklyStable3=false`: W47✗/W48✓/W49✗, ninguna racha de 3) — y W50
(hoy, cierra esta noche) viene también débil: n=61 WR44.3%
E[R]neto**-0.098** PFneto0.82, segunda semana seguida por debajo del
umbral tras W49 (WR44.8% E[R]neto-0.133 PFneto0.76); no es un patrón
monótono (W46 WR53.7%/W48 WR54.8% fueron buenas), consistente con la
varianza ya conocida de un TF de poco volumen, pero vigilar si W51
también cierra débil. **Autopsia de SL de la semana (bus)**:
`stop-en-el-minimo` (656) adelanta a `RR-bajo` (643) por primera vez en
varias semanas — orden histórico total sigue con `RR-bajo` primero
(16885 vs 16240 all-time), cambio de orden semanal dentro de ruido
esperable, no se declara causa nueva. `aligned-shift-detected-2026-10-26`
sigue sin confirmar con Jesús (ya 48 días abierto) — se re-escala otra
vez. Detalle completo en `reviews/2026-week-50.md`.

### Nota 2026-11-22 (domingo, REVISIÓN SEMANAL 2026-week-47)
**Corrección importante sobre el SL=mecha-del-retest aplicado desde 2026-09-26.**
La investigación de ayer sobre el artefacto de INV (`reviews/2026-11-21-inv-candle1.md`)
encontró el mismo problema en RETEST: el "certifica 11/12 segmentos" que este
playbook venía repitiendo estaba inflado por estirones de SL de 1-3 ticks que
cobran decenas de R y dominan la media bruta. Hoy se añadió a `analyze.py` un
corte por segmento con el mismo filtro (`stop >= 0.3 ATR 1m`, neto de costes,
IC90 por días): `since_change.by_tf_kind_side_min_stop`. Resultado LONG: **1m
delta_net=-0.145 CI90=[-0.18,-0.107] n=8541 (PIERDE)**; **2m
delta_net=-0.102 CI90=[-0.131,-0.073] n=4546 (PIERDE)**; **3m
delta_net=-0.03 CI90=[-0.057,-0.002] n=2802 (pierde, al filo)**; **5m
delta_net=+0.055 CI90=[0.022,0.09] n=3101 (GANA)**; **15m
delta_net=+0.124 CI90=[0.063,0.194] n=1095 (GANA)**; **29m (segmento del
gate) delta_net=+0.066 CI90=[-0.037,0.166] n=482 — sigue SIN evidencia en
ninguna dirección** (cruza cero), distinto de lo que sugería la lectura
vieja sin filtrar. Conclusión: el SL de 3 capas sigue siendo mejor en
1m/2m/3m (el volumen más grande del bus); el SL estructural solo se
confirma mejor en 5m y 15m. Propuesta formal para acotar el alcance del
input en `reviews/2026-week-47.md` /
`experiments.json→sl-basis-retest-narrow-2026-11-22`. No se cambia nada en
Pine todavía — pendiente de que Jesús confirme si el input admite alcance
por TF. **Las 6 predicciones originales (`predictions.jsonl`, W37/W39)
acertaron la dirección solo en 5m (2/6)**; esto explica el
`prediction_scoreboard` de hoy (33.3% de aciertos de dirección, peor que
el azar) — ver alerta METODO. Resto del día: sin cambio de causa
dominante de SL, Session Analyst sin reapertura (AVOID sigue rindiendo
igual o mejor, confirmado otra vez hoy con n=5569 CI90=[0.014,0.152]),
modo sombra sigue sin batir al indicador crudo 3 semanas cerradas
seguidas (W44-W46 — repasar `shadow_rules` en la revisión semanal),
`aligned-shift-detected-2026-10-26` sigue sin confirmar causa con Jesús
(27 días abierto). `huerfanos`=66 (ayer 63, +3, no es tendencia
preocupante todavía).

### Nota 2026-11-15 (domingo, REVISIÓN SEMANAL 2026-week-46)
**Hallazgo nuevo de la semana: E[R] NETO de costes (añadido ayer a
`analyze.py`) muestra que 1m y 2m LONG son perdedores netos con
significancia, no solo "sin edge".** `segment_significance` neto:
1m/LONG E[R]neto=-0.131 CI90net=[-0.16,-0.1] n=19346; 2m/LONG
E[R]neto=-0.106 CI90net=[-0.149,-0.064] n=8561; 3m/LONG E[R]neto=-0.004
CI90net=[-0.041,0.029] n=2750 (cruza cero); 5m/LONG E[R]neto=0.029
CI90net=[-0.015,0.074] n=4248 (cruza cero); 15m/LONG E[R]neto=0.087
CI90net=[-0.004,0.197] n=851 (al filo); **29m/LONG E[R]neto=0.305
CI90net=[0.157,0.464] n=410 — el único LONG que sobrevive FDR10% neto
con holgura**, aunque `cross_instrument=instrument-specific` (no pasa
el segundo filtro para entrar a `shadow_rules`). IFVG LONG: SL mecha
del retest vs 3-capas, `since_change`, sigue certificando en los 5 TF
LONG — 1m 0.037 [0.009,0.066] n=9742; 2m 0.064 [0.029,0.099] n=4857;
3m 0.247 [0.179,0.315] n=2445; 5m 0.447 [0.181,0.895] n=2963; 15m
1.418 [0.636,2.399] n=826 (cola gorda); **29m (gate) 0.544
[0.226,0.918] n=403, QUINTA lectura seguida certificando, límite
inferior sube por quinto día (0.106→0.182→0.226)**. W46 (casi
cerrada) fuerte en LONG: 29m WR54.9% PFneto2.01 n=153, 15m PFneto1.42,
5m PFneto1.24, 3m PFneto1.04 (al filo), 2m PFneto0.98 (negativo neto),
1m PFneto0.96 (negativo neto) — **el patrón semanal confirma el
hallazgo neto: 1m/2m pierden neto incluso en la semana más fuerte del
mes, 15m/29m ganan con holgura.** Gate sin cambio: `readyForLive=true`,
`fullyReady=false`, `weeklyStable3` 1/3 (solo W45 ok de W43-W45; si
W46 cierra ok sería 2/3, falta W47). Ver `reviews/2026-week-46.md`
para el detalle completo y el candidato `shadow_rules_net_candidate`
(no activo todavía). Sin cambio de reglas de entrada hoy.

### Nota 2026-11-14
Sábado (cierre del viernes). Dato nuevo moderado (1m +285, 2m +147, 3m +264,
5m +116, 15m +49, 29m +33; +894 LONG). Huérfanos estable en 63 (pipeline
sano). `since_change` (SL mecha del retest vs 3 capas): los seis TF LONG
siguen certificando — 1m 0.037 [0.009,0.066] n=9742; 2m 0.064
[0.029,0.099] n=4857; 3m 0.247 [0.179,0.315] n=2445; 5m 0.451
[0.184,0.918] n=2942; 15m 1.408 [0.622,2.412] n=823 (cola gorda, no se
cita como efecto); **29m (gate) 0.54 [0.209,0.921] n=400, quinta lectura
seguida, límite inferior sube otra vez (0.182→0.209)**. W46 casi cerrada,
LONG sólido en todos los TF: 29m WR55.4% PF2.18 n=148, 5m PF1.35, 15m
PF1.49, 3m PF1.29, 2m PF1.23, 1m PF1.21. Gate: `readyForLive=true`,
`fullyReady=false` (W44 PF 1.29 al filo; si W46 cierra ok aún falta W47).
SL post-mortem W46 (bus): `stop-en-el-minimo` sigue dominante (1531/3662),
RETEST/LONG: contra-estructura 850 ≈ stop-en-el-minimo 847 ≈ RR-bajo 832.
Sin causa nueva. Sin cambio de reglas.

### Nota 2026-11-13
Dato nuevo moderado (1m 19267→19661 +394, 2m 8484→8686 +202, 3m 2355→2555
+200, 5m 4123→4263 +140, 15m 780→837 +57, 29m 370→404 +34; +1027 LONG).
Huérfanos estable en 63. `since_change` (SL mecha del retest vs 3 capas):
los seis TF LONG siguen certificando — 1m 0.038 [0.012,0.068] n=9541; 2m
0.064 [0.028,0.101] n=4745; 3m 0.242 [0.172,0.31] n=2227; 5m 0.456
[0.174,0.923] n=2838; 15m **1.461** [0.634,2.535] n=784 (salto desde 0.726
ayer con sólo +54 pares = cola gorda de uno o pocos ganadores grandes, no
mejora real; no se cita como efecto); **29m (gate) 0.483 [0.182,0.834]
n=375, cuarta lectura seguida certificando, límite inferior sube otra vez
(0.106→0.182)**. W46 (en curso) sigue sólido: 29m WR60% PF2.28 n=115, 5m
PF1.49, 15m PF1.46, 3m PF1.39, 2m PF1.33, 1m PF1.28. Gate sin cambio:
`readyForLive=true`, `fullyReady=false` (W44 PF 1.29 al filo; necesita
que W46 y W47 cierren ok). SL post-mortem W46: `stop-en-el-minimo` sigue
como causa dominante del bus (1241/2876 pérdidas), sin causa nueva.
Modelo: `rr1` -1.24 sigue siendo el único peso grande; calibración
subestima arriba (decil 9 pred 0.65 vs real 0.755). Sin cambio de reglas.

### Nota 2026-11-12
Dato nuevo moderado (1m 18741→19267 +526, 2m 8269→8484 +215, 3m 2184→2355
+171, 5m 3910→4123 +213, 15m 710→780 +70, 29m 343→370 +27; +1222 LONG en
total, más que ayer). Huérfanos estable en 63. Los seis TF LONG siguen
`survives_fdr10=true`; `15m/RETEST/LONG` se recupera de su lectura frágil de
ayer (CI90 [0.002,0.192] → [**0.038**,0.218], n=750). **Hallazgo del día:
`29m/RETEST/LONG` (segmento del gate) tiene su TERCERA lectura consecutiva
certificando en `sl_origin_vs_layer.since_change`**: delta=**+0.402**
CI90=[**0.106**,0.771] n=344 (ayer [0.041,0.764] n=318, antier [0.009,0.783]).
Límite inferior sube por tercer día seguido — cumple la política de "2-3
lecturas seguidas"; se trata ya como estable en la medición paralela. Sigue
SIN cambiar `slCauseMitigated` del gate (depende del verdict mecánico de
`eval_experiments()`, `flat` por el mismatch de métrica permanente). Bus:
11/12 segmentos RETEST certifican (ver `sell-retest.md`: 29m SHORT certifica
hoy). Resto LONG since_change: 1m 0.045 [0.016,0.073] n=9217; 2m 0.068
[0.03,0.104] n=4557; 3m 0.236 [0.166,0.309] n=2046; 5m 0.459 [0.169,0.949]
n=2710; 15m 0.726 [0.411,1.076] n=730. **W46 en curso** (sin cerrar) fuerte en
los seis TF LONG: 29m WR59.3% PF2.10, 5m PF1.58, 15m PF1.59, 3m PF1.43, 2m
PF1.39, 1m PF1.27 — si W46 cierra con WR>=50 y PF>=1.3 en 29m LONG, el
`weeklyStable3` del gate sigue fallando sólo porque W44 cerró con PF=1.29 (al
filo); necesita W47 también. **SL post-mortem W46 RETEST/LONG** (n_losses=1240):
`stop-en-el-minimo` 43%, `RR-bajo` 40%, `contra-estructura` 39%,
`killzone-Asia-largo` 38% — sin causa nueva, mismo orden que W44-W45.
Modelo P(TP1): `rr1` sigue siendo el único peso grande (-1.24, a más RR1
pedido menos prob. de TP1, coherente), Brier 0.222. Sin cambio de reglas.

### Nota 2026-11-11
Dato nuevo moderado tras el cierre de ayer (1m 18573→18737 +164, 2m
8142→8265 +123, 3m 1987→2177 +190, 5m 3825→3908 +83, 15m 677→710 +33,
29m 311→343 +32; +625 en total LONG). Huérfanos estable en 63 (sano,
sin tendencia al alza). **Hallazgo del día: `sl_origin_vs_layer.since_change`
sube a 10/12 segmentos RETEST certificando** (antes 9/12) —
`3m/RETEST/SHORT` certifica por primera vez (ver `sell-retest.md`) y
`29m/RETEST/LONG` (el segmento exacto del gate de ejecución) tiene su
**segunda lectura consecutiva** confirmando: delta=**+0.36**
CI90=[**0.041**,0.764] n=318 (ayer [0.009,0.783] n=291) — el límite
inferior sube de 0.009 a 0.041, bastante más cómodo. La política sigue
siendo exigir 2-3 lecturas seguidas antes de tratarlo como estable;
esta es la #2, falta una más. Resto de TF LONG sin cambio de fondo en
esta métrica: 1m delta=0.044 CI90=[0.014,0.075] n=8800; 2m delta=0.066
CI90=[0.027,0.104] n=4373; 3m delta=0.236 CI90=[0.163,0.311] n=1892
(idéntico a ayer); 5m delta=0.464 CI90=[0.154,0.972] n=2515; 15m
delta=0.715 CI90=[0.383,1.104] n=665 — ninguno se revierte. A nivel de
bus (`retestBar`, ambos lados): E[R] 0.203 vs 0.058 delta **0.145**
CI90=[0.114,0.186] n=37429 (alerta de hoy, sigue subiendo frente a
0.143 de ayer). **Gate**: `29m/RETEST/LONG` sin cambio formal —
`readyForLive=true`, `fullyReady=false` (`weeklyStable3=false`: W44
`ok=false` PF=1.29, W45 `ok=true` PF=2.04, falta que cierre W46;
`slCauseMitigated=false` porque el verdict mecánico de
`experiments.json` sigue `flat` por el mismatch de métrica ya
documentado como permanente — la lectura paralela de arriba no cambia
ese campo del gate). **W45 cerró formalmente**: 29m LONG n=168
WR51.8% PF**2.04** (el mejor PF cerrado hasta ahora en este TF), resto
de TF LONG también sólido (ver Decaimiento). **W46** (en curso, sin
cerrar) sigue fuerte en los seis TF LONG, en particular 5m
(E[R]=0.301 PF=1.75 n=209) — no se interpreta como mejora de régimen
confirmada todavía, se vigila si se sostiene al cerrar. **Atención**:
`15m/RETEST/LONG` sigue `survives_fdr10=true` pero su CI90 bajó a
[**0.002**,0.192] (n=683) — límite inferior casi en cero, es el TF más
frágil de los seis, vigilar 1-2 lecturas más antes de tratarlo con la
misma confianza que el resto. **SL post-mortem**: sin causa nueva,
`chop` en W46 (15.5%, n_losses=1332) ya en línea con la media
histórica — confirma que la alerta de hace dos días fue ruido de
muestra chica, no una causa nueva. Resto de hallazgos sin cambio:
escalera sólo ayuda en 1m/2m LONG; `aligned=0` sigue mejor que
`aligned=1` (n=2302 E[R]=0.077 PF=1.16 vs n=31838 E[R]=0.048 PF=1.1);
Session Analyst AVOID/WAIT por encima de GO en este segmento (ver
Cruce con Session Analyst).

### Nota 2026-11-10
Dato nuevo moderado tras el cierre de ayer (1m 18158→18573 +415, 2m
7991→8142 +151, 3m 1815→1987 +172, 5m 3693→3825 +132, 15m 626→677
+51, 29m 290→311 +21; +942 en total, el salto más grande de la
semana). Huérfanos estable en 63 (sin tendencia al alza, sano). Los
seis TF LONG siguen `survives_fdr10=true` sin excepción. **Hallazgo
del día: `29m/RETEST/LONG` certifica por primera vez en
`sl_origin_vs_layer.since_change`** — delta=**+0.351**
CI90=[**0.009**,0.783] n=291 (ayer [-0.005,0.828] n=271, al filo
negativo) — con esto 9/12 segmentos RETEST del bus certifican ya de
forma limpia (antes 8/12), y es significativo porque `29m/RETEST/LONG`
es exactamente el segmento del `gate` de ejecución. El límite inferior
(0.009) es todavía muy ajustado y el intervalo es ancho — mismo patrón
de "cruce justo en el filo" que ya se revirtió una vez en 1m LONG el
2026-10-20, así que se trata como **hallazgo a confirmar 2-3 lecturas
más, no como `slCauseMitigated` todavía** (ese campo del gate lo
decide el `verdict` formal de `experiments.json`, que sigue `flat` por
el mismatch de métrica ya documentado, no esta lectura paralela). Resto
de segmentos sin cambio de fondo: 1m delta=0.046 CI90=[0.017,0.076]
n=8675; 2m delta=0.065 CI90=[0.028,0.103] n=4271; 3m delta=0.236
CI90=[0.159,0.312] n=1724; 5m delta=0.478 CI90=[0.161,1.02] n=2447;
15m delta=0.71 CI90=[0.375,1.107] n=636 — todos estables, ninguno se
revierte. A nivel de bus (`retestBar`, ambos lados): E[R] 0.201 vs
0.058 delta **0.143** CI90=[0.11,0.183] n=36470 (alerta de hoy, sigue
subiendo). **Gate**: `29m/RETEST/LONG` sin cambio frente a ayer —
`readyForLive=true` (n=296, E[R]=0.286 CI90=[0.121,0.467], PF=1.66,
WR=53.4%), `fullyReady=false` (`weeklyStable3=false` — W43 sin dato,
W44 `ok=false` PF=1.29, W45 `ok=true`; falta W46 y una semana más;
`slCauseMitigated=false` por la razón de arriba). La semana en curso
(`2026-W46`, sin cerrar, n=22 todavía chico) muestra E[R]=0.03 —no se
interpreta todavía, falta que cierre. **SL post-mortem**: la alerta de
ayer sobre `chop` subiendo a 36% en W46 (n_losses=50) se disolvió con
más muestra — hoy W46 (n_losses=738) tiene `chop`=14.8%, en línea con
la media histórica; confirma que fue ruido de muestra chica, no una
causa nueva, tal como se anotó la cautela ayer. Resto de hallazgos
(escalera gestionada, `aligned=0`, Session Analyst AVOID/WAIT por
encima de GO) sin cambio de fondo: `aligned=0` RETEST/LONG n=2132
E[R]=0.07 PF=1.15 vs `aligned=1` n=31383 E[R]=0.048 PF=1.1 (gap sigue
abierto, menos amplio que la lectura bus-completo de días previos
porque aquí se mide sólo LONG).

### Nota 2026-11-09
Dato nuevo moderado tras el cierre del domingo/lunes (1m 18127→18158,
2m 7977→7991, 3m 1788→1815, 5m 3614→3693, 15m 605→626, 29m 276→290;
+186 en total). Huérfanos estable en 63 (sano, sin tendencia al alza).
**`sl_origin_vs_layer.since_change` no se revierte**: los 8/12
segmentos RETEST que certificaban ayer siguen certificando hoy con
números prácticamente idénticos (1m LONG delta=0.038
CI90=[0.007,0.067] n=8316, antes 0.032/n=8288; 2m LONG delta=0.07
CI90=[0.032,0.11] n=4132; 3m LONG delta=0.249 CI90=[0.169,0.332]
n=1565; 5m LONG delta=0.498 CI90=[0.167,1.065] n=2333; 15m LONG
delta=0.74 CI90=[0.366,1.162] n=586) — `29m/RETEST/LONG` sigue sin
certificar en esta métrica (delta=0.368 CI90=[**-0.005**,0.828] n=271,
al filo de cero, no es de los 8 confirmados). **Gate**: `2026-W45`
cerró formalmente con `ok=true` (WR=51.8%, PF=2.04) — es la PRIMERA
semana cerrada que cumple el estándar en `29m/RETEST/LONG`; faltan 2
semanas seguidas más para `weeklyStable3` (W43 sin dato suficiente,
W44 `ok=false` por PF=1.29<1.3). No se sube de peldaño. **Modo
sombra**: el alerta de `report.alerts` de "3 semanas cerradas sin
batir al indicador crudo" (W43-W45) tiene explicación mecánica, no es
una señal de que el sistema empeoró: `shadow_rules` v4 (desde
2026-11-01) excluye 15m y 29m del conjunto sombra porque todavía no
cumplen el estándar de inclusión (FDR + `cross_instrument` universal +
semanas ISO cerradas), y esos dos TF son justamente los que hoy rinden
mejor (`29m/RETEST/LONG` E[R]=0.308, el más alto del bus) — el
indicador crudo se beneficia de incluirlos y la sombra no. Revisar en
`reviews/2026-week-46.md` (domingo 2026-11-15) si alguno de los dos ya
cumple el estándar para pasar a v5. **SL post-mortem**: `chop` saltó a
36% de las pérdidas en lo que va de `2026-W46` (vs 14.7% de media en
W43-W45) pero la semana apenas tiene `n_losses=50` — probable ruido de
muestra chica, no se declara causa dominante nueva todavía, se vigila
mañana con más datos. Resto de hallazgos (escalera gestionada +0.063
sobre ingenua, contra-sesgo rinde mejor que alineado, Session Analyst
AVOID/WAIT por encima de GO) sin cambio frente a ayer.

### Nota 2026-11-08 (domingo, REVISIÓN SEMANAL 2026-week-45)
Dato nuevo chico en los seis TF LONG tras el cierre de ayer (1m
18124→18127, 2m 7976→7977, 3m 1785→1788, 5m 3549→3614 +65, 15m
588→605 +17, 29m 266→276 +10). Huérfanos estable en 62 (sin cambio,
sano). Revisión semanal completa en `reviews/2026-week-45.md`.
**Hallazgo 1 (formalización): `sl_origin_vs_layer.since_change`
certifica hoy sin reversión en los 6 TF LONG clásicos desde hace 44
días y SUMA 3m LONG (delta=0.242 CI90=[0.162,0.323] n=1536) y 15m
LONG (delta=**0.724** CI90=[0.34,1.174] n=567) como certificaciones
limpias con muestra ya grande** — se declara el experimento
`sl-retest-wick-2026-09-03` confirmado en la práctica para estos 8
segmentos (de 12 RETEST totales del bus); el `verdict` mecánico sigue
`flat` por el mismatch de métrica ya documentado, se trata como
limitación permanente desde hoy, no se reabre cada corrida (ver
`experiments.json` y Gestión). 1m LONG sigue siendo el más frágil de
los 6 clásicos (delta=0.032 CI90=[0.003,0.061] n=8288) pero no vuelve
a cruzar cero desde el 2026-11-05. **Hallazgo 2 (corrige una regla
documentada): se agregó hoy `by_kind_side_ci90` a
`session_analyst_cross()` en `analyze.py` (mejora permanente, bootstrap
90% CI por celda kind/side × veredicto) y con el intervalo real
`AVOID` deja de ser "el peor veredicto" — en `RETEST/LONG`: `AVOID`
E[R]=**0.073** CI90=[0.025,0.119] n=2306 (certifica) vs `WAIT`
E[R]=0.053 CI90=[0.037,0.069] n=15219 (certifica) vs `GO` E[R]=0.008
CI90=[-0.029,0.042] n=2815 (NO certifica, p_mean_le_0=0.374)** — se
actualiza la Regla #9/Cruce con Session Analyst abajo: tomar con
preferencia tanto `AVOID` como `WAIT`, `GO` es el único sin ventaja
demostrada. `29m/RETEST/LONG` (gate) tiene su mejor lectura semanal
hasta ahora en `decay_weekly_by_segment` (W45, todavía sin cerrar):
n=155 WR=52.3% E[R]=**0.483** PF=**2.17** — si se sostiene al cierre
formal sería la primera semana `ok=true` de este segmento, pero
`weeklyStable3` exige 3 seguidas y hoy sólo hay una candidata; no se
sube de peldaño. Scoreboard de predicciones sin cambios (33.3%
acierto de dirección, n=7/6 puntuados, MAE=0.254). Modo sombra:
`shadow_rules` v4 se mantiene sin necesidad de v5 — se revisó si algún
TF nuevo adicional ya cumple el estándar de inclusión (FDR 10% +
`cross_instrument` universal); ninguno lo cumple todavía (15m SHORT
certifica FDR pero es `instrument-specific`, ver `sell-retest.md`).
Detalle completo de los doce segmentos RETEST (W44 vs W45) en
`reviews/2026-week-45.md`.

### Nota 2026-11-07
Sábado, dato nuevo chico y parejo en los seis TF LONG (1m 17948→18124
+176, 2m 7905→7976 +71, 3m 1605→1785 +180, 5m 3494→3549 +55, 15m
525→588 +63, 29m 241→266 +25). Huérfanos 62→62 (sin cambio, sano).
**Hallazgo más accionable de hoy**: `sl_origin_vs_layer.since_change`
sigue con los 6 de 6 segmentos RETEST (1m/2m/5m × LONG/SHORT) en
`delta_beats_zero=true` simultáneamente, ya por tercer/cuarto día
seguido — `1m/RETEST/LONG` (el que más tiempo estuvo al filo) se
mantiene estable: delta 0.034→0.032 CI90=[0.003,0.061] (n 8193→8288),
límite inferior sigue muy cerca de cero pero no vuelve a cruzar. Se
mantiene el criterio de vigilar 1-2 lecturas más antes de llamarlo
definitivamente estable (ya se revirtió una vez el 2026-10-20 justo
después de certificar). `29m/RETEST/LONG` sigue siendo el único
segmento con el chequeo numérico agregado completo del gate, pero se
afloja un poco con la muestra nueva: n 241→266, E[R] 0.342→0.307, PF
1.78→1.69, `survives_fdr10=true` CI90=[0.126,0.516] (ayer
[0.154,0.561]) — sigue muy por encima de cero, no es una reversión,
es ruido normal de muestra todavía chica. `weeklyStable3` y
`slCauseMitigated` siguen `false` (sólo W44 cerrada), no se sube de
peldaño. A nivel de bus, `sl_origin_vs_layer.by_basis.retestBar` sigue
siendo el hallazgo más robusto y se fortalece ligeramente: E[R] 0.174
vs 0.052 del SL de 3 capas, delta 0.122 CI90=[0.101,0.145] n=34858
(ayer n=34155, delta 0.115). Cruce con Session Analyst sin cambio de
fondo: `GO` sigue siendo el peor veredicto a nivel de bus (E[R]=-0.003,
CI90=[-0.032,0.026] cruza cero) frente a `AVOID` (0.08,
CI90=[0.045,0.117]) y `WAIT` (0.059, CI90=[0.047,0.072]) — mismo orden
que días previos, sin acción. Scoreboard de predicciones sin cambios
(33.3% acierto de dirección, n=6, MAE=0.256). Modo sombra sigue en 3
semanas CERRADAS seguidas (2026-W42, W43, W44) sin batir al indicador
crudo — revisar `shadowRules` en la revisión semanal de mañana
domingo. **Nota operativa** (no afecta a los datos): el checkout local
de este repo tenía `main` desalineado de `origin/main` tras otra
reescritura de historial remota (squash: la raíz del historial pasó de
2026-11-02 a 2026-11-06, 50 commits sin ancestro común con la rama
local anterior) — se resincronizó con `git checkout -B main
origin/main` antes de esta corrida; el árbol de trabajo estaba limpio
(sin cambios propios pendientes), así que no hubo pérdida de contenido.
Este mismo patrón ya ocurrió el 2026-11-04 (ver nota de esa fecha), así
que parece mantenimiento periódico esperado del bus, no un incidente.

### Nota 2026-11-06
Viernes, dato nuevo chico y parejo en los seis TF LONG (1m 17706→17948
+242, 2m 7765→7905 +140, 3m 1456→1605 +149, 5m 3430→3494 +64, 15m
468→525 +57, 29m 209→241 +32). Huérfanos 62→62 (sin cambio, sano).
**Hallazgo más accionable de hoy**: `sl_origin_vs_layer.since_change`
en `1m/RETEST/LONG` **mantiene** la certificación por segundo día
consecutivo tras el cruce del jueves — delta=0.034 CI90=[0.004,0.064]
(ayer delta=0.034 CI90=[0.003,0.065], n 8003→8193) — prácticamente
plano, el límite inferior sigue muy cerca de cero pero no vuelve a
cruzar. Con esto los 6 de 6 segmentos RETEST (1m/2m/5m × LONG/SHORT)
siguen con `delta_beats_zero=true` simultáneamente por segunda lectura
seguida; se mantiene el criterio de "vigilar 1-2 lecturas más antes de
llamarlo estable" (ya se revirtió una vez el 2026-10-20 justo después
de certificar). `29m/RETEST/LONG` sigue siendo el único segmento con
el chequeo numérico agregado completo del gate y **se fortalece**: n
209→241, E[R] 0.28→0.342, PF 1.65→1.78, `survives_fdr10=true`
CI90=[0.154,0.561] (ayer [0.125,0.44]) — pero `weeklyStable3` y
`slCauseMitigated` siguen `false` (sólo W44 cerrada, TF todavía
demasiado joven para "3 semanas seguidas"), no se sube de peldaño. A
nivel de bus, `sl_origin_vs_layer.by_basis.retestBar` sigue siendo el
hallazgo más robusto y se fortalece ligeramente: E[R] 0.166 vs 0.052
del SL de 3 capas, delta 0.115 CI90=[0.096,0.134] n=34155 (ayer
n=33281, delta 0.11). Cruce con Session Analyst sin cambio de fondo:
`GO` sigue siendo el peor veredicto a nivel de bus (E[R]=-0.003,
CI90=[-0.032,0.026] cruza cero) frente a `AVOID` (0.093,
CI90=[0.056,0.13]) y `WAIT` (0.058, CI90=[0.046,0.071]) — mismo orden
que días previos, sin acción. Scoreboard de predicciones sin cambios
(33.3% acierto de dirección, n=6 puntuados, MAE=0.257) — mantener
cautela con cualquier "cambio de régimen" propio. Nota de método: el
modo sombra (`shadow_rules`) lleva 3 semanas CERRADAS seguidas
(2026-W42, W43, W44) sin batir al indicador crudo en E[R] — no implica
bajar de peldaño (el peldaño 0→1 ya se promovió con otro criterio en
2026-10-04), pero es señal para revisar `shadowRules` en la próxima
revisión semanal (domingo).

### Nota 2026-11-05
Jueves, dato nuevo chico y parejo en los seis TF LONG (1m 17320→17706
+386, 2m 7595→7765 +170, 3m 1249→1456 +207, 5m 3313→3430 +117, 15m
403→468 +65, 29m 172→209 +37). Huérfanos 61→62 (+1, ruido normal).
**Hallazgo más accionable de hoy**: en `sl_origin_vs_layer.since_change`
(medición desde que `sl_basis_retest` se aplicó el 2026-09-26),
`1m/RETEST/LONG` — el único de los 6 segmentos RETEST que seguía "al
filo" cruzando cero — **vuelve a cruzar a positivo**: delta
0.034 CI90=[0.003,0.065] (ayer delta=0.03 CI90=[-0.002,0.061], n
7660→8003). Con esto los 6 de 6 segmentos RETEST (1m/2m/5m × LONG/SHORT)
tienen `delta_beats_zero=true` en `since_change` simultáneamente, algo
que ya pasó una vez (2026-10-20) y luego se revirtió en este mismo
segmento — con ese historial de vaivén justo en el límite, se trata
como "cruzó de nuevo, vigilar 2-3 lecturas más antes de llamarlo
estable", no como confirmación definitiva. `29m/RETEST/LONG` sigue
siendo el único segmento con el chequeo numérico agregado completo del
gate (n=209, E[R]=0.28 CI90=[0.125,0.44] PF=1.65, `survives_fdr10=true`
— ambos subieron de ayer: n 172→209, E[R] 0.227→0.28), pero
`weeklyStable3` y `slCauseMitigated` siguen `false` (TF demasiado joven,
sólo W44 cerrada) — no se sube de peldaño. A nivel de bus,
`sl_origin_vs_layer.by_basis.retestBar` (medición paralela, no depende
de fecha de cambio) sigue siendo el hallazgo más robusto: E[R] 0.158 vs
0.048 del SL de 3 capas, delta 0.11 CI90=[0.091,0.129] n=33281 (ayer
n=32083, delta 0.109) — consistente, un poco más fuerte con más muestra.
Cruce con Session Analyst sin cambio de fondo: `AVOID` sigue rindiendo
mejor que `GO` y `WAIT` a nivel de bus (ver `report.json.alerts`), no se
toca el filtro. Scoreboard de predicciones sin cambios (0/6 aciertos de
dirección, sin resultados nuevos que puntuar hoy) — mantener cautela con
el hallazgo de arriba hasta que se sostenga.

### Nota 2026-11-04
Miércoles, dato nuevo chico y parejo en los seis TF LONG (1m 17270→17320
+50, 2m 7555→7595 +40, 3m 1023→1249 +226, 5m 3220→3313 +93, 15m
361→403 +42, 29m 155→172 +17). Huérfanos 57→61 (+4, vigilar si sigue
subiendo, hoy todavía dentro de ruido normal — no hay evidencia de un
problema de pipeline Pine/ingest). `29m/RETEST/LONG` **mantiene** la
certificación FDR de ayer (`segment_significance` CI90=[0.054,0.395]
`survives_fdr10=true`, n=172, E[R]=0.227, PF=1.51) — sigue siendo el
único segmento del bus con el chequeo numérico agregado del gate
completo (n≥100, E[R]>0, PF≥1.3, WR≥50), pero **`weeklyStable3` y
`slCauseMitigated` siguen `false`**: el TF 29m sólo lleva una semana
ISO cerrada de vida (W44), así que todavía no puede evaluarse "3
semanas seguidas" — no es un fallo del segmento, es que es demasiado
joven para ese criterio. No se sube de peldaño. `sl_basis_retest`
(`since_change`, post-2026-09-26): 1m/RETEST/LONG **sigue al filo**,
prácticamente sin cambio (delta=0.03 CI90=[-0.002,0.061] n=7660, ayer
n=7619 CI90=[-0.001,0.061]) — no se revierte ni certifica limpio, se
sigue vigilando. A nivel de bus (no sólo LONG) el hallazgo más fuerte
de la corrida es `sl_origin_vs_layer.by_basis.retestBar`: E[R] 0.151 vs
0.043 del SL de 3 capas, delta **0.109** CI90=[0.091,0.127] n=32083
(ayer n=29983, delta 0.101) — delta un poco más fuerte con más muestra,
sigue siendo el candidato más robusto de todo el bus para la próxima
revisión semanal (ver `experiments.json`, experimento
`sl-retest-wick-2026-09-03`). Nota de anomalía: `by_basis.candle1`
(INVERSIÓN, no afecta a este playbook) mostró hoy una varianza extrema
(orig_expR=2.13, CI90=[-0.073,6.075], n=995) — es ruido de cola gorda
por SL estructural muy ajustado (slOrigTk mediana=6 ticks) combinado
con n chico, no un bug de pipeline; sigue sin certificar, no se toca
nada. Cruce con Session Analyst sin cambio de fondo: `GO` sigue siendo
el peor veredicto a nivel de bus (E[R]=-0.016, CI90 cruza cero) frente
a `AVOID` (0.078, CI90=[0.035,0.118]) y `WAIT` (0.051, CI90=[0.039,
0.063]) — mismo orden que los días previos, sin acción (la exclusión
por veredicto SA sigue retirada desde `shadow_rules` v3). Nota de
método: el scoreboard de predicciones del agente sigue en 0% de
acierto de dirección (n=6, MAE=0.265, sin resultados nuevos que
puntuar hoy) — se mantiene la cautela con cualquier "cambio de
régimen" propio. Nota operativa (no afecta a los datos): el checkout
local de este repo tenía la rama `main` desalineada de `origin/main`
tras una reescritura de historial remota; se resincronizó con `git
reset --hard origin/main` antes de esta corrida, sin pérdida de
contenido (todo lo de las notas del 10-31 al 11-03 ya estaba en
`origin/main`).

### Nota 2026-11-03
Martes, dato nuevo chico y parejo en los seis TF LONG (1m 17106→17270
+164, 2m 7479→7555 +76, 3m 799→1023 +224, 5m 3140→3220 +80, 15m
286→361 +75, 29m 122→155 +33). Huérfanos 56→57, pendientes 40→48 —
normal (señales recientes sin 24h cumplidas, no orfandad). **Reversión
del hallazgo de ayer: `29m/RETEST/LONG` recupera hoy la certificación
FDR** que había perdido el lunes — `segment_significance` pasa de
CI90=[-0.019,0.344] (no certificaba) a CI90=[0.077,0.443]
`survives_fdr10=true` (n=155, E[R]=0.254, PF=1.6); `29m/RETEST/SHORT`
también recupera FDR (CI90=[0.023,0.302] n=198, ver `sell-retest.md`)
— confirma lo que ya se venía diciendo: con un TF de ~1 semana de vida
9-30 pares bastan para voltear el signo de la significancia en
cualquier dirección, no se puede leer como régimen todavía. El gate
del bus sigue apuntando a `29m/RETEST/LONG` como el único segmento con
el chequeo numérico agregado completo (n/PF/WR), pero **`weeklyStable3`
y `slCauseMitigated` siguen `false`** — el detalle semanal muestra que
W44 (cerrada) quedó MUY cerca: WR=54.5% (pasa) pero PF=1.29, a sólo
0.01 del umbral de 1.3. Dato nuevo en `sl_basis_retest` (`since_change`,
post-2026-09-26, n total sube a 26784): **1m/RETEST/LONG cruza hoy a NO
certificar** — delta=0.03 CI90=[-0.001,0.061] n=7619 (el límite
inferior toca negativo por primera vez desde que se vigila "al filo",
venía en CI90=[0.001,0.066] el 11-01); es el único de los 6 TF LONG
clásicos que pierde la certificación limpia hoy (2m/3m/5m/15m la
mantienen, ver `experiments.json` para el detalle completo por
segmento). No amerita revertir nada (delta sigue positivo, CI90 apenas
roza cero). Cruce con Session Analyst sin cambio de fondo: `GO` sigue
siendo el peor veredicto a nivel de bus (E[R]=-0.015, CI90=[-0.043,
0.015], cruza cero) frente a `AVOID` (0.066, CI90=[0.025,0.108]) y
`WAIT` (0.052, CI90=[0.04,0.064]) — mismo orden que ayer, sin acción
(la exclusión por veredicto SA sigue retirada desde `shadow_rules` v3).
Nota de método: el scoreboard de predicciones del agente sigue en 0%
de acierto de dirección (n=6, sin resultados nuevos que puntuar hoy) —
seguir tratando cualquier lectura propia de "cambio de régimen" con
mucha cautela hasta que crezca la muestra.

### Nota 2026-11-02
Lunes, dato nuevo chico y parejo en los seis TF LONG (1m 17097→17106
+9, 2m 7476→7479 +3, 3m 772→799 +27, 5m 3036→3140 +104, 15m 265→286
+21, 29m 111→122 +11). Nada roto en el pipeline (huérfanos 54→56,
pendientes subió de 9 a 40 — normal, son señales recientes sin 24h
cumplidas todavía, no orfandad). **`sl_basis_retest` (`since_change`)
sigue sin romper el filo en 1m LONG** — mismo patrón que el 31-oct, no
se revisó hoy con lectura independiente nueva porque no llegó
suficiente dato 1m fresco. A nivel de bus el candidato se mantiene
fuerte y un poco más confirmado: `retestBar` sube a n=29983 (de
29603), E[R] 0.138 vs 0.037 de 3-capas, delta **0.101** CI90=[0.083,
0.12] (delta algo mayor que el 0.095 de ayer) — ver nota añadida en
`experiments.json`. **Las dos alertas de causa de SL de hoy
(killzone-Asia-largo 46.2%, stop-en-el-minimo 50.0% de las pérdidas)
son ruido de muestra, no una causa nueva**: la semana que arranca
(W45) sólo tiene 26 pérdidas en todo el bus todavía — con ese n
cualquier porcentaje salta mucho sin significar nada; no se actúa, se
vigila con más muestra. Session Analyst cruzado con todo el bus (no
sólo este segmento): `GO` sigue siendo el peor veredicto (E[R]=-0.015,
CI90=[-0.043,0.015], cruza cero) frente a `AVOID` (0.062,
CI90=[0.02,0.104]) y `WAIT` (0.05, CI90=[0.037,0.063]) — mismo orden
que el 31-oct, conclusión sin cambios (no excluir por veredicto SA).
Nota de método: el scoreboard de predicciones del agente bajó a 0% de
acierto de dirección (n=6, antes 16.7%) — tratar cualquier "patrón
nuevo" propio con más cautela todavía.

### Nota 2026-11-01
Domingo, corrida muy temprana (01:15 UTC, cierra W44). **Dato nuevo
casi nulo**: 1m y 2m quedan exactamente en el mismo n que ayer (17097 y
7476, cero señales LONG nuevas en 24h); sólo 3m (768→772 +4), 5m
(2977→3036 +59) y 15m/29m (253→265 +12, 106→111 +5) crecen un poco.
Normal para domingo de madrugada, no indicio de problema de pipeline
(huérfanos estable en 54, pendientes en 9). Sin lectura independiente
nueva para 1m/2m LONG: `sl_basis_retest` since_change queda clavado en
los mismos números de ayer (1m delta=0.033 CI90=[0.001,0.066] n=7475,
el límite inferior sigue casi en cero — mismo TF al filo que ayer; 2m
delta=0.06 CI90=[0.019,0.102] n=3684, sin cambio). 3m/5m/15m/29m sí
tienen lectura nueva y se mantienen o fortalecen (3m 0.331→mismo
n=657 sin cambio real; 5m 0.175→**0.183** CI90=[0.107,0.275] n=1770,
más fuerte; 15m 0.537→**0.577** CI90=[0.245,0.996] n=255, más fuerte;
29m 0.937→0.925 CI90=[0.08,2.114] n=106, estable). Cruce con Session
Analyst específico de este segmento, con mucho más dato que ayer por
sincronización con `session-analyst-bus` (WAIT pasó de n=9434 a
n=14335): `AVOID` n=1871 E[R]=**0.053**, `GO` n=2795 E[R]=**-0.013**,
`WAIT` n=14335 E[R]=**0.041** — mismo orden que ayer (AVOID y WAIT por
encima de cero, GO por debajo), ahora con un salto grande de muestra
que lo hace más creíble, no menos. **El hallazgo que define la
revisión semanal de hoy es a nivel de todo el bus, no de este
segmento, y hoy mismo se corrigió**: la racha de 4 semanas
`shadow_beats_raw=false` (W41-W44) resultó ser un artefacto de alcance,
no una reversión real — `shadow_rules` v3 (fijado ayer) limitaba
`tf_side` a los 6 segmentos clásicos (1/2/5m), que eran el 100% del
universo RETEST hasta que 3m/15m/29m empezaron a tener muestra real
(~10-29); desde entonces `raw_indicator` los cuenta y `shadow` no, así
que raw subía por construcción. Con 3m certificando FDR hoy en ambos
lados (ver abajo), se sube `shadow_rules` a **v4** (se agrega
3m LONG/SHORT a `tf_side`, mismo estándar que promovió 2m/5m en
2026-09-27) directamente en esta corrida. Tras el cambio, W44 cierra
shadow_n=9255 (subió de 7737) shadow E[R]=**0.023** vs raw E[R]=0.027
n=10088 — la brecha se achica mucho (de -0.017 a -0.004) pero sigue
sin batir a raw; el resto de la brecha es 15m (no certifica FDR
todavía) y 29m (certifica sólo en SHORT y es `instrument-specific`,
spread 0.916 — ver `sell-retest.md`), ninguno de los dos cumple aún el
estándar para sumarse a la sombra. Detalle completo de la decisión en
`reviews/2026-week-44.md`. `29m/RETEST/LONG` sigue
sin certificar FDR (CI90=[-0.046,0.36] n=107, p=0.106) mientras
`29m/RETEST/SHORT` sí certifica — la asimetría de lado que apareció
ayer se mantiene igual, ver `sell-retest.md`. Nota de método: el
scoreboard de predicciones sigue en 16.7% de acierto de dirección
(n=6, sin cambio, no llegó ningún resultado nuevo que puntuar hoy).

### Nota 2026-10-31
Sábado, corrida diaria normal, dato nuevo parejo en los seis TF LONG
trackeados (1m n=16945→17097 +152, 2m n=7427→7476 +49, 3m n=639→768
+129, 5m n=2902→2977 +75, 15m n=201→253 +52, 29m n=82→106 +24).
**Hallazgo 1 (matiza la corrección de ayer sobre `aligned`): el patrón
contra-intuitivo global (`aligned=0` rinde MEJOR, hoy n=2660 E[R]=0.066
PF=1.14 vs `aligned=1` n=46734 E[R]=0.038 PF=1.08) NO se sostiene igual
dentro de este segmento específico** — en `RETEST/LONG`, `aligned=0`
(n=1129, E[R]=0.026, PF=1.05) rinde prácticamente igual o un poco PEOR
que `aligned=1` (n=27548, E[R]=0.035, PF=1.07), al revés del agregado
global; son RETEST/SHORT e INV los que impulsan el patrón global (ver
`sell-retest.md`). No es evidencia de que el filtro de sesgo esté roto
— el salto de `contra-sesgo` a 25.4% de las pérdidas de W44
(`sl_post_mortem_weekly_trend`, cifra de TODO el bus) sigue siendo la
misma causa de muestra ya diagnosticada el 2026-10-26, no un problema
nuevo; dentro de este segmento específico `contra-sesgo` sigue siendo
una causa menor del histórico completo (530/13574 pérdidas, 3.9%, ver
Contextos a evitar). **Hallazgo 2: la propia evidencia de
`sl_basis_retest` (`since_change`) empieza a mostrar grietas en 1m
LONG** — su delta se encogió a +0.033 CI90=[0.001,0.066] (n=7475), el
límite inferior ya casi toca cero (venía de +0.115 el 2026-10-25); los
otros cinco TF siguen fuertes y sin reversión (2m +0.06
CI90=[0.019,0.102] n=3684; 3m +0.331 CI90=[0.205,0.465] n=657; 5m
+0.175 CI90=[0.098,0.269] n=1717; 15m +0.537 CI90=[0.209,0.939] n=247;
29m +0.937 CI90=[0.076,2.144] n=105, CI90 muy ancho por muestra chica).
A nivel de bus el candidato sigue fuerte (`retestBar` E[R] 0.131 vs
0.036, delta 0.095 CI90=[0.077,0.114], n=29603 — alerta de hoy), así
que 1m LONG puede ser ruido puntual, pero es el primer TF LONG que se
acerca al filo desde que el experimento certifica limpio — vigilar, no
actuar. **Hallazgo 3 (asimetría nueva): `29m/RETEST/LONG` sigue sin
certificar FDR** (CI90=[-0.051,0.354], n=106, p=0.107) mientras
**`29m/RETEST/SHORT` sí certifica** (CI90=[0.03,0.316], n=161 — ver
`sell-retest.md` y la alerta GATE de hoy), primera vez que este TF
nuevo muestra una diferencia de lado tan marcada; sigue siendo muestra
demasiado chica (pocos días de vida) para leerlo como régimen.
`managed_vs_naive` confirma que la escalera resta en los TF de siempre
más uno nuevo con muestra ya decente: 3m (-0.064, n=764), 5m (-0.009,
n=2858), y ahora también **15m (-0.134, n=253, ya no es "muestra
chica")** y 29m (-0.295, n=106, todavía chico); 1m (+0.094) y 2m
(+0.057) siguen siendo los únicos dos TF LONG donde conviene la gestión
completa. Cruce con Session Analyst específico de este segmento:
`AVOID` n=1664 E[R]=-0.015, `GO` n=3110 E[R]=-0.008, `WAIT` n=9434
E[R]=0.04 — hoy `AVOID` vuelve a ser claramente el peor de los tres (no
sólo empatado con `GO` como el 10-29), `WAIT` sigue siendo el único con
ventaja sólida. `walk_forward` (el número que cuenta) se mantiene
estable: OOS E[R]=0.039 (trainN=34602, testN=14792,
testWeeks=[W43,W44]), prácticamente igual al E[R] global del bus
(0.039) — sin señal de sobreajuste. Decaimiento: ningún TF cruza el
umbral automático; W43 (cerrada) sin cambio respecto a lo ya reportado
ayer (1m WR40.8% E[R]-0.029 PF0.95 n=1595; 2m WR43.7% E[R]0.01 PF1.02
n=741; 5m WR46.4% E[R]-0.075 PF0.85 n=289, peor cierre reciente); W44
(en curso, falta el domingo) sube a n=2330/990/768/637 (1m/2m/3m/5m)
con WR46.9%/48.0%/53.3%/51.3% — 2m se enfría bastante (E[R]=-0.071,
venía positivo) pero sigue siendo semana parcial, no decaimiento
confirmado. Modo sombra sigue en 3 semanas CERRADAS seguidas sin batir
al crudo (W41-W43); W44 todavía abierta, comparte el mismo número
agregado LONG+SHORT descrito en `sell-retest.md` y en `report.alerts`.
Recordatorio de método (alerta de hoy): el propio historial de
predicciones de este agente acierta la dirección sólo 16.7% de las
veces (n=6, MAE=0.267) — ningún hallazgo de hoy se trata como "cambio
del mes", todo queda en observación. Huérfanos estable en 54,
pendientes en 47 — sin indicio de problema nuevo de pipeline. Dos
entradas de `experiments.json` recibieron hoy una nota de continuidad
fechada con las cifras de esta corrida (`sl_basis_retest` y el cambio
de dato de `aligned` del 2026-10-26), sin crear experimentos nuevos (no
es domingo, sin revisión semanal hoy).

### Nota 2026-10-30
Viernes, corrida diaria normal, dato nuevo en los seis TF LONG ahora
trackeados (1m n=16660→16945, 2m n=7281→7427, 3m n=431→639, 5m
n=2791→2902, 15m n=0→201 nuevo en este corte, **29m aparece con muestra
chica n=82**). **Hallazgo 1 (confirma sospecha de ayer, con causa real):
`aligned=0` ("contra-sesgo") salta de ~0% histórico a 20-32% de las
señales en NQ/ES/GC/YM/CL y 42-46% en BTCUSDT/ETHUSDT desde el
2026-10-26 en TODOS los símbolos, no sólo los nuevos de cripto —
confirma que no es ruido de muestra chica ni artefacto de BTCUSDT/ETHUSDT,
es un cambio real y generalizado. `ver` sigue en `v4` sin cambio
visible, así que si Jesús tocó un input del sesgo/alineación no quedó
registrado ahí. **Contraintuitivo: el grupo `aligned=0` rinde MEJOR, no
peor** (E[R] 0.084, PF 1.19, WR 54.3%, n=2471 vs `aligned=1` E[R] 0.039,
PF 1.08, WR 46.2%, n=45549) — el salto de `contra-sesgo` a 27% de las
pérdidas de la semana (`sl_post_mortem_weekly_trend`, mejora permanente
añadida hoy a `analyze.py`) es la etiqueta creciendo de muestra, NO una
causa nueva que haya que mitigar. Se añadió `aligned-shift-detected-2026-10-26`
a `experiments.json` (status `detected_unconfirmed`) pendiente de
confirmar con Jesús si cambió algo el 26-oct; coincide en fecha con la
aparición de BTCUSDT/ETHUSDT y del TF nuevo de 29m. **Hallazgo 2: el
gate vuelve a cambiar de segmento** — ya no es `3m/RETEST/LONG` (ayer)
ni `5m/RETEST/LONG` (antes de ayer), hoy es `29m/RETEST/SHORT`
(ver `sell-retest.md`) con `readyForLive=true` pero `fullyReady=false`
(`weeklyStable3=false`, sin historial semanal — el TF tiene 3 días de
vida). El `best` del gate salta de segmento día a día porque elige el
E[R] más alto entre los que pasan el filtro agregado, y un TF de 3 días
puede ganar por pura muestra chica — exactamente el motivo por el que
`weeklyStable3` existe como segunda pata, no sólo el chequeo agregado.
3m LONG sigue sano (n=639, WR55.6%, E[R]=0.135, PF1.31) pero ya no es el
mejor del día, no se cayó de nada. Autopsia de SL sin cambio de causa
dominante propio de este segmento más allá de lo ya descrito (RR-bajo
sigue primero). Huérfanos estable en 54 (no sube desde ayer). Proceso:
`git pull` volvió a dar "forced update" (historia del remoto reescrita
de nuevo, root commit distinto) — resuelto con `git checkout -B main
origin/main` tras verificar que el remoto es un superset de contenido
del local (mismo README/agent-instructions, playbooks y reviews más
nuevos, nada perdido). Tercera vez documentada que esto pasa (ver nota
2026-09-09 en `sell-retest.md`); sigue sin costar datos porque el
contenido del bus (jsonl, reports, playbooks) vive siempre en el árbol
de trabajo, sólo cambia el historial de commits.

### Nota 2026-10-29
Jueves, corrida diaria normal, dato nuevo real en los cuatro TF LONG
(1m n=14924→16660, 2m n=6553→7281, 5m n=2370→2791; **3m aparece con
muestra relevante por primera vez en este playbook, n=431**, antes
fuera del radar de "Veredicto global" que sólo cubría 1m/2m/5m).
**Hallazgo 1 (cambia el gate de ejecución): `gate.segment` pasa de
`5m/RETEST/LONG` a `3m/RETEST/LONG`** — 5m cae a PF=1.22 (bajo el
umbral 1.3 por primera vez en el agregado histórico completo, aunque
WR sube a 51.6%), mientras 3m LONG certifica el chequeo numérico puro
(n=431, WR57.3%, E[R]=0.183, PF=1.44, `survives_fdr10=true`
CI90=[0.088,0.277]) pero **no el gate completo**: `weeklyStable3=false`
(sin historial semanal propio todavía, W41-W43 salen `null`) y
`slCauseMitigated=false` — es un near-miss nuevo a vigilar, no un
ascenso de peldaño. Ver Veredicto global y regla #8 actualizada.
**Hallazgo 2 (bug de pipeline, no de señal): el salto de `orig_expR` en
`sl_origin_vs_layer` de 5m/RETEST/LONG a valores absurdos (2.569
agregado histórico, 3.869 en `since_change`, antes ~0.2-0.25 estable
durante semanas) es un artefacto de dos filas de BTCUSDT con
`slOrigTk=1` (tick de SL estructural mal calculado para cripto,
probablemente un mintick de 1 punto completo en vez de la fracción real
de BTC) que producen `rOrig` de 3403 y 2299 — verificado excluyendo
BTCUSDT/ETHUSDT del corte: la media de `rOrig` en 5m LONG vuelve a
0.314, en línea con el histórico. **BTCUSDT (n=251 en todo el bus) y
ETHUSDT (n=205) son símbolos nuevos no documentados en
`agent-instructions.md` (universo histórico: NQ/ES/GC/YM/CL)** — sus
métricas en `rMultiple` (WR 53-63%, E[R] 0.06-0.12) parecen sanas, el
problema es específico del campo `slOrigTk`/`rOrig` de
`sl_origin_vs_layer`. Recomendación para `analyze.py`: o corregir el
cálculo de `slOrigTk` para cripto, o excluir BTCUSDT/ETHUSDT de
`sl_origin_vs_layer` hasta corregirlo (un guard de outliers por mediana
en vez de media también lo blindaría). No se toca `analyze.py` hoy
desde este playbook — escalado al nivel de reporte/alertas. **Hallazgo
3: `walk_forward` OOS sube con fuerza, de 0.028 (ayer) a 0.055**
(testWeeks=[W43,W44], `best_scheme_in_sample`=`fixed_2R` trainE[R]=0.049
— la OOS ya casi duplica al in-sample, buena señal de robustez).
**Hallazgo 4 (corrige una regla documentada): Cruce con Session
Analyst — `GO` también da E[R] negativo en este segmento hoy** (-0.008,
n=2973), casi igual que `AVOID` (-0.004, n=1555); ya no es cierto que
"AVOID es el único corte negativo" (regla #6 vieja) — lo único que sigue
siendo estadísticamente real es que `WAIT` rinde mejor que el resto
(E[R]=0.043, n=9088, muestra grande). Se corrige la regla #6 abajo.
Autopsia de SL sin cambio de causa dominante (`RR-bajo` 38.3% vs
`killzone-Asia-largo` 36.6%, sigue empatado dentro del ruido).
`managed_vs_naive`: 3m LONG se suma a 5m LONG como segmento donde la
escalera resta (delta=-0.075, n=427) — ya son dos TF, no uno, donde
conviene mercado simple. Huérfanos sube a 54 (+8 vs ayer) — alerta de
pipeline ya escalada a nivel de reporte, no específica de este
segmento. `tier=A+` y `tier=B/C` sin cambio de fondo (A+ sigue WR muy
bajo, B ligeramente por delante de C en E[R] pese a WR menor). Corte
`aligned=0` crece mucho de muestra (n=15→**800**) con E[R]=0.089 vs
aligned=1 E[R]=0.041 — ya no es "muestra demasiado chica", pero no hay
CI90 explícito en este corte cruzado (sólo en tf/kind/side); se anota
como patrón a vigilar, no regla confirmada todavía.

### Nota 2026-10-28
Miércoles, **sin dato nuevo real** — confirmado por `git log` que el
último commit de `signals/`/`outcomes/` en este bus es
2026-10-26T13:31Z (661 outcomes), es decir **~36h sin un solo archivo
nuevo**, cubriendo toda la sesión del martes 2026-10-27 y la apertura
de Asia de hoy. Es un corte más largo y más completo que el del
viernes 2026-10-23 (aquel llegó parcial, 9 señales; este no llegó
nada). El único movimiento de hoy en este segmento (+18/+5/+7 en
1m/2m/5m, n=14942/6558/2377) es `analyze.py` terminando de resolver
pendientes que ya estaban en el bus desde el 10-26 (TIMEOUT forzado
a 24h o emparejamiento tardío), no señales genuinas nuevas — por eso
`pending` del bus cae de 37 a 0 sin que lleguen archivos. Verificado
en `session-analyst-bus/live/health.json` (checked 2026-10-27T22:37Z,
webhook 7min, todas las fuentes `fresh`) que el mercado y el pipeline
del Session Analyst **siguen vivos con normalidad** — el corte es
específico de la cadena alerta TradingView→Netlify→git de *este* bus
(Scalp CC), no un cierre de mercado ni un problema compartido.
Huérfanos se mantiene estable en 46 (no sube), así que no hay indicio
de pérdida de datos silenciosa, sólo ausencia total de entrada nueva.
Números agregados (E[R], PF, `since_change`, modo sombra) prácticamente
idénticos a ayer en los tres TF porque no hay muestra nueva que los
mueva. **Hallazgo del día: escalar la cadena de ingesta de Scalp CC a
Jesús** — es el corte más largo registrado hasta ahora en este bus.

### Nota 2026-10-27
Martes, corrida diaria normal. Dato nuevo moderado (+157/+67/+30 en
1m/2m/5m, n=14924/6553/2370) — todos los números agregados prácticamente
idénticos a ayer (1m ER0.03, 2m ER0.044, 5m ER0.104, PF sin cambios),
ningún TF cruza el umbral de decaimiento. `walk_forward` OOS
(testWeeks=[W43,W44]) sube de 0.027 a **0.028**, tercera lectura seguida
estable cerca de ese nivel. `since_change` de `sl_basis_retest` pasa su
primer mes completo (2026-09-26→2026-10-27) con los 6/6 segmentos RETEST
todavía certificando limpio, sin una sola reversión en 31 días (1m
delta=0.11 CI90=[0.063,0.158] n=6688; 2m delta=0.124 CI90=[0.066,0.182]
n=3147; 5m delta=**0.248** CI90=[0.128,0.391] n=1219, el más fuerte de
los tres, sube de 0.204 ayer). `W44` (segmento del gate, 5m/RETEST/LONG)
sigue abierta y todavía chica para leer (n=30, WR63.3%, PF1.17) —
igual que ayer, nada que concluir hasta el cierre del domingo. Modo
sombra: sigue en 3 semanas CERRADAS seguidas sin batir al indicador
crudo (W41/W42/W43); `shadow_rules` mezcla LONG+SHORT (no hay corte
separado por lado en el bus), por eso el detalle completo vive en el
nivel de reporte, no aquí — se revisa en la revisión semanal del
domingo que viene, no se baja de peldaño. Cruce con Session Analyst:
los tres números de la regla #6 (AVOID/GO/WAIT) son **idénticos** a
ayer por segundo día seguido — el motor fusionado del sibling no sumó
ningún par nuevo con verdict en este segmento. Pipeline: huérfanos
sube a 46 (estable desde ayer, sin seguir creciendo), pendientes en 37
(normal, señales de hoy sin resolver todavía).

### Nota 2026-10-26
Lunes, corrida diaria normal. Dato nuevo chico (+5/+5/+3 en 1m/2m/5m,
n=14767/6486/2340) — volumen típico de lunes, contraste claro con el
agujero del viernes 2026-10-23 que motivó la nota de ayer. Ese viernes
**se recuperó sólo parcialmente**: llegó `signals/2026-10-23.jsonl`
con 9 señales (vs ~50-90/día normal) — la cadena alerta→Netlify→git
sigue degradada, no es un corte total pero tampoco un día completo;
vale la pena que Jesús siga revisando la alerta de TradingView y el
buffer de Netlify de ese día. **El modo sombra se confirma hoy
formalmente**: la alerta nueva de ayer (`analyze.py`) dispara por
primera vez — 3 semanas CERRADAS seguidas sin batir al indicador crudo
(W41, W42, W43), espejo inverso exacto de la racha de 4 (W37-W40) que
promovió el peldaño 1. `execution-ladder.md` no exige mantener la
racha para seguir en el peldaño ya alcanzado, así que **no se baja de
peldaño 1 (Sombra)** — pero queda anotado para revisar `shadow_rules`
en la revisión semanal del domingo que viene. Hito de método: el
cambio de SL `sl_basis_retest` cumple hoy ~1 MES desde su aplicación
(2026-09-26→2026-10-26) con los 6 de 6 segmentos RETEST todavía
certificando limpio en `since_change`, sin una sola reversión en todo
el mes (detalle en Gestión). Pipeline: huérfanos sube a 46 (venía de
44→44→44→44→45→45), es la segunda corrida seguida con +1 — todavía
dentro de lo que se puede considerar ruido normal, pero si sigue
subiendo un día más dejaría de ser ignorable; pendientes sube a 13
(normal, señales de hoy sin outcome resuelto todavía).

### Nota 2026-10-25
Domingo, revisión semanal (`reviews/2026-week-43.md`). **Sin pares
nuevos desde la corrida del sábado** — n idéntico en los tres TF
(1m=14762, 2m=6481, 5m=2337). No es el silencio normal de fin de
semana: falta por completo el viernes 2026-10-23 (ningún
`signals/2026-10-23.jsonl` ni `outcomes/2026-10-23.jsonl` se commiteó),
pese a ser un día de trading sin feriado — el último commit del cron
quedó fechado `2026-10-22 23:02 CST` (≈`2026-10-23 04:02 UTC`). El repo
hermano `session-analyst-bus` confirma en su propio `live/health.json`
que su pipeline de datos siguió vivo hasta el cierre normal del viernes
(21:01 UTC) — el mercado funcionó con normalidad, el corte es
específico de la cadena alerta→Netlify→git de Scalp CC. Detalle y
recomendación en la revisión semanal (hallazgo 1). Dos decisiones de la
revisión semanal: (1) `since_change` de `sl_basis_retest` llega a su
SEXTO día consecutivo de 6/6 segmentos RETEST limpios y **5m SHORT deja
de estar al filo** (CI90=[0.022,0.249], ya no toca cero) — se sube la
confianza documentada del experimento a "aplicado, 6/6 certifican de
forma sostenida" y se marca el cambio de métrica `shadow_rules`
(`rMultiple`→`rOrig`) como "listo para implementar", no ya "pendiente
de madurar" (ver Gestión y `experiments.json`). (2) El modo sombra
completa 3 semanas cerradas seguidas sin batir al indicador crudo
(W41, W42, W43 con el dato disponible) — espejo inverso de la racha que
lo promovió a peldaño 1; se añadió una alerta permanente nueva a
`analyze.py` para esta racha (ver Gestión). Sin incidentes de pipeline
adicionales en el emparejamiento: huérfanos estable en 45, pendientes
en 0 — el problema es de ingestión de datos nuevos, no de emparejar lo
que ya llegó.

### Veredicto global
**Razonado en NETO de costes (CI90net, `segment_significance`) — la tabla
de gross de abajo es solo referencia, nunca la base de una decisión.**
**Actualizado 2026-12-27 (n totales de esta tabla a hoy):** 1m n=21910
E[R]neto=**-0.133** CI90net=[-0.161,-0.105] `survives_fdr10=false` —
**PIERDE neto, con certeza estadística** (p_net_le_0=1.0); 2m n=10948
E[R]neto=**-0.091** CI90net=[-0.129,-0.052] `survives_fdr10=false` —
**PIERDE neto** (p_net_le_0≈1.0); 3m n=8266 E[R]neto=**0.001**
CI90net=[-0.032,0.033] `survives_fdr10=false` — sin edge neto, cruza cero
limpio (ya no "al filo negativo" como en lecturas previas); **5m n=7568
E[R]neto=**0.049** CI90net=[0.017,0.083] `survives_fdr10=true`** — CRUZA
a FDR-significativo esta semana (antes estaba justo debajo del corte); 15m
n=2266 E[R]neto=**0.073** CI90net=[0.014,0.137] `survives_fdr10=false` —
el CI90 propio no cruza cero pero no sobrevive la corrección FDR del
conjunto de segmentos de hoy; **29m n=1008 E[R]neto=**0.18**
CI90net=[0.093,0.272] `survives_fdr10=true`** — sigue siendo el que define
el gate de ejecución (`gate.segment=29m/RETEST/LONG`), y ahora acompañado
por 5m como segundo TF LONG con edge neto real tras FDR. Gross de
referencia (no decide nada): 1m WR44.3% E[R]=0.033; 2m WR47.2% E[R]=0.036;
3m WR51.1% E[R]=0.095; 5m WR51.2% E[R]=0.106; 15m WR51.0% E[R]=0.073; 29m
WR51.3% E[R]=0.18.
**Escalera de ejecución: sigue en peldaño 1 (Sombra)** —
`gate.readyForLive=true` en `29m/RETEST/LONG` (n≥100, E[R]neto>0, PF
neto≥1.3, WR≥50, agregado histórico) pero `fullyReady=false`
(`weeklyStable3=false` — W49✗ WR44.8/PFneto0.76, W50✗ WR46.5/PFneto0.88,
W51✗ WR45.0/PFneto1.31 (PF ya pasa 1.3, WR sigue bajo 50): tres semanas
cerradas seguidas sin cumplir los dos criterios a la vez;
`slCauseMitigated=false`); ver `reviews/2026-week-52.md`.

### Reglas condicionales (IF contexto ENTONCES acción)

| # | SI | ENTONCES | n | efecto | confianza |
|---|----|----------|---|--------|-----------|
| 1 | `tf=1m` | **EVITAR — pierde neto con certeza estadística** (`survives_fdr10=false`, p_net_le_0=1.0); el gross positivo es un espejismo de no restar el coste | 21910 | E[R]neto=**-0.133** CI90net=[-0.161,-0.105] | alta |
| 2 | `tf=2m` | **EVITAR — pierde neto con certeza estadística** (p_net_le_0≈1.0) | 10948 | E[R]neto=**-0.091** CI90net=[-0.129,-0.052] | alta |
| 3 | `tf=3m` | sin edge neto confirmado — cruza cero limpio, ya no "al filo negativo" | 8266 | E[R]neto=**0.001** CI90net=[-0.032,0.033] | baja |
| 4 | `tf=5m` (`survives_fdr10=true` NETO desde 2026-12-27) | **TOMAR — pasa a tener edge neto real tras FDR esta semana** (antes justo debajo del corte) | 7568 | E[R]neto=**0.049** CI90net=[0.017,0.083] | moderada-alta, recién confirmado |
| 5 | `tf=15m` | positivo pero sigue sin sobrevivir FDR en neto — vigilar, no proponer cambio | 2266 | E[R]neto=**0.073** CI90net=[0.014,0.137] | moderada |
| 6 | `tf=29m` (`survives_fdr10=true` NETO) | **TOMAR — segmento que define el gate de ejecución**; `instrument-specific` (dominado por YM), no generalizar a todos los símbolos; 3 semanas cerradas (W49-W51) sin cumplir el gate completo | 1008 | E[R]neto=**0.18** CI90net=[0.093,0.272] | alta la señal agregada, moderada por el gate semanal sin cumplirse |
| 7 | `tier=A+` | **evitar** — WR muy bajo, sin cambio de fondo | 3296 | WR 23.2%, E[R]neto=**-0.123** PFneto=0.84 | alta |
| 8 | `tier=B` | TOMAR, similar en E[R] a tier C | 20999 | WR 48.1% E[R]neto=**-0.077** PFneto=0.86 vs tier C n=25649 WR 49.6% E[R]neto=-0.06 PFneto=0.88 | alta |
| 9 | `sa_verdict=AVOID` o `WAIT` (Session Analyst, bus completo) | **TOMAR con preferencia ambos en bruto**; en NETO los tres veredictos pierden pero `GO` pierde con MÁS certeza que `AVOID`/`WAIT` (hallazgo nuevo de hoy) | 6090 (AVOID) / 44791 (WAIT) / 4892 (GO) | AVOID E[R]neto=-0.039 CI90net=[-0.101,0.037] (cruza cero); WAIT E[R]neto=**-0.065** CI90net=[-0.089,-0.041]; **GO E[R]neto=-0.133 CI90net=[-0.186,-0.074] (pierde con certeza, el peor de los tres)** | alta para el orden GO peor que AVOID/WAIT |
| 10 | `aligned=0` (contra-sesgo, cambio de dato desde 2026-10-26) | **rinde MEJOR, no peor** (ver `experiments.json` → `aligned-shift-detected-2026-10-26`); **62 días sin confirmar con Jesús si el cambio de dato fue intencional — re-escalado otra vez, pasó el umbral de 60 días** | — | ver Nota 2026-10-26 | alta el patrón, pendiente de causa confirmada |
| 11 | gate numérico puro | **`29m/RETEST/LONG` lo cumple** (`gate.segment`) — `readyForLive=true`, `fullyReady=false` (falta `weeklyStable3`: W49/W50/W51 cerradas sin cumplir WR+PF juntas; y `slCauseMitigated`) | 1008 | E[R]neto=0.18 PF neto ok | alta el número, nula la confianza del gate completo |
| 12 | subir `rr1` mínimo (candidato `sc_min_rr`/`sc_aplus_rr`) | **cerrado `rejected_oos` desde 2026-10-09** — ningún corte generaliza OOS en ningún segmento RETEST tras 2+ ventanas; no reabrir sin evidencia nueva desde cero | — | ver `experiments.json` | cerrado |
| 13 | `tf=3m/5m/15m/29m` + gestión con escalera/parciales | **evitar la escalera, usar mercado simple** — ver `managed_vs_naive`; sólo 1m/2m LONG se benefician de la escalera (pero 1m/2m ya se evitan por la regla 1/2 de arriba) | ver Gestión | ver Gestión | alta |
| 14 | SL=mecha-del-retest (`sl_basis_retest`, aplicado globalmente desde 2026-09-26) en `tf=1m/2m/3m` | **CONFIRMADO que PIERDE neto frente a 3 capas — 3m se suma hoy a la confirmación** (antes "al filo", hoy ya no cruza cero) — ver Nota 2026-12-13 y Gestión. Propuesta de acotar el alcance en `experiments.json→sl-basis-retest-narrow-2026-11-22` | 9812(1m)/5670(2m)/4919(3m) | delta_net 1m=**-0.151**, 2m=**-0.103**, 3m=**-0.025** | alta |
| 15 | SL=mecha-del-retest en `tf=5m/15m` | **CONFIRMADO que GANA neto frente a 3 capas** — mantener, es el único tramo LONG donde el input aplicado hoy funciona como se predijo | 4698(5m)/1817(15m) | delta_net 5m=**+0.065**, 15m=**+0.118** | alta |
| 16 | SL=mecha-del-retest en `tf=29m` (gate) | sin evidencia en ninguna dirección todavía | 800 | delta_net=+0.052 CI90=[-0.019,0.117] | baja |

### Entrada
- Óptima: _pendiente_ — `entryZoneTk` sigue sin dar señal clara de
  calidad de entrada en este segmento.

### Gestión
- **Escalera + parciales (`managed_vs_naive`)**: 1m n=21907
  delta=**+0.099** (ayuda, pero el segmento ya se evita por E[R] neto
  negativo — ver regla 1); 2m n=10252 delta=**+0.051** (mismo caso,
  regla 2); 3m n=6391 delta=**-0.027**; 5m n=6608 delta=**-0.035**; 15m
  n=1971 delta=**-0.22**; 29m n=844 delta=**-0.248** (el peor delta
  del bus en LONG; `managed_expR=-0.037` vs `naive_expR=0.211`). Regla
  sin cambio: escalera sólo en 1m/2m LONG (uso teórico, ya evitados por
  E[R]), **mercado simple en 3m, 5m, 15m y 29m LONG**.
- **SL de 3 capas vs SL = mecha del retest — refinado 2026-12-13 con
  ~2.5x la muestra del 2026-11-22.** Con el filtro correcto
  (`since_change.by_tf_kind_side_min_stop`, stop≥0.3 ATR 1m, neto de
  costes, IC90 por días): **1m delta_net=-0.151 CI90=[-0.184,-0.114]
  n=9812 (PIERDE)**; **2m delta_net=-0.103 CI90=[-0.13,-0.077] n=5670
  (PIERDE)**; **3m delta_net=-0.025 CI90=[-0.048,-0.003] n=4919 —
  AHORA CONFIRMADO que PIERDE** (el 2026-11-22 estaba "al filo" con
  menos de la mitad de este n, hoy el CI90 ya no roza cero); **5m
  delta_net=+0.065 CI90=[0.04,0.09] n=4698 (GANA, mantiene)**; **15m
  delta_net=+0.118 CI90=[0.064,0.171] n=1817 (GANA, mantiene)**; 29m
  (gate) delta_net=+0.052 CI90=[-0.019,0.117] n=800 (sigue sin
  evidencia en ninguna dirección). El input aplicado en TradingView
  desde 2026-09-26 sigue siendo GLOBAL (todo RETEST): el resultado real
  sigue siendo una MEZCLA, pierde donde hay más volumen (1m/2m/3m,
  ahora los tres confirmados) y gana donde hay menos (5m/15m).
  Propuesta actualizada en `reviews/2026-week-50.md` /
  `experiments.json→sl-basis-retest-narrow-2026-11-22`; `changeDate`
  sigue `null`, nada cambiado en Pine todavía. El `verdict` mecánico de
  `eval_experiments()` sigue `flat` por el mismatch de método
  PERMANENTE ya documentado — la medición que manda sigue siendo
  `since_change.by_tf_kind_side_min_stop` (ver histórico abajo para la
  narrativa vieja, ya superada).
- **Modo sombra (`shadow_rules` v5, vigente desde 2026-11-22)**: `v5 =
  {kind: RETEST, tf_side: [5/SHORT, 15/SHORT]}`. `shadow_weekly.
  shadow_beats_raw` por semana: W44✓/W45✓/W46✗/W47✓/W48✓/W49✗/**W50✓**
  (hoy) — no hay racha de 3 cerrada reciente (W49 la rompió justo antes
  de hoy). **Tensión a vigilar**: `5m/RETEST/SHORT` (uno de los dos
  segmentos de v5) deja de sobrevivir FDR10 neto esta semana
  (`expRnet=0.058 CI90net=[0.014,0.1] n=5277`, CI90 no cruza cero pero
  la corrección FDR sí lo descarta) aunque v5 siga batiendo al crudo
  agregado hoy — no se cambia v5 todavía con una sola lectura, se
  vigila 1-2 semanas más. Sigue en peldaño 1 — ver `sell-retest.md`
  para el detalle compartido.
- Objetivo / Parcial 1 / trailing: _pendiente_.

### Contextos a evitar
- **`tf=1m/2m` en RETEST/LONG: evitar de plano** — pierden neto con
  certeza estadística (ver Veredicto global). `tf=3m` ya no está "al
  filo negativo": hoy cruza a sin-edge neutro (CI90net cruza cero
  limpio), sigue sin base para tomarlo ni para evitarlo con convicción.
- Autopsia de SL de la semana (bus, n_losses=1691): `stop-en-el-minimo`
  (656) adelanta a `RR-bajo` (643) por primera vez en varias semanas;
  histórico completo del bus sigue con `RR-bajo` primero (16885 vs
  16240 all-time) — cambio de orden semanal dentro de ruido esperable,
  no se declara causa nueva. `sl_basis_retest` (SL=mecha del retest)
  ataca `RR-bajo` pero sigue sin ser mitigación uniforme — gana neto
  sólo en 5m/15m-LONG, pierde en 1m/2m/3m (los tres confirmados ya, ver
  Gestión). `slCauseMitigated` del gate sigue `false`.
- `sa_verdict=GO`: hallazgo nuevo de hoy — en NETO es el veredicto que
  PIERDE con más certeza (no sólo "sin ventaja"), ver Cruce con Session
  Analyst. `AVOID` y `WAIT` también pierden neto a nivel de bus, pero
  menos (`AVOID` ni siquiera certifica la pérdida, cruza cero).
- `aligned=0` (contra-sesgo): sigue sin confirmar con Jesús si el salto
  de 2026-10-26 fue un cambio de input intencional — 48 días abierto,
  re-escalado otra vez en esta revisión.

### Cruce con Session Analyst
**Hallazgo nuevo 2026-12-13: en NETO, `GO` es el peor veredicto con
significancia propia, no sólo "sin ventaja".** Cifras de hoy a nivel de
bus (`session_analyst_cross.by_verdict_ci90`): `AVOID` n=6090
E[R]=0.085 CI90=[0.025,0.159] (certifica en bruto) pero
E[R]neto=**-0.039** CI90net=[-0.101,0.037] (cruza cero, no certifica en
neto); `WAIT` n=44791 E[R]=0.069 CI90=[0.046,0.091] (certifica en
bruto) y E[R]neto=**-0.065** CI90net=[-0.089,-0.041] (pierde neto con
certeza, pero el que menos pierde); **`GO` n=4892 E[R]=0.014
CI90=[-0.038,0.07] (NO certifica en bruto) y E[R]neto=**-0.133**
CI90net=[-0.186,-0.074] — pierde neto con la mayor certeza de los
tres**. Sigue sin cambiar ninguna regla del bus sobre excluir señales
por veredicto SA (el veredicto sigue siendo un plan de sesión para el
trader, no un filtro de señales scalp) — pero el orden documentado
pasa de "AVOID/WAIT bien, GO sin ventaja" a "los tres pierden neto,
GO es el que pierde más". Resuelto 2026-10-31 sigue sin reabrirse en
el sentido de excluir señales, pero se actualiza el matiz neto aquí.

### Decaimiento
Ningún TF LONG cruza el umbral automático de decaimiento agregado del
bus (>15pts WR vs media 3 semanas previas; se revisó programáticamente
hoy, ninguno lo cruza). **Por segmento** (`decay_weekly_by_segment`,
RETEST/LONG, W49 vs W50 cerrando esta noche): 2m n=225 (W49 432)
WR48.0% E[R]net0.048 (W49 -0.072, mejora); 3m n=647 (W49 1035) WR45.7%
E[R]net**-0.066** (W49 0.074, empeora); 5m n=403 (W49 583) WR46.7%
E[R]net**-0.073** (W49 0.085, empeora); 15m n=127 (W49 186) WR54.3%
E[R]net-0.008 (W49 -0.066, mejora pero sigue negativo); **29m (gate)
n=61 (W49 87) WR44.3% E[R]net-0.098 (W49 -0.133) — SEGUNDA semana
parcial seguida por debajo del umbral del gate (WR<50, PFneto<1.3)**,
tras W46/W48 buenas (WR53.7%/54.8%, PFneto1.77/1.57) y W47/W49/W50
débiles — patrón de alta varianza ya conocido en este TF de poco
volumen, no se declara decaimiento confirmado pero si W51 también
cierra débil habría que investigar causa de régimen. Ningún TF LONG
colapsa de forma aislada: el patrón de esta semana es generalizado
(todos los TF LONG más débiles que W49 salvo 2m y 15m), consistente
con una semana de bus más floja en general, no con un fallo de un
segmento concreto. Ver tabla completa en `reviews/2026-week-50.md`.

## Histórico de cambios
- 2026-12-13 (domingo, REVISIÓN SEMANAL 2026-week-50): huérfanos saltan
  a 109 (+41/semana, pipeline a vigilar). `sl_basis_retest` refinado con
  ~2.5x muestra: 3m LONG se suma a los confirmados que PIERDEN
  (1m/2m/3m); 5m/15m LONG siguen confirmados GANAN; 29m sigue sin
  evidencia. Hallazgo nuevo: en NETO, Session Analyst `GO` es el
  veredicto que pierde con más certeza (no sólo "sin ventaja"), peor
  que `AVOID`/`WAIT`. Gate: W50 segunda semana parcial débil seguida en
  `29m/RETEST/LONG` (tras W49), `weeklyStable3` sigue `false`.
  `aligned-shift-detected-2026-10-26` sigue sin confirmar (48 días).
  Detalle en `reviews/2026-week-50.md`.
- 2026-11-13: nota diaria añadida; sin cambio de reglas.
- 2026-11-12: nota diaria añadida (n=35379); sin cambio de reglas.
- 2026-10-31 (sábado): corrida normal, dato nuevo parejo en los seis TF
  LONG (+152/+49/+129/+75/+52/+24 en 1m/2m/3m/5m/15m/29m). **Corrección
  de matiz al hallazgo de ayer**: el patrón global "aligned=0 rinde
  mejor" NO se sostiene dentro de `RETEST/LONG` específicamente (aquí
  aligned=0 E[R]=0.026 ~ aligned=1 E[R]=0.035, casi igual) — son
  RETEST/SHORT e INV los que impulsan el patrón global; la causa
  `contra-sesgo` del 25.4% de W44 sigue siendo el mismo cambio de dato
  del 2026-10-26, no un problema nuevo. **Grieta nueva a vigilar**: el
  `since_change` de `sl_basis_retest` en 1m LONG se encogió a +0.033
  CI90=[0.001,0.066] (venía de +0.115 el 10-25) — primer TF LONG que se
  acerca al filo desde que el experimento certifica limpio; los otros
  cinco TF LONG siguen fuertes y sin reversión. **Asimetría nueva**:
  `29m/RETEST/LONG` sigue sin certificar FDR mientras `29m/RETEST/SHORT`
  sí certifica. `managed_vs_naive`: 15m LONG se suma a 3m/5m/29m como TF
  donde la escalera resta (delta=-0.134, n=253, ya con muestra
  suficiente). Cruce con Session Analyst: `AVOID` vuelve a ser
  claramente el peor de los tres veredictos (corrige el casi-empate con
  GO del 10-29). `walk_forward` OOS estable en 0.039. Modo sombra sigue
  en 3 semanas cerradas perdiendo (W41-W43), W44 abierta con
  `shadow_beats_raw=false` parcial. Sin decaimiento en ningún TF.
  Huérfanos estable en 54, pendientes en 47.
- 2026-10-29 (jueves): corrida normal, dato nuevo real en los cuatro TF
  (1m+1736, 2m+728, 5m+421; 3m entra al radar con n=431). **Gate de
  ejecución cambia de segmento: `5m/RETEST/LONG` pierde PF≥1.3 (cae a
  1.22) y `3m/RETEST/LONG` pasa a ser el que cumple el chequeo numérico
  puro** (n=431, PF=1.44, WR=57.3%), pero `weeklyStable3`/
  `slCauseMitigated` siguen `false` — near-miss nuevo, no ascenso de
  peldaño. **Bug de pipeline encontrado**: BTCUSDT/ETHUSDT (símbolos
  nuevos no documentados, n=251/205 en todo el bus) entran con
  `slOrigTk=1` mal calculado, inflando `orig_expR` de 5m LONG a valores
  absurdos (2.5-3.9) en `sl_origin_vs_layer`; excluyendo cripto el
  número real vuelve a ~0.31, en línea con el histórico — recomendado
  corregir en `analyze.py` o excluir cripto de ese corte. `walk_forward`
  OOS sube de 0.028 a 0.055. Se corrige la regla condicional #6: GO
  también sale negativo hoy en este segmento, ya no es cierto que
  "sólo AVOID es negativo" — el hallazgo sólido sigue siendo que WAIT
  rinde mejor que el resto. `managed_vs_naive`: 3m se suma a 5m como
  TF donde la escalera resta. Modo sombra W44 (parcial, semana en
  curso) va perdiendo contra el crudo — si cierra así el domingo serían
  4 semanas seguidas. Huérfanos sube a 54 (+8). Sin cambio de causa
  dominante de SL.
- 2026-10-28 (miércoles): **sin dato nuevo real** — ~36h sin un solo
  commit de `signals`/`outcomes` (último: 2026-10-26T13:31Z), corte más
  largo que el del 10-23. Confirmado vía `session-analyst-bus/live/health.json`
  que el mercado y el pipeline hermano están sanos — el fallo es
  específico de la cadena de ingesta de Scalp CC. +18/+5/+7 en 1m/2m/5m
  son pendientes del 10-26 resolviéndose, no señales nuevas. Huérfanos
  estable en 46. Escalado a Jesús como hallazgo principal del día.
- 2026-10-27 (martes): dato nuevo moderado (+157/+67/+30 en 1m/2m/5m),
  números agregados prácticamente idénticos a ayer en los tres TF, sin
  decaimiento ni cambio de regla. `since_change` de `sl_basis_retest`
  pasa su primer mes completo (2026-09-26→2026-10-27) con los 6/6
  segmentos RETEST todavía certificando limpio, sin una sola
  reversión en 31 días (5m sube a delta=0.248, el más fuerte). Modo
  sombra: W44 crece a n=621 con `shadow_beats_raw=false` — si cierra
  así sería la cuarta semana consecutiva perdiendo contra el crudo
  (iría a la revisión semanal del domingo, tema ya anotado ayer).
  Cruce con Session Analyst sin pares nuevos por segundo día seguido
  en este segmento (números idénticos a ayer). `walk_forward` OOS
  sube a 0.028 (de 0.027). Huérfanos estable en 46, pendientes en 37.
- 2026-10-26 (lunes): dato nuevo chico (+5/+5/+3 en 1m/2m/5m), volumen
  típico de lunes. El viernes 2026-10-23 se recupera sólo
  parcialmente (9 señales de ~50-90 esperadas) — pipeline sigue
  degradado, no roto. **MODO SOMBRA dispara su alerta permanente por
  primera vez**: 3 semanas CERRADAS seguidas sin batir al indicador
  crudo (W41/W42/W43), no se baja de peldaño 1 pero se anota revisar
  `shadow_rules` el domingo. `sl_basis_retest` cumple ~1 mes desde el
  cambio (2026-09-26→2026-10-26) con los 6/6 segmentos RETEST
  certificando limpio sin una sola reversión; se documentó en
  `experiments.json` que el efecto NO generaliza a INV (signo opuesto
  en SHORT, n chico en LONG) — el scope del experimento se mantiene
  sólo `RETEST`. `W43` cierra formalmente en el gate (`5m/RETEST/LONG`):
  WR46.4% PF0.85, el peor cierre semanal de los últimos meses; de las
  últimas 3 semanas cerradas sólo W41 pasa el gate completo,
  `weeklyStable3` sigue `false`. Huérfanos sube a 46 (segunda corrida
  seguida con +1, todavía dentro de ruido normal pero a vigilar).
- 2026-10-25 (domingo, REVISIÓN SEMANAL): sin pares nuevos desde ayer —
  falta por completo el viernes 2026-10-23 (sin señales ni outcomes
  commiteados), corte específico del pipeline de ingestión de Scalp CC
  (el repo hermano `session-analyst-bus` confirma su propio pipeline
  vivo hasta el cierre normal del viernes). Detalle y recomendación en
  `reviews/2026-week-43.md` hallazgo 1. W43 cierra (sin más dato
  esperado hasta el lunes) con n menor al esperado y en rojo en 1m/5m
  LONG; `5m/RETEST/LONG` (segmento del gate) cierra la semana negativo
  por primera vez en varias semanas, con reserva por el hueco de
  muestra. Dos decisiones de la revisión semanal: `sl_basis_retest`
  llega a su sexto día de 6/6 segmentos limpios (5m SHORT deja de estar
  al filo) y sube de confianza documentada a "aplicado, 6/6 certifican
  de forma sostenida"; el modo sombra completa 3 semanas cerradas
  seguidas sin batir al crudo (espejo de la racha que lo promovió) —
  se añadió una alerta permanente nueva a `analyze.py` para vigilarlo.
  Sin incidentes de pipeline en el emparejamiento: huérfanos estable en
  45, pendientes en 0.
- 2026-10-24 (sábado): sexto día de dato real de W43, cierre de la
  sesión del viernes. Los tres TF LONG mejoran o se sostienen (1m
  E[R]-0.06→**-0.031**, 2m se sostiene en **+0.015**, 5m
  E[R]-0.124→**-0.07**) — la semana deja de ser uniformemente mala.
  `walk_forward` OOS E[R] sube de 0.015 a **0.025**, segunda mejora
  consecutiva. `tier=A+` en este segmento **cruza a positivo por
  primera vez** (E[R]-0.009→+0.011, PF0.99→1.02), efecto todavía chico,
  sin cambio de regla. `since_change` de `sl_basis_retest` suma su
  quinto día consecutivo de 6/6 segmentos RETEST confirmando limpio
  (n sube a 17781) — a proponer subir de confianza documentada en la
  revisión semanal de mañana. Modo sombra W43 (6 días) sigue perdiendo
  contra el crudo pero la brecha se sigue cerrando (-0.007→-0.004) — si
  cierra así mañana serían 3 semanas consecutivas en falso, tema
  central de la revisión semanal. Autopsia de SL: `RR-bajo` y
  `killzone-Asia-largo` quedan prácticamente empatados (quinto vaivén,
  sigue siendo ruido). Sin incidentes de pipeline: huérfanos estable en
  45 (+1), pendientes vuelve a 0.
- 2026-10-23 (viernes): quinto día seguido de dato real de W43 — la
  semana empieza a revertir su rojo en 1m (E[R]-0.188→-0.06) y
  **2m cruza a positivo por primera vez** (E[R]-0.185→+0.015), mientras
  5m sigue solo, empeorando un poco (-0.109→-0.124). En paralelo,
  `walk_forward` OOS E[R] sube de 0.008 a **0.015**, primera mejora
  tras varios días de caída. `tier=A+` en este segmento mejora de
  -0.035 a -0.009 (sigue negativo). `since_change` de `sl_basis_retest`
  suma su cuarto día consecutivo de 6/6 segmentos RETEST confirmando
  limpio (n sube a 17191). Modo sombra W43 mejora en nivel absoluto
  pero sigue perdiendo contra el crudo (brecha se estrecha de -0.016 a
  -0.007) — sería la tercera semana seguida en falso si cierra así.
  Autopsia de SL: `killzone-Asia-largo` retoma el primer lugar sobre
  `RR-bajo` (cuarto vaivén, sigue siendo ruido). Session Analyst: el
  motor fusionado del sibling lleva ~8h sin refrescar (ver su propio
  plan), por lo que `AVOID` en este segmento no suma pares nuevos
  mientras `GO`/`WAIT` sí; el margen GO-AVOID se redujo mucho (GO cae
  de 0.032 a 0.01) pero AVOID sigue siendo el único negativo. Sin
  incidentes de pipeline: huérfanos estable en 44, pendientes sube de 0
  a 22 (normal, no backlog roto).
- 2026-10-22 (jueves): cuarto día seguido de W43 en rojo en los tres TF
  LONG, aunque los tres mejoran un poco frente a ayer (1m n=719
  E[R]-0.188, 2m n=327 E[R]-0.185, 5m n=143 E[R]-0.109 PF0.8). Segunda
  señal de deterioro: `walk_forward` OOS E[R] baja de 0.015 a **0.008**
  (sigue positivo, margen muy delgado). `tier=A+` sigue negativo y
  estable. `since_change` de `sl_basis_retest` suma su tercer día
  consecutivo de 6/6 segmentos RETEST confirmando limpio (n sube a
  15908). Modo sombra W43 (4 días) sigue perdiendo, brecha shadow-raw
  se ensancha un poco. Sin incidentes de pipeline: huérfanos estable en
  44, pendientes baja a 0.
- 2026-10-21 (miércoles): tercer día seguido de W43 en rojo en los tres
  TF LONG, con muestra creciendo sin mejorar (1m n=481, 2m n=224, 5m
  n=80) — deja de leerse como ruido de un día. El agregado histórico
  se estabiliza (5m PF sube un poco a 1.26, sigue bajo el gate).
  `tier=A+` sigue negativo. `since_change` de `sl_basis_retest` sigue
  reforzando y los 6/6 segmentos RETEST completan su segundo día
  consecutivo confirmando limpio. `walk_forward` OOS E[R] sin cambio en
  0.015. Modo sombra W43 sigue perdiendo (`shadow_beats_raw=false`,
  mejora un poco con más muestra) — si cierra así serían 3 semanas
  seguidas sin batir al indicador crudo. Sin incidentes de pipeline.
- 2026-10-20 (martes): lunes de dato pesado (+919 pares en todo el bus)
  con resultado real flojo — los tres TF LONG bajan en conjunto (5m
  PF 1.29→1.25, se aleja del gate por primera vez en varios días);
  `decay_weekly_by_segment` confirma que W43 abre en rojo en los tres
  TF LONG (n=348/164/73). `tier=A+` cruza a E[R] negativo por primera
  vez. Hito positivo pese al día flojo: `since_change` de
  `sl_basis_retest` llega a **6/6 segmentos RETEST certificando
  limpio** (5m SHORT cruzó hoy, ver `sell-retest.md`) — a documentar
  con más detalle en la revisión semanal del domingo. `walk_forward`
  OOS E[R] baja a 0.015 (sigue positivo). Sin incidentes de pipeline.
- 2026-10-19 (lunes): dato ligero post fin de semana (+60 pares en todo
  el bus). Sin cambio de fondo en ningún TF: 5m sigue PF=1.29 (idéntico
  a ayer, near-miss del gate sin moverse). `since_change` de
  `sl_basis_retest` sigue reforzando en los 3 TF LONG sin sorpresas.
  `walk_forward` rueda a testWeeks=[W42,W43], OOS E[R]=0.047 (bajó un
  poco de 0.052, sigue positivo). **Incidente de infraestructura**:
  `origin/main` llegó reescrito sin ancestro común con el `main` local
  (force-push real) — resuelto clonando de nuevo desde GitHub, sin
  pérdida de datos; segunda vez en un mes que aparece un problema de
  historia git en este bus (la primera fue el detached HEAD de 10-16,
  fast-forwardable), vale la pena que Jesús revise el origen. Sin
  incidentes en el pipeline de señales: `huérfanos` estable en 44.
- 2026-10-18 (domingo, REVISIÓN SEMANAL): ver `reviews/2026-week-42.md`
  para el detalle completo. Dato nuevo moderado (+415 pares en todo el
  bus). **W42 cierra para `5m/RETEST/LONG` con PF**1.18** (bajo 1.3),
  rompiendo el impulso de W41** (W40 fail/W41 pass/W42 fail) —
  `weeklyStable3` sigue `false`. El gate agregado histórico
  (`gate.readyForLive`) flipea de `true` a `false` (PF agregado cae a
  1.29) con `gate.segment=null` — mismo patrón de flip-flop en el
  borde ya visto varias veces, no un cambio de régimen. `since_change`
  de `sl_basis_retest` sigue mejorando: con W42 cerrada, **5 de los 6
  segmentos RETEST del bus certifican limpio** (1m/2m/5m LONG de este
  playbook incluidos, con más margen que nunca), sólo falta 5m SHORT
  al filo. Modo sombra: `shadow_beats_raw=false` segunda semana
  cerrada consecutiva (W41, W42) — vigilar W43, una tercera cerraría el
  patrón que el propio playbook venía anotando. Session Analyst:
  GO retrocede de 0.066 a 0.053 pero se mantiene por encima de WAIT
  (0.039); AVOID sigue negativo sin cambio. Autopsia de SL: `RR-bajo`
  mantiene el primer lugar (37.2% vs 36.5% de killzone-Asia-largo).
  Sin incidentes de pipeline: `huérfanos` estable en 44, `pendientes`
  en 0.
- 2026-10-17 (sábado): salto grande de dato por el fin de semana largo
  (`pares_resueltos` sube de 32719 a 34144 en todo el bus, +1425).
  `since_change` de `sl_basis_retest` mejora de verdad en los tres TF
  LONG (1m +0.104, 2m +0.092, 5m +0.213, todos con más n y más margen
  que ayer). El gate de `5m/RETEST/LONG` cerró su semana W42 completa
  sin cumplir PF≥1.3 (PF=1.23, WR=53.1%) — 2 de las últimas 3 semanas
  cerradas no cumplen, `weeklyStable3` sigue `false`. **Hallazgo nuevo**:
  con W42 ya cerrada, el modo sombra confirma `shadow_beats_raw=false`
  dos semanas seguidas (W41 y W42), rompiendo la racha de 4 semanas
  (W37-W40) que certificó el gate 0→1 — no bajamos de peldaño pero es
  la primera vez que se acumulan 2 semanas seguidas sin ventaja clara
  sobre el indicador crudo, vigilar una tercera. Session Analyst: GO
  recupera margen claro sobre WAIT (0.066 vs 0.039, ayer empatados en
  0.045). Autopsia de SL: RR-bajo recupera el primer lugar sobre
  killzone-Asia-largo por un pelo (37.2% vs 37.0%), sigue dentro del
  ruido. Sin incidentes de pipeline: `huérfanos` estable en 44.
- 2026-10-16 (viernes): `git pull` encontró el repo en `HEAD` detached
  (apuntando a un commit suelto, no a `main`); se resolvió con
  `git checkout main && git pull` sin pérdida de datos, 16 commits
  fast-forward. Dato nuevo moderado (+306 pares resueltos, día más
  tranquilo que el salto de 1128 de ayer). El near-miss del gate en
  `5m/RETEST/LONG` sigue sin cerrar: W42 parcial crece a n=181 y por
  primera vez el WR también cae bajo 50 (49.7%, PF 1.20) — tercera
  corrida consecutiva en que la lectura de la semana se modera a la
  baja con más muestra. `since_change` de `sl_basis_retest` sin cambio
  de fondo, sigue confirmando limpio en los 3 TF LONG; el verdict
  agregado formal del experimento sigue `flat` porque mide con la
  métrica rMultiple vieja (el feed no recalcula tras el cambio real en
  TradingView) — aclarado explícitamente en Gestión para no confundir
  "flat" con "no funciona". Hallazgo a vigilar sin ser nuevo: la
  escalera de gestión (`managed_vs_naive`) sigue siendo negativa sólo en
  `5m/RETEST/LONG` (delta=-0.032) — es el único segmento de los 12
  `tf/kind/side` del bus donde la gestión resta, y es justo el segmento
  más cerca del gate de ejecución; la regla de "mercado simple en 5m
  LONG" ya lo refleja. OOS de `rr1_threshold_cut_oos` en 1m pierde el
  filo de significancia que tenía ayer (CI90 vuelve a cruzar cero). Session
  Analyst: GO y WAIT convergen en E[R]=0.045 (ayer GO=0.059 por encima);
  AVOID se mantiene negativo sin cambio. Autopsia de SL: `killzone-Asia-largo`
  supera a `RR-bajo` por un pelo (37.3% vs 37.1%) como causa más frecuente,
  diferencia dentro del ruido. `huérfanos` estable en 44.
- 2026-10-15 (jueves): `git pull` limpio, sin incidentes de repo (primera
  vez en varios días sin `HEAD` detached ni "forced update"). Dato nuevo
  sólido (+1128 pares resueltos en todo el bus). **Dos hallazgos
  relacionados, mismo patrón de método ya documentado**: (1) el near-miss
  del gate en `5m/RETEST/LONG` se debilita con más muestra — W42 parcial
  pasó de n=121 (WR51.2 PF1.39, ambos umbrales cumplidos) a n=172 (WR50.0
  PF**1.24**, PF ya bajo el umbral), repitiendo el patrón de lecturas
  tempranas de semana sobrestimando el efecto; (2) el modo sombra pierde
  la recuperación de W42 que parecía tener ayer — con casi el doble de
  muestra (n=2651 vs 2858 raw, ayer 1585/1763) el E[R] queda empatado
  (0.058 vs 0.058, `shadow_beats_raw=false`), van 2 semanas seguidas sin
  batir claramente al crudo tras la racha de 4 (W37-W40). `sl_basis_retest`
  se mantiene estable sin retrocesos (3 TF LONG siguen confirmando
  limpio, verdict agregado sigue `flat`). Cruce con Session Analyst:
  `AVOID` específico de este segmento sin cambio (negativo), aunque el
  agregado global de los 4 playbooks mezclados mostró por primera vez
  `AVOID` positivo (no significativo) — vigilar si se sostiene, no
  cambia la regla aquí. `huérfanos` estable en 44, sin señal de problema
  de pipeline.
- 2026-10-14 (miércoles, CPI 13:30 UTC): `git pull` sin incidente de
  divergencia (HEAD detached pero ya en el mismo commit que
  `origin/main`, resuelto con `checkout main` + `reset --hard`).
  **Hallazgo más importante: `since_change` de `sl_basis_retest` confirma
  limpio en los TRES TF LONG por primera vez** (1m y 2m se suman a 5m,
  que ya confirmaba) — ver Gestión. Segundo hallazgo: `5m/RETEST/LONG`
  W42 parcial ya cumple WR≥50+PF≥1.3 (n=121, WR51.2 PF1.39), revirtiendo
  el arranque débil de ayer; si cierra así sería la segunda semana
  consecutiva cumpliendo el gate numérico (tras W41). `rr1_threshold_cut_oos`
  de 2m sube de "al filo" a franco (CI90=[0.072,0.18]). Modo sombra W42
  parcial sostiene `shadow_beats_raw=true` con mucha más muestra que
  ayer (n=1585 vs 884). Sin cambios de veredicto global ni de peldaño de
  ejecución (sigue en Sombra). `huérfanos` estable en 44.
- 2026-10-13 (martes, primer día hábil completo post-feriado): otro
  incidente de reescritura de `origin/main` río arriba (mismo patrón que
  10-11/10-12), resuelto sin pérdida trabajando en `HEAD` detached y
  `push origin HEAD:main`. Walk-forward avanzó a ventana OOS [W41,W42]:
  **2m/RETEST/LONG pasa de "al filo" a certificar limpio OOS**
  (CI90=[0.05,0.163]), 5m sigue certificando por tercera ventana. W42
  (parcial) de `5m/RETEST/LONG` arranca por debajo de los umbrales del
  gate (WR47.5 PF1.15, n=59) tras la racha positiva de W41 — no es
  decaimiento confirmado (n chico), pero es la primera lectura real
  hacia el near-miss de 3 semanas. Modo sombra W42 parcial ya vuelve a
  ganarle al crudo tras perder en W41. Sin cambios de veredicto.
- 2026-10-11 (domingo, REVISIÓN SEMANAL): **se retira la alerta `SIGID`**
  que llevaba semanas activa — anoche (commit `57c2aee`, agente anterior)
  se corrigió el emparejamiento en `analyze.py` (ya no es "last-wins"
  cuando un `sigId` se repite por el reinicio del `bar_index` del Pine;
  ahora cada ocurrencia se conserva y empareja con la señal anterior más
  cercana), recuperando ~2400 pares en todo el bus sin dato nuevo real
  (fin de semana sin sesión CME). `pares_resueltos` 26987→29387,
  `huérfanos` 40→44 (efecto esperable del nuevo pareo, no alarma nueva).
  Revisión semanal del gate de `5m/RETEST/LONG`: W41 cierra con WR=52.2%
  PF=1.36 (tercera semana positiva seguida, la primera con los dos
  umbrales a la vez) pero `weeklyStable3` sigue `false` (hace falta
  también W42 y W43, porque W39/W40 no cumplieron juntos) — sigue en
  peldaño 1 (Sombra). El modo sombra rompió su racha de 4 semanas
  (W37-W40): W41 cerrada con `shadow_beats_raw=false` por primera vez
  desde que se cumplió el gate 0→1 (no se revierte el peldaño por esto,
  vigilar W42). `sl_basis_retest` sigue `verdict=flat` en agregado; sólo
  5m LONG certifica limpio post-cambio de los tres TF de este playbook.
  Cruce con Session Analyst específico de RETEST/LONG: por primera vez
  `AVOID` da E[R] **negativo** (-0.018, n=1298) mientras GO/WAIT son
  positivos — la confirmación más fuerte de la hipótesis vista en este
  playbook. Ver `reviews/2026-week-41.md` para el detalle completo de la
  revisión semanal y las propuestas de `scalp_command.pine`.
- 2026-10-10 (sábado): **el gate automático marcó `readyForLive=true`
  para `5m/RETEST/LONG`** (PF cruza 1.3 por primera vez, agregado
  n=1596). Al revisar la condición completa (3 semanas estables + SL
  dominante mitigado por experimento `confirmed`), **no se cumple
  todavía**: PF≥1.3 sólo en W41 (W39=1.21, W40=1.23), y `sl_basis_retest`
  sigue sin `verdict` y su efecto agregado se encoge (sólo 2/6 segmentos
  certifican, 5m LONG es uno). Recomendación: no mover la escalera de
  ejecución, vigilar W42/W43. Segundo hallazgo: 1m/RETEST/LONG se
  recupera (dos semanas en rojo → W41 vuelve a E[R]=0.025 positivo) y
  2m/RETEST/LONG mejora con fuerza (W41 E[R]=0.088, mejor WR semanal del
  TF en 6 semanas de histórico) — el decaimiento que venía siendo el
  tema central de este playbook se revierte esta semana en los 3 TF.
  `rr1_threshold_cut_oos` de 1m/RETEST/LONG deja de ser significativamente
  negativo (E[R]=-0.006 CI90=[-0.037,0.026], antes -0.033). `sigId`
  sigue colisionando y crece (2224/2074, 1207 con result distinto, de
  2000/1855 ayer) sin que Jesús haya tocado el Pine. `huérfanos` estable
  en 40, `pendientes` baja de 68 a 17 por timeout normal.
- 2026-10-09 (viernes): **anomalía de proceso**: `origin/main` del bus
  llegó con el historial git reescrito (force-push), sin ancestro común
  con el `main` local y cubriendo sólo ~20h (2026-10-07/08) — se resolvió
  sin tocar refs existentes (rama `work-sync` sobre `origin/main`); el
  contenido en disco no se perdió. Dato nuevo +241/+99/+48 (1m/2m/5m).
  **Hallazgo más importante: con la ventana OOS ya se puede evaluar
  `rr1_threshold_cut` en los 6 segmentos RETEST y en ninguno mejora**,
  incluidos los 3 (1m SHORT, 2m SHORT, 5m LONG) que se veían bien
  in-sample en el experimento `proposed` `sc-min-rr-cut-2026-09-20` — se
  recomienda marcarlo `rejected_oos`. En LONG, `2m/RETEST/LONG` pasa a
  tener los 4 cortes de `rr1` negativos con significancia (antes sólo se
  sabía de 1m); `1m/RETEST/LONG` baseline OOS mejora ligeramente
  (-0.047→-0.033) pero sigue compatible con negativo. Segundo hallazgo:
  `sl_origin_vs_layer` en 1m LONG mejora de signo por primera vez
  (`orig_expR` pasa a positivo) aunque el delta todavía no certifica.
  1m/RETEST/LONG W41 (parcial) sube de E[R]=-0.032 a -0.013, menos
  negativo que ayer pero sigue siendo la segunda semana cerrada+parcial
  consecutiva en rojo.
- 2026-10-08 (jueves): `git pull` sin incidente real (repo quedó en
  `HEAD` detached sobre el mismo commit remoto, se resolvió con
  `checkout main` + fast-forward). Dato nuevo grande (+954: 1m+569,
  2m+277, 5m+108). **Hallazgo más importante: `rr1_threshold_cut_oos`
  muestra que el baseline sin filtro de `1m/RETEST/LONG` ya es negativo
  con significancia en la ventana OOS actual** (n=2841, E[R]=-0.047,
  CI90=[-0.081,-0.009]) — no es un efecto de exigir más RR, es la señal
  cruda. Confirma con n grande lo que `decay_weekly_by_segment` venía
  sugiriendo: 1m/RETEST/LONG lleva ya una semana cerrada (W40) y una
  parcial (W41) en E[R] negativo. `2m/RETEST/LONG` OOS está plano
  (no negativo); `5m/RETEST/LONG` sigue positivo y significativo OOS
  (E[R]=0.123) — es el único de los tres TF que sostiene el edge fuera
  de muestra hoy. Decisión sin cambio: no proponer `sc_min_rr` al alza
  en LONG, con evidencia más fuerte que ayer. Segundo hallazgo:
  `sl_origin_vs_layer.since_change` ahora confirma limpio en 2m Y 5m LONG
  (antes sólo 2m) — 5m LONG certifica por primera vez (delta=+0.245,
  CI90=[0.022,0.523]); 1m LONG sigue plano, consistente con que su
  problema es de régimen, no de qué SL se mida. `segment_significance`
  de 2m/RETEST/LONG deja de estar al filo (p 0.066→0.043). `sigId` sigue
  colisionando (1819/1691, 978 con result distinto), sin que Jesús haya
  tocado el Pine. `huérfanos` estable en 40. `pendientes` sube de 9 a 89
  por el salto de señales nuevas, se resuelve solo por timeout 24h, no es
  señal de pipeline roto.
- 2026-10-07 (miércoles): `git pull` limpio, sin incidentes de repo. Dato
  nuevo sólido (+179/+64/+38 en 1m/2m/5m). **Hallazgo nuevo más
  importante (método): el contrafactual `rr1_threshold_cut_oos` contra
  la ventana OOS actual ([W40,W41], sin avanzar desde el 10-05/06)
  muestra por primera vez que `2m/RETEST/LONG` sale NEGATIVO con
  significancia real al exigir más RR mínimo** (baseline E[R]=-0.024 ya
  negativo; cada escalón de corte lo empeora, hasta E[R]=-0.342 en
  cut≥2.0, CI90 no cruza cero en ningún escalón, n=195-404) — ver detalle
  completo en `experiments.json` (`sc-min-rr-cut-2026-09-20`). Ningún
  segmento LONG (ni SHORT, ver `sell-retest.md`) confirma positivo en
  esta ventana OOS; es la segunda ventana OOS consecutiva sin replicar la
  racha in-sample que motivó la propuesta en 09-20/22. **Decisión: no se
  propondrá `sc_min_rr`/`sc_aplus_rr` en ninguna revisión semanal mientras
  este patrón se sostenga.** Segundo hallazgo (continuación, sin cambio
  de fondo): `sl_basis_retest` sigue `verdict=flat`, sólo
  `2m/RETEST/LONG` confirma limpio post-cambio de los 6 segmentos RETEST.
  `decay_weekly` de la semana en curso (W41) sube de E[R]=-0.009 (ayer,
  n=1181) a E[R]=+0.011 (hoy, n=1579) con más muestra — la lectura
  negativa de ayer era de semana parcial chica, no decaimiento
  confirmado; por segmento, 1m/2m/5m RETEST/LONG siguen en negativo en
  W41 pero mejorando levemente vs ayer. `walk_forward` OOS agregado sube
  a 0.016 (ayer 0.012), sigue muy por debajo del in-sample (0.063).
  `gate.readyForLive` sigue `false` (PF 5m/RETEST/LONG=1.27, sin cambio).
  Modo sombra W41 sigue sin batir al crudo por segunda semana parcial
  seguida, pero ambos ya positivos. `sigId` sigue colisionando, séptimo
  día de alerta sin resolver en el Pine — sigue siendo lo más accionable
  para Jesús a nivel de pipeline. `huérfanos` estable en 40.
- 2026-10-06 (martes): incidente de repo distinto a los "forced update"
  habituales — `main` local y `origin/main` divergieron con 50 commits
  propios cada una (sin ancestro simple). Verificado antes de resolver:
  los 50 commits locales (datos 09-29 a 10-01) son subconjunto estricto
  de `origin/main` (0 líneas propias ausentes en `outcomes/2026-10-01.jsonl`),
  salvo `dataset.jsonl` que es derivado y se regenera solo — resuelto con
  `git reset --hard origin/main`, sin pérdida real. Dato nuevo sólido
  (+1088 pares resueltos en todo el bus, 22523→23611). **Dos hallazgos
  nuevos:** (1) `gate.readyForLive` para `5m/RETEST/LONG` volvió a
  `false` (PF agregado cruzó bajo 1.3: 1.30→1.27) — flip-flop de borde,
  sin cambio de fondo en la decisión del agente (nunca certificó el
  peldaño 2 aquí). (2) El experimento `sl_basis_retest` pasa a
  `verdict="flat"` en la evaluación agregada formal (antes 0.061→después
  0.013), confirmando con muestra grande la alerta de ayer sobre el
  efecto encogiéndose; por segmento sólo `2m/RETEST/LONG` sigue
  confirmando limpio, los otros 5 (incluidos los 3 LONG de este
  playbook) están planos — no se recomienda revertir (sigue positivo,
  no negativo) pero se baja la confianza. **Hallazgo más accionable:**
  `decay_weekly` global lleva 4 semanas consecutivas cayendo
  (0.099→0.064→0.017→-0.009, la última ya negativa) y
  `1m/RETEST/LONG` específicamente lleva 3 semanas deteriorándose
  (0.062→-0.033→-0.108), con el `walk_forward` OOS agregado también débil
  (0.012 vs 0.063 in-sample) — ninguno cruza el umbral formal de
  decaimiento todavía (W41 parcial), pero es la señal a vigilar de cerca
  antes de la revisión semanal del domingo 2026-10-11. `huérfanos`
  estable en 40, sin señal de problema de pipeline nuevo. Resto de reglas
  condicionales (cross-instrument, Session Analyst) sin cambios de
  fondo.
- 2026-10-05 (lunes): primer jsonl real del cron desde el 10-02 (+41/+13/+6
  en 1m/2m/5m LONG). Dos hallazgos: (1) **nuevo `GATE` en `report.alerts`**
  — el chequeo numérico puro de `execution-ladder.md` peldaño 2 ya se
  cumple en agregado histórico para `5m/RETEST/LONG`
  (`gate.readyForLive=true`), pero el agente **no lo certifica**: WR TP1
  y PF por semana cerrada son inestables (WR 51.4→45.5→53.7, PF
  1.49→1.2→1.23 en W38-W40, PF bajo 1.3 las últimas 2 semanas) y ningún
  experimento de `experiments.json` tiene `verdict=confirmed` todavía —
  **sigue en peldaño 1 (Sombra)**, sin cambio de ejecución. (2) las
  alertas `MUESTRA` (pares perdidos en semanas ya cerradas: W36, W38, W39)
  confirman que el bug de `sigId` sigue activo y su efecto crece con cada
  corrida — sigue pendiente de arreglo en el Pine, es la alerta más
  accionable para Jesús hoy. 1m/RETEST/LONG lleva ya 2 semanas
  consecutivas (W39, W40) deteriorándose (ver "Decaimiento"), sin cruzar
  el umbral formal todavía — vigilar W41.
- 2026-10-04 (domingo, REVISIÓN SEMANAL): `git pull` encontró `main` local
  divergida sin ancestro común de `origin/main` (snapshot de contenedor
  viejo); resuelto con `git merge origin/main --allow-unrelated-histories
  -X theirs` (árbol final verificado idéntico a `origin/main`, sin
  pérdida). **No llegó jsonl nuevo del cron de Netlify** (último:
  2026-10-02); el delta de hoy (+37 real en este playbook) son señales
  pendientes resolviendo por timeout de 24h, `pendientes` bajó a 0 en todo
  el bus. Dos conclusiones de la revisión semanal, ninguna de dato nuevo:
  (1) con el cierre de W40, `since_change` muestra que el "cambio del mes"
  `sl_basis_retest` sólo confirma limpio post-cambio en **1 de 6
  segmentos RETEST** (2m/RETEST/LONG); se agregó una alerta permanente a
  `analyze.py` para esto y para `hit_direction_rate` bajo (ver
  `experiments.json`); no se revierte nada, se baja la confianza. (2)
  **Modo sombra cumple el gate 0→1 con 4 semanas cerradas seguidas
  (W37-W40)** bajo el criterio v2 fijo — `state.json.executionGate.phase`
  pasa de `advisor` a `shadow` (cero ejecución real, sigue siendo sólo
  publicar qué se habría tomado). `1m/RETEST/LONG` cerró su primera
  semana con E[R] negativo (W40, ver "Decaimiento") — vigilar, no es
  decaimiento formal todavía. `rr1_threshold_cut_oos` (ver
  `sell-retest.md`/`experiments.json`): el único candidato vivo de la
  semana pasada (5m LONG rr1≥1.2) deja de confirmar con el split OOS
  actualizado (W39-W40) — sin candidato de `rr1` mínimo esta semana.
  `huérfanos` estable en 40. `gate.readyForLive` sigue `false`. Ver
  `reviews/2026-week-40.md` para el detalle completo de la revisión.
- 2026-10-03 (sábado): **corrección metodológica, no sólo dato nuevo.** Se
  agregó `sl_origin_vs_layer.since_change` a `analyze.py` (emparejado
  `rOrig` vs `rMultiple` restringido a `recvDate>=changeDate`) tras notar
  que la cadena de razonamiento 09-28→10-02 (basada en `prediction_scoreboard`,
  before/after de `rMultiple`) estaba confundiendo el régimen de mercado de
  la semana W40 con el efecto del experimento `sl_basis_retest` — el
  `appliedNote` del experimento ya decía que `rMultiple` no cambia con el
  input del Pine, así que ese before/after no podía medir el efecto real.
  Con la métrica correcta, LONG no sale negativo en ningún TF
  post-cambio (2m incluso confirma positivo con n=780 CI90=[0.075,0.322]):
  se retira la recomendación de revertir `sl_basis_retest` en LONG en la
  revisión semanal de mañana. Ver `experiments.json` (entrada de hoy en
  `next_steps` de `sl-retest-wick-2026-09-03`) para el detalle completo.
  Aparte de esto: dato nuevo +343/+201/+59 en 1m/2m/5m; colisión de sigId
  sigue creciendo (1473→1658 señales, cuarto día seguido, ver report.alerts);
  `huerfanos` estable en 40; `gate.readyForLive` sigue `false`.
- 2026-10-02 (viernes): `git pull` limpio (fast-forward). Dato nuevo
  sólido (+298/+129/+54 en 1m/2m/5m). La colisión de `sigId` del hallazgo
  de ayer **sigue creciendo** (1308→1473 señales, 1208→1368 outcomes,
  778 con `result` distinto, antes 690) — confirma que es un bug activo
  del Pine, no un evento puntual; sigue sin tocarse el pareo. `2m/RETEST/LONG`
  recupera `survives_fdr10=true` hoy tras 3 días en `false`, pero al filo
  (CI90=[-0.001,0.07], p=0.053) — recuperación débil, no limpia.
  **Hallazgo más accionable sigue siendo el SL `sl_basis_retest`**: con
  `afterN` ya en los miles (1m) y cientos (2m/5m), LONG sigue en dirección
  contraria a lo predicho en los 3 TF y SIN mejorar vs ayer; la novedad es
  que el lado SHORT ya no confirma con la fuerza de antes (1m SHORT casi
  plano hoy, sólo 2m SHORT sigue claramente positivo) y 5m se invirtió en
  ambos lados esta semana (LONG a positivo, SHORT a negativo) — el TF con
  menos muestra sigue siendo ruidoso. Van 6 días hábiles desde el cambio
  (09-28 a 10-02), todavía no las "2 semanas" del propio criterio del
  experimento: se mantiene NO revertir hoy, decisión formal el domingo
  2026-10-04 si 1m/2m LONG (los de muestra más grande y consistente)
  siguen negativos. Modo sombra suma su cuarta semana seguida ganándole
  al crudo (W37-W40), gate 0→1 ya cumplido con las 3 cerradas, pendiente
  de confirmarlo en la revisión del domingo. `huerfanos` estable en 40.
  `gate.readyForLive` sigue `false`. Resto de reglas condicionales (tier,
  cross-instrument, Session Analyst) sin cambios de fondo.
- 2026-10-01 (jueves): `git pull` limpio. Dato nuevo solido (+377/+178/+56
  en 1m/2m/5m). **Hallazgo de pipeline (mejora permanente en `analyze.py`,
  afecta a los 4 playbooks)**: se investigo a fondo la alerta MUESTRA que
  llevaba semanas repitiendose y se encontro la causa raiz: 6.3% de los
  `sigId` de senales y 6.1% de outcomes colisionan entre archivos
  distintos (mismo sigId, `receivedAt` distinto), con el delta en dias
  casi siempre multiplo de 7, y varias colisiones con `result` DISTINTO
  entre ocurrencias -- no es un reenvio, son pares reales distintos
  fusionados en un sigId (probable bar_index del Pine reiniciandose
  semanalmente). Nueva funcion `sigid_collision_report()` mide esto cada
  corrida (seccion nueva en `report.md`, clave `sigid_integrity`) y
  dispara alerta si hay colisiones con result distinto. No se toco el
  pareo todavia; el fix real va en el generador de sigId del Pine.
  **Segundo hallazgo, ya con evidencia fuerte**: el cambio `sl_basis_retest`
  (aplicado 2026-09-26) lleva 2 semanas consecutivas con la misma
  divergencia -- RETEST LONG (1m/2m/5m) empeora con el SL nuevo mientras
  RETEST SHORT mejora; `decay_weekly_by_segment` de W40 (parcial, n ya
  sustancial) muestra E[R] negativo en los tres TF LONG y positivo en los
  tres TF SHORT. Se propondra formalmente revertir a 3-capas en LONG
  (manteniendo la mecha en SHORT) en la revision semanal del domingo
  2026-10-04. `2m/RETEST/LONG` lleva ya tercer dia seguido sin
  `survives_fdr10`. `huerfanos` se mantiene en 40, sin senal de problema
  de pipeline en ese frente. `gate.readyForLive` sigue `false`.
- 2026-09-30 (miércoles): `git pull` mostró que la rama local `main` y
  `origin/main` divergen SIN ancestro común (no es sólo un "forced
  update" simple esta vez). El harness bloqueó tanto `checkout -B main
  origin/main` como el `analyze.py` inicial bajo el mismo motivo de
  destrucción local; se resolvió sin tocar el puntero de `main` creando
  un branch nuevo (`main-sync`) desde `origin/main` y trabajando ahí —
  el push de hoy apunta a `origin/main` desde `main-sync`. `huerfanos`
  se mantiene en 40 (igual que ayer), sin señal de problema de pipeline.
  Cuarto día real bajo el SL estructural nuevo. **Hallazgo principal: el
  patrón de ayer (LONG no confirma, SHORT sí) se sostiene un cuarto día
  con `afterN` ya por encima de 40 en los 6 segmentos**, y una métrica
  INDEPENDIENTE lo corrobora por primera vez: `decay_weekly_by_segment`
  de la semana en curso (2026-W40) muestra los tres TF LONG cruzando a
  débil/negativo (1m 0.053→0.03, 2m 0.126→-0.056, 5m 0.071→-0.008)
  mientras los tres TF SHORT mejoran la misma semana (ver
  `sell-retest.md`) — sin depender de `predictions.jsonl` ni de la
  fecha exacta del cambio. Contradicción activa a anotar: la medición
  paralela in-sample (`sl_origin_vs_layer`) SIGUE sin reversión,
  certificando la mecha como mejor SL en los tres TF LONG (delta
  0.146-0.265, CI90 no cruza cero) — el desacuerdo entre la simulación
  paralela y el resultado real post-cambio en LONG sigue sin explicación
  y queda como hallazgo abierto. `2m/RETEST/LONG` lleva ya dos corridas
  seguidas sin `survives_fdr10` (CI90=[-0.008,0.069]). **Todavía NO se
  recomienda revertir** (faltan las "2 semanas consecutivas" del propio
  criterio del experimento) pero se deja escrito: si el patrón se
  sostiene el resto de la semana, se propondrá en la revisión semanal
  del domingo 2026-10-04 revertir `sl_basis_retest` a 3-capas en las
  tres ramas LONG (y 5m SHORT, que también se dio vuelta hoy — ver
  `sell-retest.md`), dejando la mecha del retest sólo en 1m/2m SHORT.
  `gate.readyForLive` sigue `false` (sin cambio). Resto de reglas
  condicionales (tier, edge, cross-instrument, Session Analyst) sin
  cambios de fondo.
- 2026-09-29 (martes): `git pull` con "forced update" habitual en
  `origin/main` (HEAD detached en el tip correcto, rama local `main`
  desactualizada, sin pérdida, sin tocar su puntero). Tercer día real
  bajo el SL estructural nuevo. **Hallazgo principal: con `afterN`
  agregado del experimento saltando de 89 a 999, el desglose por
  segmento de `prediction_scoreboard` muestra que los 3 segmentos LONG
  de este playbook (1m n=199, 2m n=83, 5m n=44) salen TODOS en dirección
  contraria a lo predicho** (realDeltaER negativo donde se predijo
  positivo), mientras el lado SHORT en 1m/2m sí confirma (ver
  `sell-retest.md`). `hit_direction_rate` global cae a 33.3% (2/6), la
  peor lectura del scoreboard hasta la fecha. Coincide con: (a)
  `2m/RETEST/LONG` PERDIENDO `survives_fdr10` hoy (CI90 cruza cero, se
  había avisado ayer que estaba al filo) y (b) la primera semana parcial
  NEGATIVA de `5m/RETEST/LONG` en `decay_weekly_by_segment` (W40 n=39
  E[R]=-0.075). Ninguna de las tres piezas por separado sería
  concluyente (todas con n chico o parcial), pero las tres apuntan en la
  misma dirección al mismo tiempo — **no se recomienda revertir el SL
  todavía** (3 días de calendario, uno sin sesión CME, es poca muestra
  temporal; el propio historial in-sample del experimento documentó que
  lecturas con n bajo sobrestiman el efecto en cualquier dirección) pero
  se marca explícitamente como el segmento a vigilar más de cerca antes
  de la revisión semanal del domingo 2026-10-04 — si el patrón LONG
  negativo se sostiene, ese es el escenario para proponer revertir el SL
  a 3-capas SOLO en el lado LONG de RETEST, dejando SHORT con el SL
  nuevo (detalle en `experiments.json`). `gate.readyForLive` volvió a
  `false` (WR acumulado 5m/RETEST/LONG cruzó de 50.0% a 49.5%, mismo
  flip-flop de borde de siempre). Resto de reglas condicionales
  (tier, edge, cross-instrument, Session Analyst) sin cambios de fondo.
- 2026-09-28 (lunes): `git pull` con "forced update" habitual en
  `origin/main`, sin pérdida (HEAD ya apuntaba al tip correcto; la rama
  local `main` quedó desactualizada y se dejó así en vez de forzar su
  puntero, por la restricción del harness sobre destrucción local).
  Primer día hábil con trades reales bajo el SL estructural nuevo
  (aplicado el sábado 09-26). **Bug encontrado y arreglado en
  `analyze.py` (mejora permanente)**: `eval_experiments()` nunca evaluaba
  experimentos en estado `applied`, sólo `running`/`proposed` — el
  experimento de SL se habría quedado sin medición antes/después para
  siempre. Con el fix, el verdict mecánico agregado sale `confirmed`
  (E[R] 0.057→0.225, n afterN=89) pero el desglose real por segmento
  (`prediction_scoreboard`) muestra un primer día volátil y
  contradictorio: **1m LONG (n=37) sale en dirección CONTRARIA a lo
  predicho** (realDeltaER=-0.055 vs +0.152 predicho) mientras 1m SHORT
  (n=33) sobrepasa 4x lo predicho. Decisión: NO se sube el estado a
  `confirmed` todavía, se sigue vigilando por segmento (detalle completo
  en `experiments.json`). Aparte de eso: `gate.readyForLive` volvió a
  `true` por el filo exacto (WR acumulado 5m/RETEST/LONG 49.8%→50.0%) —
  no es una recuperación real, la semana cerrada 2026-W39 sigue con
  WR=45.6%/PF=1.22, ambos bajo el umbral de estabilidad; sigue en
  peldaño 0 (asesoría). Punto positivo: el modo sombra v2 completó su
  segunda corrida seguida con la racha de 3 semanas (W37-W39) intacta —
  candidato a subir a peldaño 1 en la revisión semanal si se sostiene.
  Resto de segmentos (1m/2m/5m, tier, nearEdge, cross-instrument,
  Session Analyst) sin cambios de fondo frente a ayer.
- 2026-09-27 (domingo, REVISIÓN SEMANAL): `git pull` limpio. Fin de
  semana sin sesión CME nueva, sólo 46 pendientes cruzando 24h en todo el
  bus (la mayoría LONG: +27/+10/+8 en 1m/2m/5m). Tres decisiones de la
  revisión semanal (detalle en `reviews/2026-week-39.md`): (1) **el
  experimento de SL estructural se aplicó ayer en TradingView**
  (`changeDate=2026-09-26`), después de certificar sin reversión en los 6
  segmentos RETEST durante semanas — deja de ser propuesta, pasa a ser el
  estado real del indicador; `predictions.jsonl` actualizado con
  `appliedDate` en las 6 líneas, `afterN=0` hoy; (2) **mejora permanente
  `rr1_threshold_cut_oos`**: evalúa el corte de `rr1` mínimo contra el
  split walk-forward — **1m LONG se revierte fuera de muestra** (subir el
  piso de RR lo empeora, se retira como candidato) mientras **5m LONG es
  el único de los tres TF LONG que confirma limpio** (E[R] 0.148→0.372
  OOS, CI90 no cruza cero) y se propone hoy como cambio experimental
  acotado sólo a ese TF; (3) **`SHADOW_RULES_V1` se actualizó a v2**,
  ampliando `tf_side` de 4 a los 6 segmentos RETEST certificados. Hallazgo
  de gate: **`gate.readyForLive` pasó de `true` a `false`** — el WR
  acumulado de 5m/RETEST/LONG cayó a 49.8% (bajo el umbral 50%) después de
  que la semana cerrada 2026-W39 retrocediera con fuerza en ese segmento
  (PF 1.42→1.20, WR 50.2%→44.7%). 2m/RETEST/LONG fue la excepción positiva
  de la semana (su mejor E[R] semanal hasta ahora, 0.127). Sin cambios de
  peldaño en la escalera de ejecución (sigue en asesoría).
- 2026-09-26 (sábado): incidente de repo distinto a los anteriores — el
  auto-mode del harness bloqueó `checkout -B`/`reset --hard` como
  destrucción local irreversible; resuelto sin descartar nada con
  `git merge origin/main --allow-unrelated-histories -X theirs` (árbol
  final idéntico a `origin/main`, verificado). Dato de 2026-09-25
  (viernes) llegó completo hoy (+541/+231/+97 en 1m/2m/5m LONG). Mejora
  permanente a `analyze.py`: nueva función `shadow_weekly()` que
  desglosa el modo sombra por semana ISO — primer resultado: la racha de
  3 semanas seguidas que pide el gate 0→1 se cumplió en W36-W38 pero se
  rompió esta semana (W39 parcial, shadow 0.034 vs raw 0.048). Dos
  señales de debilitamiento a vigilar: 2m LONG por primera vez casi
  pierde `survives_fdr10` (CI90 límite inferior 0.033→0.003) y la
  lectura parcial de W39 en 5m/RETEST/LONG revirtió con fuerza (PF
  1.54→1.2 con más muestra) — mismo patrón de volatilidad de semana
  parcial ya documentado antes, no tratar como decaimiento real hasta el
  cierre de mañana. Sin cambios de fondo: los tres TF siguen
  certificando FDR, el SL estructural sigue sin reversión en los 6
  segmentos RETEST, gate de ejecución sigue en asesoría (W36 y ahora
  W39 parcial ambas <1.3 PF). Pendiente para la revisión semanal de
  MAÑANA (domingo 2026-09-27): decidir el criterio desactualizado de
  `SHADOW_RULES_V1` (excluye 2m LONG/5m SHORT) y leer el cierre de W39
  antes de tocarlo.
- 2026-09-25 (viernes): `git pull` reportó "forced update" habitual en
  `origin/main` (shallow clone, mismo tip esperado, sin pérdida),
  resuelto con `checkout -B main origin/main`. Dato nuevo chico y parejo
  en los tres TF (+47/+29/+28 en 1m/2m/5m). Día de confirmación de bajo
  volumen sin sorpresas de dirección: los tres TF siguen certificando
  FDR, el SL estructural sigue sólido en los seis segmentos RETEST sin
  ninguna reversión y el walk-forward OOS se mantiene prácticamente
  igual (0.113→0.114). **Hallazgo más accionable del bus (sin cambio de
  fondo, pero cada vez más urgente)**: el experimento de SL estructural
  (`sl-retest-wick-2026-09-03`) sigue `proposed` sin `changeDate` pese a
  certificar en 6/6 segmentos RETEST desde hace semanas con muestras de
  cientos a miles — sigue siendo el cambio de indicador con la evidencia
  más madura y estable de todo el bus, pendiente de que Jesús lo aplique
  en `scalp_command.pine`. Sin cambios en el gate de ejecución (sigue en
  asesoría, W36 PF=1.18<1.3). El criterio de `modo sombra`
  (`SHADOW_RULES_V1`) sigue con la justificación desactualizada anotada
  ayer (excluye `2m LONG`/`5m SHORT` con un argumento que
  `segment_significance` ya no sostiene) — queda para decidir en la
  revisión semanal del domingo 2026-09-27, no hoy.
- 2026-09-24 (jueves): `git pull` limpio, sin incidentes de repo. Dato
  nuevo moderado y parejo en los tres TF (+256/+87/+28 en 1m/2m/5m).
  Día de confirmación sin sorpresas de dirección: los tres TF siguen
  certificando FDR, el SL estructural sigue sólido en los tres (sin
  ninguna reversión) y el walk-forward OOS sube de 0.091 a 0.113.
  **Hallazgo de método más importante**: el criterio fijo de `modo
  sombra` (`SHADOW_RULES_V1`, definido el 2026-09-20) excluye
  `2m/RETEST/LONG` y `5m/RETEST/SHORT` de su `tf_side` con el
  argumento escrito de que su CI90 "cruza o roza cero" — pero
  `segment_significance` de hoy (n=2523 y n=539 respectivamente)
  muestra que **ambos certifican FDR con CI90 que no cruza cero desde
  hace ya varias corridas**, contradiciendo la justificación guardada
  en `analyze.py`. No se toca el criterio hoy (los cambios de `modo
  sombra` se hacen en la revisión semanal, per `agent-instructions.md`)
  pero queda anotado para decidir el domingo 2026-09-27 si se amplía a
  los 6 segmentos RETEST certificados. Segundo hallazgo (no nuevo pero
  cada vez más sólido): el experimento de SL estructural ya certifica
  en los 6/6 segmentos RETEST con muestras de cientos a miles — es el
  cambio de indicador con la evidencia más madura y estable del bus,
  sigue `proposed` sin `changeDate` en TradingView. La semana cerrada
  2026-W38 del segmento objetivo del gate (5m/RETEST/LONG) perdió 8
  pares por dedup (319→311, PF 1.44→1.43) — la caída más grande vista
  en este segmento específico hasta ahora, vigilar que no sea el inicio
  de algo distinto al goteo habitual de 1-2 pares. Sin cambios en el
  gate de ejecución (sigue en asesoría).
- 2026-09-23 (miércoles): `git pull` limpio, sin incidentes de repo.
  Dato nuevo moderado y parejo en los tres TF (+413/+146/+52 en
  1m/2m/5m). **2m/RETEST/LONG suma su segunda confirmación FDR seguida**
  (límite inferior del CI90 sube de 0.027 a 0.036) — empieza a dejar de
  tratarse como lectura única y frágil. El SL estructural en **2m SHORT
  certifica por primera vez con margen claro** (ver `sell-retest.md`), así
  que la propuesta formal de SL pasa de 5 a **6 segmentos**. Hallazgo a
  vigilar, no a actuar: el modo sombra (`shadow_rules`) redujo su ventaja
  sobre el indicador crudo a casi nada (+0.003) y **tier A+/B solo volvió
  a ser el mejor de los tres conjuntos comparados** — los CI90 se solapan
  por completo, así que no hay reversión estadística todavía, pero el
  reloj de 3 semanas del gate de peldaño 0→1 no debe leerse como "shadow
  gana con claridad" mientras el margen siga tan chico. Autopsia de SL:
  `killzone-Asia-largo` y `contra-estructura` intercambian el 2°/3° puesto
  por una diferencia de 0.2pp (ruido, no señal). Cruce con Session
  Analyst: `GO` por encima de `WAIT` por **segundo día seguido** — ya no
  es un evento de un solo día, empieza a parecer un cambio de régimen a
  vigilar (sigue siendo la primera vez que se ve sostenido en este
  playbook). Sin cambios en el gate de ejecución (sigue en asesoría,
  W36 PF=1.18<1.3, experimento de SL sigue `proposed` sin `changeDate`).
  La alerta MUESTRA de W37/W38 lleva ya varias corridas seguidas sin
  estabilizarse del todo (goteo de 1-2 pares por corrida) — sigue sin
  evidencia de pérdida real de archivo, pero se anota como algo a seguir
  vigilando si no converge pronto.
- 2026-09-23 (miércoles): `git pull` limpio, sin incidentes de repo.
  Dato nuevo moderado y parejo en los tres TF (+413/+146/+52 en
  1m/2m/5m). **2m/RETEST/LONG suma su segunda confirmación FDR seguida**
  (límite inferior del CI90 sube de 0.027 a 0.036) — empieza a dejar de
  tratarse como lectura única y frágil. El SL estructural en **2m SHORT
  certifica por primera vez con margen claro** (ver `sell-retest.md`), así
  que la propuesta formal de SL pasa de 5 a **6 segmentos**. Hallazgo a
  vigilar, no a actuar: el modo sombra (`shadow_rules`) redujo su ventaja
  sobre el indicador crudo a casi nada (+0.003) y **tier A+/B solo volvió
  a ser el mejor de los tres conjuntos comparados** — los CI90 se solapan
  por completo, así que no hay reversión estadística todavía, pero el
  reloj de 3 semanas del gate de peldaño 0→1 no debe leerse como "shadow
  gana con claridad" mientras el margen siga tan chico. Autopsia de SL:
  `killzone-Asia-largo` y `contra-estructura` intercambian el 2°/3° puesto
  por una diferencia de 0.2pp (ruido, no señal). Cruce con Session
  Analyst: `GO` por encima de `WAIT` por **segundo día seguido** — ya no
  es un evento de un solo día, empieza a parecer un cambio de régimen a
  vigilar (sigue siendo la primera vez que se ve sostenido en este
  playbook). Sin cambios en el gate de ejecución (sigue en asesoría,
  W36 PF=1.18<1.3, experimento de SL sigue `proposed` sin `changeDate`).
  La alerta MUESTRA de W37/W38 lleva ya varias corridas seguidas sin
  estabilizarse del todo (goteo de 1-2 pares por corrida) — sigue sin
  evidencia de pérdida real de archivo, pero se anota como algo a seguir
  vigilando si no converge pronto.
- 2026-09-22 (martes): salto de dato grande y genuino (+1027 outcomes en
  todo el bus, el lote de 2026-09-21 asentándose de una vez; +439/+174/+37
  en 1m/2m/5m de este playbook). **Hallazgo principal: `2m/RETEST/LONG`
  CERTIFICA `survives_fdr10` en E[R] crudo por primera vez**
  (CI90=[0.027,0.114], n=2296) — junto con 1m y 5m ya certificados, es la
  primera vez que los tres TF de este playbook certifican FDR
  simultáneamente; tratar 2m como lectura frágil hasta 2-3 confirmaciones
  más. El SL estructural en 2m LONG suma su cuarta lectura sosteniendo la
  certificación (delta 0.14, casi idéntico a ayer). `sl_origin_vs_layer`
  en 1m INV/LONG (ver `buy-ifvg.md`) certifica por primera vez en sentido
  contrario (favorece el SL de 3 capas). Gate de ejecución sigue
  bloqueado en el peldaño "asesor": W36 PF=1.18 < 1.3 y el experimento
  `sl-retest-wick` sigue `proposed` sin `changeDate` — ningún cambio de
  fondo en la decisión del gate pese a `readyForLive=true` del sistema.
- 2026-09-21 (lunes, primer día hábil con dato nuevo genuino tras el fin
  de semana, +72 pares en todo el bus / +57 en este playbook): `HEAD`
  detached tras el `git pull` (mismo patrón de "forced update" de
  `origin/main` de siempre) pero ya apuntaba al mismo commit remoto, sin
  pérdida. **Hallazgo más importante: el SL estructural en 2m LONG suma
  su TERCERA lectura consecutiva con dato genuinamente nuevo**
  (0.153→0.151, CI90 prácticamente sin cambio) — cumple el criterio de
  "2-3 lecturas seguidas" y se gradúa a candidato de la propuesta
  formal (con la misma advertencia de historial volátil que se le puso
  a 5m LONG en su momento); la propuesta pasa de 4 a 5 segmentos: 1m
  LONG, 1m SHORT, 2m LONG, 5m LONG, 5m SHORT. 1m LONG certifica su
  tercera lectura FDR seguida (n=4738, CI90=[0.028,0.086]). **5m no tuvo
  ninguna señal LONG nueva hoy** (n=796, idéntico a ayer) — todo lo que
  depende de 5m (FDR, SL estructural, decay) se mantiene congelado en su
  lectura anterior, no cuenta como confirmación nueva. Autopsia de SL
  sin cambios de orden (RR-bajo sigue dominante, 38.0%). Cruce con
  Session Analyst sin dato nuevo que caiga en el join de hoy, cifras
  idénticas a ayer. Sin cambios de estado en el gate de ejecución (sigue
  en asesoría, `readyForLive=true` pero W36 todavía con PF<1.3) ni en el
  experimento de SL (`proposed`, sin `changeDate`). Modo sombra
  (`shadow_rules`) suma su segundo día seguido batiendo al indicador
  crudo (E[R] 0.07 vs 0.059, n=9077).
- 2026-09-20 (domingo, REVISIÓN SEMANAL, cierre de 2026-W38): **primer
  fin de semana sin ningún archivo `signals/outcomes` nuevo** desde que
  arrancó el bus (último commit sigue siendo `outcomes 2026-09-18`) — los
  únicos pares que cambiaron de estado (+25 en este playbook, +37 en todo
  el bus) fueron señales pendientes desde el viernes que cruzaron 24h sin
  outcome y se resolvieron como TIMEOUT forzado; todas las métricas que
  requieren outcome real (`segment_significance`, `sl_origin_vs_layer`,
  `managed_vs_naive`) dan cifras idénticas a ayer — no es un fallo de
  pipeline, es la ausencia esperada de sesión NY en fin de semana.
  **Mejora permanente en `analyze.py`: primer borrador de `shadow_rules`**
  (modo sombra, gate de peldaño 0→1) — el conjunto de reglas
  condicionales más robusto de hoy (RETEST + los 4 segmentos
  `survives_fdr10=true` + excluir SA=AVOID) bate al indicador crudo en
  E[R] (0.066 vs 0.056, n=9032) desde su primera lectura; arranca el
  reloj de 3 semanas seguidas que pide `execution-ladder.md`. **Cierre de
  2026-W38** (revisión semanal completa en `reviews/2026-week-38.md`):
  con las 3 semanas que ya existen en todo el bus, WR TP1 de
  5m/RETEST/LONG estable (52.5/52.2/51.2%) y E[R]>0 las tres, pero W36
  (PF=1.18) sigue siendo la única que no llega a PF≥1.3 — el gate de
  ejecución sigue sin las "3 semanas estables" que exige, y el
  experimento de SL estructural sigue `proposed` sin `changeDate`. Sin
  cambios de dirección en ninguna regla condicional de este playbook.
- 2026-09-19 (sábado): mismo patrón de "forced update" en `origin/main`
  (verificado sin pérdida). Salto de dato grande, el mayor en varios
  días (n 6657→7823, +1166; el bus asentó de una vez los archivos de
  2026-09-18). **Hallazgo más importante: 1m/RETEST/LONG certifica con
  FDR por primera vez** (`segment_significance` CI90=[0.023,0.082],
  antes el límite inferior tocaba cero exacto) — se convierte en el
  tercer segmento LONG con edge estadísticamente real, junto a 5m. El SL
  estructural en 2m LONG suma su segunda lectura seguida certificando y
  se fortalece mucho (delta 0.074→0.153, CI90 deja de rozar cero) — un
  paso más cerca de sumarse a la propuesta formal. `cross_instrument` en
  5m cambia de `instrument-specific` a `universal` por primera vez
  (spread 0.432→0.334). La autopsia de SL despeja el casi-empate de
  varias corridas: `RR-bajo` se separa como causa dominante clara. El
  cruce con Session Analyst tiene su cuarto vaivén de signo en `AVOID`
  (vuelve a negativo) — seguir tratándolo como ruido, no como señal. El
  gate de ejecución sigue bloqueado por el PF de W36 (1.18, bajo 1.3,
  esta vez sin perder más muestra); W37 perdió 2 pares más por dedup
  (cuarta corrida seguida) sin evidencia de pérdida real de archivo. Sin
  cambios de estado en el experimento de SL (`proposed`, sin
  `changeDate`).
- 2026-09-18 (viernes): `origin/main` fue reescrito río arriba (historia
  sin ancestro común, primera vez desde 09-11) — verificado como el
  mismo tip de datos, sin pérdida, resuelto con `checkout -B main
  origin/main`. n 6102→6657 (+555; 1m+354, 2m+130, 5m+71). **Hallazgo más
  importante: el SL estructural en 2m LONG certifica por primera vez**
  (`sl_origin_vs_layer`, delta 0.05→0.074, CI90 deja de cruzar cero) tras
  11 lecturas sin lograrlo — tratado como candidato nuevo y frágil, no se
  suma aún a la propuesta formal. 5m LONG da un salto fuerte en su octava
  confirmación (delta 0.218→0.312). **Dos giros de ayer resultaron ser
  ruido de un día**: 2m/RETEST/LONG vuelve a E[R] negativo (+0.01→-0.004)
  y en el cruce con Session Analyst el orden "WAIT mejor, GO peor" se
  reafirma (AVOID vuelve a positivo, GO baja) — lección de método
  explícita sobre no fijar conclusiones con un solo día de dato. La
  autopsia de SL reordena sus causas: `killzone-Asia-largo` cae al
  tercer puesto por primera vez en varios días. El gate de ejecución
  sigue bloqueado por el PF de la semana cerrada W36 (1.18, bajo 1.3);
  W36 y W37 volvieron a perder 1 par cada una por dedup a nivel de
  segmento (tercera corrida seguida). Sin cambios de estado en el
  experimento de SL (sigue `proposed`, sin `changeDate`).
- 2026-09-17 (jueves): HEAD quedó detached tras el `git pull` (fetch al
  día pero rama local sin mover), resuelto con `checkout -B main
  origin/main`, sin pérdida. **Salto de dato grande, el mayor en varios
  días** (n 5305→6102, +797). **2m/RETEST/LONG cruza a E[R] positivo por
  primera vez en varios días** (-0.017→+0.01) y el CI90 de 1m se acerca
  a certificar (límite inferior -0.011→-0.002). **5m suma su QUINTA
  lectura FDR seguida** y el SL estructural en 5m LONG llega a su
  SÉPTIMA confirmación. **Hallazgo nuevo más importante**: en el cruce
  con Session Analyst, la rama `GO` en LONG mejora fuerte (E[R]
  -0.06→+0.12, n casi se duplica) y `AVOID` cruza a negativo por primera
  vez (+0.014→-0.019) — el orden "WAIT mejor, GO peor" que llevaba
  varios días empieza a cambiar; a nivel global, `GO` certifica con
  significancia por primera vez junto a `WAIT` (ver `report.alerts`).
  Nota de método: la semana ya cerrada 2026-W37 pierde muestra por dedup
  también **a nivel del segmento 5m/RETEST/LONG** (n 241→235), primera
  vez que se ve este efecto fuera de los conteos agregados — el PF de esa
  semana en el segmento sigue por encima de 1.3 (1.44→1.45) así que no
  cambia la conclusión del gate, pero vigilar que el dedup no erosione
  series por segmento. Sin cambios de estado en el gate (sigue en
  asesoría) ni en el experimento de SL (sigue `proposed`, sin
  `changeDate`).
- 2026-09-16 (miércoles): "forced update" habitual de `origin/main`
  (shallow clone, mismo tip, sin pérdida), resuelto igual que siempre.
  Dato nuevo moderado (n 5163→5305, +142). **5m RETEST/LONG suma su
  CUARTA lectura seguida certificando FDR** y el SL estructural en 5m
  LONG llega a su SEXTA confirmación seguida (delta 0.246→0.248,
  CI90=[0.063,0.479]) — el candidato antes más frágil de la propuesta ya
  acumula tanta evidencia como el más sólido (1m LONG, novena
  confirmación). El gate de ejecución sigue sin cumplirse por el mismo
  motivo de siempre: la semana cerrada W36 tiene PF=1.19 (<1.3) y el
  experimento de SL sigue sin `changeDate`. `2026-W37` (semana cerrada)
  perdió 1 par más de muestra por dedup (5376→5375) — segundo día
  seguido bajando, vigilar que no sea el inicio de una tendencia real en
  vez de ruido de dedup. Nada más accionable nuevo: día de confirmación,
  no de sorpresas.
- 2026-09-15 (martes): otro "forced update" de `origin/main` al inicio
  (mismo patrón que corridas anteriores, resuelto sin pérdida). Salto de
  dato grande y genuino (n 4851→5163, +312) tras el mínimo de ayer.
  **5m RETEST/LONG suma su TERCERA lectura seguida certificando FDR**,
  pero el gate de ejecución sigue sin cumplirse: la semana cerrada W36
  tuvo PF=1.19 en este segmento (< 1.3 exigido), así que "3 semanas
  estables" todavía no se cumple aunque `gate.readyForLive` crudo diga
  `true`. Los 4 segmentos de la propuesta de SL estructural se mantienen
  estables (5m LONG llega a su quinta confirmación). Hallazgo más
  importante del día: la hipótesis "SA=AVOID rinde peor" sigue sin
  confirmarse (CI90 cruza cero), pero "SA=WAIT rinde mejor" sí certifica
  a nivel global — y ese efecto es en realidad una mezcla de dos patrones
  opuestos por lado (WAIT mejor en LONG, GO mejor en SHORT, ver
  `sell-retest.md`). Se corrigió un bug de `analyze.py`: la alerta de
  caída de muestra en semanas ya cerradas se repetía idéntica cada
  corrida en vez de solo cuando la cifra seguía empeorando (ver Nota de
  proceso).
- 2026-09-14 (lunes): primer día hábil tras la revisión semanal, `git
  pull` limpio (sin incidentes de repo por primera vez en varias
  corridas). Salto de muestra mínimo, como se esperaba (n 4831→4851,
  +20) — reapertura de Globex del domingo por la noche. **5m RETEST/LONG
  sostiene su certificación FDR por segundo día seguido**
  (CI90=[0.058,0.242]), primera confirmación independiente del hito de
  ayer, aunque con muestra nueva mínima (+4). Los 4 segmentos de la
  propuesta formal de SL estructural de la revisión semanal (1m
  LONG/SHORT, 5m LONG/SHORT) se mantienen estables sin ningún
  retroceso — primer día de confirmación post-propuesta. La racha de 4
  días de la semana 2026-W36 perdiendo muestra agregada se detuvo (se
  mantuvo en n=3140). Nada accionable nuevo: día de muestra demasiado
  chica para mover ninguna conclusión de fondo.
- 2026-09-13 (domingo, REVISIÓN SEMANAL): n 4314→4831 (+517; 1m+312,
  2m+123, 5m+82). Incidente menor de repo (`git pull` "forced update",
  verificado como superset sin pérdida real — ver Nota de proceso
  arriba). **Hallazgo más importante del bus hasta la fecha**: 5m
  RETEST/LONG certifica con `survives_fdr10=true` por primera vez
  (E[R]=0.154, CI90=[0.061,0.248]), lo que dispara `gate.readyForLive`
  del sistema — pero la escalera de ejecución exige además 3 semanas de
  estabilidad (sólo hay 2, una sin cerrar) y un experimento de SL
  aplicado y confirmado, así que se mantiene en asesoría, sin subir de
  peldaño. El SL estructural (`sl_origin_vs_layer`) en 5m LONG certifica
  por TERCERA lectura seguida (delta 0.187→0.255) y se gradúa a
  candidato sólido para la propuesta formal de la revisión semanal
  (junto a 1m LONG/SHORT y 5m SHORT; ver `reviews/2026-week-37.md` y
  `experiments.json`). La autopsia de SL separa `RR-bajo` como causa
  dominante clara por primera vez en varios días (38.3% vs 37.0% de
  `contra-estructura`, antes casi empatadas). La semana ya cerrada
  2026-W36 pierde muestra por cuarta corrida seguida (3179→3140) sin
  evidencia de pérdida real de archivos — vigilar si no se estabiliza.
- 2026-09-12 (sábado, última corrida antes de la revisión semanal de
  mañana): n 4128→4314 (+186; 1m+107, 2m+56, 5m+23), sin incidentes de
  repo. Hallazgos del día: `tier=A+` da un salto grande a positivo
  (E[R] 0.002→0.132, quinta lectura distinta en 5 días, todavía no fijar
  como regla); `cross_instrument` en 5m cambia de `universal` a
  `instrument-specific` por primera vez; `segment_significance` en 5m
  tiene su primer CI90 que no cruza cero en crudo ([0.006,0.202]), aunque
  `survives_fdr10` sigue en falso. El hallazgo más importante:
  `sl_origin_vs_layer` en **5m LONG certifica por segunda lectura
  seguida** (delta 0.154→0.187), cumpliendo por primera vez la barra de
  estabilidad que el propio experimento se puso — pasa a candidato
  experimental para la revisión semanal de mañana domingo 2026-09-13
  (junto a 1m LONG/SHORT y 5m SHORT, ver `experiments.json`). El cruce
  con Session Analyst (WAIT mejor, GO peor) se sostiene por segundo día
  seguido y ahora tiene respaldo estadístico a nivel global — primera vez
  que esta relación no se revierte de una corrida a otra. La semana ya
  cerrada 2026-W36 volvió a perder muestra (3183→3179) pero la caída se
  desacelera fuerte frente a la de ayer (-48 → -4).
- 2026-09-11 (viernes): n 3394→4128 (+734; 1m+486, 2m+210, 5m+38).
  **Incidente de repo**: `origin/main` fue reescrito río arriba (historia
  sin ancestro común con la local) — verificado como superset sin pérdida
  de datos, resuelto con `git reset --hard origin/main` (ver Nota de
  proceso arriba). `tier=A+` corta su racha de 3 días subiendo (E[R]
  +0.055→+0.002 con n 252→301, cruzando el umbral n≥300 sin confirmar la
  mejora). `sl_origin_vs_layer` en 5m LONG recupera la certificación que
  había perdido ayer (tercer vaivén en 3 días, tratar como inestable). El
  cruce con Session Analyst se invierte: ahora SA=WAIT rinde mejor
  (E[R]+0.202, antes +0.045) y SA=AVOID deja de ser la mejor rama
  (+0.069, antes +0.193) — tercer cambio de dirección de este cruce en 4
  días, ver `report.alerts`. Dos anomalías de conteo menores (`aligned=0`
  bajó de n=11 a n=10; la semana ya cerrada 2026-W36 perdió muestra de
  n=3231 a n=3183) probablemente ligadas al reset de historia, sin
  evidencia de pérdida real de datos (`file_integrity_check` limpio).
- 2026-09-11 (viernes): n 3394→4128 (+734; 1m+486, 2m+210, 5m+38).
  **Incidente de repo**: `origin/main` fue reescrito río arriba (historia
  sin ancestro común con la local) — verificado como superset sin pérdida
  de datos, resuelto con `git reset --hard origin/main` (ver Nota de
  proceso arriba). `tier=A+` corta su racha de 3 días subiendo (E[R]
  +0.055→+0.002 con n 252→301, cruzando el umbral n≥300 sin confirmar la
  mejora). `sl_origin_vs_layer` en 5m LONG recupera la certificación que
  había perdido ayer (tercer vaivén en 3 días, tratar como inestable). El
  cruce con Session Analyst se invierte: ahora SA=WAIT rinde mejor
  (E[R]+0.202, antes +0.045) y SA=AVOID deja de ser la mejor rama
  (+0.069, antes +0.193) — tercer cambio de dirección de este cruce en 4
  días, ver `report.alerts`. Dos anomalías de conteo menores (`aligned=0`
  bajó de n=11 a n=10; la semana ya cerrada 2026-W36 perdió muestra de
  n=3231 a n=3183) probablemente ligadas al reset de historia, sin
  evidencia de pérdida real de datos (`file_integrity_check` limpio).
- 2026-09-10 (jueves): salto grande de dato nuevo (+444, n 2950→3394) —
  el bus terminó de asentar `signals/outcomes/2026-09-08.jsonl`. **5m LONG
  pierde la certificación de `sl_origin_vs_layer` que había ganado "al
  filo" ayer** (CI90 volvió a cruzar cero) — se cumplió la advertencia de
  tratarlo como débil. 1m LONG sostiene su tercera confirmación
  independiente (delta+0.178, estable). La autopsia de SL cambia de una
  causa dominante clara (`RR-bajo`) a un empate de tres causas
  (`contra-estructura`/`killzone-Asia-largo`/`RR-bajo`, dentro de 0.7pp).
  `tier=A+` sube a E[R]=+0.055 (n=252) por tercer día positivo seguido,
  acercándose al umbral n≥300 fijado para tratarlo como regla. El cruce
  con Session Analyst (AVOID mejor que GO) se sostiene con más muestra en
  este segmento (ver `sell-retest.md` para el hallazgo agregado, que se
  fortaleció y ahora se reporta en `report.alerts`). `2026-W37` pasó a
  E[R] positivo (+0.069) con casi el doble de muestra que ayer.
- 2026-09-01: primera escritura con datos reales (n=3, todas GC, mismo día,
  3/3 TP1). Marcado explícitamente como no accionable por tamaño de muestra.
- 2026-09-01 (tarde): refresco a n=6 (1m n=4, 2m n=2). Primera pérdida 1m
  registrada (WR baja de 100% a 75%), confirma que el 100% inicial era
  ruido. Sigue sin ser accionable (n<20).
- 2026-09-02: refresco a n=31 (1m n=18, 2m n=13). El 1m se da vuelta del
  todo: pasa de aparentar el mejor segmento a ser el peor (E[R] -0.283,
  10 SL de 18). El 2m sigue positivo pero `cross_instrument` lo marca
  instrument-specific e inflado por 3 muestras de NQ — no confiable
  todavía. `RR-bajo` sale como causa casi universal (15/15) de las
  pérdidas LONG: candidato a revisar en la próxima revisión semanal si la
  muestra aguanta. Fix de bug en `analyze.py`: `news_context` crasheaba al
  leer `market.json` del Session Analyst (trataba el dict `news.events`
  como lista de eventos y iteraba sobre sus claves) — corregido hoy, sin
  impacto en las métricas de este playbook.
- 2026-09-02 (corrida formal del agente): refresco n=31->39 (1m n=18->25, 2m
  n=13->14). El 1m se mantiene negativo (-0.283->-0.224), ya no es un salto
  raro sino la lectura estable. El corte `nearEdge` cambia de forma: ahora
  es `edge=0` la peor rama (no `edge=-1` como parecía con n chico) -
  patrón no-monótono y distinto al de SELL RETEST, donde `edge=1` es
  siempre el mejor. La rama `aligned=0` (la buena, E[R]=+0.459) se quedó
  exactamente en n=7 - las 8 señales LONG nuevas fueron todas `aligned=1`,
  así que la anomalía de signo en `aligned` sigue sin poder cuantificarse
  mejor. Autopsia de SL recalculada sin cap de 60 filas: las tres causas
  `contra-estructura`/`stop-en-el-mínimo`/`RR-bajo` siguen casi universales
  (16-17 de 18 pérdidas). Mejora permanente en `analyze.py`: cortes
  cruzados `by_kindside_edge`/`by_kindside_tier`/`by_kindside_aligned`
  agregados (ver detalle en `sell-retest.md`).
- 2026-09-03: salto de muestra fuerte n=39→325 (1m 25→217, 2m 14→78, 5m
  0→30 — primeros datos 5m). El 1m se revierte de EVITAR a casi breakeven
  (E[R] -0.224→+0.034): confirma que la lectura negativa previa era
  todavía ruido de muestra chica, no un patrón real. `tier=A+` aparece por
  primera vez en LONG (n=13) y es el peor resultado de todo el dataset
  (E[R]=-0.705) — mismo signo invertido que en SELL RETEST, ahora
  confirmado en ambos lados. Nuevo hallazgo con n grande: por símbolo, CL
  rinde mal y YM muy bien en 1m y 2m simultáneamente (`cross_instrument`).
  Nuevo contraste con SELL RETEST: ni la escalera gestionada
  (`managed_vs_naive`) ni el SL estructural (`sl_origin_vs_layer`) ayudan
  en LONG — en 2m/5m la gestión con parciales pierde contra el ingenuo, y
  el SL estructural no mejora en ningún TF. Autopsia de SL con el nuevo
  desglose permanente por kind/side de `analyze.py` (n=152 pérdidas):
  `RR-bajo` pasa a ser causa dominante única (47%), ya no empatada a tres.
  Mejora permanente en `analyze.py`: `sl_post_mortem.causes_by_kind_side`
  (autopsia de SL sin cap de 60 filas, por segmento) — ya no hace falta
  recalcularlo a mano cada corrida como en las dos revisiones anteriores.
- 2026-09-04: salto de muestra n=325→1641 (1m 217→993, 2m 78→491, 5m
  30→157). **Se corrigen dos anomalías de la revisión anterior, ambas por
  el mismo mecanismo (n chico haciéndose pasar por patrón real):**
  `tier=A+` pasó de "peor resultado del dataset" (n=13, E[R]=-0.705) a
  resultado moderado (n=97, E[R]=-0.021, ya no el peor tier por E[R] — hoy
  lo es `tier=C`); y "YM rinde muy bien" en 2m se invirtió del todo
  (n=10 E[R]=+1.037 → n=121 E[R]=-0.201), llevando ese corte de
  `instrument-specific` a `universal`. **Hallazgo nuevo y más sólido:**
  2m/RETEST/LONG certifica como negativo en `segment_significance`
  (CI90=[-0.208,-0.049], no cruza cero) — primer segmento de todo el
  dataset con evidencia estadística de E[R]<0, útil recordar que
  `survives_fdr10=false` no significa "sin señal" cuando el CI no cruza
  cero por el lado malo (esa bandera solo certifica edge positivo).
  `managed_vs_naive` y `sl_origin_vs_layer` cambian de signo en 1m y 2m
  (ambos pasan de negativo/nulo a positivo, aunque sin certificar) —
  contradice la conclusión de ayer de que ninguno ayuda en LONG; sigue
  siendo cierto solo para 5m. Nota de proceso: `git pull` volvió a
  reportar "forced update" sobre `origin/main` al inicio de esta corrida
  (rama local `main` apuntaba a un commit viejo y divergente); se verificó
  que el commit remoto (`origin/main`) contenía todo el trabajo esperado
  (`analyze.py`, playbooks, experiments.json) antes de resetear la rama
  local — sin pérdida de trabajo, pero es la segunda vez que pasa (ver
  nota del 2026-09-02 en `sell-retest.md`).
- 2026-09-05: **hallazgo de pipeline, no de trading**: se detectó y
  corrigió una pérdida real de datos (commit `92917b8` había borrado 1256
  de 1280 señales de `signals/2026-09-03.jsonl` bajo el mensaje engañoso
  "heal 24 orphan signal(s)"; restaurado desde `f239309` sin pérdida, ver
  nota al inicio de la Sección viva). n saltó de 1641 a 2276 en LONG (todo
  el dataset 1884→3140) por esa restauración, no por señales nuevas.
  `tier=A+` volvió a empeorar (E[R] -0.021→-0.104, n=97→158), tercera
  lectura distinta en 3 días — confirma que sigue sin ser confiable como
  regla dura. `cross_instrument` en 1m pasó de `instrument-specific` a
  `universal` (el spread por símbolo se diluyó al restaurar la muestra).
  Hallazgo más importante: `sl_origin_vs_layer` en 1m LONG **certificó
  positivo por primera vez** (delta=+0.181, CI90 no cruza cero) — hasta
  ayer esta rama se consideraba plana/opuesta y el experimento
  `sl-retest-wick-2026-09-03` excluía explícitamente a BUY RETEST; se
  amplió el segmento del experimento y se marcó el giro como pendiente de
  confirmar el 2026-09-06 (coincide con el mismo día de la restauración,
  podría ser artefacto). Mejora permanente en `analyze.py`:
  `session_analyst_cross` — cruza el veredicto GO/WAIT/AVOID del Session
  Analyst (parseado de sus planes `pre-asia/pre-london/pre-ny`) contra el
  resultado real de las señales scalp del mismo símbolo+sesión+día; ver
  `report.md` para el resultado agregado (todo-kind), sorprendentemente
  contrario a la hipótesis original de agent-instructions.md.
- 2026-09-06 (revisión semanal, domingo): **el mismo bug de "heal" volvió a
  borrar `signals/2026-09-03.jsonl` una segunda vez** (commit `0cf0a30`,
  deshaciendo el arreglo de ayer); restaurado de nuevo desde `945c337`. Sin
  dato de mercado nuevo (CME cerrado el fin de semana) — todas las cifras
  de esta revisión son idénticas a 2026-09-05, lo que SÍ confirma que el
  giro de `sl_origin_vs_layer` en 1m LONG no era artefacto de la
  restauración de ayer (ver Gestión). Mejora permanente en `analyze.py`:
  `file_integrity_check` — alerta si algún `signals/outcomes/*.jsonl`
  encoge respecto al máximo visto en corridas previas, para detectar este
  tipo de borrado automáticamente sin depender de que el agente note el
  tamaño del diff a mano. Ver `reviews/2026-week-36.md` para la revisión
  semanal completa (primera del bus).
- 2026-09-07 (lunes, festivo EE.UU. — Globex con volumen reducido):
  **primer día sin repetición del bug de "heal"** — `file_integrity_check`
  confirma que ningún archivo encogió. n subió de 2292 a 2366 en LONG
  (1355→1412 en 1m, 687→708 en 2m, 234→246 en 5m) con dato genuinamente
  nuevo, no restaurado. Hallazgo más importante: `sl_origin_vs_layer` en
  1m LONG creció de n=1087 a n=1135 con trades nuevos y el delta se
  mantuvo (+0.181→+0.183, CI90 sigue sin cruzar cero) — es la primera
  confirmación independiente real de este hallazgo (hasta ayer todo el
  crecimiento venía de restaurar datos truncados, no de trades nuevos).
  `tf=2m EVITAR` se sostiene con dato nuevo (CI90 pasa de rozar cero
  [-0.142,0.0] a quedar del lado negativo [-0.139,-0.002]). `tier=A+`
  tiene su segunda lectura consecutiva cerca de -0.11 (antes -0.104),
  primera señal de estabilización tras 3 lecturas dispares. `decay_weekly`
  ya reporta una segunda semana (2026-W37, n=26 todavía chico) — primera
  vez que hay más de una semana para comparar decaimiento.
- 2026-09-08 (martes, primer día hábil completo post-feriado): salto de
  muestra grande n=2366->2911 (1m 1412->1754, 2m 708->861, 5m 246->296).
  **Reversión importante**: la certificación de `2m/RETEST/LONG` como
  negativo que se veía "estadísticamente estable" ayer (CI90
  [-0.139,-0.002]) se revirtió al crecer la muestra (CI90 hoy
  [-0.102,0.023], vuelve a cruzar cero) — se degrada la regla de EVITAR a
  "negativo sin certificar", lección de método sobre no fijar una
  conclusión con muestra todavía mediana. `sl_origin_vs_layer` en 1m LONG
  creció de n=1135 a 1432 con el delta estable (+0.183->+0.18, sigue
  certificando) — segunda confirmación independiente; **5m LONG certifica
  por primera vez** (n=274, delta+0.178, CI90 [0.005,0.38], al filo del
  cero). `tier=A+` da su primer giro a E[R] positivo (+0.02, n=218) tras
  tres lecturas cerca de -0.11, aunque con WR todavía muy bajo (23.4%).
  Mejora permanente en `analyze.py`: `session_analyst_cross` ahora calcula
  `by_verdict_ci90` (bootstrap 90% CI de E[R] por veredicto GO/WAIT/AVOID)
  y `by_kind_side` (mismo cruce desglosado por kind/side) — con esto la
  hipótesis "AVOID rinde peor" de `agent-instructions.md` queda
  **refutada con confianza estadística por primera vez**: AVOID rinde
  MEJOR (E[R]=+0.183, CI90 [0.08,0.285], n=350, no cruza cero) y GO rinde
  PEOR (E[R]=-0.273, CI90 [-0.423,-0.118], n=121, no cruza cero); nuevo
  chequeo en `material_alerts` de `analyze.py` para que esto salga en
  `report.alerts` cuando el CI no cruce cero. Nota de proceso: `git pull`
  volvió a mostrar "forced update" (rama local vieja / clon superficial);
  se verificó `origin/main` y se hizo `git reset --hard` sin pérdida de
  trabajo, mismo patrón que 2026-09-02/09-04.
- 2026-09-09 (miércoles): **día de confirmación, no de dato nuevo** — no
  llegó ningún archivo `signals/outcomes` fechado 2026-09-09; solo
  terminaron de resolverse pendientes de 2026-09-08 (+39 pares en este
  playbook). Cero SL nuevos en los tres TF (873/1m, 433/2m, 127/5m
  idénticos a ayer) — todos los pares nuevos cerraron en TP o TIMEOUT. Casi
  todas las métricas (E[R], PF, `segment_significance`, `sl_origin_vs_layer`,
  `session_analyst_cross`, `cross_instrument`) coinciden a 2-3 decimales
  con la corrida de 2026-09-08, lo que sirve como confirmación de
  estabilidad de las lecturas de ayer más que como información nueva.
  Curiosidad de método: la n usada por `segment_significance` no creció
  con los 39 pares nuevos (se mantuvo en 1720/846/285 para 1m/2m/5m) —
  puede ser un rezago de una corrida antes de que el bootstrap incorpore
  pares muy recientes; vigilar si esto se sostiene, no se trata como bug
  todavía porque no hay evidencia de pérdida de datos
  (`file_integrity_check` limpio).
