import qrcode

data=input("Enter the text").strip()
filename=input("Enter the name of the file").strip()
qr=qrcode.QRCode(box_size=10, border=5)
qr.add_data(data)
image=qr.make_image(fill_color="black", back_color="white")
image.save(filename)
print("QR code generated successfully")