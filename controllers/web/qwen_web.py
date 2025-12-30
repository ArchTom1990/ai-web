from flask_restful import Resource
from flask import request, Response, stream_with_context
from controllers.web import api
from core.llm.init import llm_client


class ChatStreamAPI(Resource):

    def post(self):
        # data = request.get_json()
        # messages = data.get("messages", [])

        messages = [
            {"role": "user", "content": "你是谁？"}
        ]

        def generate():
            for token in llm_client.stream_chat(messages):
                yield token

        return Response(
            stream_with_context(generate()),
            mimetype="text/plain"
        )


api.add_resource(ChatStreamAPI, "/chat/stream")
