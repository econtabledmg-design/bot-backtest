# Backtest: 2020-12-18 a 2026-12-16 (velas de 1 día, 16 monedas)

Referencia: Bitcoin comprado y mantenido **+90.2%**. Canasta de las 16 monedas (igual peso, sin rebalanceo) **+390.8%**.

Capital 1.000 $, riesgo 1% por operación, máximo 3 posiciones, comisión 0,05% por lado y deslizamiento 0,02%. Entradas en la apertura de la vela siguiente a la señal. Parámetros fijos, sin optimizar. Cierre por tiempo a las 72 velas y espera de 3 velas tras cada cierre.

| Señal | Salida | Oper. | Oper./sem. | Resultado | Caída máx. | Acierto | Gan. media | Pérd. media | Por oper. | Costos | Por trimestre |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Actual del bot | Stop 1,5 / objetivo 2,5 | 492 | 1.6 | +119.7% | -26.9% | 45% | +21.95 $ | -13.57 $ | +2.38 $ | -91 $ | +2% +8% +8% +0% +8% -3% -7% -3% -3% -5% +5% +16% +7% -3% +10% -3% +8% +3% -1% -0% +8% -2% +9% +11% |
| Actual del bot | Objetivo corto 1,5 | 834 | 2.7 | +94.7% | -32.0% | 55% | +12.91 $ | -13.45 $ | +1.12 $ | -159 $ | +2% +3% +4% +11% +7% +12% -9% -8% +0% -9% +5% +11% -1% -5% +14% -1% -0% +2% +8% -1% +12% -5% +8% +8% |
| Actual del bot | Equilibrio tras +1 ATR | 813 | 2.6 | +211.0% | -20.4% | 29% | +25.77 $ | -7.12 $ | +2.55 $ | -185 $ | +9% +2% +4% +5% +10% +2% -7% -5% +4% -4% +10% +10% +6% -5% +15% -1% -1% +7% +9% +3% +15% +1% +10% +12% |
| Cruce 10/20 + filtro 150/200 | Stop 1,5 / objetivo 2,5 | 265 | 0.8 | -20.0% | -34.3% | 36% | +15.44 $ | -9.80 $ | -0.75 $ | -38 $ | +1% +0% +1% +2% +1% +5% -3% -2% -2% +2% +5% +3% -3% -4% +2% -8% -5% -5% -4% -9% +7% -1% +1% +2% |
| Cruce 10/20 + filtro 150/200 | Objetivo corto 1,5 | 323 | 1.0 | -15.9% | -26.2% | 48% | +9.53 $ | -9.85 $ | -0.49 $ | -48 $ | -0% +3% -2% +0% -1% +6% -3% -2% -1% +2% +4% -1% -3% +4% +3% -7% -1% -6% -4% -5% +5% -4% +0% +1% |
| Cruce 10/20 + filtro 150/200 | Equilibrio tras +1 ATR | 322 | 1.0 | -11.0% | -27.3% | 26% | +16.42 $ | -6.16 $ | -0.34 $ | -50 $ | +1% +2% -1% -0% +2% +3% -6% +1% -1% +1% +5% +4% +2% -1% +5% -2% -4% -7% -2% -5% +5% -6% -0% -0% |
| Cruce 10/20 + filtro 150/200 | Salir con cruce contrario | 58 | 0.2 | +4.6% | -44.4% | 3% | +39.19 $ | -8.94 $ | -7.28 $ | -7 $ | +7% -6% +16% +2% -11% -7% -3% +6% -6% -5% +3% -7% -1% -5% +5% +13% -4% +8% +10% -10% +4% +14% -2% -4% |
| Cruce 10/20 solo | Stop 1,5 / objetivo 2,5 | 365 | 1.2 | +51.9% | -15.3% | 44% | +18.62 $ | -11.85 $ | +1.42 $ | -64 $ | +1% +1% -1% +1% +3% +3% +1% -5% -5% +8% +3% +11% -7% +4% +9% -1% +9% -1% +8% -2% +3% -11% +1% +14% |
| Cruce 10/20 solo | Objetivo corto 1,5 | 508 | 1.6 | +24.7% | -19.4% | 53% | +10.59 $ | -10.98 $ | +0.49 $ | -84 $ | +0% +3% +7% -4% -5% +7% -7% -6% +5% -1% +0% -0% -8% +15% +8% +2% +11% -1% +6% -3% -1% -4% -8% +11% |
| Cruce 10/20 solo | Equilibrio tras +1 ATR | 495 | 1.6 | +55.8% | -14.2% | 29% | +19.97 $ | -6.76 $ | +1.13 $ | -95 $ | -0% +2% +1% +2% +0% +6% -7% -6% +3% +8% +4% +7% +5% +5% +10% +3% +1% -2% -0% +1% +6% -7% -2% +4% |
| Cruce 10/20 solo | Salir con cruce contrario | 261 | 0.8 | +600.2% | -28.8% | 32% | +129.71 $ | -30.21 $ | +20.65 $ | -160 $ | +76% +28% +17% +0% -2% +9% -1% -6% -2% -1% +2% +9% +21% +7% +4% +10% +6% +10% +11% +0% +6% +7% -5% +6% |

