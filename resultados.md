# Backtest: 2020-12-18 a 2026-12-16 (velas de 1 día, 16 monedas)

Referencia: Bitcoin comprado y mantenido **+92.7%**. Canasta de las 16 monedas (igual peso, sin rebalanceo) **+397.2%**.

Capital 1.000 $, riesgo 1% por operación, máximo 3 posiciones, comisión 0,05% por lado y deslizamiento 0,02%. Entradas en la apertura de la vela siguiente a la señal. Parámetros fijos, sin optimizar. Cierre por tiempo a las 72 velas y espera de 3 velas tras cada cierre.

| Señal | Salida | Oper. | Oper./sem. | Resultado | Caída máx. | Acierto | Gan. media | Pérd. media | Por oper. | Costos | Por trimestre |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Actual del bot | Stop 1,5 / objetivo 2,5 | 492 | 1.6 | +119.2% | -26.9% | 45% | +21.95 $ | -13.57 $ | +2.38 $ | -91 $ | +2% +8% +8% +0% +8% -3% -7% -3% -3% -5% +5% +16% +7% -3% +10% -3% +8% +3% -1% -0% +8% -2% +9% +11% |
| Actual del bot | Objetivo corto 1,5 | 834 | 2.7 | +94.1% | -32.0% | 55% | +12.91 $ | -13.45 $ | +1.12 $ | -159 $ | +2% +3% +4% +11% +7% +12% -9% -8% +0% -9% +5% +11% -1% -5% +14% -1% -0% +2% +8% -1% +12% -5% +8% +8% |
| Actual del bot | Equilibrio tras +1 ATR | 813 | 2.6 | +210.3% | -20.4% | 29% | +25.77 $ | -7.12 $ | +2.55 $ | -185 $ | +9% +2% +4% +5% +10% +2% -7% -5% +4% -4% +10% +10% +6% -5% +15% -1% -1% +7% +9% +3% +15% +1% +10% +12% |
| Cruce 10/20 + filtro 150/200 | Stop 1,5 / objetivo 2,5 | 265 | 0.8 | -20.0% | -34.3% | 36% | +15.44 $ | -9.80 $ | -0.75 $ | -38 $ | +1% +0% +1% +2% +1% +5% -3% -2% -2% +2% +5% +3% -3% -4% +2% -8% -5% -5% -4% -9% +7% -1% +1% +2% |
| Cruce 10/20 + filtro 150/200 | Objetivo corto 1,5 | 323 | 1.0 | -15.9% | -26.2% | 48% | +9.53 $ | -9.85 $ | -0.49 $ | -48 $ | -0% +3% -2% +0% -1% +6% -3% -2% -1% +2% +4% -1% -3% +4% +3% -7% -1% -6% -4% -5% +5% -4% +0% +1% |
| Cruce 10/20 + filtro 150/200 | Equilibrio tras +1 ATR | 322 | 1.0 | -11.0% | -27.3% | 26% | +16.42 $ | -6.16 $ | -0.34 $ | -50 $ | +1% +2% -1% -0% +2% +3% -6% +1% -1% +1% +5% +4% +2% -1% +5% -2% -4% -7% -2% -5% +5% -6% -0% -0% |
| Cruce 10/20 + filtro 150/200 | Salir con cruce contrario | 58 | 0.2 | +4.4% | -44.4% | 3% | +39.19 $ | -8.94 $ | -7.28 $ | -7 $ | +7% -6% +16% +2% -11% -7% -3% +6% -6% -5% +3% -7% -1% -5% +5% +13% -4% +8% +10% -10% +4% +14% -2% -4% |
| Cruce 10/20 solo | Stop 1,5 / objetivo 2,5 | 365 | 1.2 | +51.9% | -15.3% | 44% | +18.62 $ | -11.85 $ | +1.42 $ | -64 $ | +1% +1% -1% +1% +3% +3% +1% -5% -5% +8% +3% +11% -7% +4% +9% -1% +9% -1% +8% -2% +3% -11% +1% +14% |
| Cruce 10/20 solo | Objetivo corto 1,5 | 508 | 1.6 | +24.7% | -19.4% | 53% | +10.59 $ | -10.98 $ | +0.49 $ | -84 $ | +0% +3% +7% -4% -5% +7% -7% -6% +5% -1% +0% -0% -8% +15% +8% +2% +11% -1% +6% -3% -1% -4% -8% +11% |
| Cruce 10/20 solo | Equilibrio tras +1 ATR | 495 | 1.6 | +55.8% | -14.2% | 29% | +19.97 $ | -6.76 $ | +1.13 $ | -95 $ | -0% +2% +1% +2% +0% +6% -7% -6% +3% +8% +4% +7% +5% +5% +10% +3% +1% -2% -0% +1% +6% -7% -2% +4% |
| Cruce 10/20 solo | Salir con cruce contrario | 261 | 0.8 | +599.9% | -28.8% | 32% | +129.71 $ | -30.21 $ | +20.65 $ | -160 $ | +76% +28% +17% +0% -2% +9% -1% -6% -2% -1% +2% +9% +21% +7% +4% +10% +6% +10% +11% +0% +6% +7% -5% +6% |

Lectura: "Por oper." positivo y estable en la mayoría de los trimestres es lo que indica una ventaja real. Un buen resultado en un solo trimestre puede ser suerte.

