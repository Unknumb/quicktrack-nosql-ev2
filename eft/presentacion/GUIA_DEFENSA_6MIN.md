# Guía de Defensa Individual (6 minutos) y Banco de Preguntas Técnicas (80 % de la EFT)

La presentación es **individual**, dura **máximo 6 minutos** y vale **80 % de la nota final**. Cada estudiante debe proyectar su **Línea de tiempo PDF** (`Linea_Tiempo_*.pdf`), el **diagrama de arquitectura** (`fig_arquitectura_eft.png`) y su **dashboard en Power BI**.

---

## 1. Estructura exacta de los 6 minutos (mapeada 1 a 1 con la rúbrica)

| Minuto | Qué debes cubrir oralmente | Indicadores cubiertos (peso) |
|---|---|---|
| **0:00 – 0:50** | **Contexto QuickTrack + Elección NoSQL + 4 cargas de trabajo con ejemplos reales.** Menciona brevemente los 4 escenarios (documental: QuickTrack/eBay, clave-valor: sesiones Redis/Amazon, columnar: telemetría Cassandra/Netflix, grafos: fraude Neo4j/PayPal) y por qué QuickTrack usa modelo documental. | `IE2` (**5 %**) |
| **0:50 – 2:10** | **Flujo completo sobre el diagrama de arquitectura (EP2 + EP3).** Recorre de izquierda a derecha: MongoDB Atlas (`$jsonSchema`, índices ESR, CRUD transaccional, API Flask + Postman 20/20) + Cosmos DB Serverless → ADF (`JOIN h IN s.historial`, 100/100/302 filas, Schedule Trigger) → Python/Power Query (RICE, centavos `es-CL`) → OneDrive/Blob → Power BI. | `IE3` (**5 %**), `IE5` (**5 %**), `IE6` (**5 %**), `IE10` (**5 %**) |
| **2:10 – 3:20** | **Tu participación directa en extracción y transformación.** Explica tu consulta específica (ej. `JOIN … IN`, `SELECT` en ADF o `$lookup` en PyMongo), 2–3 decisiones de tu tabla RICE con evidencia real y cómo limpiaste/transformaste los datos. | `IE4` (**5 %**), `IE7` (**5 %**) |
| **3:20 – 4:10** | **Por qué Power BI (4 características) + automatización.** Nombra las **4 características exactas**: (1) modelo semántico y DAX con contexto de filtro (`ALL`/`SUMX`), (2) interactividad cruzada, (3) integración Azure/Power Query/OneDrive, (4) formato condicional por regla y vista de consultas DAX. Explica cómo se automatiza (Schedule Trigger ADF + actualización programada en Power BI). | `IE9` (**5 %**), `IE13` (**5 %**), `IE14` (**5 %**) |
| **4:10 – 5:35** | **Defensa profunda de TU KPI (4 argumentos con evidencia concreta) + demo en vivo del filtro.** Demuestra 1 clic de filtro en el dashboard y entrega **4 argumentos** (ver sección 2). | `IE15` (**10 %**), `IE16` (**5 %**) |
| **5:35 – 6:00** | **Cierre y decisión de negocio.** Resume en 2 frases qué acción concreta debe tomar la gerencia de QuickTrack y cuál es la principal limitación de la muestra (100 órdenes históricas). | `IE16` (**5 %**) |
| **Después** | **2 preguntas técnicas del docente** (responde directo, técnico y con cifras reales). | `IE17` (**15 %**) |

---

## 2. Los 4 argumentos de `IE15` (10 % de la nota) por estudiante

> Para obtener **100 % en `IE15`**, debes presentar **cuatro argumentos coherentes y convincentes respaldados por evidencia/ejemplos concretos** sobre tu KPI elegido.

