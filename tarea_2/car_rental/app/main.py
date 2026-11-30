import os
from dotenv import load_dotenv
from db import PgManager
from repositories.user_repository import UserRepository 
from datetime import date, datetime
from flask import Flask, request, jsonify
from models.user import User

app = Flask(__name__)

load_dotenv()

db_manager = PgManager(
    db_name='postgres',
    user=os.getenv('USER_DB'),
    password=os.getenv('PASSWORD_DB'),
    host='localhost'
)

users_repo = UserRepository(db_manager)

@app.route("/users/", methods=["GET"])
def get_users():
    users = users_repo.get_all()
    return jsonify(users), 200

@app.route("/users/", methods=["POST"])
def create_user():
    try:
        json_body_request = request.json
        new_user = User(**json_body_request)
        print("user created: ", new_user.name)
        
        new_user_id = users_repo.create_user(new_user)
        
        return jsonify(message=f"User created: {new_user.name} {new_user.last_name}, id: {new_user_id}"),201

    except (ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400
                    
    except Exception as error:
        return (
        jsonify({"error": f"Error when we try to create an user: {str(error)}"}),
        500,
    )