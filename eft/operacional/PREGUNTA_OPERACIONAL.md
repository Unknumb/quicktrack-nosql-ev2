# QuickTrack · EFT · Pregunta OPERACIONAL (Nicolás Mansilla)

Consolidación en el repositorio del desarrollo operacional de Nicolás Mansilla (EP3 → EFT).

## 1. Pregunta de negocio y flujo

- **Tipo:** Operacional (gestión de casos y priorización de revisión por atención al cliente).
- **Pregunta:** *¿Qué órdenes requieren revisión según el puntaje y el comentario de la valoración, y en qué zona y estado se encuentran?*
- **Flujo técnico:** `Azure Cosmos DB (quicktrack_shared)` → `Azure Data Factory (PL_ETL_QuickTrack_Operacional)` → `Azure Blob Storage` (JSON *Array of objects*) → `Power Query (operacional_ordenes / prioridades_operacionales)` → `Power BI Desktop`.
- **Regla de negocio:** `prioridad_operacional = "Prioritaria"` si `puntaje <= 2` **o** `comentario` contiene `"retraso"` o `"mal estado"`.

## 2. Resultados verificados (100 órdenes)

- **Órdenes prioritarias:** **49 de 100** (**49,0 %**)
- **Puntaje promedio global:** **3,07 / 5** (2,12 / 5 dentro de las 49 prioritarias)
- **Distribución de órdenes prioritarias por zona:**
  - Oriente: 11 · Poniente: 11 · Norte: 10 · Centro: 9 · Sur: 8
- **Sugerencia para EFT (`IE11` exige 4 KPIs):** agregar una 4.ª tarjeta KPI en el tablero operacional (por ejemplo, `% Órdenes con Comentario Crítico` = 26,0 % — 14 con retraso + 12 producto en mal estado — o `Puntaje Promedio Prioritarias` = 2,12/5) para complementar las 3 tarjetas actuales (`Órdenes prioritarias`, `% Prioritario` y `Puntaje promedio`).

## 3. Evidencias incluidas en `figuras/`

- `op_adf_ordenes.png` — Monitor ADF `Copiar_Ordenes` (100 filas)
- `op_adf_rutas.png` — Monitor ADF `Copiar_Rutas` (100 filas)
- `op_adf_valoraciones.png` — Monitor ADF `Copiar_Valoraciones` (100 filas)
- `op_pbi_modelo.png` — Vista de modelo Power BI (`prioridades_operacionales`, 11 columnas)
- `op_pbi_dashboard.png` — Dashboard operacional sin filtros
- `op_pbi_filtro_prioritaria.png` — Dashboard operacional filtrado por `"Prioritaria"`
- `op_arquitectura.png` — Diagrama de arquitectura del flujo operacional
