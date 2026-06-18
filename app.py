from flask import Flask, render_template, request
import qrcode
from io import BytesIO
import base64

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    qr_code_b64 = None
    link = ""
    if request.method == 'POST':
        link = request.form.get('link')
        if link:
            # Generate QR code
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_H,
                box_size=10,
                border=4,
            )
            qr.add_data(link)
            qr.make(fit=True)
            
            # Using transparent background to blend nicely with the glassmorphism card
            img = qr.make_image(fill_color="#ffffff", back_color="transparent")
            img_io = BytesIO()
            img.save(img_io, 'PNG')
            img_io.seek(0)
            
            # Convert to base64 to embed directly in HTML
            qr_code_b64 = base64.b64encode(img_io.getvalue()).decode('utf-8')
            
    return render_template('index.html', qr_code=qr_code_b64, link=link)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