### Álvaro Uribe — KPI: `% de Ingreso Perdido en Zonas Críticas (83,7 %)` y `% Cancelación (23,0 %)`
1. **Evidencia económica directa:** de las 100 órdenes, 23 canceladas destruyen **$2.672.017**, y el **83,7 %** se concentra en las 3 zonas sobre el promedio global (Centro 47,1 % con $1.111.187, Norte 36,4 % con $810.247 y Sur 23,1 % marginal).
2. **Priorización operativa (regla de Pareto):** solo **Centro y Norte** explican **16 de 23 cancelaciones (70 %)** y el **72 % de la pérdida monetaria**; auditar esas dos zonas ataca casi tres cuartos del problema.
3. **Refutación de una hipótesis errónea:** al cruzar con distancia por tramos, no hay tendencia creciente (28,6 % corta · 17,6 % media · 31,0 % larga · 15,2 % muy larga), evitando gastar presupuesto en rutas largas cuando el problema es por zona.
4. **Rigor técnico del cálculo DAX:** usa `ALL(tactico_ordenes)` en el denominador para mantener el total global como referencia incluso al filtrar (al filtrar Centro muestra **41,6 %**, es decir, $1.111.187 de $2.672.017) y evita el error `es-CL` dividiendo centavos enteros por 100.

### Nicolás Mansilla — KPI: `Órdenes Prioritarias para Revisión (49 / 100 · 49,0 %)` y `Puntaje Promedio (3,07 / 5)`
1. **Criterio objetivo y accionable:** combina dos señales complementarias (`puntaje <= 2` **o** comentario con `"retraso"` / `"mal estado"`), evitando que pasen inadvertidos reclamos graves con puntaje 3.
2. **Validación de severidad al filtrar:** al activar el segmentador `"Prioritaria"`, el puntaje promedio cae de **3,07/5 a 2,12/5**, confirmando que la regla aísla efectivamente el segmento insatisfecho.
3. **Distribución balanceada por zona:** los 49 casos se reparten en Oriente (11), Poniente (11), Norte (10), Centro (9) y Sur (8), mostrando que los reclamos de atención al cliente no ocurren solo donde hay cancelaciones (ej. Oriente tiene baja cancelación 7,7 %, pero 11 casos prioritarios por comentarios de retraso).
4. **Trazabilidad operativa inmediata:** la tabla interactiva entrega el `orden_id`, estado, zona, puntaje y comentario exacto para que el equipo de posventa gestione caso a caso.

### Génesis Montero — KPI: `Ingreso Efectivo ($8.267.595)` y `Tasa de Cancelación por Segmento (Persona 19,0 % vs. Empresa 28,6 %)`
1. **Diferencia clara entre segmentos:** de 100 órdenes (64 clientes únicos), **Persona** genera **58 órdenes** y **$5.307.398** de ingreso efectivo con **19,0 %** de cancelación, mientras **Empresa** genera **42 órdenes** y **$2.960.197** con **28,6 %** de cancelación (**$1.619.089** perdidos).
2. **Detección de pico crítico en 2023:** la serie temporal 2022–2024 revela que la cancelación en **Empresa se disparó a 41,2 % en 2023** (año peak con 45 órdenes y $1.776.270 perdidos), advirtiendo a gerencia investigar la causa antes de expandir en B2B.
3. **Identificación de zonas estables para expansión:** al cruzar con `zona`, **Oriente (7,7 %)** y **Poniente (9,1 %)** son las únicas bajo 10 % de cancelación, convirtiéndose en el foco seguro de inversión comercial (confirmando el hallazgo táctico de Centro y Norte como zonas críticas).
4. **Rigor técnico y transparencia:** reutilizó `ordenes_planas.json` y `rutas.json` agregando solo `Copiar_Clientes` en ADF (100 filas), aplicó centavos enteros (`es-CL`) y declaró las limitaciones (`tipo_cliente` derivado por regla determinista y 2024 parcial con 17 órdenes).

---

## 3. Banco de preguntas técnicas probables del docente (`IE17` — 15 % de la nota)

