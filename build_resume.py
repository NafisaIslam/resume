"""Generate modern German-style resumes (DOCX + PDF, EN + DE) for Nafisa Islam.

Run:
  /Users/meshu/Downloads/resume/project1-fastapi/.venv/bin/python build_resume.py

Outputs in this folder:
  Resume_NafisaIslam2026_EN.docx  /  .pdf
  Resume_NafisaIslam2026_DE.docx  /  .pdf

Design (tabellarischer Lebenslauf — traditional German CV layout):
- Single column, full-width body.
- Top: thin blue accent bar, then name + contact (left) with photo (right).
- Blue section headers (#0b5394) in bold sans-serif.
- Job entries: company bold + role italic navy, date in grey, bullet list.
- Typeface: Inter (embedded in PDF; Word falls back to Calibri if not installed).

Content order matches modern best practice for a junior Python backend candidate:
  Profile → Professional Experience → Portfolio Projects → Education →
  Skills → Languages & Work Authorization → Achievements
"""

from __future__ import annotations

from dataclasses import dataclass


# ============================================================================
# Palette & fonts
# ============================================================================
BLUE = "0B5394"          # section headers + blue accent bar
BLUE_SUB = "1155CC"      # organisation names, links
INK = "1F2937"           # body text
SUBTLE = "6B7280"        # dates
HEADLINE = "353744"      # name

INTER_REGULAR = "Inter-Regular.ttf"
INTER_MEDIUM = "Inter-Medium.ttf"
INTER_SEMIBOLD = "Inter-SemiBold.ttf"
INTER_BOLD = "Inter-Bold.ttf"
INTER_ITALIC = "Inter-Italic.ttf"

PHOTO = "photo.jpg"


# ============================================================================
# Content (EN + DE)
# ============================================================================
@dataclass
class ResumeContent:
    name: str
    role_tagline: str

    # Contact (stacked lines under the name)
    contact_lines: list[str]

    # Section titles
    summary_title: str
    experience_title: str
    projects_title: str
    education_title: str
    skills_title: str
    languages_title: str
    achievements_title: str
    visa_label: str

    # Content
    summary_text: str
    experience: list[dict]
    projects: list[dict]
    education: list[dict]
    skills: list[tuple[str, str]]  # (group, items)
    languages: list[str]
    achievements: list[str]
    visa_text: str


