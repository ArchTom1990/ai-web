from flask_restful import Resource
from flask import request, session

from controllers.web import api


class LoginAPI(Resource):
    def get(self):
        data = request.get_json()
        user = data.get("user")
        pwd = data.get("pwd")
        if user == "admin" and pwd == "123":
            session["user"] = user
            return {"msg": "login success"}, 200
        return {"msg": "invalid credentials"}, 401


api.add_resource(LoginAPI, '/login')
