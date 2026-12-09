from flask import Flask, request, jsonify
from repositories.user_repository import UserRepository

app = Flask(__name__)

users_repo = UserRepository()

@app.route('/users', methods=['POST'])
def create_user():
    try:
        json_body_request = request.json
        new_user = users_repo.create_user(json_body_request['full_name'])
        return jsonify(message=f"New user created id: {new_user.id}, full name: {new_user.full_name}"), 201
    except:
        return jsonify(message=f"An internal error happened")

@app.route("/users", methods=['GET'])
def get_users():
    try:
        json_body_request = request.json
        users = users_repo.get_all_users()
        return jsonify(message= users), 200

    except Exception as error:
        return jsonify(message= f"An error happended: {error}"), 500
        
        