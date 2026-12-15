# Backtest: 2024-12-15 a 2026-12-15 (velas de 4 horas, 16 monedas)

Referencia: Bitcoin comprado y mantenido **-55.1%**. Canasta de las 16 monedas (igual peso, sin rebalanceo) **-70.0%**.

Capital 1.000 $, riesgo 1% por operación, máximo 3 posiciones, comisión 0,05% por lado y deslizamiento 0,02%. Entradas en la apertura de la vela siguiente a la señal. Parámetros fijos, sin optimizar. Cierre por tiempo a las 72 velas y espera de 3 velas tras cada cierre.

| Señal | Salida | Oper. | Oper./sem. | Resultado | Caída máx. | Acierto | Gan. media | Pérd. media | Por oper. | Costos | Por trimestre |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Actual del bot | Stop 1,5 / objetivo 2,5 | 1187 | 11.4 | -30.2% | -46.3% | 38% | +8.86 $ | -5.92 $ | -0.26 $ | -242 $ | -17% -18% +1% +1% -0% +10% -8% +0% |
| Actual del bot | Objetivo corto 1,5 | 1819 | 17.4 | -67.0% | -73.2% | 48% | +4.35 $ | -4.78 $ | -0.37 $ | -301 $ | -9% -21% -9% -9% -22% -3% -23% -5% |
| Actual del bot | Equilibrio tras +1 ATR | 1723 | 16.5 | -56.1% | -65.7% | 25% | +6.65 $ | -2.65 $ | -0.33 $ | -267 $ | -17% -35% +6% -10% -16% +10% -7% -5% |
| Cruce 10/20 + filtro 150/200 | Stop 1,5 / objetivo 2,5 | 618 | 5.9 | -3.0% | -33.3% | 38% | +12.32 $ | -7.72 $ | -0.07 $ | -183 $ | +10% +2% +4% +1% -6% -11% -8% +4% |
| Cruce 10/20 + filtro 150/200 | Objetivo corto 1,5 | 763 | 7.3 | -22.5% | -38.1% | 49% | +6.32 $ | -6.59 $ | -0.30 $ | -190 $ | +5% -6% -5% +2% -6% -14% -9% +6% |
| Cruce 10/20 + filtro 150/200 | Equilibrio tras +1 ATR | 719 | 6.9 | -15.8% | -38.9% | 25% | +11.69 $ | -4.12 $ | -0.23 $ | -196 $ | +6% +4% -2% -2% -6% -13% -11% +5% |
| Cruce 10/20 + filtro 150/200 | Salir con cruce contrario | 117 | 1.1 | -7.1% | -34.0% | 9% | +43.34 $ | -6.43 $ | -1.75 $ | -29 $ | -2% -11% -4% -5% +14% +9% -11% +10% |
| Cruce 10/20 solo | Stop 1,5 / objetivo 2,5 | 846 | 8.1 | +1.8% | -29.6% | 39% | +13.65 $ | -8.72 $ | +0.00 $ | -270 $ | +0% +27% +4% -12% -5% -2% +3% -8% |
| Cruce 10/20 solo | Objetivo corto 1,5 | 1153 | 11.1 | -33.7% | -48.0% | 49% | +6.97 $ | -7.29 $ | -0.29 $ | -306 $ | +10% +6% -1% -13% -12% -10% -7% -10% |
| Cruce 10/20 solo | Equilibrio tras +1 ATR | 1116 | 10.7 | -31.6% | -38.2% | 24% | +10.50 $ | -3.74 $ | -0.29 $ | -277 $ | +7% -3% -11% +1% -7% -18% -3% +2% |
| Cruce 10/20 solo | Salir con cruce contrario | 673 | 6.5 | -43.1% | -59.2% | 22% | +12.28 $ | -4.30 $ | -0.70 $ | -132 $ | -22% -3% -2% -11% -12% -5% +13% -8% |

Lectura: "Por oper." positivo y estable en la mayoría de los trimestres es lo que indica una ventaja real. Un buen resultado en un solo trimestre puede ser suerte.

