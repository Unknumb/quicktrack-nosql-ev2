"""
Generador del Informe Técnico Final (EFT) · BDY0101 · QuickTrack (Forma B).
Produce: Informe_Final_EFT_QuickTrack.docx (tamaño Carta, tabla de contenido,
numeración de páginas, 7 apartados obligatorios mapeados a IE1–IE14, capturas reales
de EP2, EP3 y diagrama unificado, + bloques de autoría propia según política IA Duoc UC).

Uso:
  python3 generar_informe_eft.py
"""
from pathlib import Path
import docx
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor

EFT_DIR = Path(__file__).resolve().parents[1]
_parent = EFT_DIR.parent
REPO_ROOT = _parent if (_parent / "capturas").exists() else (_parent / "ev2" / "quicktrack-nosql")
CAP_EP2 = REPO_ROOT / "capturas"
FIG_EP3 = REPO_ROOT / "ev3" / "informe" / "figuras"
FIG_OP = EFT_DIR / "operacional" / "figuras"
FIG_EST = EFT_DIR / "estrategico" / "figuras"
FIG_EFT = EFT_DIR / "figuras"
OUT_DOCX = EFT_DIR / "informe" / "Informe_Final_EFT_QuickTrack.docx"

NAVY = RGBColor(0x1E, 0x3A, 0x5F)
BLUE = RGBColor(0x1D, 0x4E, 0xD8)
GREY = RGBColor(0x52, 0x52, 0x5B)
DARK = RGBColor(0x18, 0x18, 0x1B)
AMBER_TXT = RGBColor(0x78, 0x35, 0x0F)


def set_cell_shading(cell, fill_hex: str):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)


def set_cell_margins(cell, top=80, bottom=80, left=110, right=110):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_table_borders(table, color="CBD5E1", sz="4"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f"</w:tblBorders>"
    )
    tblPr.append(borders)


def add_page_number(run):
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w"))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls("w"))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w"))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w"))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


def add_toc_field(doc: Document):
    p = doc.add_paragraph()
    run = p.add_run()
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w"))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> TOC \o "1-2" \h \z \u </w:instrText>' % nsdecls("w"))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w"))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w"))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)
    # Habilitar actualización automática de campos al abrir en Word
    settings = doc.settings.element
    settings.append(parse_xml(f'<w:updateFields {nsdecls("w")} w:val="true"/>'))


def add_p(doc: Document, text: str, bold=False, italic=False, size=10.5, color=DARK, space_after=6, align=None):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    # Soporte simple para **negrita**
    parts = text.split("**")
    for i, part in enumerate(parts):
        if not part:
            continue
        r = p.add_run(part)
        r.font.name = "Arial"
        r.font.size = Pt(size)
        r.font.bold = bold or (i % 2 == 1)
        r.font.italic = italic
        r.font.color.rgb = color
    return p


def add_bullet(doc: Document, text: str, size=10.0):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    parts = text.split("**")
    for i, part in enumerate(parts):
        if not part:
            continue
        r = p.add_run(part)
        r.font.name = "Arial"
        r.font.size = Pt(size)
        r.font.bold = (i % 2 == 1)
        r.font.color.rgb = DARK
    return p


def add_h1(doc: Document, text: str, page_break=False):
    if page_break:
        doc.add_page_break()
    p = doc.add_heading(text, level=1)
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(6)
    for r in p.runs:
        r.font.name = "Arial"
        r.font.size = Pt(15)
        r.font.bold = True
        r.font.color.rgb = NAVY
    return p


def add_h2(doc: Document, text: str):
    p = doc.add_heading(text, level=2)
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    for r in p.runs:
        r.font.name = "Arial"
        r.font.size = Pt(12)
        r.font.bold = True
        r.font.color.rgb = BLUE
    return p


def add_code(doc: Document, lines: list[str]):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_shading(cell, "F4F4F5")
    set_cell_margins(cell, top=80, bottom=80, left=140, right=140)
    set_table_borders(tbl, color="D4D4D8", sz="4")
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.05
    r = p.add_run("\n".join(lines))
    r.font.name = "Courier New"
    r.font.size = Pt(8.5)
    r.font.color.rgb = DARK
    doc.add_paragraph().paragraph_format.space_after = Pt(4)


def add_callout(doc: Document, title: str, body: str, fill="FEF3C7", border="D97706"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_shading(cell, fill)
    set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
    set_table_borders(tbl, color=border, sz="8")
    p1 = cell.paragraphs[0]
    p1.paragraph_format.space_after = Pt(4)
    r1 = p1.add_run(title)
    r1.font.name = "Arial"
    r1.font.size = Pt(10)
    r1.font.bold = True
    r1.font.color.rgb = AMBER_TXT
    p2 = cell.add_paragraph()
    p2.paragraph_format.space_after = Pt(0)
    p2.paragraph_format.line_spacing = 1.15
    parts = body.split("**")
    for i, part in enumerate(parts):
        if not part:
            continue
        r2 = p2.add_run(part)
        r2.font.name = "Arial"
        r2.font.size = Pt(9.5)
        r2.font.bold = (i % 2 == 1)
        r2.font.color.rgb = AMBER_TXT
    doc.add_paragraph().paragraph_format.space_after = Pt(4)


def add_table(doc: Document, headers: list[str], rows: list[list[str]], col_widths: list[float], font_size=8.8, center_cols=None, status_col=None):
    center_cols = set(center_cols or [])
    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl, color="CBD5E1", sz="4")

    # Header
    hdr_cells = tbl.rows[0].cells
    trPr = tbl.rows[0]._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
    trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
    for j, h in enumerate(headers):
        c = hdr_cells[j]
        c.width = Inches(col_widths[j])
        set_cell_shading(c, "1E3A5F")
        set_cell_margins(c, top=70, bottom=70, left=85, right=85)
        c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if j in center_cols else WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.font.name = "Arial"
        r.font.size = Pt(font_size)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    # Body
    status_fills = {
        "Conservar": "DCFCE7",
        "Conservar (cautela)": "DCFCE7",
        "Evaluar": "FEF9C3",
        "Descartar": "FEE2E2",
    }
    for i, row in enumerate(rows):
        tr = tbl.rows[i + 1]
        tr._tr.get_or_add_trPr().append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        for j, val in enumerate(row):
            c = tr.cells[j]
            c.width = Inches(col_widths[j])
            set_cell_margins(c, top=55, bottom=55, left=85, right=85)
            c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            if status_col is not None and j == status_col and val in status_fills:
                set_cell_shading(c, status_fills[val])
            elif i % 2 == 1:
                set_cell_shading(c, "F8FAFC")
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if j in center_cols else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.1
            parts = str(val).split("**")
            for k, part in enumerate(parts):
                if not part:
                    continue
                r = p.add_run(part)
                r.font.name = "Arial"
                r.font.size = Pt(font_size)
                r.font.bold = (k % 2 == 1)
                r.font.color.rgb = DARK
    doc.add_paragraph().paragraph_format.space_after = Pt(4)


def add_figure(doc: Document, img_path: Path, caption: str, width_in=6.2):
    if not img_path.exists():
        add_callout(doc, f"IMAGEN FALTANTE: {img_path.name}", f"Verificar ruta: {img_path}")
        return
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(4)
    p_img.paragraph_format.space_after = Pt(3)
    p_img.paragraph_format.keep_with_next = True
    p_img.add_run().add_picture(str(img_path), width=Inches(width_in))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_after = Pt(8)
    r = p_cap.add_run(caption)
    r.font.name = "Arial"
    r.font.size = Pt(8.8)
    r.font.italic = True
    r.font.color.rgb = GREY


