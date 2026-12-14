# Backtest: 2024-12-14 a 2026-12-14 (velas de 1 hora, 16 monedas)

Referencia: Bitcoin comprado y mantenido **-55.4%**. Canasta de las 16 monedas (igual peso, sin rebalanceo) **-70.4%**.

Capital 1.000 $, riesgo 1% por operación, máximo 3 posiciones, comisión 0,05% por lado y deslizamiento 0,02%. Entradas en la apertura de la vela siguiente a la señal. Parámetros fijos, sin optimizar.

| Señal | Salida | Oper. | Resultado | Caída máx. | Acierto | Gan. media | Pérd. media | Por oper. | Costos | Por trimestre |
|---|---|---|---|---|---|---|---|---|---|---|
| Actual del bot | Stop 1,5 / objetivo 2,5 | 4740 | -86.4% | -88.4% | 37% | +2.78 $ | -1.95 $ | -0.18 $ | -550 $ | -24% -34% -20% -23% -27% -20% -7% -14% |
| Actual del bot | Objetivo corto 1,5 | 7296 | -96.4% | -96.5% | 49% | +1.10 $ | -1.30 $ | -0.13 $ | -546 $ | -36% -52% -24% -33% -37% -15% -29% -32% |
| Actual del bot | Equilibrio tras +1 ATR | 6994 | -89.9% | -90.9% | 25% | +2.66 $ | -1.07 $ | -0.13 $ | -783 $ | -28% -28% -16% -31% -33% -18% -22% -16% |
| Cruce 10/20 + filtro 150/200 | Stop 1,5 / objetivo 2,5 | 2516 | -59.2% | -64.4% | 38% | +3.49 $ | -2.48 $ | -0.24 $ | -424 $ | -17% -20% -9% -12% -15% +10% -22% +7% |
| Cruce 10/20 + filtro 150/200 | Objetivo corto 1,5 | 3114 | -65.8% | -66.8% | 50% | +1.96 $ | -2.36 $ | -0.21 $ | -503 $ | -24% -18% -9% -13% -2% +4% -27% -2% |
| Cruce 10/20 + filtro 150/200 | Equilibrio tras +1 ATR | 3010 | -54.2% | -58.3% | 26% | +3.78 $ | -1.56 $ | -0.18 $ | -575 $ | -17% -14% -8% -12% +3% +7% -27% -1% |
| Cruce 10/20 + filtro 150/200 | Salir con cruce contrario | 498 | -23.0% | -41.3% | 8% | +27.47 $ | -3.23 $ | -0.77 $ | -113 $ | -12% -5% -4% -16% +1% +18% -16% +15% |
| Cruce 10/20 solo | Stop 1,5 / objetivo 2,5 | 3467 | -81.7% | -82.7% | 36% | +3.03 $ | -2.10 $ | -0.24 $ | -478 $ | -22% -19% -33% +12% -25% -3% -27% -27% |
| Cruce 10/20 solo | Objetivo corto 1,5 | 4654 | -81.6% | -82.3% | 49% | +1.67 $ | -1.98 $ | -0.18 $ | -603 $ | -33% -13% -22% -6% -26% -6% -28% -16% |
| Cruce 10/20 solo | Equilibrio tras +1 ATR | 4565 | -75.0% | -77.1% | 25% | +3.40 $ | -1.34 $ | -0.16 $ | -726 $ | -22% -13% -21% -1% -20% +5% -36% -15% |
| Cruce 10/20 solo | Salir con cruce contrario | 2692 | -75.1% | -80.8% | 23% | +5.88 $ | -2.15 $ | -0.28 $ | -464 $ | -19% -12% -13% +10% -27% -20% -11% -30% |

Lectura: "Por oper." positivo y estable en la mayoría de los trimestres es lo que indica una ventaja real. Un buen resultado en un solo trimestre puede ser suerte.
