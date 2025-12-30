from flask_restful import Resource
from flask import session

from controllers.web import api


class LogoutAPI(Resource):

    def get(self):
        session.pop("user", None)
        return {"msg": "logout success"}


api.add_resource(LogoutAPI, '/logout')
