# QuickTrack · EFT · Pregunta ESTRATÉGICA (Génesis Montero)

Consolidación en el repositorio del desarrollo estratégico de Génesis Montero (EP3 → EFT).

## 1. Pregunta de negocio y flujo

- **Tipo:** Estratégico (proyección de expansión comercial a mediano plazo, horizonte 1–3 años).
- **Pregunta:** *¿Cuál es la evolución anual de la demanda (órdenes), los ingresos facturados y la tasa de cancelación según el tipo de cliente (Empresa vs. Persona) y su zona geográfica, para proyectar qué segmento ofrece el mayor potencial de expansión sostenible?*
- **Flujo técnico:** `Azure Cosmos DB (clientes, ordenes_entrega, rutas)` → `Azure Data Factory (Copiar_Clientes + reutilización de ordenes_planas.json y rutas.json)` → `Azure Blob Storage (salida-etl/)` → `Python (estrategico_clientes.csv, montos en centavos int64)` → `Power BI Service (4 KPIs, medidas DAX, barras apiladas, líneas y 3 segmentadores)`.

## 2. Resultados verificados (100 órdenes, 64 clientes únicos, 2022–2024)

| Tipo de cliente | Órdenes | Tasa de cancelación | Ingreso efectivo | Ingreso perdido |
|---|---:|---:|---:|---:|
| **Persona** | 58 | **19,0 %** | **$5.307.398** | $1.052.928 |
| **Empresa** | 42 | **28,6 %** *(41,2 % en 2023)* | $2.960.197 | **$1.619.089** |
| **Total** | **100** | **23,0 %** | **$8.267.595** | **$2.672.017** |

- **Por año:** 2022 (38 órdenes, 13,2 % canc., $2.973.553 efectivo), 2023 (45 órdenes, 31,1 % canc., $3.786.801 efectivo, $1.776.270 perdido), 2024 parcial (17 órdenes, 23,5 % canc., $1.507.241 efectivo).
- **Por zona:** Oriente (7,7 %) y Poniente (9,1 %) presentan la menor cancelación (< 10 %), ideales para proyectar expansión; Centro (47,1 %) y Norte (36,4 %) requieren intervención previa.

## 3. Evidencias incluidas en `figuras/`

- `est_adf_clientes.png` — Monitor ADF `Copiar_Clientes` (100 filas leídas y escritas, 12 s, Brazil South)
- `est_pbi_modelo.png` — Vista de modelo Power BI Service (`estrategico_clientes`, 10 columnas y medidas DAX)
- `est_pbi_dashboard.png` — Dashboard estratégico completo (4 tarjetas KPI, barras apiladas, líneas y 3 segmentadores)
