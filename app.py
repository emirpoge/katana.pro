from flask import Flask, request, render_template_string
import qrcode
import base64
from io import BytesIO
from datetime import datetime

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<title>Katana Pro QR</title>

<style>
body { background:#0d0d0d; color:white; text-align:center; font-family:Arial; }
input, button { padding:10px; margin:5px; border:none; border-radius:5px; }
button { background:red; color:white; cursor:pointer; }
a { color:cyan; }
.box { margin-top:30px; }
</style>

</head>

<body>

<h1>KATANA PRO</h1>

<a href="https://t.me/bedava_panelcik" target="_blank">
Telegram kanalımıza katılmak için tıklayın
</a>

<div class="box">
<h2>QR Kod Oluştur</h2>

<form method="POST">
<input type="text" name="data" placeholder="Link / Yazı / WiFi / Tel" required>
<br>
<button type="submit">QR Oluştur</button>
</form>
</div>

{% if qr %}
<div class="box">
<h3>QR Kodun</h3>

<img src="data:image/png;base64,{{ qr }}" width="250">

<br><br>

<a href="data:image/png;base64,{{ qr }}" download="katana_qr.png">
<button>İndir</button>
</a>

</div>
{% endif %}

<div class="box">
<h3>İstatistik</h3>
Toplam QR: {{ count }}
</div>

</body>
</html>
"""

counter = 0

@app.route("/", methods=["GET","POST"])
def index():
    global counter
    qr_img = None

    if request.method == "POST":
        data = request.form.get("data")

        if data:
            counter += 1

            qr = qrcode.make(data)
            buffer = BytesIO()
            qr.save(buffer, format="PNG")
            buffer.seek(0)

            qr_img = base64.b64encode(buffer.getvalue()).decode()

            with open("logs.txt", "a", encoding="utf-8") as f:
                f.write(f"{datetime.now()} | {request.remote_addr} | {data}\\n")

    return render_template_string(HTML, qr=qr_img, count=counter)

# 🔥 BURASI ÖNEMLİ
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)