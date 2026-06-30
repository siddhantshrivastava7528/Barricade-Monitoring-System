import os
import uuid

from flask import current_app


def allowed_file(filename):

    if "." not in filename:
        return False

    extension = filename.rsplit(".", 1)[1].lower()

    return extension in current_app.config["ALLOWED_EXTENSIONS"]


def generate_filename(filename):

    extension = filename.rsplit(".", 1)[1]

    return f"{uuid.uuid4().hex}.{extension}"