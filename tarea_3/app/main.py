from flask import Flask, request, jsonify
from repositories.user_repository import UserRepository
from repositories.car_repository import CarRepository
from sqlalchemy.exc import SQLAlchemyError

app = Flask(__name__)

users_repo = UserRepository()
cars_repo = CarRepository()

# --------- Cars --------- 
@app.route("/cars", methods=["POST"])
def create_car():
    try:
        json_body = request.get_json(silent=True) or {}
        user_id = json_body.get('user_id')
        
        if user_id:
            users_repo.get_user_by_id(user_id)
            
        new_car = cars_repo.create_car(json_body)
        return jsonify(message=f"New car created. {new_car}")
            
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except (Exception, SQLAlchemyError) as error:
        return jsonify({"error": f"Error when we try to get Users: {str(error)}"}), 500

@app.route("/cars", methods=["GET"])
def get_cars():
    try:    
        cars = cars_repo.get_user_lits(request.args.to_dict())
        return jsonify(message=cars), 200
    
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except (Exception, SQLAlchemyError) as error:
        return jsonify({"error": f"Error when we try to get Users: {str(error)}"}), 500
    
@app.route("/cars/<int:car_id>", methods=["PATCH"])
def update_car(car_id: int):
    try:    
        json_body = request.get_json(silent=True) or {}
        user_id = json_body.get("user_id")
        
        if(user_id):
            users_repo.get_user_by_id(user_id)
            
        result = cars_repo.update_car_by_id(car_id, json_body)
        return jsonify(message=f"car updated: {result}")
    
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except (Exception, SQLAlchemyError) as error:
        return jsonify({"error": f"Error when we try to get Users: {str(error)}"}), 500

@app.route("/cars/<int:car_id>", methods=["DELETE"])
def delete_car(car_id: int):
    try:
        cars_repo.delete_car(car_id)
        return jsonify(message=f"Car id: {car_id} deleted!")
    
    
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except (Exception, SQLAlchemyError) as error:
        return jsonify({"error": f"Error when we try to get Users: {str(error)}"}), 500

# --------- Users --------- 

@app.route('/users', methods=['POST'])
def create_user():
    try:
        json_body_request = request.json
        new_user = users_repo.create_user(json_body_request['full_name'])
        return jsonify(message=f"New user created id: {new_user.id}, full name: {new_user.full_name}"), 201
    
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except (Exception, SQLAlchemyError) as error:
        return jsonify({"error": f"Error when we try to get Users: {str(error)}"}), 500

@app.route("/users", methods=['GET'])
def get_users():
    try:
        users = users_repo.get_all_users(request.args.to_dict())
        return jsonify(message= users), 200
    
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except (Exception, SQLAlchemyError) as error:
        return jsonify({"error": f"Error when we try to get Users: {str(error)}"}), 500

@app.route("/users/<int:user_id>", methods=["PATCH"])
def update_user(user_id: int):
    try:
        json_body = request.get_json(silent=True) or {}
        
        updated_user = users_repo.update_user(user_id, json_body)
        
        return jsonify(user=updated_user), 200
        
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except (Exception, SQLAlchemyError) as error:
        return jsonify({"error": f"Error when we try to get Users: {str(error)}"}), 500
    
@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id: int):
    try:
        users_repo.delete_user(user_id)
        return jsonify(message=f"User {user_id} deleted")
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except (Exception, SQLAlchemyError) as error:
        return jsonify({"error": f"Error when we try to get Users: {str(error)}"}), 500
    