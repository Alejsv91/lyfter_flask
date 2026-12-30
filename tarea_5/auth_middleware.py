from functools import wraps
from flask import g, jsonify, request

from repositories.user_repository import UserRepository

user_repository = UserRepository()

def require_roles(jwt_manager, *allowed_roles):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            auth_header = request.headers.get("Authorization", "")
            parts = auth_header.split()

            if len(parts) != 2 or parts[0] != "Bearer":
                return jsonify(error="Authorization header must be 'Bearer <token>'"), 401

            decoded = jwt_manager.decode_token(parts[1], expected_type="access")
            if decoded is None:
                return jsonify(error="Invalid or expired access token"), 401
            print("getting user with role")
            user = user_repository.get_with_role(decoded["id"])
            if user is None:
                return jsonify(error="User not found"), 401
            print("Validate current role is allowed")
            if user["role_description"] not in allowed_roles:
                return jsonify(error="Forbidden: insufficient permissions"), 403

            print("Creating Current User")
            g.current_user = user
            print("returning")
            return func(*args, **kwargs)

        return wrapper

    return decorator
