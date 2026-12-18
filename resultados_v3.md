# Agentes sobre el bot diario: 2020-12-10 a 2026-12-17

Configuración del bot diario actual: señal actual, hasta 6 posiciones, 0,5% de riesgo c/u, sin apalancamiento, costos normales. Cada agente se prueba solo, sobre la misma base. Se acepta si mejora la relación resultado/caída en las dos mitades del período.

## Regla A · stop 1,5 / objetivo 2,5

| Variante | Oper. | Resultado | Caída máx. | Acierto | Por oper. | 1ª mitad (res. / caída) | 2ª mitad (res. / caída) |
|---|---|---|---|---|---|---|---|
| Base (bot diario actual) | 993 | +185.5% | -15.9% | 47% | +1.87 $ | +49.0% / -16% | +90.3% / -9% |
| + Selector: 16 más líquidas de 30 | 960 | +108.2% | -22.0% | 44% | +1.11 $ | +26.7% / -22% | +63.6% / -13% |
| + Selector: fuerza relativa vs BTC | 869 | +80.0% | -14.8% | 44% | +0.92 $ | +21.6% / -15% | +47.2% / -11% |
| + Contexto: tendencia de BTC | 880 | +112.7% | -19.5% | 45% | +1.29 $ | +43.2% / -18% | +47.5% / -20% |
| + Señales: ADX > 20 | 918 | +115.4% | -16.9% | 45% | +1.26 $ | +42.0% / -17% | +50.6% / -11% |
| + Señales: lado de la EMA 200 | 948 | +131.3% | -13.0% | 45% | +1.39 $ | +47.1% / -13% | +56.2% / -10% |
| + Riesgo: mitad tras -10% y máx. 4 del mismo lado | 823 | +81.3% | -8.6% | 44% | +0.99 $ | +30.0% / -9% | +38.7% / -8% |

## Regla C · equilibrio tras +1 ATR

| Variante | Oper. | Resultado | Caída máx. | Acierto | Por oper. | 1ª mitad (res. / caída) | 2ª mitad (res. / caída) |
|---|---|---|---|---|---|---|---|
| Base (bot diario actual) | 1468 | +154.4% | -14.0% | 30% | +1.05 $ | +52.2% / -14% | +66.0% / -9% |
| + Selector: 16 más líquidas de 30 | 1425 | +105.0% | -18.0% | 28% | +0.73 $ | +39.7% / -18% | +45.8% / -11% |
| + Selector: fuerza relativa vs BTC | 1247 | +77.9% | -14.3% | 28% | +0.64 $ | +26.1% / -14% | +40.5% / -11% |
| + Contexto: tendencia de BTC | 1239 | +93.0% | -18.1% | 28% | +0.75 $ | +30.8% / -18% | +46.7% / -15% |
| + Señales: ADX > 20 | 1283 | +104.2% | -16.5% | 29% | +0.81 $ | +44.1% / -16% | +40.8% / -9% |
| + Señales: lado de la EMA 200 | 1370 | +100.7% | -16.5% | 29% | +0.74 $ | +30.4% / -17% | +52.9% / -10% |
| + Riesgo: mitad tras -10% y máx. 4 del mismo lado | 1225 | +120.4% | -11.7% | 29% | +0.98 $ | +38.1% / -12% | +58.5% / -8% |

# Agentes sobre el bot de 1 hora: 2024-12-18 a 2026-12-18 (16 monedas)

Configuración del bot actual de esa temporalidad: hasta 3 posiciones, 1% de riesgo c/u, costos normales. El contexto usa la tendencia DIARIA de BTC del día anterior.

## Regla A

| Variante | Oper. | Resultado | Caída máx. | Acierto | Por oper. | 1ª mitad (res. / caída) | 2ª mitad (res. / caída) |
|---|---|---|---|---|---|---|---|
| Base (bot actual) | 4729 | -86.2% | -88.4% | 37% | -0.18 $ | -69.4% / -74% | -55.1% / -57% |
| + Contexto: tendencia de BTC ✅ | 3472 | -67.1% | -76.0% | 38% | -0.19 $ | -66.3% / -72% | -3.0% / -25% |
| + Señales: ADX > 20 | 4363 | -88.6% | -89.9% | 37% | -0.20 $ | -72.7% / -77% | -58.2% / -58% |
| + Señales: lado de la EMA 200 ✅ | 4643 | -85.9% | -88.6% | 37% | -0.18 $ | -68.4% / -73% | -55.6% / -60% |
| + Selector: fuerza relativa vs BTC | 3812 | -83.3% | -86.0% | 37% | -0.22 $ | -68.4% / -72% | -47.3% / -52% |
| + Riesgo: mitad tras -10% y máx. 2 del mismo lado | 4001 | -74.5% | -76.8% | 37% | -0.19 $ | -54.8% / -58% | -43.7% / -45% |
| Todos juntos ✅ | 1687 | -49.2% | -54.8% | 37% | -0.29 $ | -36.4% / -44% | -20.3% / -24% |