# Backtest: 2024-12-16 a 2026-12-15 (velas de 1 día, 16 monedas)

Referencia: Bitcoin comprado y mantenido **-57.0%**. Canasta de las 16 monedas (igual peso, sin rebalanceo) **-70.9%**.

Capital 1.000 $, riesgo 1% por operación, máximo 3 posiciones, comisión 0,05% por lado y deslizamiento 0,02%. Entradas en la apertura de la vela siguiente a la señal. Parámetros fijos, sin optimizar. Cierre por tiempo a las 72 velas y espera de 3 velas tras cada cierre.

| Señal | Salida | Oper. | Oper./sem. | Resultado | Caída máx. | Acierto | Gan. media | Pérd. media | Por oper. | Costos | Por trimestre |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Actual del bot | Stop 1,5 / objetivo 2,5 | 164 | 1.6 | +52.2% | -11.2% | 49% | +18.31 $ | -11.40 $ | +3.10 $ | -29 $ | +10% -6% +5% -3% +8% +4% +7% +17% |
| Actual del bot | Objetivo corto 1,5 | 269 | 2.6 | +40.2% | -8.2% | 58% | +10.84 $ | -11.25 $ | +1.48 $ | -48 $ | +4% -2% +8% -2% +12% +0% +0% +14% |
| Actual del bot | Equilibrio tras +1 ATR | 261 | 2.5 | +89.8% | -7.9% | 33% | +20.83 $ | -5.06 $ | +3.37 $ | -54 $ | +7% +1% +7% +2% +15% +8% +5% +20% |
| Cruce 10/20 + filtro 150/200 | Stop 1,5 / objetivo 2,5 | 82 | 0.8 | -5.7% | -19.9% | 37% | +14.65 $ | -9.55 $ | -0.69 $ | -12 $ | +5% -4% -6% -8% +7% +4% -7% +2% |
| Cruce 10/20 + filtro 150/200 | Objetivo corto 1,5 | 104 | 1.0 | -6.5% | -18.1% | 47% | +9.63 $ | -9.75 $ | -0.62 $ | -16 $ | +5% +0% -8% -4% +5% -1% -7% +2% |
| Cruce 10/20 + filtro 150/200 | Equilibrio tras +1 ATR | 105 | 1.0 | -7.7% | -16.5% | 22% | +15.66 $ | -5.33 $ | -0.73 $ | -16 $ | +3% -3% -7% -0% +6% -1% -7% -0% |
| Cruce 10/20 + filtro 150/200 | Salir con cruce contrario | 18 | 0.2 | +3.5% | -17.1% | 0% | +0.00 $ | -9.50 $ | -9.50 $ | -3 $ | -2% -4% -8% +8% +3% +1% +0% +4% |
| Cruce 10/20 solo | Stop 1,5 / objetivo 2,5 | 124 | 1.2 | +15.9% | -14.9% | 44% | +16.35 $ | -10.35 $ | +1.28 $ | -22 $ | -2% +9% +3% -1% -2% -2% +2% +7% |
| Cruce 10/20 solo | Objetivo corto 1,5 | 171 | 1.6 | -2.8% | -19.4% | 50% | +9.26 $ | -9.47 $ | -0.16 $ | -28 $ | -4% +4% +1% -1% -6% +6% -10% +7% |
| Cruce 10/20 solo | Equilibrio tras +1 ATR | 164 | 1.6 | -2.7% | -11.8% | 25% | +14.92 $ | -5.19 $ | -0.16 $ | -26 $ | -6% -3% -1% +4% +3% +0% -2% +1% |
| Cruce 10/20 solo | Salir con cruce contrario | 92 | 0.9 | +12.9% | -15.8% | 25% | +23.53 $ | -7.42 $ | +0.31 $ | -15 $ | -6% -7% +1% +4% +4% +12% -1% +5% |

Lectura: "Por oper." positivo y estable en la mayoría de los trimestres es lo que indica una ventaja real. Un buen resultado en un solo trimestre puede ser suerte.
