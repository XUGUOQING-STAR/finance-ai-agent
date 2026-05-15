from flask import Flask, request, jsonify
from extractor import extract_invoice_info

app = Flask(__name__)

@app.route("/upload", methods=["POST"])
def upload_file():

    file = request.files["file"]

    text = file.read().decode("utf-8")

    result = extract_invoice_info(text)

    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
