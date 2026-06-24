from flask import Flask, render_template, request
from parser import extract_resume_data
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/", methods=["GET", "POST"])
def home():
    data = None

    if request.method == "POST":
        file = request.files["resume"]

        if file:
            filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            file.save(filepath)

            data = extract_resume_data(filepath)

    return render_template("index.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)
    