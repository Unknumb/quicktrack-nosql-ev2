"""
Genera las 3 Líneas de Tiempo individuales en HTML y PDF (formato paisaje Carta)
para la presentación oral de la EFT (BDY0101 · QuickTrack).

Salidas en eft/presentacion/:
  - Linea_Tiempo_Alvaro_Uribe.pdf
  - Linea_Tiempo_Nicolas_Mansilla.pdf
  - Linea_Tiempo_Genesis_Montero.pdf
"""
import subprocess
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

ESTUDIANTES = [
    {
        "slug": "Alvaro_Uribe",
        "nombre": "Álvaro Uribe",
        "rol": "Enfoque Táctico · Zonas críticas, cancelaciones e ingreso perdido",
        "accent": "#0369a1",
        "accent_light": "#e0f2fe",
        "participacion": "Carga idempotente a Cosmos DB (cargar_cosmos.py), pipeline ADF PL_ETL_QuickTrack_Tactico (100/100/302 filas con JOIN … IN), ETL Python (transformar_tactico.py, centavos es-CL), 8 medidas DAX y automatización.",
        "kpi_nombre": "% de Ingreso Perdido en Zonas Críticas (83,7 %) y % Cancelación (23,0 %)",
        "kpi_detalle": "Centro (47,1 %, $1.111.187) y Norte (36,4 %, $810.247) concentran 16/23 cancelaciones y 72 % de la pérdida; la distancia no explica la cancelación.",
        "decision": "Priorizar auditoría operativa en Centro y Norte, registrar motivo de cancelación y no intervenir basándose solo en rutas largas.",
    },
    {
        "slug": "Nicolas_Mansilla",
        "nombre": "Nicolás Mansilla",
        "rol": "Enfoque Operacional · Priorización de revisión de órdenes por valoración",
        "accent": "#b45309",
        "accent_light": "#fef3c7",
        "participacion": "Integración operativa (MongoDB Atlas, CRUD y API REST Flask/Postman), pipeline ADF PL_ETL_QuickTrack_Operacional (valoraciones, órdenes y rutas en JSON Array), transformación en Power Query (operacional_ordenes) y tablero operacional.",
        "kpi_nombre": "Órdenes Prioritarias para Revisión (49 / 100 · 49,0 %) y Puntaje Promedio (3,07 / 5)",
        "kpi_detalle": "Regla: puntaje ≤ 2 o comentario con 'retraso'/'mal estado'. Al filtrar 'Prioritaria', el puntaje cae a 2,12/5 (Oriente 11, Poniente 11, Norte 10, Centro 9, Sur 8).",
        "decision": "Entregar a atención al cliente una cola priorizada y filtrable por zona/estado para contactar los 49 casos críticos y registrar acciones de seguimiento.",
    },
    {
        "slug": "Genesis_Montero",
        "nombre": "Génesis Montero",
        "rol": "Enfoque Estratégico · Demanda, ingresos y cancelación (Empresa vs. Persona)",
        "accent": "#15803d",
        "accent_light": "#dcfce7",
        "participacion": "Fundamentación NoSQL (IE1/IE2), actividad ADF Copiar_Clientes (100 filas), matriz RICE estratégica (6/8 campos), ETL Python (estrategico_clientes.csv en centavos es-CL), modelo semántico y 4 medidas DAX en Power BI Service.",
        "kpi_nombre": "Ingreso Efectivo ($8.267.595) y Tasa de Cancelación por Segmento (Persona 19,0 % vs. Empresa 28,6 %)",
        "kpi_detalle": "Persona concentra 58 órdenes y $5.307.398 efectivos con menor riesgo; Empresa sufre un pico de 41,2 % de cancelación en 2023 ($1.619.089 perdidos). Oriente (7,7 %) y Poniente (9,1 %) lideran estabilidad.",
        "decision": "Priorizar la expansión comercial en Persona y en las zonas Oriente y Poniente, e investigar el alza de cancelaciones en Empresa (2023) antes de invertir.",
    },
]

