import qrcode
import barcode
from barcode.writer import ImageWriter
from pyzbar.pyzbar import decode
from PIL import Image

# Generate QR Code
qr = qrcode.make("Hello Python")
qr.save("qrcode.png")

# Generate Barcode
code = barcode.get(
    "code128", "123456789",
    writer=ImageWriter()
)
code.save("barcode")

# Decode QR Code
img = Image.open("qrcode.png")
result = decode(img)

for data in result:
    print(data.data.decode())

print("QR Code and Barcode Created")
```[cite: 10]