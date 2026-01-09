from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from textwrap import wrap

# 🔧 TEXT WRAP HELPER (VERY IMPORTANT)
def wrap_text(text, max_chars=45):
    if not text:
        return ""
    return "\n".join(wrap(text, max_chars))


def generate_two_column_resume(file_path, data):
    c = canvas.Canvas(file_path, pagesize=A4)
    width, height = A4

    # Margins & columns
    left_x = 40
    right_x = width / 2 + 20
    top_y = height - 50

    # ================= HEADER =================
    c.setFont("Helvetica-Bold", 18)
    c.drawString(left_x, top_y, data.name)

    y = top_y - 25
    c.setFont("Helvetica", 10)
    c.drawString(left_x, y, data.email)
    y -= 14
    c.drawString(left_x, y, data.phone)
    y -= 14
    c.drawString(left_x, y, data.address)
    y -= 14
    c.drawString(left_x, y, f"LinkedIn: {data.linkedin}")

    # ================= LEFT COLUMN =================
    left_y = y - 30

    def left_section(title, content):
        nonlocal left_y
        c.setFont("Helvetica-Bold", 11)
        c.drawString(left_x, left_y, title)
        left_y -= 14

        c.setFont("Helvetica", 9)
        wrapped = wrap_text(content, 40)
        for line in wrapped.split("\n"):
            c.drawString(left_x, left_y, line)
            left_y -= 12

        left_y -= 10

    left_section("SKILLS", data.skills)
    left_section("EDUCATION", data.education)
    left_section("CERTIFICATIONS", data.certifications)

    # ================= RIGHT COLUMN =================
    right_y = top_y - 70

    def right_section(title, content):
        nonlocal right_y
        c.setFont("Helvetica-Bold", 11)
        c.drawString(right_x, right_y, title)
        right_y -= 14

        c.setFont("Helvetica", 9)
        wrapped = wrap_text(content, 50)
        for line in wrapped.split("\n"):
            c.drawString(right_x, right_y, line)
            right_y -= 12

        right_y -= 12

    right_section("TARGET ROLE", data.job_role)
    right_section("PROFESSIONAL SUMMARY", data.summary)
    right_section("PROJECTS", data.projects)
    right_section("ACHIEVEMENTS", data.achievements)

    c.save()