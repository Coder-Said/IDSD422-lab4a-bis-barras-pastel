# Informe — Barras y pastel: reporte para gerencia (Práctica 4a-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** 24/12/2026

## Resumen ejecutivo

Este reporte compara el desempeño de las regiones y sucursales de RetailAndina S.A. durante 8 semanas (28/09/2026 al 22/11/2026) usando dos bases distintas: la frecuencia de **días registrados** (280 días-sucursal) y el **volumen de ventas** (514,576 USD). Aunque la **Sierra** concentra el 60.0 % de los días (168 vs. 112 de Costa) y lidera por poco el total facturado (266,792 USD, 51.8 % vs. 247,784 USD, 48.2 %), la **Costa** alcanza una venta media diaria 39.3 % superior (2,212.36 USD/día frente a 1,588.05 USD/día en Sierra). Estos resultados permiten a gerencia evitar decisiones basadas solo en presencia operativa (número de tiendas o días) y enfocar la asignación de inventario, capacidad y expansión en la Costa, mientras se revisa la brecha comercial de Quito Sur y Cuenca.

## 1. Tablas de frecuencia

### Por región

| Región | Frecuencia absoluta | Frecuencia relativa |
|---|---:|---:|
| Sierra | 168 | 0.60 |
| Costa | 112 | 0.40 |
| **Total** | **280** | **1.00** |

### Por sucursal

| Sucursal | Frecuencia absoluta | Frecuencia relativa |
|---|---:|---:|
| Guayaquil Centro | 56 | 0.20 |
| Guayaquil Norte | 56 | 0.20 |
| Quito Norte | 56 | 0.20 |
| Quito Sur | 56 | 0.20 |
| Cuenca | 56 | 0.20 |
| **Total** | **280** | **1.00** |

**Verificación e interpretación:** en ambas tablas las frecuencias absolutas cierran exactamente en **280 días-sucursal** (168 + 112 = 280 y 5 × 56 = 280) y las relativas suman **1.00** (0.60 + 0.40 = 1.00 y 5 × 0.20 = 1.00). La frecuencia de días mide únicamente la **cobertura operativa registrada** (cuántas jornadas aportó cada sucursal o región; como las cinco tiendas operaron 56 días, el 60.0 % de Sierra frente al 40.0 % de Costa refleja solo que Sierra tiene 3 tiendas y Costa 2). En cambio, esta métrica **NO mide** volumen vendido, facturación en dólares, afluencia ni rentabilidad diaria.

## 2. Barras de días

![Días registrados por región](figuras/barras_dias_region.png)

Con base en **días registrados** (n = 280), se observa de un vistazo que la **Sierra** acumula 168 días (60.0 %) frente a 112 días de la **Costa** (40.0 %), exactamente en proporción 3:2 por el número de sucursales en cada región. El gráfico aplica las reglas del buen gráfico: título explícito (*"Días registrados por región"*), ejes identificados con categoría (*"Región"*) y unidad (*"Días registrados"*), etiquetas horizontales legibles y escala vertical desde cero hasta 200 para conservar la proporción visual real.

![Días registrados por sucursal](figuras/barras_dias_sucursal.png)

Sobre la misma base de **días registrados** (n = 280), las cinco sucursales —Cuenca, Guayaquil Norte, Guayaquil Centro, Quito Sur y Quito Norte— presentan barras idénticas de **56 días** cada una (20.0 % del total), lo que confirma cobertura uniforme durante las 8 semanas sin días faltantes. Se aplicaron barras horizontales para acomodar los nombres largos sin rotarlos, título descriptivo (*"Días registrados por sucursal"*), eje horizontal con unidades (*"Días registrados"*) y escala que arranca en cero (0 a 60).

## 3. Días vs. volumen

| Región | Días | % días | Ventas (USD) | % volumen | Venta media por día |
|---|---:|---:|---:|---:|---:|
| Sierra | 168 | 60.0 % | 266,792 | 51.8 % | 1,588.05 USD |
| Costa | 112 | 40.0 % | 247,784 | 48.2 % | 2,212.36 USD |
| **Total** | **280** | **100.0 %** | **514,576** | **100.0 %** | **1,837.77 USD** |

Si se evalúa sobre la base de **días registrados**, la **Sierra** tiene más días (168 vs. 112; 60.0 % vs. 40.0 % de los 280 registros). Sin embargo, al pasar a la base de **dólares (USD)**, la **Costa** vende mucho más por día: 2,212.36 USD/día frente a 1,588.05 USD/día en la Sierra (+624.31 USD/día, equivalente a +39.3 %). Ambas respuestas no coinciden porque la Sierra solo lidera en días (y por un margen estrecho de 19,008 USD en el volumen total: 51.8 % vs. 48.2 % de 514,576 USD) al operar con tres sucursales frente a dos en la Costa, mientras que la facturación diaria promedio de cada tienda costeña es considerablemente mayor.

