from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def generate_modern_resume(file_path, data):
    c = canvas.Canvas(file_path, pagesize=A4)
    width, height = A4

    y = height - 50

    # Header
    c.setFont("Helvetica-Bold", 18)
    c.drawString(40, y, data.name)
    y -= 25

    c.setFont("Helvetica", 10)
    c.drawString(
        40,
        y,
        f"{data.email} | {data.phone} | {data.address}"
    )
    y -= 15
    c.drawString(40, y, f"LinkedIn: {data.linkedin}")
    y -= 30

    # Helper function for sections
    def section(title, content):
        nonlocal y
        c.setFont("Helvetica-Bold", 12)
        c.drawString(40, y, title)
        y -= 15

        c.setFont("Helvetica", 10)
        for line in content.split("\n"):
            c.drawString(50, y, line)
            y -= 14
        y -= 10

    # Sections
    section("TARGET ROLE", data.job_role)
    section("PROFESSIONAL SUMMARY", data.summary)
    section("SKILLS", data.skills)
    section("EDUCATION", data.education)
    section("PROJECTS", data.projects)
    section("ACHIEVEMENTS", data.achievements)
    section("CERTIFICATIONS", data.certifications)

    c.save()
def draw_section(c, title, content, x, y):
    c.setFont("Helvetica-Bold", 12)
    c.drawString(x, y, title)
    y -= 18

    c.setFont("Helvetica", 10)
    for line in content.split("\n"):
        c.drawString(x, y, line)
        y -= 14

    return y - 10