def build():
    doc = Document()

    # Configurar página Carta (8.5 x 11 in) y márgenes de 1"
    for sec in doc.sections:
        sec.page_width = Inches(8.5)
        sec.page_height = Inches(11.0)
        sec.top_margin = Inches(0.95)
        sec.bottom_margin = Inches(0.9)
        sec.left_margin = Inches(1.0)
        sec.right_margin = Inches(1.0)
        sec.different_first_page_header_footer = True

        # Pie de página con número de página (desde página 2)
        footer = sec.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r1 = fp.add_run("BDY0101 · Evaluación Final Transversal · Caso QuickTrack (Forma B) · Página ")
        r1.font.name = "Arial"
        r1.font.size = Pt(8.5)
        r1.font.color.rgb = GREY
        r2 = fp.add_run()
        r2.font.name = "Arial"
        r2.font.size = Pt(8.5)
        r2.font.color.rgb = GREY
        add_page_number(r2)

    # ==================== PORTADA ====================
    add_p(doc, "Duoc UC · Escuela de Informática y Telecomunicaciones", size=11, color=GREY, space_after=48)
    add_p(doc, "Evaluación Final Transversal (EFT)", bold=True, size=26, color=NAVY, space_after=8)
    add_p(doc, "Informe Técnico Final — Solución Integral de Datos NoSQL y BI", bold=True, size=15, color=BLUE, space_after=6)
    add_p(doc, "Caso de Negocio: QuickTrack (Forma B)", size=13, color=GREY, space_after=36)

    add_table(
        doc,
        ["Campo", "Información del Proyecto"],
        [
            ["**Asignatura**", "BDY0101 · Bases de Datos No Relacionales"],
            ["**Sección**", "BDY0101-001D"],
            ["**Docente**", "German Barrientos"],
            [
                "**Integrantes y Enfoque**",
                "Álvaro Uribe — Pregunta Táctica (cancelaciones e ingreso perdido por zona/tramo)\n"
                "Nicolás Mansilla — Pregunta Operacional (priorización de revisión de órdenes)\n"
                "Génesis Montero — Pregunta Estratégica (demanda, ingresos y cancelación: Empresa vs. Persona)",
            ],
            ["**Repositorio GitHub**", "https://github.com/Unknumb/quicktrack-nosql-ev2"],
            ["**Fecha de entrega**", "16 de diciembre de 2026"],
        ],
        [2.0, 4.5],
        font_size=10,
    )

    # ==================== TABLA DE CONTENIDO ====================
    doc.add_page_break()
    add_p(doc, "Tabla de Contenido", bold=True, size=16, color=NAVY, space_after=10)
    add_toc_field(doc)
    add_p(
        doc,
        "Estructura del documento (actualizar números de página al abrir en Microsoft Word):",
        italic=True,
        size=9,
        color=GREY,
        space_after=4,
    )
    toc_preview = [
        "1. Objetivos del proyecto (IE1, IE2)",
        "2. Descripción de la necesidad cubierta con el proyecto (IE1, IE2, IE3, IE4)",
        "3. Descripción del proceso completo: configuración, consultas, CRUD, API y ETL (IE3–IE12)",
        "4. Transformación de datos: selección RICE, limpieza y cálculos DAX (IE8–IE11)",
        "5. Diseño del dashboard en Power BI y automatización de reportes (IE9, IE12–IE14)",
        "6. Diagrama de arquitectura del flujo de datos (IE3, IE6, IE7, IE9–IE11)",
        "7. Análisis y reflexión (IE2, IE13, IE14)",
        "Anexo A. Declaración y citación del uso de Inteligencia Artificial",
        "Anexo B. Repositorio y guía de reproducción",
    ]
    for item in toc_preview:
        add_p(doc, item, size=9.5, color=GREY, space_after=2)

    # ==================== APARTADO 1 ====================
    add_h1(doc, "1. Objetivos del proyecto (IE1, IE2)", page_break=True)

    add_h2(doc, "1.1 Contexto organizacional")
    add_p(
        doc,
        "**QuickTrack** es una empresa de logística enfocada en entregas express a nivel nacional. Su plataforma digital registra "
        "cinco entidades operativas en formato documental JSON (500 documentos en la muestra del anexo Forma B): **clientes**, "
        "**rutas**, **ordenes_entrega**, **seguimiento** (con historial anidado de eventos) y **valoraciones**.",
    )
    add_p(
        doc,
        "La gerencia requiere transformar estos datos no relacionales en información accionable para **optimizar rutas de entrega**, "
        "**detectar zonas críticas**, **priorizar la atención de órdenes con problemas** y **medir la satisfacción y fidelización** "
        "de los clientes a lo largo del tiempo.",
    )

    add_h2(doc, "1.2 Objetivo general")
    add_p(
        doc,
        "Diseñar, implementar e integrar una solución completa de bases de datos NoSQL en la nube para QuickTrack —abarcando "
        "almacenamiento documental, operaciones CRUD, exposición mediante API REST, extracción y transformación ETL/ELT y "
        "visualización automatizada en Power BI— que respalde la toma de decisiones operacionales, tácticas y estratégicas.",
    )

    add_h2(doc, "1.3 Objetivos específicos")
    for b in [
        "**Fundamentar la adopción de NoSQL (IE1, IE2):** distinguir ventajas, limitaciones y cargas de trabajo empresariales donde el modelo no relacional supera al relacional.",
        "**Configurar y operar la capa NoSQL transaccional (IE3, IE4, IE5, IE6):** desplegar colecciones con validación `$jsonSchema`, índices compuestos, consultas optimizadas, flujo CRUD con transacciones y una API REST trazable.",
        "**Extraer y transformar datos no relacionales (IE7, IE8, IE10):** ejecutar consultas sobre estructuras anidadas en Cosmos DB mediante Azure Data Factory y depurar atributos aplicando la matriz RICE, Python y Power Query.",
        "**Visualizar y automatizar indicadores clave (IE9, IE11, IE12, IE13, IE14):** modelar KPIs en Power BI con DAX, construir tableros interactivos por nivel de decisión e implementar actualización automatizada.",
    ]:
        add_bullet(doc, b)

    add_h2(doc, "1.4 Alineación del equipo: tres niveles de decisión")
    add_table(
        doc,
        ["Nivel", "Pregunta de negocio", "Responsable", "Decisión que respalda"],
        [
            [
                "**Táctico**",
                "¿Qué zonas de reparto y tramos de distancia concentran la mayor tasa de cancelación y el mayor ingreso perdido, y la distancia explica esas cancelaciones?",
                "Álvaro Uribe",
                "Priorizar en qué zonas y rutas intervenir primero durante el trimestre.",
            ],
            [
                "**Operacional**",
                "¿Qué órdenes requieren revisión inmediata según puntaje y comentario de la valoración, y en qué zona y estado se encuentran?",
                "Nicolás Mansilla",
                "Focalizar la revisión diaria de casos críticos por atención al cliente.",
            ],
            [
                "**Estratégico**",
                "¿Cuál es la evolución anual de la demanda (órdenes), los ingresos facturados y la tasa de cancelación según tipo de cliente (Empresa vs. Persona) y zona geográfica?",
                "Génesis Montero",
                "Definir en qué segmento de clientes y zona invertir para crecer de forma sostenible (1–3 años).",
            ],
        ],
        [1.0, 2.5, 1.1, 1.9],
        font_size=8.6,
    )

    # ==================== APARTADO 2 ====================
    add_h1(doc, "2. Descripción de la necesidad cubierta con el proyecto (IE1, IE2, IE3, IE4)", page_break=True)

    add_h2(doc, "2.1 Necesidades de negocio cubiertas por la solución")
    add_p(
        doc,
        "Almacenar los eventos logísticos de QuickTrack no resuelve por sí solo las pérdidas por cancelación ni los reclamos de "
        "los clientes. La solución cubre simultáneamente la **necesidad operativa** (registrar, consultar y actualizar envíos con "
        "integridad vía API REST sin inconsistencias entre órdenes y seguimiento) y la **necesidad analítica** (medir con evidencia "
        "cuánto dinero se pierde, dónde se concentran las fallas y qué canales fidelizan mejor):",
    )
    add_table(
        doc,
        ["Mirada", "Hallazgo clave medido (100 órdenes)", "Necesidad cubierta"],
        [
            [
                "**Táctica (Álvaro)**",
                "23,0 % de cancelación y **$2.672.017** de ingreso perdido. **Centro (47,1 %)** y **Norte (36,4 %)** concentran 16 de 23 cancelaciones (70 %) y 72 % de la pérdida. La distancia no muestra patrón creciente.",
                "Evita invertir erróneamente solo en rutas largas y concentra la auditoría logística en Centro y Norte.",
            ],
            [
                "**Operacional (Nicolás)**",
                "**49 de 100 órdenes (49 %)** cumplen criterio de revisión prioritaria (puntaje ≤ 2 o comentario con retraso/mal estado). Puntaje global 3,07/5 (2,12/5 en prioritarias). Oriente (11) y Poniente (11) lideran volumen de casos.",
                "Entrega una lista priorizada y filtrable por zona/estado para gestión inmediata de posventa.",
            ],
            [
                "**Estratégica (Génesis)**",
                "Sobre 100 órdenes (2022–2024, 64 clientes únicos): **Persona** genera mayor volumen e ingreso efectivo (**58 órdenes, $5.307.398**, cancelación **19,0 %**) frente a **Empresa** (**42 órdenes, $2.960.197**, cancelación **28,6 %**, con pico de **41,2 % en 2023**). **Oriente (7,7 %)** y **Poniente (9,1 %)** son las zonas más estables para crecer.",
                "Orienta la expansión comercial hacia el segmento Persona y zonas Oriente/Poniente, y frena inversión en Empresa hasta investigar 2023.",
            ],
        ],
        [1.15, 3.1, 2.25],
        font_size=8.6,
    )

    add_h2(doc, "2.2 Ventajas y limitaciones de NoSQL frente a bases de datos relacionales (IE1)")
    add_p(
        doc,
        "La siguiente matriz resume **cuatro ventajas** y **cuatro limitaciones** técnicas de las bases de datos NoSQL frente a "
        "motores relacionales (RDBMS), vinculadas a aplicaciones empresariales concretas:",
    )
    add_table(
        doc,
        ["#", "Ventajas de NoSQL (con aplicación empresarial)", "Limitaciones de NoSQL (con aplicación empresarial)"],
        [
            [
                "**1**",
                "**Esquema flexible y documentos anidados:** permite evolucionar atributos sin migraciones rígidas (`ALTER TABLE`). *Aplicación:* plataformas de e-commerce con catálogos heterogéneos (Mercado Libre / Amazon) o seguimiento logístico con historiales variables como QuickTrack.",
                "**Ausencia de integridad referencial nativa (FK):** no existen claves foráneas automáticas entre colecciones. *Aplicación:* sistemas ERP o contabilidad bancaria donde borrar un cliente con facturas activas debe bloquearse en el motor (en QuickTrack se resolvió validando en `servicio.py` y `$jsonSchema`).",
            ],
            [
                "**2**",
                "**Escalabilidad horizontal nativa (*sharding*):** distribuye datos y lecturas/escrituras entre múltiples nodos de bajo costo. *Aplicación:* redes sociales y mensajería masiva (WhatsApp, Instagram) o telemetría IoT con millones de eventos/segundo.",
                "**Menor soporte para JOINs complejos ad-hoc:** cruzar muchas colecciones (`$lookup`) degrada el rendimiento respecto a SQL optimizado. *Aplicación:* sistemas de reporting financiero altamente normalizados; en QuickTrack se mitigó desnormalizando `zona` en la orden y aplanando hacia Power BI.",
            ],
            [
                "**3**",
                "**Alto rendimiento en lecturas/escrituras sobre agregados autocontenidos:** una sola lectura recupera la orden y todo su historial anidado sin unir tablas. *Aplicación:* sistemas de tracking de paquetes en tiempo real y gestión de sesiones web de baja latencia.",
                "**Consistencia eventual por defecto en varios motores:** algunos motores priorizan disponibilidad y partición (CAP/BASE) sobre consistencia inmediata. *Aplicación:* reservas de inventario crítico o transferencias bancarias (en QuickTrack se exigió `writeConcern: majority` y transacciones multi-documento).",
            ],
            [
                "**4**",
                "**Modelos especializados por tipo de dato (persistencia políglota):** permite elegir documental, clave-valor, grafos o columnar según el patrón de acceso. *Aplicación:* plataformas digitales que combinan MongoDB (contenido), Redis (caché) y Neo4j (recomendaciones).",
                "**Curva de modelado dirigido por consultas y menor estandarización:** no existe un lenguaje universal equivalente a ANSI SQL (cada motor usa MQL, CQL, Cypher o Gremlin) y el diseño depende de anticipar las consultas. *Aplicación:* migraciones empresariales entre proveedores cloud.",
            ],
        ],
        [0.35, 3.08, 3.07],
        font_size=8.4,
        center_cols=[0],
    )

    add_h2(doc, "2.3 Clasificación de cargas de trabajo empresariales donde NoSQL es más eficiente (IE2)")
    add_p(
        doc,
        "A partir de las arquitecturas analizadas en la asignatura, se clasifican **cuatro situaciones de carga de trabajo** "
        "donde una base de datos NoSQL supera a un motor relacional tradicional, respaldadas con ejemplos reales:",
    )
    add_table(
        doc,
        ["#", "Carga de trabajo empresarial", "Modelo NoSQL óptimo", "Por qué supera a relacional y ejemplo real"],
        [
            [
                "**1**",
                "**Registros semiestructurados con historiales anidados y evolución frecuente**",
                "Documental (MongoDB / Cosmos DB)",
                "Evita múltiples tablas hijas y JOINs al leer el documento completo en una operación. *Ejemplos reales:* catálogos y pedidos de **eBay / Adobe**, y el tracking de órdenes con `historial[]` en **QuickTrack**.",
            ],
            [
                "**2**",
                "**Acceso de ultra baja latencia (< 1 ms) por clave primaria para sesiones y cachés**",
                "Clave-Valor (Redis / DynamoDB)",
                "Operaciones `GET`/`SET` en memoria con complejidad $O(1)$ y expiración nativa (TTL), evitando bloqueos de tablas SQL bajo millones de usuarios concurrentes. *Ejemplos reales:* carritos de compra de **Amazon** y sesiones de **Twitter/X**.",
            ],
            [
                "**3**",
                "**Ingesta masiva secuencial de eventos y series temporales con escritura intensiva**",
                "Columnar / Wide-Column (Cassandra / Bigtable)",
                "Usa estructuras LSM-Tree optimizadas para escritura secuencial y escalado lineal sin punto único de fallo. *Ejemplos reales:* historial de reproducción de **Netflix**, métricas de **Discord** y telemetría de **Uber**.",
            ],
            [
                "**4**",
                "**Consultas recursivas de múltiples saltos sobre redes y relaciones complejas**",
                "Grafos (Neo4j / Amazon Neptune)",
                "Recorre aristas con adyacencia libre de índices en tiempo proporcional al subgrafo local, evitando JOINs auto-referenciados explosivos en SQL. *Ejemplos reales:* detección de fraude financiero en **PayPal** y grafo social de **LinkedIn**.",
            ],
        ],
        [0.35, 1.65, 1.3, 3.2],
        font_size=8.4,
        center_cols=[0],
    )
    add_p(
        doc,
        "**Justificación de la elección del modelo documental para QuickTrack:** al contrastar las necesidades operativas y "
        "analíticas del caso con los cuatro modelos NoSQL, el **modelo documental** (implementado en MongoDB Atlas y Azure Cosmos DB "
        "for NoSQL) resultó el ajuste técnico más preciso. Cada orden de entrega y su seguimiento contienen estructuras JSON con "
        "arreglos anidados de longitud variable (`seguimiento.historial[]`), y el negocio exige filtros combinados por zona, estado "
        "y monto, además de agregaciones (`$group`, `$lookup`, `JOIN … IN`) para calcular KPIs. Un motor **clave-valor** habría "
        "obligado a resolver cada agregación en la capa de aplicación; un motor de **grafos** solo se justificaría si el problema "
        "fuese calcular caminos más cortos o redes complejas de relaciones, lo que el caso no solicita; y un motor **columnar** "
        "estaría sobredimensionado para 500 documentos transaccionales que además requieren actualización de estados y consistencia "
        "fuerte mediante transacciones.",
    )

    # ==================== APARTADO 3 ====================
    add_h1(doc, "3. Descripción del proceso completo (IE3–IE12)", page_break=True)
    add_p(
        doc,
        "La solución integra dos capas complementarias sobre el mismo conjunto de datos de QuickTrack (Forma B, 500 documentos): "
        "una **capa operativa/transaccional** implementada en MongoDB Atlas con API REST (EP2) y una **capa analítica cloud** "
        "desplegada en Azure Cosmos DB, Azure Data Factory, Python/Power Query y Power BI (EP3 + EFT).",
    )

    add_h2(doc, "3.1 Configuración de las bases de datos NoSQL (IE3)")
    add_table(
        doc,
        ["Parámetro", "MongoDB Atlas (Capa Operativa — EP2)", "Azure Cosmos DB for NoSQL (Capa Analítica — EP3/EFT)"],
        [
            ["Servicio / Tier", "MongoDB Atlas M0 (MongoDB 8.0), AWS São Paulo (`sa-east-1`), Replica Set 3 nodos", "Azure Cosmos DB for NoSQL, modo Serverless, región Brazil South"],
            ["Base y colecciones", "Base `QuickTrack`: `clientes`, `rutas`, `ordenes_entrega`, `seguimiento`, `valoraciones`, `contadores`", "Bases `quicktrack` / `quicktrack_shared`: 5 contenedores (100 documentos cada uno)"],
            ["Seguridad y acceso", "Usuario `quicktrack_app` (SCRAM), Network Access por IP, secretos en `.env` fuera de Git", "Claves primarias vía variables de entorno (`COSMOS_ENDPOINT`, `COSMOS_KEY`), Linked Service en ADF"],
            ["Integridad y partición", "`$jsonSchema` estricto (`validationAction: error`), `writeConcern: majority`, 7 índices (ESR y únicos); shard key propuesta `{cliente_id: 'hashed'}`", "Carga idempotente con `cargar_cosmos.py` (`upsert`, copia `_id → id`); claves de partición `/pais`, `/zona`, `/ruta_id`, `/orden_id`"],
        ],
        [1.4, 2.55, 2.55],
        font_size=8.4,
    )
    add_figure(doc, CAP_EP2 / "01_atlas_cluster.png", "Figura 1. Clúster Cluster0 operativo en MongoDB Atlas (M0, Replica Set de 3 nodos, AWS sa-east-1).", 5.8)
    add_figure(doc, CAP_EP2 / "04_compass_indices.png", "Figura 2. MongoDB Compass: índices creados en ordenes_entrega, incluido el índice compuesto ix_zona_estado_total (regla ESR).", 5.8)
    add_figure(doc, CAP_EP2 / "05_compass_validation.png", "Figura 3. MongoDB Compass: validación de esquema $jsonSchema estricta en valoraciones (Action: Error, Level: Strict).", 5.8)

    add_h2(doc, "3.2 Consultas de negocio, optimización y extracción compleja (IE4, IE7)")
    add_p(
        doc,
        "En MongoDB Atlas (`02_consultas.py`) se desarrollaron **8 consultas de negocio (C1–C8)** que cubren filtros compuestos, "
        "proyecciones, operadores `$or`/`$in`/rangos de fecha y agregaciones multi-colección (`$lookup`, `$filter`, `$dateDiff`, `$group`). "
        "Su eficiencia se evaluó con `explain('executionStats')` en `04_rendimiento.py` sobre una prueba de volumen de **20.000 órdenes**:",
    )
    add_table(
        doc,
        ["Escenario (20.000 docs)", "Plan de ejecución", "Docs examinados", "Devueltos", "ms servidor", "KB transferidos"],
        [
            ["Sin índice (`$natural`)", "COLLSCAN + SORT", "20.000", "43", "61 ms", "1,52 KB"],
            ["Con índice compuesto ESR", "IXSCAN", "43 (-99,8 %)", "43", "1 ms", "1,52 KB"],
            ["Índice sin proyección", "IXSCAN", "43", "43", "0 ms", "6,15 KB (+305 %)"],
        ],
        [1.7, 1.35, 1.1, 0.75, 0.8, 0.8],
        font_size=8.4,
        center_cols=[2, 3, 4, 5],
    )
    add_figure(doc, CAP_EP2 / "11_terminal_rendimiento.png", "Figura 4. Evaluación de rendimiento (04_rendimiento.py): comparación COLLSCAN vs. IXSCAN y reducción de payload con proyección.", 5.8)

    add_p(
        doc,
        "En la capa analítica, **Azure Data Factory** ejecuta consultas SQL directamente en el motor de Cosmos DB (*Use query = Query*) "
        "para proyectar solo los campos requeridos y **aplanar estructuras anidadas** (`JOIN h IN s.historial` convierte los 100 "
        "documentos de `seguimiento` en **302 filas de eventos**):",
    )
    add_code(
        doc,
        [
            "-- Copiar_Ordenes (100 filas) | Proyección de atributos clave",
            "SELECT c.id, c.cliente_id, c.ruta_id, c.fecha_envio, c.estado, c.medio_pago, c.total FROM c",
            "",
            "-- Copiar_Rutas (100 filas)",
            "SELECT c.id, c.zona, c.ciudad_origen, c.ciudad_destino, c.distancia_km FROM c",
            "",
            "-- Copiar_Seguimiento_Eventos (302 filas) | Aplanamiento de arreglo anidado",
            "SELECT s.orden_id, h.estado AS estado_evento, h.fecha AS fecha_evento FROM s JOIN h IN s.historial",
            "",
            "-- Copiar_Valoraciones (100 filas · Pipeline Operacional)",
            "SELECT c.id, c.orden_id, c.puntaje, c.comentario FROM c",
            "",
            "-- Copiar_Clientes (100 filas · Pipeline Estratégico)",
            "SELECT c.id, c._id, c.nombre, c.correo, c.pais, c.tipo_cliente, c.fecha_registro FROM c",
        ],
    )
    add_figure(doc, FIG_EP3 / "fig_adf_seguimiento.png", "Figura 5. Monitor de Azure Data Factory: actividad Copiar_Seguimiento_Eventos (302 filas leídas y escritas tras JOIN … IN).", 5.8)
    add_figure(doc, FIG_OP / "op_adf_valoraciones.png", "Figura 6. Monitor de Azure Data Factory (pipeline operacional): actividad Copiar_Valoraciones (100 filas leídas y escritas).", 5.8)
    add_figure(doc, FIG_EST / "est_adf_clientes.png", "Figura 7. Monitor de Azure Data Factory (pipeline estratégico): actividad Copiar_Clientes (100 filas leídas y escritas, 12 s, Brazil South).", 5.8)

    add_h2(doc, "3.3 Operaciones CRUD completas y control de integridad (IE5)")
    add_p(
        doc,
        "El script `03_crud.py` y el módulo `servicio.py` implementan el ciclo de vida completo de un envío sobre MongoDB Atlas: "
        "**Create** (cliente con correo único + orden y seguimiento en una misma transacción multi-documento), **Read** (`$lookup` "
        "multi-colección), **Update** (máquina de estados con control de concurrencia optimista y `update_many` sobre 37 valoraciones "
        "críticas) y **Delete** (borrado en cascada transaccional verificando conteos 100/100/100/100 sin pérdida de datos).",
    )
    add_p(
        doc,
        "Adicionalmente, la auditoría de integridad detectó y corrigió **72 de 100 seguimientos** cuyo `estado_actual` no coincidía "
        "con el último evento de `historial`, y **81 órdenes** desincronizadas respecto a su seguimiento (58 sincronizadas y 23 "
        "canceladas marcadas con `requiere_revision: true`).",
    )
    add_figure(doc, CAP_EP2 / "12_terminal_crud.png", "Figura 8. Ejecución completa del ciclo CRUD con transacciones multi-documento y validaciones (03_crud.py).", 5.8)

    add_h2(doc, "3.4 Integración con aplicaciones mediante API REST (IE6)")
    add_p(
        doc,
        "La base NoSQL se expone mediante una **API REST en Flask + PyMongo** (`app.py`, puerto 5050) que reutiliza las reglas de "
        "`servicio.py`, asegurando disponibilidad del **100 % de los datos** a través de 9 endpoints (`GET /health`, `GET /ordenes`, "
        "`GET /ordenes/{id}`, `POST /ordenes`, `PATCH /ordenes/{id}/estado`, `DELETE /ordenes/{id}`, `POST /clientes`, "
        "`POST /valoraciones`, `GET /kpis/zonas`). Cada petición incluye cabecera `X-Request-ID`, manejo semántico de códigos HTTP "
        "(200/201/400/404/409/500/503) y trazabilidad completa en `logs/quicktrack.log`. La colección Postman aprobó **20 de 20 pruebas**.",
    )
    add_figure(doc, CAP_EP2 / "16_postman_health.png", "Figura 9. Postman: verificación en vivo GET /health (200 OK) con ping a MongoDB Atlas y conteo de documentos.", 5.6)
    add_figure(doc, CAP_EP2 / "21_postman_runner_1.png", "Figura 10. Postman Collection Runner: 20 de 20 pruebas automáticas aprobadas (escritura, lectura inmediata y errores controlados).", 5.6)

    add_h2(doc, "3.5 Almacenamiento intermedio y carga hacia Power BI (IE10)")
    add_p(
        doc,
        "Los datos extraídos se depositan en almacenamiento intermedio cloud (**Azure Blob Storage**, contenedor `salida-etl`) y se "
        "procesan mediante tres flujos reproducibles: `transformar_tactico.py` (Álvaro), Power Query sobre JSON en formato *Array of "
        "objects* (Nicolás) y `transformar_estrategico.py` (`estrategico_clientes.csv`, Génesis). El **100 % de las 100 órdenes** "
        "llega validado y sin registros huérfanos al modelo semántico de Power BI.",
    )

    # ==================== APARTADO 4 ====================
    add_h1(doc, "4. Transformación de datos (IE8, IE9, IE10, IE11)", page_break=True)

    add_h2(doc, "4.1 Selección de atributos mediante matriz RICE")
    add_p(
        doc,
        "Antes de transformar se aplicó el marco **RICE** (`Puntaje = (R × I × C) ÷ E`; regla: **≥ 1 Conservar**, **0,5–1 Evaluar**, "
        "**< 0,5 Descartar**) respaldado por cifras medidas directamente sobre los 500 documentos del anexo Forma B:",
    )

    add_p(doc, "**A) Matriz RICE — Pregunta Táctica (Álvaro Uribe)**", size=9.5, space_after=3)
    add_table(
        doc,
        ["Atributo", "R", "I", "C", "E", "Puntaje", "Decisión", "Evidencia medida"],
        [
            ["`ordenes.total`", "1,0", "3", "1,0", "1", "3,00", "Conservar", "100/100 sin nulos; base del ingreso perdido."],
            ["`ruta.zona`", "1,0", "3", "0,8", "1", "2,40", "Conservar", "5 valores limpios; C=0,8 por geografía origen-destino."],
            ["`ordenes.estado`", "1,0", "3", "0,7", "1", "2,10", "Conservar", "4 estados sin nulos; coincide con último historial en 19/100."],
            ["`ordenes.ruta_id`", "1,0", "2", "1,0", "1", "2,00", "Conservar", "0 órdenes huérfanas; clave de cruce con rutas."],
            ["`ruta.distancia_km`", "1,0", "2", "0,4", "1", "0,80", "Evaluar", "Usada solo en tramos; mismo par ciudad varía entre 114 y 1.946 km."],
            ["`historial[].fecha`", "1,0", "3", "0,3", "3", "0,30", "Descartar", "Brecha fija de 2 días en 202/202 pares (6 días fijos): no discrimina retraso."],
            ["`historial[].estado`", "1,0", "2", "0,3", "2", "0,30", "Descartar", "8 órdenes 'Cancelado' contienen evento 'Entregado'."],
            ["`ciudad_origen/destino`", "1,0", "1", "0,4", "1", "0,40", "Descartar", "23 de 24 pares aparecen en más de una zona."],
        ],
        [1.35, 0.38, 0.35, 0.38, 0.35, 0.55, 0.82, 2.32],
        font_size=8.0,
        center_cols=[1, 2, 3, 4, 5, 6],
        status_col=6,
    )

    add_p(doc, "**B) Matriz RICE — Pregunta Operacional (Nicolás Mansilla)**", size=9.5, space_after=3)
    add_table(
        doc,
        ["Atributo", "R", "I", "C", "E", "Puntaje", "Decisión", "Evidencia medida"],
        [
            ["`valoraciones.orden_id`", "1,0", "3", "1,0", "1", "3,00", "Conservar", "100/100 válidas; clave para cruzar con órdenes."],
            ["`valoraciones.puntaje`", "1,0", "3", "1,0", "1", "3,00", "Conservar", "Enteros 1–5 sin nulos; define prioridad (≤ 2)."],
            ["`valoraciones.comentario`", "1,0", "3", "0,8", "2", "1,20", "Conservar", "Texto categórico; detecta 'retraso' y 'mal estado'."],
            ["`ordenes.estado` / `ruta_id`", "1,0", "2", "0,9", "1", "1,80", "Conservar", "Ubica estado operativo y enlaza con zona."],
            ["`rutas.zona`", "1,0", "3", "0,8", "1", "2,40", "Conservar", "Agrupa las 49 órdenes prioritarias por zona."],
            ["`clientes.correo/pais`", "1,0", "0,5", "0,4", "1", "0,20", "Descartar", "No define prioridad de revisión operativa."],
        ],
        [1.45, 0.38, 0.35, 0.38, 0.35, 0.55, 0.82, 2.22],
        font_size=8.0,
        center_cols=[1, 2, 3, 4, 5, 6],
        status_col=6,
    )

    add_p(doc, "**C) Matriz RICE — Pregunta Estratégica (Génesis Montero)**", size=9.5, space_after=3)
    add_table(
        doc,
        ["Atributo", "R", "I", "C", "E", "Puntaje", "Decisión", "Evidencia medida"],
        [
            ["`ordenes.total`", "1,0", "3", "1,0", "1", "3,00", "Conservar", "100/100 numérico sin nulos; base de ingreso efectivo y perdido."],
            ["`ordenes.fecha_envio` (año)", "1,0", "3", "1,0", "1", "3,00", "Conservar", "100/100 sin nulos; extrae año (2022–2024) para tendencia anual."],
            ["`ruta.zona` (vía `ruta_id`)", "1,0", "3", "0,8", "1", "2,40", "Conservar", "5 zonas limpias; dimensión geográfica de expansión comercial."],
            ["`ordenes.estado`", "1,0", "3", "0,7", "1", "2,10", "Conservar", "4 estados sin nulos; separa ingreso efectivo de ingreso perdido."],
            ["`ordenes.cliente_id`", "1,0", "2", "1,0", "1", "2,00", "Conservar", "0 huérfanas; clave de cruce con la colección `clientes`."],
            ["`clientes.tipo_cliente`", "1,0", "3", "0,5", "1", "1,50", "Conservar", "Derivado por regla determinista (43,75 % Empresa, 56,25 % Persona en 64 clientes únicos)."],
            ["`ordenes.medio_pago`", "1,0", "0,25", "1,0", "1", "0,25", "Descartar", "Dato limpio, pero no es dimensión estratégica de segmentación."],
            ["`seguimiento.historial`", "1,0", "1", "0,3", "3", "0,10", "Descartar", "Brecha fija de 2 días; no aporta tendencia estratégica anual."],
        ],
        [1.45, 0.38, 0.35, 0.38, 0.35, 0.55, 0.82, 2.22],
        font_size=8.0,
        center_cols=[1, 2, 3, 4, 5, 6],
        status_col=6,
    )

    add_h2(doc, "4.2 Documentación de transformaciones aplicadas (IE8)")
    add_p(
        doc,
        "El flujo aplica un enfoque **híbrido ELT + ETL**: proyección y aplanamiento de arreglos anidados en el motor NoSQL (Cosmos "
        "DB / MongoDB) y limpieza, normalización, uniones y campos derivados en Python y Power Query:",
    )
    add_table(
        doc,
        ["Categoría", "Transformación aplicada", "Herramienta", "Objetivo de negocio que habilita"],
        [
            ["Estructural", "Proyección de columnas y aplanamiento `JOIN h IN s.historial` (100 → 302 filas).", "ADF (Cosmos SQL)", "Reducir tráfico de red y perfilar brechas entre eventos."],
            ["Estructural", "Consolidación de colecciones en tablas planas (`tactico_ordenes`, `operacional_ordenes`, `estrategico_clientes`).", "Python / Power Query", "Eliminar ambigüedades de relaciones y acelerar medidas DAX."],
            ["Formato", "Normalización de `clientes._id` (`1 → 'cli_1'`) y conversión de fechas ISO y numéricos (`total`, `distancia_km`).", "Python (`01_setup`, ETL)", "Corregir 100 % de cruces fallidos entre órdenes y clientes y habilitar series temporales."],
            ["Formato (es-CL)", "Conversión de montos a **centavos enteros** (`total_centavos`, `ingreso_efectivo_centavos`, `ingreso_perdido_centavos`).", "Python", "Evita que Power BI con locale `es-CL` lea el punto decimal como separador de miles (corrigió $236 M erróneos a $2,67 M reales)."],
            ["Semántica", "Normalización de texto (`strip()`, `title()`), verificación de 0 duplicados, 0 nulos y 0 órdenes huérfanas.", "Python / Power Query", "Asegurar que cada zona, estado y segmento se agrupe sin fragmentación."],
            ["Semántica (derivados)", "`cancelada` (0/1), `ingreso_perdido`, `tramo_distancia` (4 tramos), `prioridad_operacional` (puntaje ≤ 2 o reclamo), `tipo_cliente` (Empresa/Persona) y `anio`.", "Python / Power Query", "Materializar las columnas aditivas base para todos los KPIs de negocio."],
        ],
        [1.05, 2.45, 1.15, 1.85],
        font_size=8.3,
    )

    add_h2(doc, "4.3 Agregaciones, cálculos intermedios y medidas DAX (IE11)")
    add_p(
        doc,
        "Sobre las tablas curadas se implementaron medidas DAX dinámicas que responden al contexto de filtro de Power BI y permiten "
        "comparar segmentos contra referencias globales (`ALL`, `FILTER`, `SUMX`, `DIVIDE`):",
    )
    add_code(
        doc,
        [
            "// Vista Táctica (tactico_ordenes — 8 medidas DAX)",
            "Ordenes = COUNTROWS ( tactico_ordenes )",
            "Canceladas = SUM ( tactico_ordenes[cancelada] )",
            "Pct Cancelacion = DIVIDE ( [Canceladas], [Ordenes] )                         // 23,0 %",
            "Ingreso Perdido = SUM ( tactico_ordenes[ingreso_perdido_centavos] ) / 100    // $2.672.017",
            "Pct Cancelacion Global = CALCULATE ( [Pct Cancelacion], ALL ( tactico_ordenes ) )",
            "Zona Critica = IF ( [Pct Cancelacion] > [Pct Cancelacion Global], 1, 0 )",
            "Zonas Criticas = SUMX ( VALUES ( tactico_ordenes[zona] ), [Zona Critica] )   // 3",
            "Pct Ingreso Perdido Zonas Criticas = DIVIDE (",
            "    CALCULATE ( [Ingreso Perdido], FILTER ( VALUES ( tactico_ordenes[zona] ), [Zona Critica] = 1 ) ),",
            "    CALCULATE ( [Ingreso Perdido], ALL ( tactico_ordenes ) ) )               // 83,7 %",
            "",
            "// Vista Estratégica (estrategico_clientes — 4 medidas KPI en DAX)",
            "Demanda Total = COUNTROWS ( estrategico_clientes )                           // 100",
            "Ingreso Efectivo = SUM ( estrategico_clientes[ingreso_efectivo_centavos] ) / 100  // $8.267.595",
            "Tasa Cancelacion = DIVIDE ( SUM ( estrategico_clientes[cancelada] ), COUNTROWS ( estrategico_clientes ) ) // 23,0 %",
            "Ingreso Perdido = SUM ( estrategico_clientes[ingreso_perdido_centavos] ) / 100    // $2.672.017",
        ],
    )
    add_figure(doc, FIG_EP3 / "fig_pbi_modelo.png", "Figura 11. Vista de modelo Power BI (táctico): tabla tactico_ordenes (9 columnas) y sus 8 medidas DAX.", 5.7)
    add_figure(doc, FIG_OP / "op_pbi_modelo.png", "Figura 12. Vista de modelo Power BI (operacional): tabla prioridades_operacionales (11 columnas) creada vía Power Query.", 5.7)
    add_figure(doc, FIG_EST / "est_pbi_modelo.png", "Figura 13. Vista de modelo Power BI Service (estratégico): tabla estrategico_clientes (10 columnas) y medidas DAX en formato moneda/porcentaje.", 5.7)
    add_figure(doc, FIG_EP3 / "fig_pbi_dax.png", "Figura 14. Validación de medidas en la vista de consultas DAX: verificación exacta por zona contra el script Python.", 5.7)

    # ==================== APARTADO 5 ====================
    add_h1(doc, "5. Diseño del dashboard en Power BI y automatización (IE9, IE12, IE13, IE14)", page_break=True)

    add_h2(doc, "5.1 Selección y justificación de Power BI (IE9)")
    add_p(
        doc,
        "Se seleccionó **Microsoft Power BI** (Power BI Service en navegador para macOS y Power BI Desktop en Windows) con base en "
        "**cuatro características técnicas y funcionales** directamente alineadas al caso QuickTrack:",
    )
    add_table(
        doc,
        ["#", "Característica técnica/funcional de Power BI", "Aporte directo a los requerimientos de QuickTrack"],
        [
            ["**1**", "**Modelo semántico y motor DAX con contexto de filtro**", "Permite definir KPIs una sola vez y compararlos contra totales globales sin filtro (`ALL`, `FILTER`, `SUMX`), como el umbral de 23,0 % de cancelación y el 83,7 % de pérdida en zonas críticas."],
            ["**2**", "**Interactividad y filtrado cruzado nativo**", "Los segmentadores (zona, tramo de distancia, prioridad, año, medio de pago) recalculan instantáneamente tarjetas, matrices y gráficos para responder preguntas exploratorias en reuniones gerenciales."],
            ["**3**", "**Integración nativa con Power Query y ecosistema Azure/Microsoft 365**", "Permite ingerir JSON desde Azure Blob Storage / Power Query y conectar archivos en OneDrive/SharePoint Duoc UC para habilitar actualización programada sin infraestructura adicional."],
            ["**4**", "**Formato condicional basado en reglas y validación de consultas DAX**", "Resalta visualmente zonas críticas según medidas (`Zona Critica = 1`), aplica mapas de calor en matrices y permite auditar las cifras mediante la vista de consultas DAX."],
        ],
        [0.35, 2.4, 3.75],
        font_size=8.4,
        center_cols=[0],
    )

    add_h2(doc, "5.2 KPIs clave consolidados (IE11, IE12)")
    add_table(
        doc,
        ["Vista", "KPI", "Fórmula / Cálculo", "Valor medido", "Utilidad para la decisión"],
        [
            ["Táctica", "% de cancelación", "Canceladas ÷ Órdenes totales", "**23,0 %**", "Medir severidad global y umbral de alerta por zona."],
            ["Táctica", "Ingreso perdido", "Suma `total` de canceladas", "**$2.672.017**", "Cuantificar impacto económico directo."],
            ["Táctica", "Zonas críticas", "Conteo zonas > promedio global", "**3** (Centro, Norte, Sur*)", "Definir el foco geográfico de intervención."],
            ["Táctica", "% pérdida en zonas críticas", "Pérdida críticas ÷ Pérdida total", "**83,7 %**", "Medir cuánto del problema se ataca priorizando esas zonas."],
            ["Operacional", "Órdenes prioritarias", "Puntaje ≤ 2 o reclamo grave", "**49** (49,0 %)", "Dimensionar la carga inmediata de revisión posventa."],
            ["Operacional", "Puntaje promedio", "Promedio de `puntaje` (1–5)", "**3,07 / 5** (2,12 priorit.)", "Monitorear calidad percibida del servicio."],
            ["Estratégica", "Demanda Total / Ingreso Efectivo", "Conteo órdenes / Suma no canceladas", "**100 / $8.267.595**", "Medir volumen y facturación retenida (Persona $5,31 M vs. Empresa $2,96 M)."],
            ["Estratégica", "Tasa Cancelación / Ingreso Perdido", "Canceladas÷Total / Suma canceladas", "**23,0 % / $2.672.017**", "Evaluar riesgo por segmento (Empresa 28,6 % y pico 41,2 % en 2023 vs. Persona 19,0 %)."],
        ],
        [0.85, 1.35, 1.5, 1.15, 1.65],
        font_size=8.1,
    )

    add_h2(doc, "5.3 Visualizaciones interactivas y justificación por objetivo analítico (IE12, IE13)")
    add_figure(doc, FIG_EP3 / "fig_pbi_dashboard.png", "Figura 15. Dashboard táctico completo (Álvaro Uribe): 4 KPIs, zonas críticas vs. promedio global, matriz zona × tramo e ingreso perdido.", 6.2)
    add_figure(doc, FIG_EP3 / "fig_pbi_filtro_centro.png", "Figura 16. Interactividad verificada (táctico): filtro Centro aplicado (47,1 % cancelación, $1.111.187 perdidos, 41,6 % del total perdido).", 6.2)
    add_figure(doc, FIG_OP / "op_pbi_dashboard.png", "Figura 17. Dashboard operacional sin filtros (Nicolás Mansilla): 100 órdenes, puntaje promedio 3,07/5, tabla de detalle y distribución por zona.", 6.2)
    add_figure(doc, FIG_OP / "op_pbi_filtro_prioritaria.png", "Figura 18. Interactividad verificada (operacional): filtro 'Prioritaria' activo (49 casos, puntaje promedio 2,12/5, desglose por zona).", 6.2)
    add_figure(doc, FIG_EST / "est_pbi_dashboard.png", "Figura 19. Dashboard estratégico completo (Génesis Montero): 4 KPIs, barras apiladas de ingreso efectivo y líneas de cancelación por año y tipo de cliente (Empresa vs. Persona), con 3 segmentadores.", 6.2)

    add_table(
        doc,
        ["Visualización", "Tipo de gráfico", "Datos representados", "Justificación funcional (IE13)"],
        [
            ["Tarjetas KPI (Táct./Op./Estr.)", "Tarjeta numérica", "Métricas agregadas clave", "Lectura ejecutiva instantánea de la magnitud del problema sin ruido visual."],
            ["Cancelación por zona vs. global", "Columnas + línea umbral", "Zona (cat.) vs. % cancelación", "Compara 5 categorías contra una meta común (23,0 %) destacando en azul solo las críticas."],
            ["Matriz zona × tramo distancia", "Matriz con mapa de calor", "2 dimensiones categóricas + %", "Cruza zona y distancia en un degradado monocromático para detectar focos concentrados."],
            ["Ingreso perdido por zona", "Barras horizontales ordenadas", "Zona vs. pesos ($)", "Traduce porcentajes a impacto monetario ordenado de mayor a menor para priorizar presupuesto."],
            ["Cancelación por tramo de distancia", "Columnas ordenadas por tramo", "Tramo (ordinal) vs. %", "Permite validar visualmente si existe pendiente creciente (hipótesis de rutas largas: refutada)."],
            ["Detalle de órdenes prioritarias", "Tabla interactiva + barras zona", "Orden, estado, puntaje, comentario", "Entrega a atención al cliente el listado exacto y filtrable de los 49 casos a contactar."],
            ["Ingreso efectivo y cancelación anual", "Columnas apiladas + líneas", "Año × tipo_cliente vs. $ y % canc.", "Compara la contribución de Persona vs. Empresa por año y evidencia el pico de 41,2 % en Empresa (2023)."],
        ],
        [1.45, 1.3, 1.45, 2.3],
        font_size=8.1,
    )

    add_h2(doc, "5.4 Automatización y actualización dinámica de reportes (IE14)")
    add_p(
        doc,
        "Para garantizar que los reportes sean **automatizados y actualizables** sin cargas manuales repetitivas, la arquitectura "
        "implementó y verificó dos mecanismos programados en la nube:",
    )
    add_bullet(doc, "**Orquestación en Azure Data Factory:** se creó y publicó el desencadenador programado `TR_Diario_QuickTrack_0800` (*Schedule*, estado **Iniciado**, asociado al pipeline `PL_ETL_QuickTrack_Tactico`) con ejecución diaria a las 08:00 para extraer automáticamente los documentos actualizados desde Cosmos DB hacia Azure Blob Storage.")
    add_bullet(doc, "**Refresco programado en Power BI Service:** se vinculó el archivo `tactico_ordenes_onedrive.xlsx` alojado en **OneDrive institucional (Duoc UC)** al modelo semántico `tactico_ordenes`, con **actualización programada diaria a las 08:30 a.m.** (30 minutos después del trigger de ADF), última actualización exitosa verificada y notificaciones de error activas.")
    add_figure(
        doc,
        FIG_EFT / "fig_adf_trigger_ie14.png",
        "Figura 20. Azure Data Factory (Administrar → Desencadenadores): Schedule Trigger TR_Diario_QuickTrack_0800 en estado Iniciado y vinculado al pipeline.",
        6.3,
    )
    add_figure(
        doc,
        FIG_EFT / "fig_pbi_refresh_ie14.png",
        "Figura 21. Power BI Service (Configuración del modelo semántico tactico_ordenes): actualización correcta y programación diaria activa a las 08:30 a.m. conectada a OneDrive Duoc UC.",
        4.6,
    )

    # ==================== APARTADO 6 ====================
    add_h1(doc, "6. Diagrama de arquitectura del flujo de datos (IE3, IE6, IE7, IE9, IE10, IE11)", page_break=True)
    add_p(
        doc,
        "La Figura 22 representa de punta a punta las cuatro etapas del flujo de datos de QuickTrack, integrando la capa operativa "
        "transaccional (MongoDB Atlas + API Flask) con la capa analítica cloud (Azure Cosmos DB + Data Factory + Python/Power Query "
        "+ Power BI):",
    )
    add_figure(
        doc,
        FIG_EFT / "fig_arquitectura_eft.png",
        "Figura 22. Arquitectura unificada del flujo de datos de QuickTrack: fuentes NoSQL, extracción/API, transformación ETL/ELT y visualización en Power BI.",
        6.45,
    )
    add_table(
        doc,
        ["Etapa", "Tecnologías y herramientas empleadas", "Rol en el flujo de datos"],
        [
            ["**1. Fuente NoSQL**", "MongoDB Atlas (M0, `$jsonSchema`, índices) y Azure Cosmos DB for NoSQL (Serverless)", "Almacenan las 5 colecciones documentales del caso QuickTrack (500 docs) con validación y particionamiento."],
            ["**2. Extracción y API**", "Flask + PyMongo (`app.py`, Postman), `02_consultas.py`, Azure Data Factory (`PL_ETL_QuickTrack_*`)", "Exponen CRUD y KPIs vía API REST (100 % disponibilidad) y ejecutan consultas SQL con proyección y `JOIN … IN` en origen."],
            ["**3. Transformación**", "Azure Blob Storage (`salida-etl`), Python (`pandas`/stdlib), Power Query, matriz RICE", "Limpian, normalizan tipos/IDs, aplican reglas RICE, generan campos derivados y convierten montos a centavos (`es-CL`)."],
            ["**4. Carga y BI**", "OneDrive/SharePoint + Microsoft Power BI (Service y Desktop) + DAX", "Construyen modelos semánticos con actualización programada y 3 dashboards interactivos (táctico, operacional y estratégico)."],
        ],
        [1.25, 2.35, 2.9],
        font_size=8.4,
    )

    # ==================== APARTADO 7 ====================
    add_h1(doc, "7. Análisis y reflexión (IE2, IE13, IE14)", page_break=True)
    add_p(
        doc,
        "Este apartado consolida la interpretación de los hallazgos del análisis, el valor de negocio generado para QuickTrack y "
        "la reflexión del equipo sobre cómo la visualización de datos respalda la toma de decisiones empresariales.",
    )
    add_p(doc, "**Resumen de cifras verificadas para apoyar la redacción del equipo:**", size=9.5, space_after=3)
    add_table(
        doc,
        ["Dimensión", "Evidencia medida verificada", "Limitación de datos detectada"],
        [
            ["Cancelación y rutas (Táctica)", "23,0 % cancelación ($2.672.017 perdidos); Centro (47,1 %) + Norte (36,4 %) = 72 % pérdida; distancia sin patrón creciente.", "Muestra de 100 órdenes; historial con brecha fija de 2 días (no permite medir retraso real); sin campo motivo de cancelación."],
            ["Revisión posventa (Operacional)", "49/100 órdenes prioritarias (puntaje ≤ 2 o reclamo retraso/mal estado); puntaje prom. 3,07/5 (2,12 en prioritarias).", "Datos históricos estáticos; requiere incorporar fecha de valoración y registro de gestión de reclamo."],
            ["Expansión y segmentos (Estratégica)", "Persona genera 58 órdenes y $5.307.398 efectivos (19,0 % canc.) vs. Empresa con 42 órdenes, $2.960.197 y 28,6 % canc. (pico 41,2 % en 2023). Oriente (7,7 %) y Poniente (9,1 %) son las más estables.", "`tipo_cliente` derivado por regla de negocio; 2024 incompleto (17 órdenes); zona asignada desde la ruta y no desde el domicilio del cliente."],
        ],
        [1.4, 2.75, 2.35],
        font_size=8.3,
    )
    add_h2(doc, "7.1 Interpretación de hallazgos clave del análisis")
    add_p(
        doc,
        "Al integrar las tres miradas sobre los datos de QuickTrack emergen patrones que no eran visibles en los archivos JSON "
        "originales y que incluso corrigen supuestos intuitivos del negocio:",
    )
    add_bullet(
        doc,
        "**El problema económico se concentra en la zona, no en la distancia (mirada táctica):** el 23,0 % de las órdenes "
        "terminaron canceladas, generando **$2.672.017** en ingresos perdidos. Solo **Centro (47,1 %; $1.111.187)** y "
        "**Norte (36,4 %; $810.247)** acumulan 16 de las 23 cancelaciones (70 %) y el 72 % del monto perdido (83,7 % si se incluye "
        "Sur, marginal con 23,1 %). En contraste, la cancelación por tramo de distancia no crece con los kilómetros (28,6 % corta, "
        "17,6 % media, 31,0 % larga y 15,2 % muy larga), refutando la hipótesis de que las rutas largas explican las cancelaciones.",
    )
    add_bullet(
        doc,
        "**Baja cancelación no equivale a buena experiencia (mirada operacional):** al aplicar la regla de revisión prioritaria "
        "(`puntaje ≤ 2` o comentario con retraso/mal estado), **49 de las 100 órdenes (49 %)** requieren intervención y su puntaje "
        "promedio cae de **3,07/5 a 2,12/5**. Destaca **Oriente**: aunque tiene la menor tasa de cancelación (7,7 %) y el mejor "
        "puntaje promedio (3,35/5), concentra **11 casos prioritarios** y el mayor porcentaje de menciones de retraso (19,2 %), "
        "demostrando que mirar un solo indicador oculta problemas operativos relevantes.",
    )
    add_bullet(
        doc,
        "**Brecha de desempeño entre segmentos de clientes y evolución anual (mirada estratégica):** sobre 100 órdenes (2022–2024) "
        "y **$8.267.595** en ingreso efectivo, el segmento **Persona** concentra mayor volumen (**58 órdenes**) y mayor facturación "
        "retenida (**$5.307.398**) con una tasa de cancelación menor (**19,0 %**), mientras **Empresa** presenta mayor riesgo "
        "(**28,6 %** de cancelación y **$1.619.089** perdidos), alcanzando un pico crítico de **41,2 % en 2023**. Geográficamente, "
        "**Oriente (7,7 %)** y **Poniente (9,1 %)** muestran cancelación inferior al 10 %, posicionándose como las zonas más "
        "estables para proyectar expansión sostenible.",
    )
    add_bullet(
        doc,
        "**Calidad de datos como hallazgo crítico:** el perfilado técnico evidenció problemas estructurales en el origen: "
        "identificadores incompatibles (`1` vs. `cli_1`), 72 seguimientos desalineados con su historial, 81 órdenes inconsistentes "
        "con su seguimiento, brechas fijas de 2 días entre eventos (impidiendo medir retrasos reales), 88/100 envíos con fecha "
        "anterior al registro del cliente y 2024 incompleto (enero–junio). Declarar estas limitaciones evita que la gerencia tome "
        "decisiones erróneas sobre señales sintéticas o incompletas.",
    )

    add_h2(doc, "7.2 Valor de negocio generado por la solución")
    add_p(
        doc,
        "El proyecto transforma un repositorio pasivo de documentos JSON en una plataforma operativa y analítica accionable "
        "con cuatro aportes concretos para QuickTrack:",
    )
    add_bullet(
        doc,
        "**Focalización inmediata del presupuesto operativo:** en lugar de rediseñar rutas largas sin sustento, operaciones puede "
        "auditar primero **Centro y Norte** (72 % de la pérdida económica) y atención al cliente dispone de la lista exacta de las "
        "**49 órdenes prioritarias** filtrables por zona y estado.",
    )
    add_bullet(
        doc,
        "**Prevención de errores de datos desde el origen:** la capa de EP2 (`$jsonSchema`, índices únicos, máquina de estados, "
        "transacciones multi-documento y API REST con trazabilidad `X-Request-ID`) impide que vuelvan a generarse órdenes "
        "huérfanas, correos duplicados o estados contradictorios entre colecciones.",
    )
    add_bullet(
        doc,
        "**Escalabilidad comprobada en consultas:** la validación con `explain()` sobre 20.000 documentos demostró que el índice "
        "compuesto ESR reduce los documentos examinados en un **99,8 %** (61 ms → 1 ms) y la proyección disminuye el tráfico en "
        "un **75 %**, preparando al sistema para crecer más allá de la muestra inicial.",
    )
    add_bullet(
        doc,
        "**Hoja de ruta de captura de datos para la gerencia:** el análisis dejó claro qué información falta capturar hoy para "
        "elevar la madurez analítica: **motivo de cancelación**, **fechas reales de hitos de despacho y valoración** y "
        "**distancias validadas por ruta**.",
    )

    add_h2(doc, "7.3 Reflexión sobre el aporte de la visualización a la toma de decisiones")
    add_p(
        doc,
        "La visualización en Power BI demostró ser mucho más que una capa estética final: funcionó como un mecanismo de "
        "validación y comunicación entre el trabajo técnico (NoSQL, consultas, ETL) y las decisiones de negocio. Sin los tableros "
        "interactivos, los resultados habrían quedado dispersos en scripts y archivos CSV difíciles de cruzar en una reunión "
        "gerencial. Al combinar tarjetas KPI, umbrales de referencia global, mapas de calor y filtrado cruzado, cualquier usuario "
        "de negocio puede contrastar hipótesis en segundos (por ejemplo, comprobar que la distancia no explica las cancelaciones "
        "o aislar los 49 casos prioritarios).",
    )
    add_bullet(
        doc,
        "**Reflexión — Álvaro Uribe (enfoque táctico y arquitectura):** construir el flujo de punta a punta dejó en evidencia "
        "que la visualización depende completamente de la disciplina previa en datos: desde aplicar RICE para no inflar el tablero "
        "con métricas engañosas (como el tiempo de ciclo fijo de 6 días) hasta resolver detalles reales de integración como la "
        "lectura decimal en configuración regional `es-CL` mediante centavos enteros. Un buen dashboard no solo muestra cifras, "
        "sino que hace visible dónde está el umbral crítico y evita que el negocio persiga causas equivocadas.",
    )
    add_bullet(
        doc,
        "**Reflexión — Nicolás Mansilla (enfoque operacional e integración):** conectar los datos extraídos desde Cosmos DB "
        "y modelarlos en Power Query para el tablero operacional permitió pasar de registros aislados de valoraciones a una "
        "herramienta concreta de gestión diaria. La interactividad del segmentador de prioridad convierte una tabla de 100 "
        "documentos en un flujo de trabajo claro para atención al cliente, demostrando que la visualización aporta valor directo "
        "cuando responde una pregunta operativa específica y se respalda con una base NoSQL íntegra y expuesta por API.",
    )
    add_bullet(
        doc,
        "**Reflexión — Génesis Montero (enfoque estratégico y fundamentos NoSQL):** analizar QuickTrack desde la perspectiva "
        "estratégica mostró cómo la visualización conecta la operación diaria con las decisiones de inversión a 1–3 años: "
        "al cruzar demanda, ingreso efectivo y cancelación por año y tipo de cliente (`Empresa` vs. `Persona`) en columnas apiladas "
        "y gráficos de líneas, saltó de inmediato a la vista el pico de 41,2 % de cancelación en Empresa durante 2023 y la mayor "
        "estabilidad de Persona, Oriente y Poniente. Declarar explícitamente las limitaciones del análisis (como la derivación de "
        "`tipo_cliente` y el año 2024 parcial) refuerza la credibilidad técnica del tablero frente a la gerencia.",
    )

    # ==================== ANEXO A: USO DE IA ====================
    add_h1(doc, "Anexo A. Declaración y citación del uso de Inteligencia Artificial", page_break=True)
    add_p(
        doc,
        "En cumplimiento de las orientaciones de Duoc UC para el uso ético y transparente de Inteligencia Artificial "
        "(https://bibliotecas.duoc.cl/ia), el equipo declara explícitamente las herramientas utilizadas como apoyo técnico "
        "y editorial, certificando que el diseño de la solución, las mediciones sobre los datos, las justificaciones técnicas, "
        "las conclusiones y las reflexiones individuales fueron elaboradas y validadas por los integrantes:",
    )
    add_table(
        doc,
        ["Herramienta de IA", "Propósito de uso", "Validación realizada por el equipo"],
        [
            [
                "Google Gemini (Antigravity, 2026)",
                "Apoyo en estructuración y redacción del informe técnico, generación de plantillas `.docx` y líneas de tiempo PDF, apoyo en scripts ETL/DAX y diseño del diagrama de arquitectura SVG.",
                "Todos los scripts, consultas MongoDB/Cosmos DB, mediciones RICE, cálculos de KPIs y capturas fueron ejecutados y verificados por el equipo contra los datos reales del anexo Forma B, MongoDB Atlas, Azure Data Factory y Microsoft Power BI.",
            ],
        ],
        [1.6, 2.45, 2.45],
        font_size=8.4,
    )
    add_p(
        doc,
        "**Referencia (APA 7 · https://bibliotecas.duoc.cl/ia):** Google. (2026). *Gemini* [Modelo de lenguaje de gran tamaño]. Consultado el 16 de diciembre de 2026, en https://gemini.google.com/",
        italic=True,
        size=9,
        color=GREY,
    )

    # ==================== ANEXO B: REPOSITORIO ====================
    add_h1(doc, "Anexo B. Repositorio GitHub y reproducibilidad")
    add_p(doc, "Todo el código fuente, scripts ETL, medidas DAX y evidencias se encuentran versionados en: **https://github.com/Unknumb/quicktrack-nosql-ev2**")
    add_table(
        doc,
        ["Ruta en repositorio", "Contenido y propósito"],
        [
            ["`01_setup_y_carga.py` .. `06_exportar_powerbi.py`", "Configuración MongoDB Atlas, 8 consultas, CRUD transaccional, `explain()` 20k docs, pruebas API y exportación Excel."],
            ["`app.py`, `servicio.py`, `db.py`, `postman/`", "API REST Flask + PyMongo, reglas de negocio, logging con `X-Request-ID` y colección Postman (20/20 tests)."],
            ["`ev3/tactico/`", "`cargar_cosmos.py`, `transformar_tactico.py`, salida ADF (100/100/302), CSV centavos y `medidas.dax` (Álvaro)."],
            ["`eft/operacional/`", "Consolidación operacional de Nicolás (`PREGUNTA_OPERACIONAL.md` y 7 capturas verificadas de ADF y Power BI)."],
            ["`eft/estrategico/`", "Consolidación estratégica de Génesis (`PREGUNTA_ESTRATEGICA.md` y 3 capturas verificadas: ADF `Copiar_Clientes`, modelo y dashboard)."],
            ["`eft/tactico_ordenes_onedrive.xlsx`", "Libro Excel con tabla estructurada conectado a OneDrive Duoc UC para refresco programado en Power BI Service (`IE14`)."],
            ["`eft/informe/` y `eft/presentacion/`", "Diagrama unificado (`fig_arquitectura_eft.png`), generador del informe final EFT y plantillas de líneas de tiempo PDF."],
        ],
        [2.3, 4.2],
        font_size=8.4,
    )

    OUT_DOCX.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT_DOCX))
    print(f"OK generado: {OUT_DOCX} ({OUT_DOCX.stat().st_size / 1e6:.2f} MB)")


if __name__ == "__main__":
    build()
