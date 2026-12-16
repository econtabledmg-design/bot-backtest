# Backtest: 2020-12-17 a 2026-12-16 (velas de 4 horas, 16 monedas)

Referencia: Bitcoin comprado y mantenido **+96.6%**. Canasta de las 16 monedas (igual peso, sin rebalanceo) **+399.2%**.

Capital 1.000 $, riesgo 1% por operación, máximo 3 posiciones, comisión 0,05% por lado y deslizamiento 0,02%. Entradas en la apertura de la vela siguiente a la señal. Parámetros fijos, sin optimizar. Cierre por tiempo a las 72 velas y espera de 3 velas tras cada cierre.

| Señal | Salida | Oper. | Oper./sem. | Resultado | Caída máx. | Acierto | Gan. media | Pérd. media | Por oper. | Costos | Por trimestre |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Actual del bot | Stop 1,5 / objetivo 2,5 | 3550 | 11.3 | +32.9% | -54.8% | 40% | +21.11 $ | -13.78 $ | +0.09 $ | -1473 $ | +44% +24% +37% -27% +1% +2% +1% +7% -8% -12% -12% +1% -3% +2% +11% +29% -20% -21% +7% +2% +21% -27% +7% +4% |
| Actual del bot | Objetivo corto 1,5 | 5512 | 17.6 | -44.9% | -76.1% | 51% | +9.98 $ | -10.62 $ | -0.08 $ | -1776 $ | +35% +13% +29% -24% -8% +7% -4% -5% -3% -16% +14% -2% -4% +8% +2% +29% -15% -17% +2% -10% -7% -34% -12% -6% |
| Actual del bot | Equilibrio tras +1 ATR | 5240 | 16.7 | +42.2% | -66.6% | 27% | +23.43 $ | -8.37 $ | +0.08 $ | -2513 $ | +26% -1% +44% -16% -4% +5% +11% +3% +4% -7% +17% -4% +15% +1% +3% +45% -19% -32% +5% -8% -2% -22% -5% +6% |
| Cruce 10/20 + filtro 150/200 | Stop 1,5 / objetivo 2,5 | 1787 | 5.7 | +115.1% | -33.3% | 41% | +20.90 $ | -13.50 $ | +0.63 $ | -825 $ | +12% +7% +10% +1% +15% -8% -1% -7% +6% -14% -6% +13% +3% +1% +10% +35% +10% +5% +12% -3% -2% -19% +1% -8% |
| Cruce 10/20 + filtro 150/200 | Objetivo corto 1,5 | 2240 | 7.2 | +85.8% | -38.1% | 53% | +12.85 $ | -13.85 $ | +0.38 $ | -1065 $ | -1% +14% +3% +16% +20% +2% -0% -10% +3% -6% +4% +11% -4% +0% +8% +22% +11% -1% +1% -7% -2% -17% -5% -5% |
| Cruce 10/20 + filtro 150/200 | Equilibrio tras +1 ATR | 2137 | 6.8 | +117.2% | -38.9% | 27% | +23.70 $ | -8.20 $ | +0.55 $ | -1134 $ | +10% +7% +11% +7% +15% +8% -1% -6% +10% -6% -12% +17% +4% +0% +11% +17% +4% +5% +15% -12% -3% -16% -9% -2% |
| Cruce 10/20 + filtro 150/200 | Salir con cruce contrario | 355 | 1.1 | +51.9% | -76.4% | 10% | +146.36 $ | -15.07 $ | +0.85 $ | -177 $ | +158% +35% -24% -16% +14% +3% -17% +4% -10% -17% +12% -14% +23% -6% -8% -9% +4% -13% -2% -9% +19% -4% +7% -12% |
| Cruce 10/20 solo | Stop 1,5 / objetivo 2,5 | 2474 | 7.9 | +9.9% | -48.0% | 39% | +13.39 $ | -8.65 $ | +0.03 $ | -698 $ | -4% +9% +15% -20% +28% -15% -0% -0% -9% -14% +4% -5% -14% +8% +12% +29% -4% +12% +14% -2% -4% -9% -0% -0% |
| Cruce 10/20 solo | Objetivo corto 1,5 | 3359 | 10.7 | -42.0% | -48.0% | 51% | +6.00 $ | -6.40 $ | -0.12 $ | -707 $ | -31% -1% -8% -3% +28% -6% +7% +1% -2% -4% +3% -4% -12% +1% +7% +14% +10% +0% +10% -14% -7% -15% -5% -13% |
| Cruce 10/20 solo | Equilibrio tras +1 ATR | 3330 | 10.6 | -46.3% | -50.6% | 25% | +9.68 $ | -3.34 $ | -0.14 $ | -671 $ | -19% -5% +13% +2% +11% -11% +4% -9% +2% -11% -11% -3% +1% -5% -3% +18% +3% -4% +1% -5% +1% -21% -4% -1% |
| Cruce 10/20 solo | Salir con cruce contrario | 1896 | 6.1 | +85.7% | -60.7% | 24% | +37.00 $ | -11.48 $ | +0.38 $ | -920 $ | -3% -8% +31% -4% +19% +5% +7% -4% +12% -30% +8% +48% +7% -5% +29% +49% -21% -16% +5% -3% -11% -26% +16% -4% |

Lectura: "Por oper." positivo y estable en la mayoría de los trimestres es lo que indica una ventaja real. Un buen resultado en un solo trimestre puede ser suerte.