## 4. Barras de volumen

![Volumen de ventas por región](figuras/barras_volumen_region.png)

Con base en **volumen de ventas en dólares** (total = 514,576 USD), la Sierra suma 266,792 USD (51.8 %) y la Costa 247,784 USD (48.2 %), reduciendo la brecha regional a 19,008 USD (3.7 puntos porcentuales), muy inferior a los 20 puntos de ventaja que mostraba el gráfico de días. Se mantuvieron las reglas del buen gráfico: título claro (*"Volumen de ventas por región"*), eje vertical con unidades (*"Ventas (USD)"*) y separador de miles, y escala iniciada en cero para no exagerar una diferencia moderada.

![Volumen de ventas por sucursal](figuras/barras_volumen_sucursal.png)

Sobre la base de **volumen de ventas en dólares** (total = 514,576 USD), las dos sucursales de la Costa encabezan el desempeño —**Guayaquil Centro** (130,917 USD; 25.4 %; 2,337.80 USD/día) y **Guayaquil Norte** (116,867 USD; 22.7 %; 2,086.91 USD/día)—, seguidas por **Quito Norte** (108,537 USD; 21.1 %; 1,938.16 USD/día), **Quito Sur** (85,784 USD; 16.7 %; 1,531.86 USD/día) y **Cuenca** (72,471 USD; 14.1 %; 1,294.13 USD/día). Las barras están **ordenadas por magnitud** para identificar el ranking de inmediato y son **horizontales** para leer nombres compuestos sin superposición ni rotación, manteniendo eje con unidades (*"Ventas (USD)"*) y escala desde cero.

## 5. Pasteles

### Pastel por región

![Proporción de días por región](figuras/pastel_dias_region.png)

Con base en **días registrados** (n = 280), el gráfico muestra la partición exacta entre Sierra (60.0 %, 168 días) y Costa (40.0 %, 112 días). **Evaluación:** al tener solo dos categorías y comunicar una proporción del todo, el pastel es legible y técnicamente aceptable, pero **no aporta valor analítico adicional frente a las barras**, ya que con dos valores las barras con escala desde cero (o una tabla simple) comunican la misma proporción con igual claridad y además conservan los conteos absolutos.

### Pastel por sucursal

![Participación de volumen por sucursal](figuras/pastel_volumen_sucursal.png)

Con base en **volumen de ventas en dólares** (total = 514,576 USD), el pastel reparte las cinco sucursales entre Guayaquil Centro (25.4 %), Guayaquil Norte (22.7 %), Quito Norte (21.1 %), Quito Sur (16.7 %) y Cuenca (14.1 %). **Diagnóstico:** con 5 categorías y porciones cercanas —las tres mayores se separan apenas por 2.7 y 1.6 puntos porcentuales—, el ojo humano compara con imprecisión ángulos y áreas, por lo que **sin leer las etiquetas numéricas resulta difícil distinguir cuál es la porción mayor frente a la segunda o tercera**. En su lugar debe usarse un **gráfico de barras horizontales ordenadas por magnitud** (`figuras/barras_volumen_sucursal.png`), que alinea todas las tiendas en una línea base común desde cero y permite comparar diferencias al instante.

## 6. Interpretación para gerencia

La región que vende más por día es la **Costa** (2,212.36 USD/día vs. 1,588.05 USD/día en la Sierra, un 39.3 % más sobre la base de dólares), lo cual no coincide con la región que tiene más días registrados porque la **Sierra** acumula 168 de los 280 días (60.0 %) únicamente por operar tres sucursales frente a dos en la Costa durante las mismas 8 semanas (56 días cada una). Con esta información, gerencia debería evaluar la **expansión o refuerzo de inventario y capacidad comercial en la Costa** —donde ambas tiendas superan los 2,086 USD diarios— y realizar un **diagnóstico focalizado en Quito Sur (1,531.86 USD/día) y Cuenca (1,294.13 USD/día)** para cerrar la brecha frente a Quito Norte y Guayaquil, evitando asignar presupuestos con base en conteos de días o cantidad de locales sin ponderar la productividad diaria.

## Checklist antes de entregar

- [x] Las tablas cierran en 280 y 1.0.
- [x] Los títulos dicen qué se muestra.
- [x] Los ejes tienen unidades.
- [x] Las barras arrancan en cero.
- [x] Las barras de sucursal están ordenadas y son horizontales.
- [x] El pastel de región tiene una frase de evaluación.
- [x] El pastel de sucursal tiene un diagnóstico.
- [x] Cada gráfico tiene 2–3 líneas de interpretación con cifras.
- [x] El código corre desde la raíz del repositorio.
- [x] Los gráficos están guardados en `figuras/`.