## Regla C

| Variante | Oper. | Resultado | Caída máx. | Acierto | Por oper. | 1ª mitad (res. / caída) | 2ª mitad (res. / caída) |
|---|---|---|---|---|---|---|---|
| Base (bot actual) | 6994 | -90.0% | -91.0% | 25% | -0.13 $ | -70.4% / -74% | -66.3% / -67% |
| + Contexto: tendencia de BTC ✅ | 4832 | -74.7% | -78.0% | 25% | -0.15 $ | -59.7% / -66% | -37.4% / -44% |
| + Señales: ADX > 20 | 6165 | -89.1% | -90.2% | 25% | -0.14 $ | -68.0% / -72% | -66.1% / -66% |
| + Señales: lado de la EMA 200 | 6779 | -87.4% | -88.6% | 25% | -0.13 $ | -67.4% / -72% | -61.4% / -62% |
| + Selector: fuerza relativa vs BTC ✅ | 5279 | -80.8% | -83.8% | 25% | -0.15 $ | -55.5% / -62% | -57.0% / -61% |
| + Riesgo: mitad tras -10% y máx. 2 del mismo lado ✅ | 5877 | -86.5% | -87.8% | 24% | -0.15 $ | -63.2% / -67% | -63.5% / -64% |
| Todos juntos ✅ | 2220 | -51.6% | -58.1% | 25% | -0.23 $ | -31.5% / -40% | -29.4% / -32% |

# Agentes sobre el bot de 15 minutos: 2025-12-18 a 2026-12-18 (8 monedas)

Configuración del bot actual de esa temporalidad: hasta 3 posiciones, 1% de riesgo c/u, costos normales. El contexto usa la tendencia DIARIA de BTC del día anterior.

## Regla A

| Variante | Oper. | Resultado | Caída máx. | Acierto | Por oper. | 1ª mitad (res. / caída) | 2ª mitad (res. / caída) |
|---|---|---|---|---|---|---|---|
| Base (bot actual) | 8555 | -94.1% | -94.5% | 36% | -0.11 $ | -75.4% / -76% | -76.1% / -77% |
| + Contexto: tendencia de BTC ✅ | 5516 | -79.9% | -81.7% | 37% | -0.14 $ | -54.3% / -59% | -56.2% / -60% |
| + Señales: ADX > 20 ✅ | 6895 | -87.7% | -88.5% | 37% | -0.13 $ | -66.1% / -67% | -63.8% / -66% |
| + Señales: lado de la EMA 200 ✅ | 8105 | -93.3% | -93.7% | 37% | -0.12 $ | -73.4% / -74% | -74.8% / -76% |
| + Selector: fuerza relativa vs BTC ✅ | 5157 | -79.6% | -80.6% | 37% | -0.15 $ | -39.7% / -43% | -66.4% / -68% |
| + Riesgo: mitad tras -10% y máx. 2 del mismo lado ✅ | 6707 | -89.2% | -89.9% | 36% | -0.13 $ | -64.0% / -65% | -70.2% / -72% |
| Todos juntos | 2076 | -43.1% | -44.6% | 38% | -0.21 $ | -16.0% / -20% | -32.5% / -34% |

## Regla C

| Variante | Oper. | Resultado | Caída máx. | Acierto | Por oper. | 1ª mitad (res. / caída) | 2ª mitad (res. / caída) |
|---|---|---|---|---|---|---|---|
| Base (bot actual) | 12172 | -98.4% | -98.5% | 24% | -0.08 $ | -86.2% / -86% | -88.7% / -89% |
| + Contexto: tendencia de BTC ✅ | 7540 | -91.0% | -91.5% | 24% | -0.12 $ | -69.8% / -71% | -70.3% / -72% |
| + Señales: ADX > 20 ✅ | 9249 | -94.7% | -95.0% | 24% | -0.10 $ | -79.4% / -80% | -74.3% / -76% |
| + Señales: lado de la EMA 200 ✅ | 11246 | -97.9% | -98.0% | 24% | -0.09 $ | -84.7% / -85% | -86.6% / -87% |
| + Selector: fuerza relativa vs BTC ✅ | 6845 | -87.6% | -88.2% | 24% | -0.13 $ | -49.6% / -51% | -75.5% / -77% |
| + Riesgo: mitad tras -10% y máx. 2 del mismo lado ✅ | 9433 | -95.5% | -95.7% | 24% | -0.10 $ | -77.4% / -78% | -80.1% / -81% |
| Todos juntos | 2753 | -51.5% | -52.8% | 25% | -0.19 $ | -24.5% / -27% | -36.0% / -37% |


Lectura: ✅ = el agente mejora resultado/caída en las dos mitades. Si un agente solo mejora una mitad, puede ser suerte y no se usa.
