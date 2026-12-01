import os
from dotenv import load_dotenv
from db import PgManager
from repositories.user_repository import UserRepository 
from repositories.car_repository import CarRepository
from repositories.rental_repository import RentalRepository
from datetime import date, datetime
from flask import Flask, request, jsonify
from models.user import User
from models.car import Car
from models.rental import Rental

app = Flask(__name__)

load_dotenv()

db_manager = PgManager(
    db_name='postgres',
    user=os.getenv('USER_DB'),
    password=os.getenv('PASSWORD_DB'),
    host='localhost'
)

users_repo = UserRepository(db_manager)
cars_repo = CarRepository(db_manager)
rentals_repo = RentalRepository(db_manager)

# Users
@app.route("/users/", methods=["GET"])
def get_users():
    users = users_repo.get_all()
    return jsonify(users), 200

@app.route("/users/", methods=["POST"])
def create_user():
    try:
        json_body_request = request.json
        new_user = User(**json_body_request)
        
        new_user_id = users_repo.create_user(new_user)
        
        return jsonify(message=f"User created: {new_user.name} {new_user.last_name}, id: {new_user_id}"),201

    except (ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400
                    
    except Exception as error:
        return jsonify({"error": f"Error when we try to create an user: {str(error)}"}), 500
        
# cars
@app.route("/cars/", methods=["POST"])
def create_car():
    try:
        json_body_request = request.json
        new_car = Car(**json_body_request)
        
        new_car_id = cars_repo.create_new_car(new_car)
            
        return jsonify(message=f"Car created, new car id: {new_car_id}")
    
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except Exception as error:
        return jsonify({"error": f"Error when we try to create a car: {str(error)}"}), 500
    
# rental
@app.route("/rentals/", methods=["POST"])
def create_rental():
    try:
        json_body_request = request.json
        new_rental = Rental(**json_body_request)
        
        new_rental_id = rentals_repo.create_new_rental(new_rental)
        
        return jsonify(message=f'New rental created id: {new_rental_id}'),200
    
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except Exception as error:
        return jsonify({"error": f"Error when we try to create a car: {str(error)}"}), 500
    