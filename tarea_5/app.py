from flask import Flask, jsonify, request
from repositories.fruit_repository import FruitRepository
from repositories.user_repository import UserRepository
from auth_middleware import require_roles
from sqlalchemy.exc import SQLAlchemyError
from jwt_manager import JWTManager
from pathlib import Path
from typing import Any

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
PRIVATE_KEY = (BASE_DIR / "keys" / "private.pem").read_text(encoding="utf-8")
PUBLIC_KEY = (BASE_DIR / "keys" / "public.pem").read_text(encoding="utf-8")

jwt_manager = JWTManager(
    private_key=PRIVATE_KEY,
    public_key=PUBLIC_KEY,
    algorithm="RS256",
    access_expiration=900,
    refresh_expiration=604800,
)

fruits_repo = FruitRepository()
users_repo = UserRepository()

@app.route("/fruits", methods=["POST"])
@require_roles(jwt_manager, "admin")
def create_fruits():
    try:
        json_body = request.get_json(silent=True) or {}
        fruit = fruits_repo.create_fruit(json_body)
        return jsonify({"Fruit created": fruit}), 200
        
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except (Exception, SQLAlchemyError) as error:
        return jsonify({"error": f"Error when we try to create address: {str(error)}"}), 500

@app.route("/fruits/<int:fruit_id>", methods=["GET"])
@require_roles(jwt_manager, "admin", "customer")
def get_fruits(fruit_id: int):
    try:
        fruit: dict[str, Any] = fruits_repo.get_fruit_by_id(fruit_id)
        return jsonify({"fruit": fruit})
    
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except (Exception, SQLAlchemyError) as error:
        return jsonify({"error": f"Error when we try to create address: {str(error)}"}), 500
        
    
# auth
@app.route("/liveness")
def liveness():
    return jsonify(message="Service is running")

@app.route("/register", methods=["POST"])
def register():
    try:
        data = request.get_json()
        email = data.get("email")
        password = data.get("password")
        role_id = data.get("role_id")

        if email is None or password is None or role_id is None:
            return jsonify(error="email, password and role_id are required"), 400

        new_user: dict[str, Any] = users_repo.create(email, password, role_id)
        access_token, refresh_token = jwt_manager.generate_tokens(new_user.get("id"))

        return jsonify(access_token=access_token, refresh_token=refresh_token), 201
    
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except (Exception, SQLAlchemyError) as error:
        return jsonify({"error": f"Error when we try to register the user: {str(error)}"}), 500

@app.route("/login", methods=["POST"])
def login():
    try:
        data = request.get_json()
        email = data.get("email")
        password = data.get("password")

        if email is None or password is None:
            return jsonify(error="email and password are required"), 400

        user: dict[str, Any] = users_repo.get_by_credentials(email, password)
        if user is None:
            return jsonify(error="Invalid username or password"), 401
        access_token, refresh_token = jwt_manager.generate_tokens(user["id"])
        return jsonify(access_token=access_token, refresh_token=refresh_token)
    
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except (Exception, SQLAlchemyError) as error:
        return jsonify({"error": f"Error when we try to register the user: {str(error)}"}), 500

@app.route("/me")
def me():
    token = request.headers.get("Authorization")
    if token is None:
        return jsonify(error="Missing Authorization header"), 401

    token = token.replace("Bearer ", "")
    decoded = jwt_manager.decode_token(token, "access")
    if decoded is None:
        return jsonify(error="Invalid or expired access token"), 401

    user: dict[str, Any] = users_repo.get_by_id(decoded["id"])
    print("--- User is: ", user)
    if user is None:
        return jsonify(error="User not found"), 404

    return jsonify(id=user["id"], username=user["email"])


@app.route("/refresh", methods=["POST"])
def refresh():
    data = request.get_json()
    refresh_token = data.get("refresh_token")

    if refresh_token is None:
        return jsonify(error="Refresh token is required"), 400

    decoded = jwt_manager.decode_token(refresh_token, "refresh")
    if decoded is None:
        return jsonify(error="Invalid or expired refresh token"), 401

    user: dict[str, Any] = users_repo.get_by_id(decoded["id"])
    if user is None:
        return jsonify(error="User not found"), 404

    access_token, new_refresh_token = jwt_manager.generate_tokens(user["id"])
    return jsonify(access_token=access_token, refresh_token=new_refresh_token)


if __name__ == "__main__":
    app.run(debug=True)