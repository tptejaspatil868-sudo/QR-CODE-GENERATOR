from io import BytesIO
from urllib.parse import quote
from flask import Flask, request, send_file
import qrcode

app = Flask(__name__)

@app.get("/")
def home():
    upi_id = request.args.get("upi", "").strip()
    name = request.args.get("name", "Recipient").strip()
    if not upi_id:
        return """
        <h2>UPI QR Generator</h2>
        <form method="get">
          <input name="upi" placeholder="example@oksbi" required>
          <input name="name" placeholder="Display Name">
          <button type="submit">Generate QR</button>
        </form>
        """
    url = f"upi://pay?pa={upi_id}&pn={quote(name)}&cu=INR"
    img = qrcode.make(url)
    buf = BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return send_file(buf, mimetype="image/png")