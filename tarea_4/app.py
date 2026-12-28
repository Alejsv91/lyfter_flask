from flask import Flask, request, jsonify, g

from repositories.user_repository import user_repository
from repositories.product_repository import product_repository
from jwt_manager import JWTManager
from sqlalchemy.exc import SQLAlchemyError
from pathlib import Path
from jwt_manager import JWTManager
from auth_middleware import require_roles
from utils.validations import require_float, require_int, require_str
from utils.query_filters import parse_query_filters, PRODUCT_FILTER_PARSERS, INVOICE_FILTER_PARSERS
from models.sell_item import SellItem
from utils.products import parse_sell_items
from services.invoice_service import invoice_service
from typing import Any
from werkzeug.exceptions import NotFound

app = Flask("user-service")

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

# invoices
@app.route("/sells", methods=["POST"])
@require_roles(jwt_manager, "customer", "admin")
def create_invoices():
    try:
        json_body = request.get_json(silent=True)
        items: list[SellItem] = parse_sell_items(json_body)
        user = g.current_user
        invoice_id = invoice_service.create_invoice(user_id=user.id, items=items)
        return jsonify(message=f"Invoice created: {invoice_id}"), 200
    
    except (LookupError) as error:
        return jsonify({"error": f"Product are not registered in our db"}), 404
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    except (Exception, SQLAlchemyError) as error:
        return jsonify({"error": f"Error when we try to create a invoice: {str(error)}"}), 500
    
@app.route("/invoices", methods=["GET"])
@require_roles(jwt_manager, "customer", "admin")
def get_invoices():
    try:
        user = g.current_user
        current_user_id = int(user.id)

        filters: dict[str, Any] = parse_query_filters(
            request.args, INVOICE_FILTER_PARSERS
        )

        if user.role_description == "customer":
            requested_user_id = filters.get("user_id")

            if requested_user_id is None:
                filters["user_id"] = current_user_id
            elif requested_user_id != current_user_id:
                return (
                    jsonify(
                        {
                            "error": "Customers are not allowed to fetch invoices from other customers!"
                        }
                    ),
                    403,
                )

        result = invoice_service.get_invoice_info(filters)
        return jsonify(message=result), 200

    except (ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400
    except SQLAlchemyError as error:
        return jsonify({"error": f"Error when retrieving invoices: {str(error)}"}), 500
    except Exception as error:
        return jsonify({"error": f"Unexpected error retrieving invoices: {str(error)}"}), 500

# products
@app.route("/products", methods=["POST"])
@require_roles(jwt_manager, "admin")
def create_product():
    try:
        data = request.get_json()
        name = require_str(data.get("name"), "name")
        price = require_float(data.get("price"), "price")
        quantity = require_int(data.get("quantity"), "quantity")
        
        new_product = product_repository.create_product(name, price, quantity)
        return jsonify(message=f"new product added! Product id: {new_product}"), 200
        
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except (Exception, SQLAlchemyError) as error:
        return jsonify({"error": f"Error when we try to create a product: {str(error)}"}), 500
    
@app.route("/products/<int:product_id>", methods=["GET"])
@require_roles(jwt_manager, "admin")
def get_product_by_id(product_id: int):
    try:
        result = product_repository.get_product_by_id(product_id)
        if not result:
            return jsonify({"error": f"Product not found"}), 404
        else:
            return jsonify(message=result)
    
    except (ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400
    except SQLAlchemyError as error:
        return jsonify({"error": f"Error when retrieving products: {str(error)}"}), 500
    except Exception as error:
        return jsonify({"error": f"Unexpected error retrieving products: {str(error)}"}), 500

@app.route("/products", methods=["GET"])
@require_roles(jwt_manager, "admin")
def get_products():
    try:
        filters = parse_query_filters(request.args, PRODUCT_FILTER_PARSERS)
        products = product_repository.get_products(filters=filters)
        return jsonify(message=products), 200
    
    except(NotFound) as error:
        return jsonify({"error": f"Not found Error: {str(error)}"}), 404
    except (ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400
    except SQLAlchemyError as error:
        return jsonify({"error": f"Error when retrieving products: {str(error)}"}), 500
    except Exception as error:
        return jsonify({"error": f"Unexpected error retrieving products: {str(error)}"}), 500
    
@app.route("/products/<int:product_id>", methods=["PATCH"])
@require_roles(jwt_manager, "admin")
def update_product(product_id: int):
    try:
        data = request.get_json()
        product = product_repository.update_product(product_id, data)
        return jsonify(message=f"Product updated {product}"), 200
    except (LookupError) as error:
        return jsonify({"error": f"Product are not registered in our db"}), 404
    except (ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400
    except SQLAlchemyError as error:
        return jsonify({"error": f"Error when retrieving products: {str(error)}"}), 500
    except Exception as error:
        return jsonify({"error": f"Unexpected error retrieving products: {str(error)}"}), 500
        
@app.route("/products/<int:product_id>", methods=["DELETE"])
@require_roles(jwt_manager, "admin")
def delete_product(product_id: int):
    try:
        result = product_repository.delete_product(product_id)
        if result:
            return jsonify(f"Product {product_id} deleted!"), 204
        
    except (LookupError) as error:
        return jsonify({"error": f"Product are not registered in our db"}), 404    
    except (ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400
    except SQLAlchemyError as error:
        return jsonify({"error": f"Error when retrieving products: {str(error)}"}), 500
    except Exception as error:
        return jsonify({"error": f"Unexpected error retrieving products: {str(error)}"}), 500        

# auth
@app.route("/liveness")
def liveness():
    return jsonify(message="Service is running")

@app.route("/register", methods=["POST"])
def register():
    try:
        data = request.get_json()
        email = data.get("email")
        password_hash = data.get("password_hash")
        role_id = data.get("role_id")

        if email is None or password_hash is None or role_id is None:
            return jsonify(error="email, password and role_id are required"), 400

        new_user = user_repository.create(email, password_hash, role_id)
        access_token, refresh_token = jwt_manager.generate_tokens(new_user.id)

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
        password_hash = data.get("password_hash")

        if email is None or password_hash is None:
            return jsonify(error="email and password_hash are required"), 400

        user = user_repository.get_by_credentials(email, password_hash)
        if user is None:
            return jsonify(error="Invalid username or password"), 401

        access_token, refresh_token = jwt_manager.generate_tokens(user.id)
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

    user = user_repository.get_by_id(decoded["id"])
    if user is None:
        return jsonify(error="User not found"), 404

    return jsonify(id=user.id, username=user.email)


@app.route("/refresh", methods=["POST"])
def refresh():
    data = request.get_json()
    refresh_token = data.get("refresh_token")

    if refresh_token is None:
        return jsonify(error="Refresh token is required"), 400

    decoded = jwt_manager.decode_token(refresh_token, "refresh")
    if decoded is None:
        return jsonify(error="Invalid or expired refresh token"), 401

    user = user_repository.get_by_id(decoded["id"])
    if user is None:
        return jsonify(error="User not found"), 404

    access_token, new_refresh_token = jwt_manager.generate_tokens(user.id)
    return jsonify(access_token=access_token, refresh_token=new_refresh_token)


if __name__ == "__main__":
    app.run(debug=True)