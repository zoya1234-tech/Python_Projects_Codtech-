import csv
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

# File names
DATA_FILE = "data.csv"
OUTPUT_PDF = "report.pdf"

# Read data
students = []
marks = []

with open(DATA_FILE, 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        students.append(row["Name"])
        marks.append(int(row["Marks"]))

# Analysis
total_students = len(students)
average_marks = sum(marks) / total_students
highest_marks = max(marks)
lowest_marks = min(marks)

# Create PDF
c = canvas.Canvas(OUTPUT_PDF, pagesize=A4)
width, height = A4

c.setFont("Helvetica-Bold", 16)
c.drawString(200, height - 50, "Student Performance Report")

c.setFont("Helvetica", 12)
c.drawString(50, height - 100, f"Total Students: {total_students}")
c.drawString(50, height - 130, f"Average Marks: {average_marks:.2f}")
c.drawString(50, height - 160, f"Highest Marks: {highest_marks}")
c.drawString(50, height - 190, f"Lowest Marks: {lowest_marks}")

c.drawString(50, height - 230, "Student Details:")

y = height - 260
for i in range(total_students):
    c.drawString(70, y, f"{students[i]} - {marks[i]}")
    y -= 25

c.save()

print("PDF Report Generated Successfully!")
