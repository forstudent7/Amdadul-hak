import csv
from reportlab.pdfgen import canvas

with open("student.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Marks"])
    writer.writerow(["Rahim", 85])
    writer.writerow(["Karim", 90])

pdf = canvas.Canvas("report.pdf")
pdf.drawString(100, 750, "Student Report")

with open("student.csv", "r") as f:
    reader = csv.reader(f)
    y = 700

    for row in reader:
        pdf.drawString(100, y, " ".join(row))
        y -= 30

pdf.save()
print("PDF Report Created")
```[cite: 9]