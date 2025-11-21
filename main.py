import os
import uuid

from flask import Flask, render_template, request
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

app = Flask(__name__)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/create", methods=["GET", "POST"])
def create():
    myId = uuid.uuid1()

    if request.method == "POST":
        uniqueId = request.form.get("uuid")
        reel_description = request.form.get("text")
        for key, value in request.files.items():
            print(key, value)
            file = request.files[key]
            if file:
                filename = secure_filename(file.filename)
                if not os.path.exists(os.path.join(
                        app.config['UPLOAD_FOLDER'], uniqueId)):
                    os.mkdir(os.path.join(
                        app.config['UPLOAD_FOLDER'], uniqueId))
                file.save(os.path.join(
                    app.config['UPLOAD_FOLDER'], uniqueId, filename))
            with open(os.path.join(
                    app.config['UPLOAD_FOLDER'], uniqueId, 'desc.txt'), 'w') as f:
                f.write(reel_description)
    return render_template("create.html", myId=myId)


@app.route("/gallery")
def gallery():
    return render_template("gallery.html")


app.run(debug=True)