# Backtest: 2020-12-18 a 2026-12-16 (velas de 1 día, 16 monedas)

Referencia: Bitcoin comprado y mantenido **+91.8%**. Canasta de las 16 monedas (igual peso, sin rebalanceo) **+394.2%**.

Capital 1.000 $, riesgo 1% por operación, máximo 3 posiciones, comisión 0,05% por lado y deslizamiento 0,02%. Entradas en la apertura de la vela siguiente a la señal. Parámetros fijos, sin optimizar. Cierre por tiempo a las 72 velas y espera de 3 velas tras cada cierre.

| Señal | Salida | Oper. | Oper./sem. | Resultado | Caída máx. | Acierto | Gan. media | Pérd. media | Por oper. | Costos | Por trimestre |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Actual del bot | Stop 1,5 / objetivo 2,5 | 492 | 1.6 | +119.5% | -26.9% | 45% | +21.95 $ | -13.57 $ | +2.38 $ | -91 $ | +2% +8% +8% +0% +8% -3% -7% -3% -3% -5% +5% +16% +7% -3% +10% -3% +8% +3% -1% -0% +8% -2% +9% +11% |
| Actual del bot | Objetivo corto 1,5 | 834 | 2.7 | +94.4% | -32.0% | 55% | +12.91 $ | -13.45 $ | +1.12 $ | -159 $ | +2% +3% +4% +11% +7% +12% -9% -8% +0% -9% +5% +11% -1% -5% +14% -1% -0% +2% +8% -1% +12% -5% +8% +8% |
| Actual del bot | Equilibrio tras +1 ATR | 813 | 2.6 | +210.8% | -20.4% | 29% | +25.77 $ | -7.12 $ | +2.55 $ | -185 $ | +9% +2% +4% +5% +10% +2% -7% -5% +4% -4% +10% +10% +6% -5% +15% -1% -1% +7% +9% +3% +15% +1% +10% +12% |
| Cruce 10/20 + filtro 150/200 | Stop 1,5 / objetivo 2,5 | 265 | 0.8 | -20.0% | -34.3% | 36% | +15.44 $ | -9.80 $ | -0.75 $ | -38 $ | +1% +0% +1% +2% +1% +5% -3% -2% -2% +2% +5% +3% -3% -4% +2% -8% -5% -5% -4% -9% +7% -1% +1% +2% |
| Cruce 10/20 + filtro 150/200 | Objetivo corto 1,5 | 323 | 1.0 | -15.9% | -26.2% | 48% | +9.53 $ | -9.85 $ | -0.49 $ | -48 $ | -0% +3% -2% +0% -1% +6% -3% -2% -1% +2% +4% -1% -3% +4% +3% -7% -1% -6% -4% -5% +5% -4% +0% +1% |
| Cruce 10/20 + filtro 150/200 | Equilibrio tras +1 ATR | 322 | 1.0 | -11.0% | -27.3% | 26% | +16.42 $ | -6.16 $ | -0.34 $ | -50 $ | +1% +2% -1% -0% +2% +3% -6% +1% -1% +1% +5% +4% +2% -1% +5% -2% -4% -7% -2% -5% +5% -6% -0% -0% |
| Cruce 10/20 + filtro 150/200 | Salir con cruce contrario | 58 | 0.2 | +4.3% | -44.4% | 3% | +39.19 $ | -8.94 $ | -7.28 $ | -7 $ | +7% -6% +16% +2% -11% -7% -3% +6% -6% -5% +3% -7% -1% -5% +5% +13% -4% +8% +10% -10% +4% +14% -2% -4% |
| Cruce 10/20 solo | Stop 1,5 / objetivo 2,5 | 365 | 1.2 | +51.9% | -15.3% | 44% | +18.62 $ | -11.85 $ | +1.42 $ | -64 $ | +1% +1% -1% +1% +3% +3% +1% -5% -5% +8% +3% +11% -7% +4% +9% -1% +9% -1% +8% -2% +3% -11% +1% +14% |
| Cruce 10/20 solo | Objetivo corto 1,5 | 508 | 1.6 | +24.7% | -19.4% | 53% | +10.59 $ | -10.98 $ | +0.49 $ | -84 $ | +0% +3% +7% -4% -5% +7% -7% -6% +5% -1% +0% -0% -8% +15% +8% +2% +11% -1% +6% -3% -1% -4% -8% +11% |
| Cruce 10/20 solo | Equilibrio tras +1 ATR | 495 | 1.6 | +55.8% | -14.2% | 29% | +19.97 $ | -6.76 $ | +1.13 $ | -95 $ | -0% +2% +1% +2% +0% +6% -7% -6% +3% +8% +4% +7% +5% +5% +10% +3% +1% -2% -0% +1% +6% -7% -2% +4% |
| Cruce 10/20 solo | Salir con cruce contrario | 261 | 0.8 | +600.4% | -28.8% | 32% | +129.71 $ | -30.21 $ | +20.65 $ | -160 $ | +76% +28% +17% +0% -2% +9% -1% -6% -2% -1% +2% +9% +21% +7% +4% +10% +6% +10% +11% +0% +6% +7% -5% +6% |

Lectura: "Por oper." positivo y estable en la mayoría de los trimestres es lo que indica una ventaja real. Un buen resultado en un solo trimestre puede ser suerte.
