from fpdf import FPDF

def generate_report(name, math, science, english):

    total = math + science + english
    avg = total / 3

    if avg >= 80:
        grade = "A"
    elif avg >= 60:
        grade = "B"
    elif avg >= 50:
        grade = "C"
    else:
        grade = "F"

    pdf = FPDF()
    pdf.add_page()

    # HEADER (NO EMOJIS)
    pdf.set_font("Arial", "B", 16)
    pdf.cell(200, 10, "SCHOOL REPORT CARD", ln=True, align="C")

    pdf.ln(10)

    # STUDENT INFO
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, f"Student Name: {name}", ln=True)
    pdf.cell(200, 10, f"Math: {math}", ln=True)
    pdf.cell(200, 10, f"Science: {science}", ln=True)
    pdf.cell(200, 10, f"English: {english}", ln=True)

    pdf.ln(5)

    pdf.cell(200, 10, f"Total Marks: {total}", ln=True)
    pdf.cell(200, 10, f"Average: {round(avg,2)}", ln=True)
    pdf.cell(200, 10, f"Grade: {grade}", ln=True)

    pdf.ln(5)

    # REMARKS
    if avg >= 80:
        remark = "Excellent Performance"
    elif avg >= 60:
        remark = "Good Performance"
    elif avg >= 50:
        remark = "Needs Improvement"
    else:
        remark = "Poor Performance"

    pdf.cell(200, 10, f"Remarks: {remark}", ln=True)

    filename = f"{name}_report.pdf"
    pdf.output(filename)

    return filename

    import zipfile
import os

def generate_all_reports(data):
    filenames = []

    for student in data:
        name = student[1]
        math = student[2]
        science = student[3]
        english = student[4]

        file = generate_report(name, math, science, english)
        filenames.append(file)

    zip_name = "all_reports.zip"

    with zipfile.ZipFile(zip_name, 'w') as zipf:
        for file in filenames:
            zipf.write(file)

    return zip_name