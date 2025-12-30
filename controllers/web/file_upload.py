import os
import uuid

from flask import request, jsonify
from flask_restful import Resource

from controllers.web import api

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


class ImageUploadAPI(Resource):
    def post(self):
        file = request.files.get("file")
        if not file:
            return {"error": "未上传文件"}, 400

        if not file.mimetype.startswith("image/"):
            return {"error": "只允许图片"}, 400

        ext = file.filename.rsplit(".", 1)[-1]
        filename = f"{uuid.uuid4()}.{ext}"
        path = os.path.join(UPLOAD_DIR, filename)
        file.save(path)

        return jsonify({
            "filename": filename,
            "size": os.path.getsize(path)
        })


api.add_resource(ImageUploadAPI, '/image')
