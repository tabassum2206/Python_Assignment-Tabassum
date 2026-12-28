import qrcode
import barcode
from barcode.writer import ImageWriter

qr = qrcode.make("Tabassum")
qr.save("tabassum_qr.png")

code = barcode.get("code128", "1234567890", writer=ImageWriter())
code.save("tabassum_barcode")
print("QR code and Barcode Created")
