from flask import Flask, request, send_file
import qrcode
import io
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  

@app.route("/generate", methods=["POST"])
def generate_qr():
    data = request.json.get("data")
    if not data:
        return {"error": "No data provided"}, 400

    qr_img = qrcode.make(data)
    img_io = io.BytesIO()
    qr_img.save(img_io, "PNG")
    img_io.seek(0)
    return send_file(img_io, mimetype="image/png")

if __name__ == "__main__":
    app.run(debug=True)
