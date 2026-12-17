"""
Genera la presentación PowerPoint 16:9 completa para la defensa oral individual (6 min)
de Álvaro Uribe — Evaluación Final Transversal (EFT) · BDY0101 · QuickTrack.

Incluye notas del orador (guion minuto a minuto) en cada diapositiva y todas las
capturas reales verificadas (arquitectura, ADF, RICE, automatización IE14 y Power BI).

Salida:
  - eft/presentacion/Presentacion_EFT_Alvaro_Uribe.pptx
"""
from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

EFT_DIR = Path(__file__).resolve().parents[1]
_parent = EFT_DIR.parent
REPO_ROOT = _parent if (_parent / "capturas").exists() else (_parent / "ev2" / "quicktrack-nosql")
FIG_EP3 = REPO_ROOT / "ev3" / "informe" / "figuras"
FIG_EFT = EFT_DIR / "figuras"
OUT_PPTX = EFT_DIR / "presentacion" / "Presentacion_EFT_Alvaro_Uribe.pptx"

# Paleta corporativa limpia
NAVY = RGBColor(0x1E, 0x3A, 0x5F)
SKY = RGBColor(0x03, 0x69, 0xA1)
TEAL = RGBColor(0x0F, 0x76, 0x6E)
SLATE = RGBColor(0x33, 0x41, 0x55)
MUTED = RGBColor(0x64, 0x74, 0x8B)
DARK = RGBColor(0x0F, 0x17, 0x2A)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BG_LIGHT = RGBColor(0xF8, 0xFA, 0xFC)
SKY_LIGHT = RGBColor(0xE0, 0xF2, 0xFE)
TEAL_LIGHT = RGBColor(0xCC, 0xFB, 0xF1)
AMBER_LIGHT = RGBColor(0xFE, 0xF3, 0xC7)
AMBER_DARK = RGBColor(0x92, 0x40, 0x0E)
RED_LIGHT = RGBColor(0xFE, 0xE2, 0xE2)
RED_DARK = RGBColor(0x99, 0x1B, 0x1B)
BORDER = RGBColor(0xCB, 0xD5, 0xE1)

FONT = "Arial"


def add_rect(slide, x, y, w, h, fill=BG_LIGHT, line=BORDER, line_pt=1.0, rounded=True):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    s = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(line_pt)
    if rounded and hasattr(s, "adjustments") and len(s.adjustments) > 0:
        s.adjustments[0] = 0.04
    return s


def add_text(slide, x, y, w, h, text, size=14, bold=False, color=DARK, align=PP_ALIGN.LEFT, italic=False):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name = FONT
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = color
    return tb


def add_bullets(slide, x, y, w, h, items, size=12.5, color=SLATE, space_after=6):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    for idx, item in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.15
        parts = ("• " + item).split("**")
        for k, part in enumerate(parts):
            if not part:
                continue
            r = p.add_run()
            r.text = part
            r.font.name = FONT
            r.font.size = Pt(size)
            r.font.bold = (k % 2 == 1)
            r.font.color.rgb = DARK if (k % 2 == 1) else color
    return tb


def add_picture_fit(slide, img_path: Path, x, y, max_w, max_h):
    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = min(max_w / iw, max_h / ih)
    w, h = iw * ratio, ih * ratio
    cx = x + (max_w - w) / 2
    cy = y + (max_h - h) / 2
    return slide.shapes.add_picture(str(img_path), Inches(cx), Inches(cy), width=Inches(w), height=Inches(h))


def add_header(slide, kicker, title, slide_num, total_slides=9, ie_badge=""):
    # Barra superior sutil
    add_rect(slide, 0, 0, 13.333, 0.10, fill=NAVY, line=None, rounded=False)
    add_text(slide, 0.55, 0.22, 9.0, 0.28, kicker.upper(), size=10, bold=True, color=SKY)
    add_text(slide, 0.55, 0.48, 10.2, 0.50, title, size=23, bold=True, color=NAVY)
    if ie_badge:
        pill = add_rect(slide, 10.65, 0.34, 2.13, 0.38, fill=SKY_LIGHT, line=SKY, line_pt=1.0)
        tf = pill.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = ie_badge
        r.font.name = FONT
        r.font.size = Pt(10.5)
        r.font.bold = True
        r.font.color.rgb = SKY
    # Línea divisoria
    add_rect(slide, 0.55, 1.04, 12.23, 0.025, fill=BORDER, line=None, rounded=False)
    # Pie de diapositiva
    add_text(
        slide,
        0.55,
        7.12,
        10.0,
        0.28,
        "BDY0101 · Evaluación Final Transversal · QuickTrack · Álvaro Uribe",
        size=9.5,
        color=MUTED,
    )
    add_text(slide, 11.78, 7.12, 1.0, 0.28, f"{slide_num} / {total_slides}", size=9.5, bold=True, color=NAVY, align=PP_ALIGN.RIGHT)


def set_notes(slide, text):
    # Notas del orador omitidas en el PPT final por solicitud del expositor
    return


