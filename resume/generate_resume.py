#!/usr/bin/env python3
"""Generate an improved one-page resume PDF for Ronald Andrews."""

from pathlib import Path

from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas

NAVY = HexColor("#1B2A41")
STEEL = HexColor("#3D5A80")
ACCENT = HexColor("#C45C26")
RULE = HexColor("#D0D5DD")
TEXT = HexColor("#1F2933")
MUTED = HexColor("#52606D")

PAGE_W, PAGE_H = letter
LEFT = 0.5 * inch
RIGHT = PAGE_W - 0.5 * inch
CONTENT_W = RIGHT - LEFT
BOTTOM = 0.45 * inch


def draw_wrapped(c, text, x, y, max_width, font, size, leading, color=TEXT):
    c.setFont(font, size)
    c.setFillColor(color)
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = f"{current} {word}".strip()
        if c.stringWidth(trial, font, size) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    for line in lines:
        c.drawString(x, y, line)
        y -= leading
    return y


def section_header(c, title, y):
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(LEFT, y, title.upper())
    y -= 2.5
    c.setStrokeColor(ACCENT)
    c.setLineWidth(1.4)
    c.line(LEFT, y, LEFT + 1.15 * inch, y)
    c.setStrokeColor(RULE)
    c.setLineWidth(0.5)
    c.line(LEFT + 1.2 * inch, y, RIGHT, y)
    return y - 9


def job_header(c, title, company, location, dates, y):
    c.setFont("Helvetica-Bold", 8.6)
    c.setFillColor(TEXT)
    c.drawString(LEFT, y, title)
    c.setFont("Helvetica", 7.8)
    c.setFillColor(MUTED)
    c.drawRightString(RIGHT, y, dates)
    y -= 9.5
    c.setFont("Helvetica-Oblique", 7.8)
    c.setFillColor(STEEL)
    c.drawString(LEFT, y, f"{company}  |  {location}")
    return y - 8.5


def bullets(c, items, y, leading=9.4):
    bullet_indent = LEFT + 8
    text_x = LEFT + 16
    max_w = RIGHT - text_x
    for item in items:
        c.setFillColor(ACCENT)
        c.circle(bullet_indent + 2, y + 2.2, 1.15, fill=1, stroke=0)
        y = draw_wrapped(c, item, text_x, y, max_w, "Helvetica", 7.85, leading, TEXT)
        y -= 1.4
    return y - 3.2