Lectura: "Por oper." positivo y estable en la mayoría de los trimestres es lo que indica una ventaja real. Un buen resultado en un solo trimestre puede ser suerte.

# Más posiciones a la vez: 2020-12-18 a 2026-12-16 (velas de 1 día, 16 monedas)

Dos formas de repartir el riesgo: **1% c/u** (cada posición arriesga 1%, el riesgo total crece con la cantidad) y **3% total** (el riesgo total se mantiene en 3% y se reparte entre las posiciones). El tamaño de cada posición se limita para que la exposición total nunca supere 100% del capital (sin apalancamiento).

| Señal | Salida | Máx. posiciones | Riesgo | Oper. | Oper./sem. | Resultado | Caída máx. | Acierto | Por oper. | Costos |
|---|---|---|---|---|---|---|---|---|---|---|
| Actual del bot | Stop 1,5 / objetivo 2,5 | 3 | 1% c/u | 492 | 1.6 | +119.7% | -26.9% | 45% | +2.38 $ | -91 $ |
| Actual del bot | Stop 1,5 / objetivo 2,5 | 3 | 3% total | 492 | 1.6 | +119.7% | -26.9% | 45% | +2.38 $ | -91 $ |
| Actual del bot | Stop 1,5 / objetivo 2,5 | 6 | 1% c/u | 985 | 3.1 | +486.2% | -30.2% | 46% | +4.88 $ | -288 $ |
| Actual del bot | Stop 1,5 / objetivo 2,5 | 6 | 3% total | 985 | 3.1 | +165.6% | -15.9% | 46% | +1.67 $ | -107 $ |
| Actual del bot | Stop 1,5 / objetivo 2,5 | 10 | 1% c/u | 1470 | 4.7 | +239.9% | -42.5% | 43% | +1.53 $ | -270 $ |
| Actual del bot | Stop 1,5 / objetivo 2,5 | 10 | 3% total | 1470 | 4.7 | +63.5% | -15.7% | 43% | +0.42 $ | -78 $ |
| Actual del bot | Stop 1,5 / objetivo 2,5 | 16 | 1% c/u | 1678 | 5.4 | +168.0% | -42.4% | 42% | +0.90 $ | -182 $ |
| Actual del bot | Stop 1,5 / objetivo 2,5 | 16 | 3% total | 1678 | 5.4 | +39.4% | -13.5% | 42% | +0.22 $ | -50 $ |
| Actual del bot | Equilibrio tras +1 ATR | 3 | 1% c/u | 813 | 2.6 | +211.0% | -20.4% | 29% | +2.55 $ | -185 $ |
| Actual del bot | Equilibrio tras +1 ATR | 3 | 3% total | 813 | 2.6 | +211.0% | -20.4% | 29% | +2.55 $ | -185 $ |
| Actual del bot | Equilibrio tras +1 ATR | 6 | 1% c/u | 1454 | 4.6 | +357.5% | -27.3% | 29% | +2.42 $ | -398 $ |
| Actual del bot | Equilibrio tras +1 ATR | 6 | 3% total | 1454 | 4.6 | +138.8% | -14.0% | 29% | +0.94 $ | -156 $ |
| Actual del bot | Equilibrio tras +1 ATR | 10 | 1% c/u | 2003 | 6.4 | +223.8% | -40.5% | 28% | +1.04 $ | -356 $ |
| Actual del bot | Equilibrio tras +1 ATR | 10 | 3% total | 2003 | 6.4 | +66.1% | -15.4% | 28% | +0.32 $ | -108 $ |
| Actual del bot | Equilibrio tras +1 ATR | 16 | 1% c/u | 2146 | 6.9 | +173.1% | -34.0% | 28% | +0.73 $ | -239 $ |
| Actual del bot | Equilibrio tras +1 ATR | 16 | 3% total | 2146 | 6.9 | +43.9% | -10.8% | 28% | +0.19 $ | -67 $ |
| Cruce 10/20 solo | Salir con cruce contrario | 3 | 1% c/u | 261 | 0.8 | +600.2% | -28.8% | 32% | +20.65 $ | -160 $ |
| Cruce 10/20 solo | Salir con cruce contrario | 3 | 3% total | 261 | 0.8 | +600.2% | -28.8% | 32% | +20.65 $ | -160 $ |
| Cruce 10/20 solo | Salir con cruce contrario | 6 | 1% c/u | 520 | 1.7 | +1067.9% | -36.0% | 31% | +15.41 $ | -344 $ |
| Cruce 10/20 solo | Salir con cruce contrario | 6 | 3% total | 520 | 1.7 | +413.1% | -23.1% | 31% | +6.69 $ | -113 $ |
| Cruce 10/20 solo | Salir con cruce contrario | 10 | 1% c/u | 834 | 2.7 | +1885.7% | -38.2% | 30% | +15.83 $ | -716 $ |
| Cruce 10/20 solo | Salir con cruce contrario | 10 | 3% total | 834 | 2.7 | +423.0% | -20.1% | 30% | +4.12 $ | -111 $ |
| Cruce 10/20 solo | Salir con cruce contrario | 16 | 1% c/u | 1035 | 3.3 | +1090.4% | -31.2% | 29% | +7.17 $ | -478 $ |
| Cruce 10/20 solo | Salir con cruce contrario | 16 | 3% total | 1035 | 3.3 | +204.0% | -15.3% | 29% | +1.59 $ | -64 $ |

