import csv
from reportlab.pdfgen import canvas

with open("data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Marks"])
    writer.writerow(["Tabassum", 225])

pdf = canvas.Canvas("report.pdf")
pdf.drawString(100, 750, "Student Report")
y = 720
with open("data.csv", "r", newline="") as f:
    for row in csv.reader(f):
        pdf.drawString(100, y, " - ".join(row))
        y -= 30
pdf.save()
print("PDF Report Created")