def main():
    out = Path(__file__).resolve().parent / "Ronald_Andrews_Resume.pdf"
    c = canvas.Canvas(str(out), pagesize=letter)

    # Header
    header_h = 0.82 * inch
    c.setFillColor(NAVY)
    c.rect(0, PAGE_H - header_h, PAGE_W, header_h, fill=1, stroke=0)
    c.setFillColor(ACCENT)
    c.rect(0, PAGE_H - header_h - 0.03 * inch, PAGE_W, 0.03 * inch, fill=1, stroke=0)

    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(LEFT, PAGE_H - 0.36 * inch, "RONALD ANDREWS")
    c.setFont("Helvetica", 8.2)
    c.drawString(
        LEFT,
        PAGE_H - 0.54 * inch,
        "Controls Engineer  ·  Launch Support  ·  Industrial Automation  ·  Robotics",
    )
    c.setFont("Helvetica", 7.6)
    c.drawString(
        LEFT,
        PAGE_H - 0.70 * inch,
        "Rochester, MI 48307  ·  248.786.7670  ·  ronaldjandrews3@gmail.com",
    )

    y = PAGE_H - header_h - 0.18 * inch

    y = section_header(c, "Professional Summary", y)
    summary = (
        "Controls engineer for automotive launch and industrial automation upgrades. Hands-on with "
        "Siemens STEP 7/TIA Portal and Allen-Bradley for PLC/HMI debug, Profinet & EtherNet/IP, "
        "I/O checkout, VFD retrofits, and commissioning. Combines launch-floor troubleshooting, "
        "project delivery up to $1M, FANUC field service, and Army NCO leadership to protect uptime "
        "and leave clear handoffs."
    )
    y = draw_wrapped(c, summary, LEFT, y, CONTENT_W, "Helvetica", 7.9, 10, TEXT)
    y -= 7

    y = section_header(c, "Technical Skills", y)
    skills = [
        (
            "PLC / HMI",
            "Siemens STEP 7 & TIA Portal; Allen-Bradley Studio 5000, CompactLogix, GuardLogix, "
            "RSLogix 500/5000, PanelView, FactoryTalk ME; Beckhoff exposure",
        ),
        (
            "Networks / Drives",
            "Profinet, EtherNet/IP; PowerFlex 525/755 VFDs; I/O checkout & validation; safety interfaces",
        ),
        (
            "Robotics / Tools",
            "FANUC (field service, RoboGuide, SCARA–M-900), ABB/KUKA exposure; Fusion 360; SAP PM",
        ),
        (
            "Delivery",
            "Launch support, FAT/SAT, commissioning, panel upgrades, root-cause analysis, "
            "vendor coordination; NFPA 79 / OSHA awareness",
        ),
    ]
    label_w = 72
    for label, detail in skills:
        c.setFont("Helvetica-Bold", 7.5)
        c.setFillColor(NAVY)
        c.drawString(LEFT, y, label)
        y = draw_wrapped(
            c, detail, LEFT + label_w, y, CONTENT_W - label_w, "Helvetica", 7.5, 9.2, TEXT
        )
        y -= 1.8
    y -= 4

    y = section_header(c, "Professional Experience", y)

    y = job_header(
        c, "Launch Team Controls Engineer", "Ford Motor Company", "Michigan", "Feb 2026 – Present", y
    )
    y = bullets(
        c,
        [
            "Support new-product launch for automated lines: controls debug, program verification, commissioning support, and ramp-up issue resolution.",
            "Troubleshoot Siemens STEP 7 / TIA Portal logic, Profinet communications, station I/O, sequencers, safety interfaces, and field-device faults.",
            "Run online diagnostics and cross-references; verify sensors/actuators; drive corrective actions with maintenance, engineering, production, and vendors.",
            "Document controls changes, open issues, and handoffs; contribute to cycle-time improvement, downtime reduction, and launch readiness.",
        ],
        y,
    )

    y = job_header(
        c, "Project Manager", "Serve Electric", "Sterling Heights, MI", "Aug 2025 – Feb 2026", y
    )
    y = bullets(
        c,
        [
            "Managed automation panel upgrade projects up to $1M through design, fabrication, installation, and startup.",
            "Directed CompactLogix / GuardLogix / PanelView migrations to replace legacy systems and improve operator usability.",
            "Executed PowerFlex 525/755 VFD retrofit programs to improve motor control, reliability, and uptime across multiple lines.",
            "Led engineering, vendors, and contractors on safety-integrated upgrades, EtherNet/IP, FAT/SAT, and commissioning documentation.",
        ],
        y,
    )

    y = job_header(
        c, "Controls Engineer", "Tyson Foods Incorporated", "Warren, MI", "Feb 2024 – Aug 2025", y
    )
    y = bullets(
        c,
        [
            "Implemented automation improvements and cost/time-saving changes across production equipment (~$150M asset base).",
            "Supported Allen-Bradley Studio 5000, FactoryTalk ME, and RSLogix 500/5000; used SAP for maintenance planning and downtime reduction.",
        ],
        y,
    )

    y = job_header(
        c, "Field Service Engineer", "FANUC America Corporation", "Rochester, MI", "May 2023 – Feb 2024", y
    )
    y = bullets(
        c,
        [
            "Serviced and repaired critical robotic components to restore customer operations and reduce downtime.",
            "Provided troubleshooting, quoting, software changes, and vision-related support across varied FANUC applications.",
        ],
        y,
    )

    y = job_header(
        c, "Automation Engineer", "XPS Automation", "Rochester, MI", "Oct 2022 – May 2023", y
    )
    y = bullets(
        c,
        [
            "Designed and commissioned custom automation cells; programmed Haas/FANUC CNC and FANUC robots (SCARA–M-900) with Fusion 360, RoboGuide, and Allen-Bradley PLC software.",
            "Supported robotic spot/MIG welding and custom metal-joining processes for customer applications.",
        ],
        y,
    )

    y = job_header(
        c, "Field Service Technician", "Bollhoff North America", "Troy, MI", "Sep 2021 – Sep 2022", y
    )
    y = bullets(
        c,
        [
            "On-site diagnosis and repair with Allen-Bradley, Siemens, and Beckhoff PLCs plus FANUC and KUKA robots to reduce customer downtime.",
        ],
        y,
    )

    y = job_header(
        c, "Automation Engineer", "Henry Ford Health System", "Rochester, MI", "Jun 2017 – Sep 2021", y
    )
    y = bullets(
        c,
        [
            "Maintained uptime for critical healthcare automation and pharmaceutical robots; coordinated contractors and trained staff on safe operation.",
        ],
        y,
    )

    y = section_header(c, "Military Service", y)
    y = job_header(
        c,
        "Sergeant / Non-Commissioned Officer",
        "United States Army",
        "United States",
        "Nov 2018 – Nov 2024",
        y,
    )
    y = bullets(
        c,
        [
            "Accountable for $33M in sensitive equipment with zero accountability errors; led movements, SOPs, and training while exceeding standards.",
        ],
        y,
    )

    y = section_header(c, "Education", y)
    c.setFont("Helvetica-Bold", 7.9)
    c.setFillColor(TEXT)
    c.drawString(LEFT, y, "B.S., Electrical Engineering (In Progress)")
    c.setFont("Helvetica", 7.4)
    c.setFillColor(MUTED)
    c.drawRightString(RIGHT, y, "Oakland University  ·  Began May 2024")
    y -= 10
    c.setFont("Helvetica-Bold", 7.9)
    c.setFillColor(TEXT)
    c.drawString(LEFT, y, "A.S., Technological Sciences; A.S., Robotics / Automated Systems Technology")
    y -= 9
    c.setFont("Helvetica", 7.4)
    c.setFillColor(MUTED)
    c.drawString(LEFT, y, "Oakland Community College, Auburn Hills, MI  ·  April 2023")
    y -= 11

    y = section_header(c, "Awards & Certifications", y)
    y = draw_wrapped(
        c,
        "Phi Theta Kappa Honor Society  ·  Dean’s List  ·  Aerial Lift Certification  ·  CPR Certification",
        LEFT,
        y,
        CONTENT_W,
        "Helvetica",
        7.8,
        9.5,
        TEXT,
    )

    print(f"Final y={y:.1f} (bottom margin target >={BOTTOM:.1f})")
    if y < BOTTOM:
        print("WARNING: content below bottom margin")

    c.showPage()
    c.save()
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