| Pregunta probable del profesor | Respuesta técnica corta y sólida |
|---|---|
| **1. ¿Por qué eligieron modelo documental y no relacional, grafos o clave-valor?** | Porque cada orden y su seguimiento tienen arreglos anidados (`historial[]`) y esquema flexible; necesitamos filtros, rangos y agregaciones por zona/estado/puntaje. Clave-valor no soporta agregaciones nativas y grafos solo conviene si hiciéramos recorridos de caminos cortos o redes de relaciones. |
| **2. ¿Cómo aseguraron la integridad si MongoDB no tiene claves foráneas?** | En dos capas: validación de aplicación en `servicio.py` (verifica que existan cliente y ruta antes de insertar), `$jsonSchema` estricto + índices únicos (`ux_correo`, `ux_orden`) en MongoDB y **transacciones multi-documento** (`with_transaction`) para crear orden+seguimiento y para el borrado en cascada. |
| **3. ¿Cómo demostraron que sus consultas están optimizadas?** | Con `explain("executionStats")` sobre 20.000 documentos (`04_rendimiento.py`): el índice compuesto `ix_zona_estado_total` (regla ESR: Equality, Sort, Range) redujo los docs examinados de **20.000 a 43 (-99,8 %)**, el tiempo en servidor de **61 ms a 1 ms** y eliminó `SORT` en memoria. La proyección redujo el payload de 6,15 KB a 1,52 KB (-75 %). |
| **4. ¿Cómo maneja la API la concurrencia y la trazabilidad?** | Con **control optimista** al cambiar estado (el filtro del `update` incluye el estado leído previamente; si otro proceso lo cambió, rechaza con HTTP 409) y con un header **`X-Request-ID`** único por petición registrado junto con método, ruta, status y latencia en `logs/quicktrack.log`. |
| **5. ¿Cómo aplanaron las estructuras anidadas en Cosmos DB / ADF?** | Usando la consulta SQL de Cosmos DB `SELECT s.orden_id, h.estado, h.fecha FROM s JOIN h IN s.historial` dentro de la actividad *Copy data* de ADF, transformando los 100 documentos de `seguimiento` en **302 filas de eventos** antes de escribir en Blob Storage. |
| **6. ¿Su flujo es ETL o ELT?** | **Mixto (híbrido):** la proyección y el aplanamiento `JOIN … IN` se ejecutan dentro de Cosmos DB (estilo **ELT**) para reducir tráfico de red; la limpieza, cruces, campos derivados y conversión a centavos ocurren fuera del motor en Python/Power Query antes de cargar a Power BI (estilo **ETL**). |
| **7. ¿Por qué los montos del CSV están en centavos enteros?** | Porque Power BI con configuración regional chilena (`es-CL`) interpretaba el punto decimal de `134152.77` como separador de miles, inflando el ingreso perdido de $2,67 M a $236 M. Al exportar enteros en centavos y dividir por 100 en DAX se garantiza exactitud en cualquier configuración regional. |
| **8. ¿Por qué descartaron medir retraso con el historial de seguimiento?** | Porque al perfilar las 302 filas aplanadas medimos que la brecha entre eventos consecutivos es exactamente **2 días en 202 de 202 pares** (toda orden entregada tarda 6 días exactos). Al no tener varianza, no discrimina zonas y su Confidence en RICE cae a 0,3. |
| **9. ¿Qué hace la función `ALL()` en sus medidas DAX?** | Quita los filtros activos de la tabla para calcular referencias globales constantes (como el 23,0 % global o el denominador de $2.672.017). Por eso al filtrar Centro, `% Ingreso Perdido Zonas Críticas` muestra 41,6 % ($1,11 M / $2,67 M) en vez de 100 %. |
| **10. ¿Cómo garantizan que el reporte sea automatizado (`IE14`)?** | Programando un **Schedule Trigger** diario en Azure Data Factory hacia almacenamiento cloud (Blob/OneDrive) y conectando el modelo semántico de Power BI Service a esa ubicación con **actualización programada**, evitando cargas manuales. |
