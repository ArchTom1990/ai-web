from flask_restful import Resource
from flask import make_response

from controllers.web import api


class CookieAPI(Resource):
    def get(self):
        resp = make_response({"msg": "cookie set"})
        resp.set_cookie("token", "12345", max_age=3600)
        return resp


api.add_resource(CookieAPI, '/cookie')