EN = ResumeContent(
    name="Nafisa Islam",
    role_tagline="Junior Python Developer  ·  FastAPI · Django · React",
    contact_lines=[
        "Chemnitz, Germany",
        "+49 163 873 1784",
        "Islamnafisa94@gmail.com",
        "github.com/NafisaIslam",
        "linkedin.com/in/nafisaislamtuc",
        "xing.com/profile/Nafisa_Islam3",
    ],
    summary_title="Profile",
    experience_title="Professional Experience",
    projects_title="Portfolio Projects",
    education_title="Education",
    skills_title="Skills",
    languages_title="Languages",
    achievements_title="Achievements",
    visa_label="Work authorization",
    summary_text=(
        "M.Sc. Web Engineering graduate (TU Chemnitz) specialising in Python. "
        "Builds production-shaped REST APIs with FastAPI, Django, PostgreSQL and "
        "Docker; full-stack capable with React and Node.js; machine-learning "
        "foundations from bachelor thesis, open to AI/ML growth paths. "
        "Unrestricted work authorization in Germany — immediately available."
    ),
    experience=[
        {
            "role": "Student Intern",
            "org": "LogMeIn, Dresden",
            "dates": "April 2021 – December 2021",
            "bullets": [
                "Wrote Python scripts for automated test scenarios across audio / video conferencing applications and presented structured data-analysis reports.",
                "Performed network analysis and designed test plans for conferencing product lines.",
            ],
        },
        {
            "role": "Software Engineer",
            "org": "Samsung R&D Institute Bangladesh, Dhaka",
            "dates": "September 2018 – March 2019",
            "bullets": [
                "Analysed user-experience flows and authored technical content for bug workflows and usability improvements.",
                "Evaluated UI/UX designs for technical feasibility.",
            ],
        },
    ],
    projects=[
        {
            "name": "Job Application Tracker API",
            "stack": "FastAPI · SQLAlchemy async · PostgreSQL · Docker · GitHub Actions",
            "link": "github.com/NafisaIslam/jobtracker",
            "bullets": [
                "Designed a 5-entity domain model (User, Company, Application, Interview, Reminder) with multi-tenant isolation enforced at the CRUD layer — cross-tenant access returns 404, not 403, to avoid leaking IDs.",
                "Built JWT access + refresh token rotation and a /stats/dashboard endpoint that aggregates response rate, interview rate, and average time-to-response in a single SQL query.",
                "Shipped 29 pytest integration tests against real PostgreSQL (per-test transaction rollback), a multi-stage Dockerfile (~150 MB runtime image), and GitHub Actions CI green on every push.",
            ],
        },
        {
            "name": "Whiskers — Cat Food Shop API",
            "stack": "Django 5 + DRF · PostgreSQL · JWT · drf-spectacular",
            "link": "github.com/NafisaIslam/whiskers",
            "bullets": [
                "Built the signature /products/recommended endpoint that personalises the catalog to a user's Cat profile — matches life stage and excludes products tagged with their cat's allergens.",
                "Engineered a transactional checkout service with SELECT FOR UPDATE row locking to prevent stock overselling, and snapshotted prices into OrderItem so past orders stay immutable when catalog prices change.",
                "Configured custom email-login User from day one; customised the Django admin with stock-level colour badges and bulk ship/deliver actions. 26 pytest-django tests including race-condition and allergen-exclusion scenarios.",
            ],
        },
        {
            "name": "Planspiel — Microservice Webshop",
            "stack": "Node.js · Kubernetes · Docker · REST API · Linux VMs",
            "link": "TU Chemnitz team project (3 members)",
            "bullets": [
                "Developed the REST API and container setup for a 3-person microservice webshop and deployed it to Kubernetes on Linux VMs.",
            ],
        },
    ],
    education=[
        {
            "org": "Technische Universität Chemnitz, Chemnitz",
            "degree": "M.Sc. Web Engineering",
            "dates": "October 2019 – 2025  ·  Grade 2.6",
            "detail": "Distributed Systems Design, Software Service Engineering, Security of Distributed Software, Cloud & Web Techniques, Machine Learning.",
        },
        {
            "org": "American International University Bangladesh",
            "degree": "B.Sc. Computer Science & Engineering",
            "dates": "November 2013 – February 2018  ·  Grade 2.0",
            "detail": "Bachelor thesis: Drug Advertisement Prediction — a machine-learning approach to recommend medications for physicians.",
        },
    ],
    skills=[
        ("Backend", "Python, FastAPI, Django + DRF, REST API design, JWT, SQLAlchemy async, Pydantic, asyncio"),
        ("Data", "PostgreSQL, schema design, Alembic migrations, query optimisation, transactional locking"),
        ("DevOps & Tooling", "Docker (multi-stage), docker-compose, GitHub Actions CI/CD, Kubernetes (coursework), Git, pytest, uv, Ruff"),
        ("Frontend & other", "React, Node.js, JavaScript, TypeScript (basic), HTML, CSS, Java, C++"),
        ("Machine Learning", "scikit-learn, pandas, numpy, predictive modelling (bachelor thesis: drug-advertisement prediction)"),
    ],
    languages=[
        "German — B2",
        "English — IELTS 6.5 (Speaking 7.5, Listening 6.5, Reading 6.5, Writing 6.0)",
        "Bengali — Native",
    ],
    achievements=[
        "2nd place — National Women's Hackathon, Bangladesh (2017)",
        "7th place — AIUB Girls Programming Contest (2017)",
    ],
    visa_text="Unrestricted work authorization in Germany — no visa or sponsorship required; immediately available.",
)