def build():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # ==================== SLIDE 1: PORTADA ====================
    s1 = prs.slides.add_slide(blank)
    add_rect(s1, 0, 0, 13.333, 7.5, fill=NAVY, line=None, rounded=False)
    add_rect(s1, 0, 0, 0.32, 7.5, fill=SKY, line=None, rounded=False)
    add_rect(s1, 0.85, 0.72, 4.3, 0.38, fill=SKY, line=None)
    add_text(s1, 0.95, 0.77, 4.1, 0.30, "DUOC UC · BDY0101 · SECCIÓN 001D", size=11, bold=True, color=WHITE)

    add_text(s1, 0.85, 1.55, 11.6, 1.2, "QuickTrack: Solución Integral de Datos NoSQL y BI", size=40, bold=True, color=WHITE)
    add_text(
        s1,
        0.85,
        2.85,
        11.2,
        0.8,
        "Evaluación Final Transversal (EFT) · De la base documental y API REST al dashboard táctico automatizado en Power BI",
        size=18,
        color=RGBColor(0xCB, 0xD5, 0xE1),
    )

    # Tarjetas de datos de portada
    add_rect(s1, 0.85, 4.25, 3.7, 1.65, fill=RGBColor(0x16, 0x2D, 0x4A), line=SKY, line_pt=1.2)
    add_text(s1, 1.05, 4.40, 3.3, 0.3, "EXPOSITOR", size=10, bold=True, color=RGBColor(0x7D, 0xD3, 0xFC))
    add_text(s1, 1.05, 4.72, 3.3, 0.4, "Álvaro Uribe", size=20, bold=True, color=WHITE)
    add_text(s1, 1.05, 5.18, 3.3, 0.55, "Enfoque Táctico: zonas críticas, cancelaciones e ingreso perdido", size=11.5, color=RGBColor(0xE2, 0xE8, 0xF0))

    add_rect(s1, 4.82, 4.25, 3.7, 1.65, fill=RGBColor(0x16, 0x2D, 0x4A), line=SKY, line_pt=1.2)
    add_text(s1, 5.02, 4.40, 3.3, 0.3, "EQUIPO Y DOCENTE", size=10, bold=True, color=RGBColor(0x7D, 0xD3, 0xFC))
    add_text(s1, 5.02, 4.72, 3.3, 0.65, "Álvaro Uribe · Nicolás Mansilla\nGénesis Montero", size=13.5, bold=True, color=WHITE)
    add_text(s1, 5.02, 5.38, 3.3, 0.35, "Docente: German Barrientos", size=11.5, color=RGBColor(0xE2, 0xE8, 0xF0))

    add_rect(s1, 8.79, 4.25, 3.7, 1.65, fill=RGBColor(0x16, 0x2D, 0x4A), line=SKY, line_pt=1.2)
    add_text(s1, 8.99, 4.40, 3.3, 0.3, "SOLUCIÓN Y REPOSITORIO", size=10, bold=True, color=RGBColor(0x7D, 0xD3, 0xFC))
    add_text(s1, 8.99, 4.72, 3.3, 0.55, "MongoDB Atlas · Flask API\nCosmos DB · ADF · Python · Power BI", size=12.5, bold=True, color=WHITE)
    add_text(s1, 8.99, 5.38, 3.3, 0.35, "github.com/Unknumb/quicktrack-nosql-ev2", size=10.5, color=RGBColor(0x7D, 0xD3, 0xFC))

    add_text(s1, 0.85, 6.65, 11.6, 0.35, "Caso Forma B · QuickTrack · Presentación individual (máximo 6 minutos) · 16 de diciembre de 2026", size=11, color=RGBColor(0x94, 0xA3, 0xB8))
    set_notes(
        s1,
        "[0:00 – 0:15 · Portada]\n"
        "Hola profesor, soy Álvaro Uribe y voy a presentar nuestra solución final para el caso QuickTrack, "
        "abarcando desde el fundamento NoSQL y la capa operativa con API hasta el flujo cloud en Azure y mi dashboard táctico automatizado en Power BI.",
    )

    # ==================== SLIDE 2: CONTEXTO + 4 CARGAS DE TRABAJO (IE2) ====================
    s2 = prs.slides.add_slide(blank)
    add_header(s2, "1 · Contextualización y Fundamento NoSQL", "Problema de QuickTrack y 4 cargas de trabajo NoSQL", 2, ie_badge="IE2 (5 %)")

    # Columna izquierda: Caso QuickTrack
    add_rect(s2, 0.55, 1.25, 4.45, 5.65, fill=BG_LIGHT, line=NAVY, line_pt=1.5)
    add_rect(s2, 0.55, 1.25, 4.45, 0.48, fill=NAVY, line=None, rounded=False)
    add_text(s2, 0.72, 1.34, 4.1, 0.32, "El caso QuickTrack (Forma B)", size=14, bold=True, color=WHITE)
    add_bullets(
        s2,
        0.72,
        1.88,
        4.1,
        2.3,
        [
            "**Empresa de logística express** con 5 colecciones JSON (500 docs): `clientes`, `rutas`, `ordenes_entrega`, `seguimiento` y `valoraciones`.",
            "**Necesidad de negocio:** optimizar rutas, detectar zonas críticas de cancelación, priorizar reclamos y proyectar expansión comercial.",
            "**Mi pregunta táctica:** *¿Qué zonas y tramos de distancia concentran más cancelaciones e ingreso perdido, y la distancia lo explica?*",
        ],
        size=12.5,
        space_after=8,
    )
    add_rect(s2, 0.72, 4.45, 4.1, 2.25, fill=SKY_LIGHT, line=SKY, line_pt=1.2)
    add_text(s2, 0.88, 4.56, 3.8, 0.3, "¿Por qué modelo DOCUMENTAL?", size=13, bold=True, color=SKY)
    add_bullets(
        s2,
        0.88,
        4.92,
        3.8,
        1.7,
        [
            "Documentos autocontenidos con **arreglos anidados** (`seguimiento.historial[]`).",
            "Filtros compuestos y agregaciones (`$group`, `$lookup`, `JOIN … IN`).",
            "Descartados: **Clave-Valor** (sin agregaciones) y **Grafos** (no pide caminos cortos).",
        ],
        size=11.5,
        space_after=5,
    )

    # Columna derecha: 4 cargas de trabajo empresariales (IE2 100%)
    add_text(s2, 5.25, 1.24, 7.5, 0.35, "4 cargas de trabajo donde NoSQL supera a relacional (ejemplos reales)", size=14, bold=True, color=NAVY)
    cargas = [
        ("1 · Documental (MongoDB / Cosmos DB)", SKY, SKY_LIGHT,
         "Registros semiestructurados con historiales anidados y evolución frecuente sin migraciones rígidas.",
         "Ejemplos reales: eBay / Adobe (catálogos) y QuickTrack (órdenes + historial[])."),
        ("2 · Clave-Valor (Redis / DynamoDB)", TEAL, TEAL_LIGHT,
         "Lecturas y escrituras por clave primaria con latencia < 1 ms en memoria (O(1)) y TTL nativo.",
         "Ejemplos reales: carritos de compra en Amazon y sesiones activas en X/Twitter."),
        ("3 · Columnar (Cassandra / Bigtable)", NAVY, BG_LIGHT,
         "Ingesta masiva secuencial de eventos y series temporales con escritura intensiva (LSM-Tree).",
         "Ejemplos reales: historial de reproducción en Netflix y telemetría de Uber / Discord."),
        ("4 · Grafos (Neo4j / Amazon Neptune)", AMBER_DARK, AMBER_LIGHT,
         "Consultas recursivas multi-salto sobre redes evitando JOINs auto-referenciados explosivos.",
         "Ejemplos reales: detección de fraude en PayPal y red de contactos en LinkedIn."),
    ]
    for i, (tit, col, bg, desc, ej) in enumerate(cargas):
        cy = 1.68 + i * 1.32
        add_rect(s2, 5.25, cy, 7.53, 1.18, fill=bg, line=col, line_pt=1.3)
        add_text(s2, 5.42, cy + 0.08, 7.2, 0.30, tit, size=13, bold=True, color=col)
        add_text(s2, 5.42, cy + 0.39, 7.2, 0.40, desc, size=11.5, color=DARK)
        add_text(s2, 5.42, cy + 0.80, 7.2, 0.30, ej, size=11, bold=True, color=SLATE)

    set_notes(
        s2,
        "[0:15 – 0:55 · Contexto + IE2 (4 cargas de trabajo)]\n"
        "QuickTrack registra 500 documentos en 5 colecciones con estructuras anidadas como historial[]. Elegimos modelo documental "
        "(MongoDB Atlas y Cosmos DB) porque necesitamos filtros y agregaciones sobre documentos flexibles, algo que clave-valor no soporta y grafos no requiere.\n"
        "En general, NoSQL supera a relacional en 4 cargas de trabajo reales: (1) documental para pedidos/catálogos flexibles como eBay y QuickTrack; "
        "(2) clave-valor para sesiones y carritos sub-milisegundo como Amazon y Redis; (3) columnar para escritura masiva de telemetría como Netflix y Uber; "
        "y (4) grafos para detección de fraude multi-salto como PayPal y LinkedIn.",
    )

    # ==================== SLIDE 3: LÍNEA DE TIEMPO ====================
    s3 = prs.slides.add_slide(blank)
    add_header(s3, "2 · Recorrido Completo del Proyecto", "Línea de tiempo: del problema de negocio al dashboard automatizado", 3, ie_badge="Recurso Visual")

    # Riel horizontal
    add_rect(s3, 0.9, 2.08, 11.5, 0.08, fill=SKY, line=None, rounded=False)
    etapas = [
        ("1", "Contexto", "Problema y NoSQL", False, ["500 docs JSON", "Modelo documental", "4 cargas NoSQL vs SQL"], "IE1 · IE2"),
        ("2", "Base NoSQL", "Atlas, Consultas y CRUD", False, ["$jsonSchema + 7 índices", "explain() 20k → 1 ms", "Transacciones + 72/81 fixes"], "IE3 · IE4 · IE5"),
        ("3", "Integración", "API REST y Cosmos DB", False, ["Flask + PyMongo (9 rutas)", "Postman 20/20 + logs", "Cosmos Serverless (_id→id)"], "IE3 · IE6"),
        ("4", "Extracción ELT", "Azure Data Factory", True, ["PL_ETL_QuickTrack_*", "JOIN h IN s.historial", "100 · 100 · 302 filas + Trigger"], "IE7 · IE10 · IE14"),
        ("5", "Transformación", "RICE + Python / PQ", True, ["Selección matriz RICE", "0 dup/nulos/huérfanas", "Centavos enteros (es-CL)"], "IE8 · IE10 · IE11"),
        ("6", "Visualización", "Power BI + DAX", True, ["4 características Power BI", "8 medidas DAX + 4 KPIs", "Refresco diario 08:30"], "IE9 · IE12–IE15"),
    ]
    for i, (num, phase, tit, hl, bullets, ie) in enumerate(etapas):
        x = 0.55 + i * 2.06
        dot_col = SKY if hl else NAVY
        circ = s3.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + 0.68), Inches(1.76), Inches(0.62), Inches(0.62))
        circ.fill.solid()
        circ.fill.fore_color.rgb = dot_col
        circ.line.color.rgb = WHITE
        circ.line.width = Pt(2.5)
        tf = circ.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = num
        r.font.name = FONT
        r.font.size = Pt(16)
        r.font.bold = True
        r.font.color.rgb = WHITE

        add_rect(s3, x, 2.52, 1.96, 3.05, fill=SKY_LIGHT if hl else BG_LIGHT, line=dot_col, line_pt=1.5)
        add_text(s3, x + 0.08, 2.60, 1.80, 0.25, phase.upper(), size=9, bold=True, color=dot_col)
        add_text(s3, x + 0.08, 2.86, 1.80, 0.52, tit, size=12, bold=True, color=DARK)
        add_bullets(s3, x + 0.06, 3.42, 1.84, 1.65, bullets, size=10, space_after=4)
        add_text(s3, x + 0.08, 5.20, 1.80, 0.26, ie, size=9, bold=True, color=NAVY)

    # Barra inferior resumen del equipo
    add_rect(s3, 0.55, 5.78, 12.23, 1.12, fill=NAVY, line=None)
    add_text(s3, 0.78, 5.88, 11.8, 0.30, "TRES MIRADAS COMPLEMENTARIAS SOBRE LOS MISMOS DATOS DE QUICKTRACK", size=10.5, bold=True, color=RGBColor(0x7D, 0xD3, 0xFC))
    add_text(
        s3,
        0.78,
        6.20,
        11.8,
        0.62,
        "• Táctica (Álvaro): 23,0 % cancelación, $2.672.017 perdidos; Centro y Norte = 72 % pérdida    • Operacional (Nicolás): 49/100 órdenes prioritarias (3,07/5)    • Estratégica (Génesis): Persona $5,31 M (19,0 % canc.) vs. Empresa (28,6 %; 41,2 % en 2023)",
        size=11.5,
        color=WHITE,
    )
    set_notes(
        s3,
        "[0:55 – 1:25 · Línea de tiempo]\n"
        "Esta línea de tiempo resume todo el ciclo del proyecto en 6 etapas: partimos fundamentando el modelo documental, "
        "implementamos la base en MongoDB Atlas con validación, índices, CRUD y API REST, luego migramos a la capa analítica en Azure Cosmos DB "
        "y Data Factory, depuramos con RICE y Python, y cerramos con tableros automatizados en Power BI. Las etapas 4, 5 y 6 destacadas en celeste son donde lideré el flujo táctico.",
    )

    # ==================== SLIDE 4: ARQUITECTURA UNIFICADA ====================
    s4 = prs.slides.add_slide(blank)
    add_header(s4, "3 · Flujo de Trabajo y Arquitectura Unificada", "Arquitectura completa: capa operativa (EP2) + capa analítica cloud (EP3/EFT)", 4, ie_badge="IE3 · IE5 · IE6 · IE10")

    add_picture_fit(s4, FIG_EFT / "fig_arquitectura_eft.png", 0.45, 1.12, 12.43, 4.95)

    # 3 píldoras clave abajo
    pills = [
        ("Integridad y CRUD (IE3/IE5)", TEAL, TEAL_LIGHT,
         "$jsonSchema estricto, 7 índices (ESR), transacciones multi-doc, control optimista y 72+81 inconsistencias corregidas."),
        ("Rendimiento y API (IE4/IE6)", NAVY, BG_LIGHT,
         "explain() 20k docs: IXSCAN 1 ms (-99,8 % docs) y proyección -75 % KB. API Flask (9 rutas, X-Request-ID, Postman 20/20)."),
        ("Enfoque Híbrido ELT + ETL (IE10)", SKY, SKY_LIGHT,
         "Proyección y aplanamiento JOIN…IN dentro de Cosmos DB (ELT); limpieza, RICE y centavos en Python/PQ (ETL) → 100 % datos en BI."),
    ]
    for i, (t, col, bg, d) in enumerate(pills):
        px = 0.55 + i * 4.14
        add_rect(s4, px, 6.14, 3.95, 0.90, fill=bg, line=col, line_pt=1.2)
        add_text(s4, px + 0.12, 6.18, 3.72, 0.25, t, size=10.5, bold=True, color=col)
        add_text(s4, px + 0.12, 6.44, 3.72, 0.54, d, size=9.5, color=DARK)

    set_notes(
        s4,
        "[1:25 – 2:10 · Arquitectura unificada (IE3, IE5, IE6, IE10)]\n"
        "Aquí se ven las dos capas integradas sobre los mismos 500 documentos. Arriba, la capa operativa en MongoDB Atlas M0 con $jsonSchema estricto, "
        "índice compuesto ESR ix_zona_estado_total (que en 20.000 documentos redujo el escaneo de 20.000 a 43 docs y de 61 ms a 1 ms), CRUD con transacciones "
        "y borrado en cascada, expuesto vía API Flask validada con 20 de 20 tests en Postman.\n"
        "Abajo, la capa analítica cloud: Cosmos DB Serverless → Azure Data Factory con consultas SQL en origen → Blob Storage → Python y Power Query → "
        "actualización programada hacia Microsoft Power BI con las 3 vistas del equipo.",
    )

    # ==================== SLIDE 5: PARTICIPACIÓN DIRECTA (ADF + RICE + PYTHON) ====================
    s5 = prs.slides.add_slide(blank)
    add_header(s5, "4 · Mi Participación Directa (Obtención y Transformación)", "Extracción con ADF (JOIN … IN), matriz RICE y ETL en Python", 5, ie_badge="IE4 · IE7 · IE8")

    # Izquierda: Extracción ADF
    add_rect(s5, 0.55, 1.22, 6.0, 5.75, fill=BG_LIGHT, line=SKY, line_pt=1.3)
    add_text(s5, 0.72, 1.32, 5.65, 0.32, "Extracción en Cosmos DB + Azure Data Factory (ELT)", size=13.5, bold=True, color=SKY)
    add_bullets(
        s5,
        0.72,
        1.68,
        5.65,
        1.25,
        [
            "`cargar_cosmos.py`: carga idempotente (`upsert`, copia `_id → id`) en 5 contenedores particionados.",
            "Pipeline `PL_ETL_QuickTrack_Tactico` (3 Copy data): proyección en origen + aplanamiento `JOIN h IN s.historial` → **100 · 100 · 302 filas verificadas**.",
        ],
        size=11,
        space_after=4,
    )
    add_rect(s5, 0.72, 2.95, 5.65, 0.78, fill=RGBColor(0x0F, 0x17, 0x2A), line=None)
    add_text(
        s5,
        0.84,
        3.02,
        5.42,
        0.66,
        "SELECT s.orden_id, h.estado AS estado_evento, h.fecha AS fecha_evento\nFROM s JOIN h IN s.historial   -- Aplana 100 documentos → 302 filas",
        size=10,
        color=RGBColor(0xE2, 0xE8, 0xF0),
    )
    add_picture_fit(s5, FIG_EP3 / "fig_adf_seguimiento.png", 0.72, 3.84, 5.65, 3.0)

    # Derecha: RICE + ETL Python
    add_rect(s5, 6.78, 1.22, 6.0, 3.55, fill=BG_LIGHT, line=NAVY, line_pt=1.3)
    add_text(s5, 6.95, 1.32, 5.65, 0.32, "Selección con matriz RICE (de 10 atributos)", size=13.5, bold=True, color=NAVY)
    add_bullets(
        s5,
        6.95,
        1.70,
        5.65,
        2.95,
        [
            "**Conservar (≥ 1):** `total` (3,0), `zona` (2,4), `estado` (2,1) y `ruta_id` (2,0) — 0 duplicados, 0 nulos, 0 huérfanas.",
            "**Evaluar (0,8):** `distancia_km` — el mismo par origen→destino varía de 114 a 1.946 km → se usa **solo agrupada en 4 tramos**.",
            "**Descartar (< 0,5):** `historial[].fecha` (0,30) porque la brecha entre eventos es **exactamente 2 días en 202/202 pares** (toda entrega tarda 6 días) → **no se puede medir retraso**; además 8 órdenes canceladas tenían evento 'Entregado'.",
        ],
        size=11.3,
        space_after=6,
    )

    add_rect(s5, 6.78, 4.92, 6.0, 2.05, fill=AMBER_LIGHT, line=AMBER_DARK, line_pt=1.3)
    add_text(s5, 6.95, 5.02, 5.65, 0.30, "Problema real resuelto en transformar_tactico.py (ETL)", size=13, bold=True, color=AMBER_DARK)
    add_bullets(
        s5,
        6.95,
        5.36,
        5.65,
        1.50,
        [
            "En Power BI con configuración regional chilena (`es-CL`), el punto decimal de `134152.77` se leía como separador de miles, inflando el ingreso perdido de **$2,67 M a $236 M**.",
            "**Solución:** exportar montos en **centavos enteros (`int64`)** y dividir por 100 en DAX → 100 % exacto en cualquier equipo.",
        ],
        size=11.2,
        space_after=5,
    )

    set_notes(
        s5,
        "[2:10 – 3:20 · Participación directa (IE4, IE7, IE8)]\n"
        "Mi trabajo directo comenzó cargando los 500 documentos en Cosmos DB con cargar_cosmos.py copiando _id a id, "
        "y armando el pipeline PL_ETL_QuickTrack_Tactico en ADF. Destaco la consulta compleja con JOIN h IN s.historial, que aplanó el arreglo anidado de 100 documentos a 302 filas.\n"
        "Al perfilar esas 302 filas con RICE descubrimos algo clave: la brecha entre eventos es siempre 2 días en los 202 pares, o sea toda entrega tarda 6 días fijos; "
        "por eso descartamos tiempo de ciclo (puntaje 0,30) y enfocamos el tablero en cancelación e ingreso perdido. Y en Python resolvimos el error de locale es-CL "
        "exportando montos en centavos enteros para evitar que Power BI leyera el punto decimal como separador de miles.",
    )

    # ==================== SLIDE 6: POWER BI (4 CARACT.) + AUTOMATIZACIÓN (IE9, IE14) ====================
    s6 = prs.slides.add_slide(blank)
    add_header(s6, "5 · Herramienta BI y Automatización de Reportes", "Justificación de Power BI (4 características) y automatización real", 6, ie_badge="IE9 · IE14 (10 %)")

    # Izquierda: 4 características Power BI (IE9)
    add_text(s6, 0.55, 1.22, 5.8, 0.34, "Por qué Microsoft Power BI (4 características técnicas)", size=14, bold=True, color=NAVY)
    feats = [
        ("1 · Modelo semántico y DAX con contexto de filtro",
         "Define medidas una sola vez y permite comparar contra referencias globales sin filtro usando ALL(), FILTER() y SUMX()."),
        ("2 · Interactividad y filtrado cruzado nativo",
         "Los segmentadores de zona y tramo recalculan simultáneamente tarjetas, columnas, barras y matriz en tiempo real."),
        ("3 · Integración nativa Azure / Power Query / OneDrive",
         "Conecta directo con archivos curados en OneDrive institucional Duoc UC para habilitar refresco programado sin gateway."),
        ("4 · Formato condicional por regla y vista de consultas DAX",
         "Colorea zonas críticas según la medida [Zona Critica] y permite auditar los resultados por zona en la vista DAX."),
    ]
    for i, (ft, fd) in enumerate(feats):
        fy = 1.65 + i * 1.32
        add_rect(s6, 0.55, fy, 5.75, 1.18, fill=BG_LIGHT, line=SKY, line_pt=1.2)
        add_text(s6, 0.72, fy + 0.08, 5.42, 0.30, ft, size=12, bold=True, color=SKY)
        add_text(s6, 0.72, fy + 0.42, 5.42, 0.68, fd, size=11, color=DARK)

    # Derecha: Evidencias reales IE14
    add_text(s6, 6.55, 1.22, 6.2, 0.34, "Automatización implementada y verificada (IE14)", size=14, bold=True, color=TEAL)

    add_rect(s6, 6.55, 1.65, 6.23, 1.75, fill=WHITE, line=TEAL, line_pt=1.4)
    add_text(s6, 6.70, 1.72, 5.95, 0.28, "Paso 1 · ADF Schedule Trigger diario 08:00 (TR_Diario_QuickTrack_0800 · Iniciado)", size=10.5, bold=True, color=TEAL)
    add_picture_fit(s6, FIG_EFT / "fig_adf_trigger_ie14.png", 6.65, 2.02, 6.03, 1.30)

    add_rect(s6, 6.55, 3.55, 6.23, 3.40, fill=WHITE, line=TEAL, line_pt=1.4)
    add_text(s6, 6.70, 3.62, 5.95, 0.28, "Paso 2 · Power BI Service: actualización diaria 08:30 a.m. vía OneDrive Duoc UC", size=10.5, bold=True, color=TEAL)
    add_picture_fit(s6, FIG_EFT / "fig_pbi_refresh_ie14.png", 6.65, 3.94, 6.03, 2.94)

    set_notes(
        s6,
        "[3:20 – 4:10 · Power BI IE9 + Automatización IE14]\n"
        "Elegimos Microsoft Power BI por 4 características concretas: (1) modelo semántico y DAX con contexto de filtro como ALL y SUMX; "
        "(2) interactividad cruzada entre segmentadores y visuales; (3) integración nativa con Azure, Power Query y OneDrive Duoc UC; "
        "y (4) formato condicional por regla más la vista de consultas DAX para verificar cada cifra contra Python.\n"
        "Para garantizar automatización (IE14), dejamos activo un Schedule Trigger diario en ADF a las 08:00 (TR_Diario_QuickTrack_0800 en estado Iniciado) "
        "y vinculamos tactico_ordenes desde OneDrive institucional con actualización diaria programada a las 08:30 a.m. en Power BI Service.",
    )

    # ==================== SLIDE 7: DASHBOARD TÁCTICO Y JUSTIFICACIÓN (IE12, IE13) ====================
    s7 = prs.slides.add_slide(blank)
    add_header(s7, "6 · Dashboard Interactivo y Diseño Visual", "Dashboard táctico en Power BI: 4 KPIs, 8 medidas DAX y 4 visuales", 7, ie_badge="IE12 · IE13 (5 %)")

    add_rect(s7, 0.55, 1.20, 8.35, 5.65, fill=WHITE, line=BORDER, line_pt=1.2)
    add_picture_fit(s7, FIG_EP3 / "fig_pbi_dashboard.png", 0.62, 1.26, 8.20, 5.52)

    # Justificación visual a la derecha
    add_rect(s7, 9.08, 1.20, 3.70, 5.65, fill=BG_LIGHT, line=NAVY, line_pt=1.3)
    add_text(s7, 9.24, 1.32, 3.40, 0.32, "Por qué cada visual (IE13)", size=13.5, bold=True, color=NAVY)
    add_bullets(
        s7,
        9.24,
        1.70,
        3.40,
        4.35,
        [
            "**4 tarjetas KPI:** magnitud global de un vistazo (23,0 % · $2,67 M · 3 zonas · 83,7 %).",
            "**① Columnas + umbral 23 %:** compara zonas vs. promedio; azul = crítica, gris = normal (énfasis, no arcoíris).",
            "**② Matriz de calor:** cruza zona × tramo con degradado monocromático para localizar focos.",
            "**③ Barras de ingreso perdido:** pasa de % a pesos ordenados de mayor a menor.",
            "**④ Columnas por tramo:** ordenadas de corta a muy larga para probar la hipótesis de distancia.",
        ],
        size=10.8,
        space_after=6,
    )
    pill_demo = add_rect(s7, 9.24, 6.24, 3.38, 0.44, fill=SKY, line=None)
    tf = pill_demo.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = "▶ Abrir dashboard en vivo (Power BI)"
    r.font.name = FONT
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = WHITE

    set_notes(
        s7,
        "[4:10 – 4:45 · Dashboard y justificación visual (IE12, IE13)]\n"
        "Este es mi dashboard táctico sin filtros en Power BI Service, con 8 medidas DAX. Cada visual responde una pregunta funcional: "
        "las 4 tarjetas dimensionan la gravedad global; el gráfico 1 compara cada zona contra la línea del 23 % destacando en azul solo las críticas; "
        "la matriz cruza zona y tramo con un solo tono de degradado; el gráfico 3 traduce porcentaje a dinero perdido; y el gráfico 4 ordena los tramos de corto a largo "
        "para contrastar la hipótesis de distancia. (Aquí puedes cambiar a la pestaña de Power BI en vivo).",
    )

    # ==================== SLIDE 8: DEFENSA DE MI KPI — 4 ARGUMENTOS (IE15 = 10 %) ====================
    s8 = prs.slides.add_slide(blank)
    add_header(s8, "7 · Defensa Profunda del KPI Seleccionado", "4 argumentos con evidencia: % Ingreso Perdido en Zonas Críticas (83,7 %)", 8, ie_badge="IE15 (10 %)")

    # Banner KPI
    add_rect(s8, 0.55, 1.18, 12.23, 0.72, fill=NAVY, line=None)
    kpis_top = [
        ("23,0 %", "% Cancelación global"),
        ("$2.672.017", "Ingreso perdido total"),
        ("3 zonas", "Sobre promedio (Centro, Norte, Sur*)"),
        ("83,7 %", "% pérdida en zonas críticas"),
    ]
    for i, (val, lab) in enumerate(kpis_top):
        kx = 0.75 + i * 3.05
        add_text(s8, kx, 1.22, 1.35, 0.40, val, size=18, bold=True, color=RGBColor(0x7D, 0xD3, 0xFC))
        add_text(s8, kx + 1.30, 1.27, 1.65, 0.50, lab, size=9.8, color=WHITE)

    # Izquierda: 4 argumentos concretos (IE15 100%)
    args = [
        ("Argumento 1 · Magnitud económica verificada",
         "23 de 100 órdenes canceladas destruyen $2.672.017; el 83,7 % de esa pérdida se concentra en las 3 zonas sobre el promedio global de 23,0 %."),
        ("Argumento 2 · Priorización Pareto (Centro + Norte)",
         "Solo Centro (47,1 % · $1.111.187) y Norte (36,4 % · $810.247) concentran 16 de 23 cancelaciones (70 %) y el 72 % del dinero perdido."),
        ("Argumento 3 · Refutación de hipótesis de rutas largas",
         "Por tramo de distancia la cancelación no sube (28,6 % corta · 17,6 % media · 31,0 % larga · 15,2 % muy larga): la variable crítica es la zona, no los km."),
        ("Argumento 4 · Rigor técnico DAX con ALL() y filtrado en vivo",
         "Al filtrar Centro, el KPI usa ALL() en el denominador y marca 41,6 % ($1.111.187 ÷ $2.672.017), mostrando cuánto del problema global representa esa sola zona."),
    ]
    for i, (at, ad) in enumerate(args):
        ay = 2.04 + i * 1.23
        add_rect(s8, 0.55, ay, 6.20, 1.10, fill=SKY_LIGHT if i == 3 else BG_LIGHT, line=SKY, line_pt=1.2)
        add_text(s8, 0.72, ay + 0.08, 5.88, 0.28, at, size=11.5, bold=True, color=SKY)
        add_text(s8, 0.72, ay + 0.38, 5.88, 0.65, ad, size=10.5, color=DARK)

    # Derecha: Captura con filtro Centro aplicado
    add_rect(s8, 6.95, 2.04, 5.83, 4.80, fill=WHITE, line=SKY, line_pt=1.5)
    add_text(s8, 7.10, 2.12, 5.55, 0.30, "Interactividad verificada: filtro 'Centro' activo", size=12, bold=True, color=NAVY)
    add_picture_fit(s8, FIG_EP3 / "fig_pbi_filtro_centro.png", 7.05, 2.48, 5.63, 3.65)
    add_rect(s8, 7.10, 6.18, 5.53, 0.54, fill=SKY_LIGHT, line=None)
    add_text(
        s8,
        7.20,
        6.24,
        5.33,
        0.44,
        "Centro filtrado → 47,1 % cancelación · $1.111.187 perdidos · 41,6 % del total global perdido (gracias a ALL()).",
        size=10,
        bold=True,
        color=NAVY,
    )

    set_notes(
        s8,
        "[4:45 – 5:35 · Defensa del KPI — IE15 (10 %)]\n"
        "El KPI principal que defiendo es '% Ingreso Perdido en Zonas Críticas' (83,7 %) junto al % de cancelación (23,0 %), con 4 argumentos con evidencia:\n"
        "Primero, cuantifica el golpe económico real: $2.672.017 perdidos en 23 cancelaciones.\n"
        "Segundo, permite aplicar Pareto: Centro (47,1 % y $1,11 millones) más Norte (36,4 % y $810 mil) concentran 16 de 23 cancelaciones y el 72 % de la pérdida.\n"
        "Tercero, refuta la intuición de 'rutas largas cancelan más': los tramos marcan 28,6, 17,6, 31,0 y 15,2 %, sin tendencia creciente.\n"
        "Cuarto, el rigor del cálculo DAX: al hacer clic en Centro (como se ve a la derecha o en vivo), el denominador usa ALL() y muestra 41,6 %, "
        "o sea que intervenir solo Centro ataca más del 40 % de la pérdida total de la empresa.",
    )

    # ==================== SLIDE 9: DECISIONES, LIMITACIONES Y CIERRE ====================
    s9 = prs.slides.add_slide(blank)
    add_header(s9, "8 · Valor de Negocio, Limitaciones y Cierre", "Decisiones concretas para QuickTrack y rigor técnico", 9, ie_badge="IE16 · IE17")

    # Izquierda: Decisiones
    add_rect(s9, 0.55, 1.25, 6.05, 4.55, fill=TEAL_LIGHT, line=TEAL, line_pt=1.5)
    add_text(s9, 0.75, 1.38, 5.65, 0.35, "Decisiones que respalda nuestra solución", size=15, bold=True, color=TEAL)
    add_bullets(
        s9,
        0.75,
        1.85,
        5.65,
        3.8,
        [
            "**1 · Intervenir primero Centro y Norte:** concentran 70 % de las cancelaciones y 72 % del ingreso perdido.",
            "**2 · No rediseñar por distancia:** los kilómetros no discriminan cancelación; el foco operativo es zonal.",
            "**3 · Visión integral del equipo:** complementar con las **49 órdenes prioritarias** (Nicolás) y priorizar expansión en **Persona, Oriente y Poniente** mientras se investiga el pico 2023 en Empresa (Génesis).",
            "**4 · Mejorar captura en origen:** incorporar **motivo de cancelación**, distancias validadas y fechas reales de seguimiento, manteniendo la integridad vía API REST y actualización diaria automatizada.",
        ],
        size=12,
        space_after=10,
    )

    # Derecha: Limitaciones declaradas
    add_rect(s9, 6.82, 1.25, 5.96, 4.55, fill=RED_LIGHT, line=RED_DARK, line_pt=1.5)
    add_text(s9, 7.02, 1.38, 5.56, 0.35, "Limitaciones declaradas con transparencia", size=15, bold=True, color=RED_DARK)
    add_bullets(
        s9,
        7.02,
        1.85,
        5.56,
        3.8,
        [
            "**Muestra pequeña (100 órdenes):** las celdas zona × tramo tienen entre 1 y 10 órdenes; son una señal para priorizar, no una conclusión estadística definitiva.",
            "**Retraso no medible:** la brecha constante de 2 días entre eventos impide medir cumplimiento de plazos reales con el anexo actual.",
            "**Zona Sur marginal:** supera el 23,0 % global por solo 0,08 puntos (23,08 %).",
            "**Inconsistencias de origen:** 81/100 estados de orden no coincidían con el último historial (se tomó `ordenes.estado` como fuente de verdad en el análisis y se corrigió con script en EP2).",
        ],
        size=12,
        space_after=10,
    )

    # Banner final
    add_rect(s9, 0.55, 6.02, 12.23, 0.90, fill=NAVY, line=None)
    add_text(s9, 0.80, 6.14, 7.5, 0.36, "Muchas gracias · Quedo atento a sus preguntas técnicas", size=18, bold=True, color=WHITE)
    add_text(s9, 0.80, 6.52, 11.7, 0.30, "Repositorio completo (EP2 + EP3 + EFT): https://github.com/Unknumb/quicktrack-nosql-ev2", size=11.5, color=RGBColor(0x7D, 0xD3, 0xFC))

    set_notes(
        s9,
        "[5:35 – 6:00 · Cierre y preparación IE17]\n"
        "En conclusión, recomendamos auditar primero la operación de Centro y Norte, registrar el motivo de cancelación que hoy no existe en los datos "
        "y mantener el flujo automatizado diario. Declaramos con transparencia que 100 órdenes son una señal para priorizar y que el retraso no es medible por la brecha fija de 2 días.\n"
        "Muchas gracias profesor, quedo atento a sus dos preguntas técnicas.\n\n"
        "RECORDATORIO RÁPIDO PARA PREGUNTAS (IE17):\n"
        "- ESR/explain(): 20.000 → 43 docs (-99,8 %), 61 ms → 1 ms, proyección -75 % KB.\n"
        "- Transacciones: with_transaction en orden+seguimiento y delete en cascada + control optimista (HTTP 409).\n"
        "- Centavos: locale es-CL leía '.' como miles ($236 M vs $2,67 M).\n"
        "- ALL(): mantiene el total global en el denominador (Centro = 41,6 % de $2,67 M).",
    )

    OUT_PPTX.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_PPTX))
    print(f"OK generado: {OUT_PPTX} ({OUT_PPTX.stat().st_size / 1e6:.2f} MB)")


if __name__ == "__main__":
    build()