# Más posiciones a la vez: 2020-12-18 a 2026-12-16 (velas de 1 día, 16 monedas)

Dos formas de repartir el riesgo: **1% c/u** (cada posición arriesga 1%, el riesgo total crece con la cantidad) y **3% total** (el riesgo total se mantiene en 3% y se reparte entre las posiciones). El tamaño de cada posición se limita para que la exposición total nunca supere 100% del capital (sin apalancamiento).

| Señal | Salida | Máx. posiciones | Riesgo | Oper. | Oper./sem. | Resultado | Caída máx. | Acierto | Por oper. | Costos |
|---|---|---|---|---|---|---|---|---|---|---|
| Actual del bot | Stop 1,5 / objetivo 2,5 | 3 | 1% c/u | 492 | 1.6 | +119.2% | -26.9% | 45% | +2.38 $ | -91 $ |
| Actual del bot | Stop 1,5 / objetivo 2,5 | 3 | 3% total | 492 | 1.6 | +119.2% | -26.9% | 45% | +2.38 $ | -91 $ |
| Actual del bot | Stop 1,5 / objetivo 2,5 | 6 | 1% c/u | 984 | 3.1 | +481.8% | -30.2% | 46% | +4.79 $ | -287 $ |
| Actual del bot | Stop 1,5 / objetivo 2,5 | 6 | 3% total | 984 | 3.1 | +164.6% | -15.9% | 46% | +1.65 $ | -107 $ |
| Actual del bot | Stop 1,5 / objetivo 2,5 | 10 | 1% c/u | 1470 | 4.7 | +238.2% | -42.5% | 43% | +1.53 $ | -270 $ |
| Actual del bot | Stop 1,5 / objetivo 2,5 | 10 | 3% total | 1470 | 4.7 | +63.3% | -15.7% | 43% | +0.42 $ | -78 $ |
| Actual del bot | Stop 1,5 / objetivo 2,5 | 16 | 1% c/u | 1677 | 5.4 | +166.4% | -42.4% | 43% | +0.90 $ | -182 $ |
| Actual del bot | Stop 1,5 / objetivo 2,5 | 16 | 3% total | 1677 | 5.4 | +39.3% | -13.5% | 43% | +0.22 $ | -50 $ |
| Actual del bot | Equilibrio tras +1 ATR | 3 | 1% c/u | 813 | 2.6 | +210.3% | -20.4% | 29% | +2.55 $ | -185 $ |
| Actual del bot | Equilibrio tras +1 ATR | 3 | 3% total | 813 | 2.6 | +210.3% | -20.4% | 29% | +2.55 $ | -185 $ |
| Actual del bot | Equilibrio tras +1 ATR | 6 | 1% c/u | 1454 | 4.6 | +355.9% | -27.3% | 29% | +2.42 $ | -398 $ |
| Actual del bot | Equilibrio tras +1 ATR | 6 | 3% total | 1454 | 4.6 | +138.4% | -14.0% | 29% | +0.94 $ | -156 $ |
| Actual del bot | Equilibrio tras +1 ATR | 10 | 1% c/u | 2003 | 6.4 | +222.3% | -40.5% | 28% | +1.04 $ | -356 $ |
| Actual del bot | Equilibrio tras +1 ATR | 10 | 3% total | 2003 | 6.4 | +65.8% | -15.4% | 28% | +0.32 $ | -108 $ |
| Actual del bot | Equilibrio tras +1 ATR | 16 | 1% c/u | 2145 | 6.9 | +171.5% | -34.0% | 28% | +0.73 $ | -239 $ |
| Actual del bot | Equilibrio tras +1 ATR | 16 | 3% total | 2145 | 6.9 | +43.7% | -10.8% | 28% | +0.20 $ | -67 $ |
| Cruce 10/20 solo | Salir con cruce contrario | 3 | 1% c/u | 261 | 0.8 | +599.9% | -28.8% | 32% | +20.65 $ | -160 $ |
| Cruce 10/20 solo | Salir con cruce contrario | 3 | 3% total | 261 | 0.8 | +599.9% | -28.8% | 32% | +20.65 $ | -160 $ |
| Cruce 10/20 solo | Salir con cruce contrario | 6 | 1% c/u | 520 | 1.7 | +1066.1% | -36.0% | 31% | +15.41 $ | -344 $ |
| Cruce 10/20 solo | Salir con cruce contrario | 6 | 3% total | 520 | 1.7 | +412.7% | -23.1% | 31% | +6.69 $ | -113 $ |
| Cruce 10/20 solo | Salir con cruce contrario | 10 | 1% c/u | 834 | 2.7 | +1878.4% | -38.2% | 30% | +15.83 $ | -716 $ |
| Cruce 10/20 solo | Salir con cruce contrario | 10 | 3% total | 834 | 2.7 | +421.9% | -20.1% | 30% | +4.12 $ | -111 $ |
| Cruce 10/20 solo | Salir con cruce contrario | 16 | 1% c/u | 1035 | 3.3 | +1086.8% | -31.2% | 29% | +7.17 $ | -478 $ |
| Cruce 10/20 solo | Salir con cruce contrario | 16 | 3% total | 1035 | 3.3 | +203.5% | -15.3% | 29% | +1.59 $ | -64 $ |
