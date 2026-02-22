from flask import Blueprint, request, jsonify
from bson.json_util import dumps
from bson.objectid import ObjectId
from .extensions import mongo

main = Blueprint("main", __name__)

@main.route("/")
def home():
    return "Flask Server Running"

@main.route("/submit", methods=["POST"])
def submit():
    data = request.get_json()
    mongo.db.users.insert_one(data)
    return jsonify({"message": "Data saved successfully"}), 201

@main.route("/fetch-data", methods=["GET"])
def get_users():
    users = list(mongo.db.users.find({}))
    return dumps(users), 200

@main.route("/user/<id>", methods=["GET"])
def get_user(id):
    try:
        user = mongo.db.users.find_one({"_id": ObjectId(id)})
        if user:
            return dumps(user), 200
        return jsonify({"message": "User not found"}), 404
    except:
        return jsonify({"message": "Invalid ID"}), 400