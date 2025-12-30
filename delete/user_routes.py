from app import app
from flask import request, jsonify

users = {}


@app.route('/user', methods=['POST'])
def create_user():
    data = request.json
    uid = str(len(users) + 1)
    users[uid] = data
    return jsonify({"id": uid, "user": data})


@app.route('/user/<uid>', methods=['GET'])
def get_user(uid):
    return jsonify(users.get(uid, {}))


@app.route('/user/<uid>', methods=['PUT'])
def update_user(uid):
    data = request.json
    users[uid] = data
    return jsonify({"id": uid, "user": data})


@app.route('/user/<uid>', methods=['DELETE'])
def delete_user(uid):
    users.pop(uid, None)
    return jsonify({"deleted": uid})
