from flask_restful import Resource
from flask import session

from controllers.web import api
from controllers.web.log_ import log


class CounterAPI(Resource):

    # 基于装饰器的动态代理
    @log
    def get(self):
        count = session.get("count", 0) + 1
        session["count"] = count
        return {"count": count}


api.add_resource(CounterAPI, '/counter')