DE = ResumeContent(
    name="Nafisa Islam",
    role_tagline="Junior Python Entwicklerin  ·  FastAPI · Django · React",
    contact_lines=[
        "Chemnitz, 09126",
        "+49 163 873 1784",
        "Islamnafisa94@gmail.com",
        "github.com/NafisaIslam",
        "linkedin.com/in/nafisaislamtuc",
        "xing.com/profile/Nafisa_Islam3",
    ],
    summary_title="Kurzprofil",
    experience_title="Berufserfahrung",
    projects_title="Portfolio-Projekte",
    education_title="Ausbildung",
    skills_title="Fähigkeiten",
    languages_title="Sprachkenntnisse",
    achievements_title="Erfolge",
    visa_label="Arbeitserlaubnis",
    summary_text=(
        "Absolventin M.Sc. Web Engineering (TU Chemnitz), Schwerpunkt Python. "
        "Entwickelt produktionsreife REST-APIs mit FastAPI, Django, PostgreSQL, "
        "Docker; Full-Stack mit React und Node.js; ML-Grundlagen aus der "
        "Bachelorarbeit, offen für AI/ML-Wachstum. Unbeschränkte Arbeitserlaubnis "
        "in Deutschland — sofort einsatzbereit."
    ),
    experience=[
        {
            "role": "Werkstudentin",
            "org": "LogMeIn, Dresden",
            "dates": "April 2021 – Dezember 2021",
            "bullets": [
                "Python-Skripting für automatisierte Testszenarien von Audio-/Videokonferenz-Anwendungen und strukturierte Auswertung der Ergebnisse.",
                "Netzwerkanalyse und Testplan-Design für verschiedene Konferenz-Produktlinien.",
            ],
        },
        {
            "role": "Software Engineer",
            "org": "Samsung R&D Institute Bangladesh, Dhaka",
            "dates": "September 2018 – März 2019",
            "bullets": [
                "Analyse von User-Experience-Abläufen; Erstellung technischer Inhalte für Fehler-Workflows und Usability-Verbesserungen.",
                "Bewertung von UI-/UX-Designs auf technische Machbarkeit.",
            ],
        },
    ],
    projects=[
        {
            "name": "Job Application Tracker API",
            "stack": "FastAPI · SQLAlchemy async · PostgreSQL · Docker · GitHub Actions",
            "link": "github.com/NafisaIslam/jobtracker",
            "bullets": [
                "Entwarf ein 5-Entitäten-Domänenmodell (User, Company, Application, Interview, Reminder) mit Mandantentrennung auf CRUD-Ebene — Cross-Tenant-Zugriffe liefern 404 statt 403, damit IDs nicht preisgegeben werden.",
                "Implementierte JWT Access- und Refresh-Token-Rotation sowie einen /stats/dashboard-Endpoint, der Antwort-, Interview- und durchschnittliche Reaktionszeit in einer einzigen SQL-Abfrage aggregiert.",
                "29 pytest-Integrationstests gegen echtes PostgreSQL (Per-Test-Transaktions-Rollback), Multi-Stage-Dockerfile (~150 MB Runtime-Image), GitHub Actions CI bei jedem Push grün.",
            ],
        },
        {
            "name": "Whiskers — Katzenfutter-Shop API",
            "stack": "Django 5 + DRF · PostgreSQL · JWT · drf-spectacular",
            "link": "github.com/NafisaIslam/whiskers",
            "bullets": [
                "Entwickelte den Signature-Endpoint /products/recommended, der den Katalog am Katzenprofil der Benutzer personalisiert — passende Lebensphase, ausgeschlossene Allergen-Tags.",
                "Konstruierte transaktionalen Checkout mit SELECT FOR UPDATE-Zeilensperren (verhindert Überverkauf bei gleichzeitigen Bestellungen) und Preis-Snapshotting in OrderItem, damit Bestellungen gegenüber späteren Katalog-Änderungen unveränderlich bleiben.",
                "Custom-User-Modell mit E-Mail-Login von Tag eins konfiguriert; Django-Admin mit Lagerstand-Farbbadges und Bulk-Aktionen zum Versand/Zustellung. 26 pytest-django-Tests inkl. Race-Conditions und Allergen-Ausschluss-Szenarien.",
            ],
        },
        {
            "name": "Planspiel — Microservice-Webshop",
            "stack": "Node.js · Kubernetes · Docker · REST-API · Linux-VMs",
            "link": "Team-Projekt an der TU Chemnitz (3 Mitglieder)",
            "bullets": [
                "Entwickelte REST-API und Container-Setup für einen 3-Personen-Microservice-Webshop und deployte diesen auf Kubernetes unter Linux-VMs.",
            ],
        },
    ],
    education=[
        {
            "org": "Technische Universität Chemnitz, Chemnitz",
            "degree": "M.Sc. Web Engineering",
            "dates": "Oktober 2019 – 2025  ·  Note 2,6",
            "detail": "Entwurf Verteilter Systeme, Software Service Engineering, Sicherheit Verteilter Software, Cloud- und Web-Techniken, Machine Learning.",
        },
        {
            "org": "American International University Bangladesh",
            "degree": "B.Sc. Computer Science & Engineering",
            "dates": "November 2013 – Februar 2018  ·  Note 2,0",
            "detail": "Bachelorarbeit: Medikamentenwerbungs-Vorhersage — ein maschinelles Lernverfahren zur Empfehlung von Medikamenten für Ärzte.",
        },
    ],
    skills=[
        ("Backend", "Python, FastAPI, Django + DRF, REST-API-Design, JWT, SQLAlchemy async, Pydantic, asyncio"),
        ("Daten", "PostgreSQL, Schema-Design, Alembic-Migrationen, Query-Optimierung, transaktionale Sperren"),
        ("DevOps & Tools", "Docker (multi-stage), docker-compose, GitHub Actions CI/CD, Kubernetes (Studium), Git, pytest, uv, Ruff"),
        ("Frontend & Sonstiges", "React, Node.js, JavaScript, TypeScript (Grundlagen), HTML, CSS, Java, C++"),
        ("Machine Learning", "scikit-learn, pandas, numpy, Vorhersagemodelle (Bachelorarbeit: Medikamentenwerbung)"),
    ],
    languages=[
        "Deutsch — B2",
        "Englisch — IELTS 6,5 (Sprechen 7,5, Zuhören 6,5, Lesen 6,5, Schreiben 6,0)",
        "Bengali — Muttersprache",
    ],
    achievements=[
        "2. Platz — Nationaler Frauen-Hackathon, Bangladesch (2017)",
        "7. Platz — AIUB Girls Programming Contest (2017)",
    ],
    visa_text="Unbeschränkte Arbeitserlaubnis in Deutschland — kein Visum oder Sponsoring erforderlich; sofort einsatzbereit.",
)