# Prueba de estrés: 2020-12-18 a 2026-12-16 (velas de 1 día, 16 monedas)

Configuración del bot diario: señal actual del bot, 6 posiciones máximo, riesgo total 3% (0,5% c/u), sin apalancamiento. Se castiga el resultado de distintas formas para ver si la ventaja aguanta.

| Señal / salida | Prueba | Oper. | Resultado | Caída máx. | Acierto | Por oper. |
|---|---|---|---|---|---|---|
| Actual + Stop/objetivo (A) | Base (costos normales) | 985 | +165.6% | -15.9% | 46% | +1.67 $ |
| Actual + Stop/objetivo (A) | Costos x2 | 990 | +133.5% | -17.1% | 46% | +1.34 $ |
| Actual + Stop/objetivo (A) | Costos x3 | 984 | +122.8% | -15.7% | 46% | +1.24 $ |
| Actual + Stop/objetivo (A) | Costos x5 | 999 | +78.4% | -19.4% | 45% | +0.78 $ |
| Actual + Stop/objetivo (A) | Sin las 5 mejores operaciones (aprox.) | 985 | +153.8% | -15.9% | 46% | +1.67 $ |
| Actual + Stop/objetivo (A) | Sin las 10 mejores operaciones (aprox.) | 985 | +143.6% | -15.9% | 46% | +1.67 $ |
| Actual + Stop/objetivo (A) | Solo largos | 660 | +72.1% | -14.3% | 45% | +1.09 $ |
| Actual + Stop/objetivo (A) | Solo cortos | 507 | +42.1% | -16.2% | 44% | +0.82 $ |
| Actual + Stop/objetivo (A) | Primera mitad del período | 445 | +35.7% | -15.9% | 44% | +0.80 $ |
| Actual + Stop/objetivo (A) | Segunda mitad del período | 544 | +97.0% | -9.1% | 48% | +1.77 $ |
| Actual + Stop/objetivo (A) | Sin los dos primeros años del período | 693 | +104.6% | -11.2% | 46% | +1.50 $ |
| Actual + Equilibrio (C) | Base (costos normales) | 1454 | +138.8% | -14.0% | 29% | +0.94 $ |
| Actual + Equilibrio (C) | Costos x2 | 1454 | +115.4% | -14.9% | 29% | +0.78 $ |
| Actual + Equilibrio (C) | Costos x3 | 1454 | +98.4% | -16.0% | 29% | +0.67 $ |
| Actual + Equilibrio (C) | Costos x5 | 1471 | +58.8% | -19.3% | 29% | +0.39 $ |
| Actual + Equilibrio (C) | Sin las 5 mejores operaciones (aprox.) | 1454 | +127.8% | -14.0% | 29% | +0.94 $ |
| Actual + Equilibrio (C) | Sin las 10 mejores operaciones (aprox.) | 1454 | +118.6% | -14.0% | 29% | +0.94 $ |
| Actual + Equilibrio (C) | Solo largos | 889 | +57.8% | -14.2% | 29% | +0.65 $ |
| Actual + Equilibrio (C) | Solo cortos | 741 | +57.0% | -12.9% | 30% | +0.76 $ |
| Actual + Equilibrio (C) | Primera mitad del período | 685 | +40.1% | -14.0% | 28% | +0.60 $ |
| Actual + Equilibrio (C) | Segunda mitad del período | 767 | +69.9% | -9.3% | 31% | +0.90 $ |
| Actual + Equilibrio (C) | Sin los dos primeros años del período | 1010 | +86.3% | -13.6% | 30% | +0.84 $ |

Lectura: si con costos x3 sigue ganando, si sin las mejores operaciones sigue positivo y si ambas mitades dan parecido, la ventaja es más creíble. Si todo depende de una mitad, de pocas operaciones o de un solo lado (largos/cortos), es frágil.