HTML_TMPL = """<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<style>
  @page {{ size: letter landscape; margin: 0.35in; }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; padding: 0; background: #ffffff; color: #0f172a;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif;
  }}
  .page {{
    width: 100%; height: 100%; display: flex; flex-direction: column; gap: 14px;
  }}
  .header {{
    display: flex; justify-content: space-between; align-items: center; gap: 16px;
    border-bottom: 3px solid #1e3a5f; padding-bottom: 10px;
  }}
  .title {{ font-size: 21px; font-weight: 800; color: #1e3a5f; margin: 0; }}
  .subtitle {{ font-size: 11.5px; color: #475569; margin: 3px 0 0 0; }}
  .badge {{
    background: {accent}; color: #fff; padding: 7px 14px; border-radius: 8px;
    font-size: 12px; font-weight: 700; text-align: right; flex-shrink: 0;
  }}
  .badge small {{ display: block; font-weight: 400; font-size: 10.5px; opacity: 0.92; }}

  /* Track de línea de tiempo */
  .timeline-wrap {{
    position: relative; padding-top: 8px;
  }}
  .rail {{
    position: absolute; top: 34px; left: 45px; right: 45px; height: 5px;
    background: linear-gradient(90deg, #1e3a5f 0%, {accent} 100%);
    border-radius: 4px; z-index: 1;
  }}
  .steps {{
    display: grid; grid-template-columns: repeat(6, 1fr); gap: 10px; position: relative; z-index: 2; align-items: stretch;
  }}
  .step {{
    display: flex; flex-direction: column; align-items: center; height: 100%;
  }}
  .dot {{
    width: 46px; height: 46px; border-radius: 50%; background: #1e3a5f; color: #fff;
    display: flex; align-items: center; justify-content: center; font-weight: 800; font-size: 16px;
    border: 4px solid #fff; box-shadow: 0 2px 6px rgba(15,23,42,0.18); margin-bottom: 8px; flex-shrink: 0;
  }}
  .dot.hl {{ background: {accent}; }}
  .card {{
    width: 100%; flex: 1; background: #f8fafc; border: 1.5px solid #cbd5e1; border-top: 4px solid #1e3a5f;
    border-radius: 10px; padding: 10px; display: flex; flex-direction: column;
  }}
  .card.hl {{ background: {accent_light}; border-color: {accent}; border-top-color: {accent}; }}
  .phase {{ font-size: 10px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.5px; color: #64748b; }}
  .card.hl .phase {{ color: {accent}; }}
  .card h3 {{ font-size: 12.5px; font-weight: 800; margin: 3px 0 6px 0; color: #0f172a; line-height: 1.2; }}
  .card ul {{ margin: 0; padding-left: 14px; font-size: 10.6px; line-height: 1.38; color: #334155; }}
  .card li {{ margin-bottom: 4px; }}
  .ie-tag {{
    margin-top: auto; padding-top: 6px; font-size: 9.5px; font-weight: 700; color: #1e3a5f;
    border-top: 1px dashed #cbd5e1;
  }}

  /* Bloque inferior: foco individual */
  .bottom-grid {{
    display: grid; grid-template-columns: 1.15fr 1.15fr 0.9fr; gap: 12px;
  }}
  .box {{
    border: 1.5px solid #cbd5e1; border-radius: 10px; padding: 10px 12px; background: #fff;
  }}
  .box.accent {{ border-color: {accent}; background: {accent_light}; }}
  .box h4 {{
    margin: 0 0 5px 0; font-size: 11.5px; font-weight: 800; color: #1e3a5f; text-transform: uppercase;
  }}
  .box.accent h4 {{ color: {accent}; }}
  .box p {{ margin: 0; font-size: 11px; line-height: 1.38; color: #1e293b; }}
  .kpi-val {{ font-weight: 800; color: #0f172a; margin-bottom: 4px !important; font-size: 11.5px !important; }}

  .footer {{
    display: flex; justify-content: space-between; font-size: 10px; color: #64748b;
    border-top: 1px solid #e2e8f0; padding-top: 6px;
  }}
</style>
</head>
<body>
<div class="page">
  <div class="header">
    <div>
      <h1 class="title">Línea de Tiempo del Proyecto · QuickTrack (NoSQL → BI)</h1>
      <p class="subtitle">BDY0101 Bases de Datos No Relacionales · Sección BDY0101-001D · Docente: German Barrientos · Evaluación Final Transversal (EFT)</p>
    </div>
    <div class="badge">
      {nombre}
      <small>{rol}</small>
    </div>
  </div>

  <div class="timeline-wrap">
    <div class="rail"></div>
    <div class="steps">
      <div class="step">
        <div class="dot">1</div>
        <div class="card">
          <div class="phase">Etapa 1 · Contexto</div>
          <h3>Problema y elección NoSQL</h3>
          <ul>
            <li><b>QuickTrack:</b> 500 docs JSON (5 colecciones: clientes, rutas, órdenes, seguimiento, valoraciones).</li>
            <li><b>Por qué documental:</b> arreglos anidados (<code>historial[]</code>), esquema flexible y consultas por zona/estado.</li>
            <li>4 cargas de trabajo empresariales NoSQL vs. SQL.</li>
          </ul>
          <div class="ie-tag">Indicadores: IE1 · IE2</div>
        </div>
      </div>

      <div class="step">
        <div class="dot">2</div>
        <div class="card">
          <div class="phase">Etapa 2 · Base NoSQL</div>
          <h3>Configuración, Consultas y CRUD</h3>
          <ul>
            <li><b>MongoDB Atlas M0:</b> <code>$jsonSchema</code> estricto, 7 índices ESR/únicos, SCRAM.</li>
            <li><b>Rendimiento:</b> 20k docs → IXSCAN 1 ms (-99,8 % docs).</li>
            <li><b>CRUD:</b> transacciones, control optimista, borrado en cascada; 72+81 inconsistencias corregidas.</li>
          </ul>
          <div class="ie-tag">Indicadores: IE3 · IE4 · IE5</div>
        </div>
      </div>

      <div class="step">
        <div class="dot">3</div>
        <div class="card">
          <div class="phase">Etapa 3 · Integración</div>
          <h3>API REST y Nube Cosmos DB</h3>
          <ul>
            <li><b>API Flask + PyMongo:</b> 9 endpoints (<code>/health</code>, <code>/ordenes</code>, <code>/kpis/zonas</code>), <code>X-Request-ID</code>, 20/20 tests Postman.</li>
            <li><b>Cosmos DB Serverless:</b> carga idempotente <code>_id → id</code> en 5 contenedores particionados.</li>
          </ul>
          <div class="ie-tag">Indicadores: IE3 · IE6</div>
        </div>
      </div>

      <div class="step">
        <div class="dot hl">4</div>
        <div class="card hl">
          <div class="phase">Etapa 4 · Extracción ELT</div>
          <h3>Azure Data Factory y Consultas</h3>
          <ul>
            <li>Pipelines <code>PL_ETL_QuickTrack_*</code> (Cosmos DB → Blob Storage).</li>
            <li><b>Consultas SQL en origen:</b> proyección + <code>JOIN h IN s.historial</code> (100, 100 y 302 filas).</li>
            <li><b>Automatización:</b> Schedule Trigger diario en ADF.</li>
          </ul>
          <div class="ie-tag">Indicadores: IE7 · IE10 · IE14</div>
        </div>
      </div>

      <div class="step">
        <div class="dot hl">5</div>
        <div class="card hl">
          <div class="phase">Etapa 5 · Transformación</div>
          <h3>Matriz RICE, Python y Power Query</h3>
          <ul>
            <li>Selección de atributos por <b>RICE</b> (descarte de tiempo de ciclo 2d fijos, <code>pais</code> y <code>fecha_registro</code>).</li>
            <li>Limpieza (0 dup/nulos), campos derivados y <b>centavos enteros</b> (solución locale <code>es-CL</code>).</li>
          </ul>
          <div class="ie-tag">Indicadores: IE8 · IE10 · IE11</div>
        </div>
      </div>

      <div class="step">
        <div class="dot hl">6</div>
        <div class="card hl">
          <div class="phase">Etapa 6 · Visualización</div>
          <h3>Power BI, DAX y Decisiones</h3>
          <ul>
            <li>Justificado con <b>4 características</b> (DAX, interactividad, Azure/PQ, formato condicional).</li>
            <li>Modelo semántico + actualización programada (OneDrive/Blob).</li>
            <li>Tablero interactivo con 4+ KPIs por nivel de decisión.</li>
          </ul>
          <div class="ie-tag">Indicadores: IE9 · IE12–IE15</div>
        </div>
      </div>
    </div>
  </div>

  <div class="bottom-grid">
    <div class="box">
      <h4>Mi participación directa (IE4–IE7)</h4>
      <p>{participacion}</p>
    </div>
    <div class="box accent">
      <h4>KPI / Visualización a defender (IE15 — 10 %)</h4>
      <p class="kpi-val">{kpi_nombre}</p>
      <p>{kpi_detalle}</p>
    </div>
    <div class="box">
      <h4>Decisión de negocio respaldada</h4>
      <p>{decision}</p>
    </div>
  </div>

  <div class="footer">
    <span>Repositorio: https://github.com/Unknumb/quicktrack-nosql-ev2</span>
    <span>Presentación individual · Máximo 6 minutos · Duoc UC · Diciembre 2026</span>
  </div>
</div>
</body>
</html>
"""

for est in ESTUDIANTES:
    html_path = OUT_DIR / f"linea_tiempo_{est['slug']}.html"
    pdf_path = OUT_DIR / f"Linea_Tiempo_{est['slug']}.pdf"
    html_path.write_text(HTML_TMPL.format(**est), encoding="utf-8")
    cmd = [
        CHROME,
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--user-data-dir=/tmp/chrome_eft",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        html_path.as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 or not pdf_path.exists():
        print("ERROR:", est["slug"], res.stderr[-300:])
    else:
        print(f"OK {pdf_path.name} ({pdf_path.stat().st_size // 1024} KB)")