# ============================================================================
# PDF builder — single-column tabellarischer Lebenslauf
# ============================================================================
def build_pdf(content: ResumeContent, output_path: str, assets_dir: str) -> None:
    import os
    from html import escape as esc

    from reportlab.lib.colors import HexColor
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import cm
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.pdfmetrics import registerFontFamily
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import (
        Image,
        KeepTogether,
        ListFlowable,
        ListItem,
        Paragraph,
        SimpleDocTemplate,
        Spacer,
        Table,
        TableStyle,
    )

    # Register Inter
    for fname, fpath in (
        ("Inter", INTER_REGULAR),
        ("Inter-Medium", INTER_MEDIUM),
        ("Inter-SemiBold", INTER_SEMIBOLD),
        ("Inter-Bold", INTER_BOLD),
        ("Inter-Italic", INTER_ITALIC),
    ):
        try:
            pdfmetrics.registerFont(TTFont(fname, os.path.join(assets_dir, fpath)))
        except Exception:
            pass
    registerFontFamily(
        "Inter", normal="Inter", bold="Inter-Bold", italic="Inter-Italic",
        boldItalic="Inter-Bold",
    )

    blue = HexColor(f"#{BLUE}")
    blue_sub = HexColor(f"#{BLUE_SUB}")
    ink = HexColor(f"#{INK}")
    subtle = HexColor(f"#{SUBTLE}")
    headline = HexColor(f"#{HEADLINE}")

    # ---- Styles ----
    name_style = ParagraphStyle(
        "Name", fontName="Inter", fontSize=28, textColor=headline,
        leading=32, spaceAfter=2,
    )
    tagline_style = ParagraphStyle(
        "Tagline", fontName="Inter-Medium", fontSize=11, textColor=blue,
        leading=15, spaceAfter=8,
    )
    contact_style = ParagraphStyle(
        "Contact", fontName="Inter", fontSize=9.5, textColor=subtle,
        leading=12.5, spaceAfter=0,
    )
    section_heading_style = ParagraphStyle(
        "Section", fontName="Inter-Bold", fontSize=13, textColor=blue,
        leading=16, spaceBefore=9, spaceAfter=4,
    )
    role_org_style = ParagraphStyle(
        "RoleOrg", fontName="Inter-SemiBold", fontSize=10.5, textColor=ink,
        leading=14, spaceBefore=6, spaceAfter=0,
    )
    project_title_style = ParagraphStyle(
        "ProjectTitle", fontName="Inter-Bold", fontSize=11.5, textColor=ink,
        leading=15, spaceBefore=8, spaceAfter=0,
    )
    stack_style = ParagraphStyle(
        "Stack", fontName="Inter-Medium", fontSize=9.5, textColor=blue,
        leading=12.5, spaceAfter=0,
    )
    dates_style = ParagraphStyle(
        "Dates", fontName="Inter", fontSize=9.5, textColor=subtle,
        leading=12, spaceAfter=3,
    )
    body_style = ParagraphStyle(
        "Body", fontName="Inter", fontSize=10, textColor=ink,
        leading=14, spaceAfter=4,
    )
    bullet_style = ParagraphStyle(
        "Bullet", fontName="Inter", fontSize=10, textColor=ink,
        leading=12.5, leftIndent=14, bulletIndent=2, spaceAfter=1,
    )
    link_style = ParagraphStyle(
        "Link", fontName="Inter-Italic", fontSize=9, textColor=blue_sub,
        leading=12, spaceAfter=3,
    )
    skill_label_style = ParagraphStyle(
        "SkillLabel", fontName="Inter-SemiBold", fontSize=10, textColor=ink,
        leading=14,
    )

    # ---- Helpers ----
    def p(text: str, style) -> Paragraph:
        return Paragraph(text, style)

    def bullets(items: list[str]) -> ListFlowable:
        return ListFlowable(
            [ListItem(Paragraph(esc(t), bullet_style), leftIndent=12) for t in items],
            bulletType="bullet",
            bulletFontSize=8,
            bulletFontName="Inter",
            bulletColor=blue,
            leftIndent=8,
            spaceBefore=0,
            spaceAfter=4,
        )

    def role_org_line(role: str, org: str) -> str:
        # Company bold + role italic navy (German style: "Org — Role")
        return (
            f"<b>{esc(org)}</b>"
            f"  —  <font color='#{BLUE}'><i>{esc(role)}</i></font>"
        )

    def project_link_line(link: str) -> str:
        # Use an 8pt right-arrow glyph so the link visually reads as a reference
        return f"↗  <font color='#{BLUE_SUB}'>{esc(link)}</font>"

    # ---- Build body flowables ----
    story: list = []

    # Header: name/contact block (left) + photo (right)
    left_block = [
        p(esc(content.name), name_style),
        p(esc(content.role_tagline), tagline_style),
    ]
    for line in content.contact_lines:
        left_block.append(p(esc(line), contact_style))

    photo_path = os.path.join(assets_dir, PHOTO)
    if os.path.exists(photo_path):
        photo = Image(photo_path, width=3.5 * cm, height=4.4 * cm)
        header = Table(
            [[left_block, photo]],
            colWidths=[11.5 * cm, 4.5 * cm],
            hAlign="LEFT",
        )
        header.setStyle(
            TableStyle(
                [
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("ALIGN", (1, 0), (1, 0), "RIGHT"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 0),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                    ("TOPPADDING", (0, 0), (-1, -1), 0),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                ]
            )
        )
        story.append(header)
    else:
        story.extend(left_block)

    def section(title: str):
        story.append(p(esc(title), section_heading_style))

    # Profile
    section(content.summary_title)
    story.append(p(esc(content.summary_text), body_style))

    # Professional Experience
    section(content.experience_title)
    for job in content.experience:
        story.append(
            KeepTogether(
                [
                    p(role_org_line(job["role"], job["org"]), role_org_style),
                    p(esc(job["dates"]), dates_style),
                    bullets(job["bullets"]),
                ]
            )
        )

    # Portfolio Projects
    section(content.projects_title)
    for proj in content.projects:
        story.append(
            KeepTogether(
                [
                    p(esc(proj["name"]), project_title_style),
                    p(esc(proj["stack"]), stack_style),
                    p(project_link_line(proj["link"]), link_style),
                    bullets(proj["bullets"]),
                ]
            )
        )

    # Education
    section(content.education_title)
    for ed in content.education:
        story.append(
            KeepTogether(
                [
                    p(role_org_line(ed["degree"], ed["org"]), role_org_style),
                    p(esc(ed["dates"]), dates_style),
                    p(esc(ed["detail"]), body_style),
                ]
            )
        )

    # Skills
    section(content.skills_title)
    for label, items in content.skills:
        skill_line = f"<b>{esc(label)}:</b>  {esc(items)}"
        story.append(p(skill_line, body_style))

    # Languages & Work authorization — compact inline paragraphs (saves space)
    section(content.languages_title)
    story.append(p("  ·  ".join(esc(lang) for lang in content.languages), body_style))
    story.append(p(f"<b>{esc(content.visa_label)}:</b>  {esc(content.visa_text)}", body_style))

    # Achievements — keep heading + bullets together so it doesn't orphan
    story.append(
        KeepTogether(
            [
                p(esc(content.achievements_title), section_heading_style),
                bullets(content.achievements),
            ]
        )
    )

    # ---- Draw top accent bar on every page ----
    page_w, page_h = A4
    bar_color = blue
    left_margin = 1.9 * cm
    right_margin = 1.9 * cm
    top_margin = 2.3 * cm   # leave room for the bar
    bottom_margin = 1.6 * cm

    def draw_top_bar(canvas, _doc):
        canvas.saveState()
        canvas.setFillColor(bar_color)
        # Thin bar near the top, full page width minus margins
        bar_y = page_h - 1.0 * cm
        canvas.rect(left_margin, bar_y, page_w - left_margin - right_margin, 0.12 * cm,
                    stroke=0, fill=1)
        canvas.restoreState()

    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        leftMargin=left_margin,
        rightMargin=right_margin,
        topMargin=top_margin,
        bottomMargin=bottom_margin,
        title=f"{content.name} — Resume",
        author=content.name,
    )
    doc.build(story, onFirstPage=draw_top_bar, onLaterPages=draw_top_bar)
    print(f"  ✓ {output_path}")


