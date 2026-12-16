# Guía Rápida de Cierre para Hoy (Entrega 23:59)

Todo el trabajo pesado ya está armado en `eft/`. Esta guía contiene **solo los pasos manuales en la nube y redacción propia** que deben completar hoy para sacar 100 % en la rúbrica.

---

## 1. Álvaro · Cerrar `IE14` (Automatización en 20 minutos)

### A) Schedule Trigger en Azure Data Factory
1. Entra a **Azure Data Factory Studio** → pestaña **Author** → abre `PL_ETL_QuickTrack_Tactico`.
2. Arriba haz clic en **Add trigger → New/Edit → + New**.
3. Configura:
   - **Name:** `TR_Diario_QuickTrack_0800`
   - **Type:** `Schedule`
   - **Start date:** hoy · **Recurrence:** `Every 1 Day(s)` · **Time:** `08:00` (UTC-3 / America/Santiago)
   - Marca **Start trigger on creation** → **OK**.
4. Haz clic en **Publish all** (arriba a la izquierda).
5. Ve a **Manage → Triggers** y toma **Captura 1 (Figura 19)** donde se vea el trigger en estado **Started**.

### B) Actualización programada en Power BI Service (sin Power BI Desktop en Mac)
1. Sube `ev3/tactico/out/powerbi/tactico_ordenes.csv` (o `quicktrack_powerbi.xlsx`) a tu **OneDrive institucional de Duoc UC** (`onedrive.com` con cuenta `@duocuc.cl`).
2. En **Power BI Service** (`app.powerbi.com`):
   - **Mi área de trabajo → Cargar → OneDrive para la Empresa** → selecciona el archivo subido.
   - Una vez importado, haz clic en los **3 puntos (`…`) del Modelo semántico → Configuración**.
   - Abre la sección **Actualización de OneDrive** (o **Actualización programada**) y verifica que esté activada (**Activado**).
3. Toma **Captura 2 (Figura 20)** mostrando la configuración de actualización automática activa y la última actualización correcta.

---

## 2. Génesis · Armar Dashboard Estratégico en 15 minutos

El archivo listo para Power BI (con montos en centavos enteros para evitar el bug `es-CL`) ya fue generado aquí:
- CSV: `eft/estrategico/out/powerbi/estrategico_ordenes.csv`
- Medidas DAX: `eft/estrategico/medidas_estrategico.dax`
- Cifras y tabla RICE verificadas: `eft/estrategico/PREGUNTA_ESTRATEGICA.md`

**Pasos:**
1. Sube `estrategico_ordenes.csv` a tu **OneDrive Duoc UC** e impórtalo en **Power BI Service** (o ábrelo en Power BI Desktop).
2. Ve a **Vista de consultas DAX** → pega todo `medidas_estrategico.dax` → **Ejecutar** → **Actualizar modelo con cambios**.
   - Verifica el resultado global: **Ventas Totales `$10.939.613` · Venta Efectiva `$8.267.595` · Ticket Promedio `$109.396` · Tasa Recomendación `45,0 %` · Puntaje Promedio `3,07`**.
3. Crea 1 página de informe con:
   - **2 segmentadores:** `anio` y `zona` (o `medio_pago`).
   - **4 tarjetas KPI:** `Ventas Totales`, `Venta Efectiva`, `Ticket Promedio`, `Tasa Recomendacion`.
   - **3 visuales:**
     1. Columnas agrupadas: `Tasa Recomendacion` por `medio_pago` (Transferencia 50 %, Tarjeta 47,1 %, Efectivo 38,2 %).
     2. Líneas y columnas agrupadas: `anio` en eje X, `Ventas Totales` en columnas, `Tasa Recomendacion` en línea (34,2 % → 48,9 % → 58,8 %).
     3. Barras horizontales: `Venta Efectiva` por `zona` (Poniente $2,52 M y Oriente $2,32 M lideran; Centro $0,63 M rezagada).
4. Saca **2 capturas** (dashboard sin filtro = **Figura 17**, y filtrado por `Transferencia` o `2023` = **Figura 18**) y pégalas en el Word.

---

## 3. Nicolás · Verificación rápida de respaldo (15 minutos)

1. Tus 7 capturas y tu resumen ya fueron integrados en `eft/operacional/` y en `eft/informe/Informe_Final_EFT_QuickTrack.docx`.
2. (Opcional recomendado para `IE11`) En tu dashboard de Power BI Desktop, agrega una 4.ª tarjeta KPI (ej. `Puntaje Promedio Prioritarias = 2,12` o `% Comentarios Críticos = 26,0 %`) para completar 4 KPIs explícitos.
3. Prueba una vez `python3 app.py` y `GET /health` en Postman para asegurar que la API + Atlas siguen respondiendo de cara a tu defensa oral (`IE3–IE6`).

---

## 4. Cierre del Informe PDF antes de las 22:30 (Los 3 juntos)

1. Abran `eft/informe/Informe_Final_EFT_QuickTrack.docx` en Microsoft Word.
2. Completen **con sus propias palabras (sin IA)** los recuadros amarillos:
   - Párrafo de cierre de Apartado 2 (por qué QuickTrack encaja en el modelo documental).
   - **Apartado 7:** Interpretación de hallazgos, valor de negocio y las **3 reflexiones individuales** (Álvaro, Nicolás y Génesis).
   - Completen el nombre de la herramienta/fecha en **Anexo A (Declaración de uso de IA)**.
3. Peguen las capturas faltantes (**Figuras 17 y 18** de Génesis; **Figuras 19 y 20** de automatización `IE14`).
4. **Borren todos los recuadros amarillos.**
5. Clic derecho en la **Tabla de Contenido** (pág. 2) → **Actualizar campos → Actualizar toda la tabla**.
6. Exporten a **PDF tamaño Carta** (`Informe_Final_EFT_QuickTrack.pdf`).
7. Suban a **AVA** antes de las **23:00**:
   - `Informe_Final_EFT_QuickTrack.pdf`
   - Las 3 líneas de tiempo en PDF (`eft/presentacion/Linea_Tiempo_*.pdf`).
8. Hagan `git add` + `git commit` + `git push` para dejar el repositorio al día.
