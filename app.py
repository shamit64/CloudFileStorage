from flask import Flask, request, render_template, send_from_directory, redirect, url_for, abort
from werkzeug.utils import secure_filename
import os
from datetime import datetime

app = Flask(__name__)

UPLOAD_FOLDER = os.path.abspath("uploads")
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Reject uploads larger than 25 MB (Flask answers with 413 Request Entity Too Large)
app.config["MAX_CONTENT_LENGTH"] = 25 * 1024 * 1024

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def safe_path(filename):
    """Return the absolute path of a file directly inside UPLOAD_FOLDER, or None
    if the name tries to point anywhere else (for example "../app.py")."""
    if not filename or filename in (".", "..") or os.path.basename(filename) != filename:
        return None
    path = os.path.abspath(os.path.join(UPLOAD_FOLDER, filename))
    if os.path.dirname(path) != UPLOAD_FOLDER:
        return None
    return path


@app.route("/")
def index():
    files = []

    for filename in os.listdir(UPLOAD_FOLDER):
        filepath = os.path.join(UPLOAD_FOLDER, filename)

        if os.path.isfile(filepath):
            size = os.path.getsize(filepath)
            modified = os.path.getmtime(filepath)

            files.append({
                "name": filename,
                "size": round(size / 1024, 2),
                "date": datetime.fromtimestamp(modified).strftime("%Y-%m-%d %H:%M:%S")
            })

    return render_template("index.html", files=files)


@app.route("/upload", methods=["POST"])
def upload_file():

    if "file" not in request.files:
        return "No file selected", 400

    file = request.files["file"]

    if file.filename == "":
        return "No file selected", 400

    # Never trust the name the browser sends: "../app.py" becomes "app.py"
    filename = secure_filename(file.filename)

    if not filename:
        return "Invalid file name", 400

    file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

    return redirect(url_for("index"))


@app.route("/download/<filename>")
def download_file(filename):

    # send_from_directory already refuses paths outside the folder
    return send_from_directory(
        app.config["UPLOAD_FOLDER"],
        filename,
        as_attachment=True
    )


# POST only: a plain link (or a link preview, or a crawler) can no longer delete files
@app.route("/delete/<filename>", methods=["POST"])
def delete_file(filename):

    filepath = safe_path(filename)

    if filepath is None:
        abort(400)

    if os.path.isfile(filepath):
        os.remove(filepath)

    return redirect(url_for("index"))


@app.errorhandler(413)
def too_large(error):
    return "File is too large. The limit is 25 MB.", 413


if __name__ == "__main__":
    # Debug mode lets anyone who can reach the app run code on your machine,
    # so it stays off unless you turn it on yourself: FLASK_DEBUG=1 python app.py
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