# ============================================================================
# DOCX builder — matching single-column layout
# ============================================================================
def build_docx(content: ResumeContent, output_path: str, assets_dir: str) -> None:
    import os

    from docx import Document
    from docx.enum.table import WD_ALIGN_VERTICAL
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt, RGBColor

    FONT = "Inter"

    def hex_rgb(h: str) -> RGBColor:
        return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))

    doc = Document()
    for section in doc.sections:
        section.top_margin = Cm(1.8)
        section.bottom_margin = Cm(1.5)
        section.left_margin = Cm(1.9)
        section.right_margin = Cm(1.9)

    base = doc.styles["Normal"]
    base.font.name = FONT
    base.font.size = Pt(10)
    base.font.color.rgb = hex_rgb(INK)

    def run(para, text, *, size=10, bold=False, italic=False, color=INK, font=FONT):
        r = para.add_run(text)
        r.font.name = font
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = hex_rgb(color)
        return r

    # Top blue accent bar — render via a 1-cell table with blue fill
    bar_tbl = doc.add_table(rows=1, cols=1)
    bar_tbl.autofit = False
    bar_cell = bar_tbl.cell(0, 0)
    bar_cell.width = Cm(17.2)
    # Shade cell
    tcPr = bar_cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), BLUE)
    shd.set(qn("w:val"), "clear")
    tcPr.append(shd)
    # Thin row height
    tr = bar_tbl.rows[0]
    trPr = tr._tr.get_or_add_trPr()
    trHeight = OxmlElement("w:trHeight")
    trHeight.set(qn("w:val"), "60")   # ~3pt
    trHeight.set(qn("w:hRule"), "exact")
    trPr.append(trHeight)
    # Clear default paragraph inside the bar cell
    bar_cell.paragraphs[0]._element.clear_content()
    bar_p = bar_cell.paragraphs[0]
    bar_p.paragraph_format.space_after = Pt(0)
    bar_p.paragraph_format.space_before = Pt(0)

    # Spacer
    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(6)

    # Header: name/contact on left, photo on right — 2-col table
    header_tbl = doc.add_table(rows=1, cols=2)
    header_tbl.autofit = False
    header_tbl.columns[0].width = Cm(12.2)
    header_tbl.columns[1].width = Cm(5.0)
    left_cell = header_tbl.cell(0, 0)
    right_cell = header_tbl.cell(0, 1)
    left_cell.width = Cm(12.2)
    right_cell.width = Cm(5.0)
    left_cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
    right_cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP

    left_cell.paragraphs[0]._element.clear_content()
    name_p = left_cell.paragraphs[0]
    name_p.paragraph_format.space_after = Pt(0)
    run(name_p, content.name, size=26, bold=False, color=HEADLINE)

    tag_p = left_cell.add_paragraph()
    tag_p.paragraph_format.space_after = Pt(6)
    run(tag_p, content.role_tagline, size=11, color=BLUE)

    for line in content.contact_lines:
        lp = left_cell.add_paragraph()
        lp.paragraph_format.space_after = Pt(0)
        run(lp, line, size=9.5, color=SUBTLE)

    right_cell.paragraphs[0]._element.clear_content()
    photo_path = os.path.join(assets_dir, PHOTO)
    if os.path.exists(photo_path):
        photo_p = right_cell.paragraphs[0]
        photo_p.alignment = 2  # right align
        photo_p.add_run().add_picture(photo_path, width=Cm(4.0))

    # ---- Body helpers (single column below header) ----
    def section_heading(title: str):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        run(p, title, size=14, bold=True, color=BLUE)

    def role_org_line(role: str, org: str):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(0)
        run(p, org, size=10.5, bold=True, color=INK)
        run(p, "  —  ", size=10.5, color=INK)
        run(p, role, size=10.5, italic=True, color=BLUE)

    def project_title_line(name: str, stack: str):
        # Line 1: project name (bold, prominent)
        p1 = doc.add_paragraph()
        p1.paragraph_format.space_before = Pt(8)
        p1.paragraph_format.space_after = Pt(0)
        run(p1, name, size=11.5, bold=True, color=INK)
        # Line 2: tech stack subtitle (medium weight, blue)
        p2 = doc.add_paragraph()
        p2.paragraph_format.space_after = Pt(0)
        run(p2, stack, size=9.5, color=BLUE)

    def dates_line(text: str):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        run(p, text, size=9.5, color=SUBTLE)

    def link_line(text: str):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        run(p, "↗  ", size=9, color=BLUE_SUB)
        run(p, text, size=9, italic=True, color=BLUE_SUB)

    def body_line(text: str, *, space_after=4):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(space_after)
        run(p, text, size=10, color=INK)

    def skill_line(label: str, items: str):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        run(p, f"{label}: ", size=10, bold=True, color=INK)
        run(p, items, size=10, color=INK)

    def bullet_line(text: str):
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.left_indent = Cm(0.55)
        if p.runs:
            for r in p.runs:
                r.text = ""
        run(p, text, size=10, color=INK)

    # ---- Sections ----
    # Profile
    section_heading(content.summary_title)
    body_line(content.summary_text)

    # Professional Experience
    section_heading(content.experience_title)
    for job in content.experience:
        role_org_line(job["role"], job["org"])
        dates_line(job["dates"])
        for b in job["bullets"]:
            bullet_line(b)

    # Portfolio Projects
    section_heading(content.projects_title)
    for proj in content.projects:
        project_title_line(proj["name"], proj["stack"])
        link_line(proj["link"])
        for b in proj["bullets"]:
            bullet_line(b)

    # Education
    section_heading(content.education_title)
    for ed in content.education:
        role_org_line(ed["degree"], ed["org"])
        dates_line(ed["dates"])
        body_line(ed["detail"])

    # Skills
    section_heading(content.skills_title)
    for label, items in content.skills:
        skill_line(label, items)

    # Languages & Work authorization — compact inline format
    section_heading(content.languages_title)
    body_line("  ·  ".join(content.languages))
    body_line(f"{content.visa_label}: {content.visa_text}")

    # Achievements
    section_heading(content.achievements_title)
    for a in content.achievements:
        bullet_line(a)

    doc.save(output_path)
    print(f"  ✓ {output_path}")


# ============================================================================
# Main
# ============================================================================
if __name__ == "__main__":
    import os

    here = os.path.dirname(os.path.abspath(__file__))
    assets = os.path.join(here, "resume_assets")

    print("Building English version...")
    build_docx(EN, os.path.join(here, "Resume_NafisaIslam2026_EN.docx"), assets)
    build_pdf(EN, os.path.join(here, "Resume_NafisaIslam2026_EN.pdf"), assets)

    print("Building German version...")
    build_docx(DE, os.path.join(here, "Resume_NafisaIslam2026_DE.docx"), assets)
    build_pdf(DE, os.path.join(here, "Resume_NafisaIslam2026_DE.pdf"), assets)

    print(
        "\nLayout: tabellarischer Lebenslauf (single-column, German style).\n"
        "  - Blue accent bar at top of every page.\n"
        "  - Name + contact (left) + photo (right) header.\n"
        "  - Full-width body with blue section headings.\n"
        "  - Typeface: Inter (embedded in PDF; Word substitutes if not installed).\n"
        "  - Originals in this folder are untouched.\n"
    )
