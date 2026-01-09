from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def generate_classic_resume(file_path, data):
    c = canvas.Canvas(file_path, pagesize=A4)
    width, height = A4

    margin = 40
    y = height - 50

    # NAME
    c.setFont("Helvetica-Bold", 18)
    c.drawString(margin, y, data.name)
    y -= 25

    # CONTACT
    c.setFont("Helvetica", 10)
    c.drawString(margin, y, f"{data.email} | {data.phone} | {data.linkedin}")
    y -= 30

    # SECTIONS
    y = draw_section(c, "PROFESSIONAL SUMMARY", data.summary, margin, y)
    y = draw_section(c, "SKILLS", data.skills, margin, y)
    y = draw_section(c, "PROJECTS", data.projects, margin, y)
    y = draw_section(c, "ACHIEVEMENTS", data.achievements, margin, y)
    y = draw_section(c, "EDUCATION", data.education, margin, y)
    y = draw_section(c, "CERTIFICATIONS", data.certifications, margin, y)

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