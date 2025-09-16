import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Home page with upload form
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        if "file" not in request.files:
            return "No file selected"
        file = request.files["file"]
        if file.filename == "":
            return "No file selected"
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(filepath)
        return redirect(url_for("gallery"))
    return render_template("index.html")

# Gallery page
@app.route("/gallery")
def gallery():
    images = os.listdir(app.config["UPLOAD_FOLDER"])
    return render_template("gallery.html", images=images)

if __name__ == "__main__":
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    app.run(debug=True)
