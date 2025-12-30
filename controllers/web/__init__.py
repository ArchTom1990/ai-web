from flask import Blueprint
from flask_restful import Api

web_bp = Blueprint('web', __name__, url_prefix='/api')  # 宝宝，这个url呢？
api = Api(web_bp)

from . import login, logout, cookie, counter, qwen_web, file_upload
