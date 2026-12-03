import os
from dotenv import load_dotenv
from db import PgManager
from repositories.user_repository import UserRepository 
from repositories.car_repository import CarRepository
from repositories.rental_repository import RentalRepository
from repositories.rental_status_repository import RentalStatusRepository
from repositories.car_status_repository import CarStatusRepository
from flask import Flask, request, jsonify
from models.user import User
from models.car import Car
from models.rental import Rental
from models.car_status import CarStatus
from models.rental_status import RentalStatus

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
rental_status_repo = RentalStatusRepository(db_manager)
car_status_repo= CarStatusRepository(db_manager)

# Users
@app.route("/users/", methods=["GET"])
def get_users():
    try:
        username = request.args.get("username", type=str)
        print(f"Search by: {username}")
        users = users_repo.get_all(username)
        return jsonify(users), 200
    
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except Exception as error:
        return jsonify({"error": f"Error when we try to create a car: {str(error)}"}), 500
    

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
    
@app.route("/users/<int:user_id>/status", methods=["PATCH"])
def update_user_status(user_id):
    try:
        json_body_request = request.json
        json_body_request = request.get_json(silent=True) or {}
        user_status = {
            'active_account': json_body_request.get("active_account"),
            'user_status_id': json_body_request.get('user_status_id')
            }
        
        id = users_repo.update_user_status(user_status, user_id)
        
        return jsonify(f"User {id} updated"),200
        
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except Exception as error:
        return jsonify({"error": f"Error when we try to update the user: {str(error)}"}), 500

        
# cars
@app.route("/cars/", methods=["POST"])
def create_car():
    try:
        json_body_request = request.json
        new_car = Car(**json_body_request)
        
        new_car_id = cars_repo.create_new_car(new_car)
            
        return jsonify(message=f"Car created, new car id: {new_car_id}"), 201
    
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except Exception as error:
        return jsonify({"error": f"Error when we try to create a car: {str(error)}"}), 500
    
@app.route("/cars/", methods=["GET"])
def get_car_list():
    try:
        model_id = request.args.get("model_id", type=int)
        print(f'Model id: {model_id}')
        cars = cars_repo.get_cars(model_id)
        return jsonify(cars), 200
    
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except Exception as error:
        return jsonify({"error": f"Error when we try to create a car: {str(error)}"}), 500

@app.route("/cars/<int:car_id>/status", methods=["PATCH"])
def update_car_status(car_id):
    try:
        json_body_request = request.get_json(silent=True) or {}
        new_status = json_body_request.get("car_status_id")
        
        if new_status is None:
            return jsonify({"error": "car_status_id is required"}), 400

        updated_car_id, updated_status_id = (
            cars_repo.update_car_status_by_id(car_id, new_status)
        )

        return (
            jsonify({
                "message": "Car status updated successfully",
                "car_id": updated_car_id,
                "car_status_id": updated_status_id,
            }),
            200,
        )

    except (ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400

    except Exception as error:
        return (
            jsonify({
                "error": f"Error when trying to update car status: {str(error)}"
            }),
            500,
        )
        
# rentals
@app.route("/rentals/", methods=["GET"])
def get_rental_list():
    try: 
        car_id = request.args.get("car_id", type=int)
        rentals = rentals_repo.get_list(car_id)
        return jsonify(rentals), 200
    
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except Exception as error:
        return jsonify({"error": f"Error when we try to get the rental list: {str(error)}"}), 500

    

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
    
@app.route("/rentals/<int:rental_id>/complete", methods=["PATCH"])
def complete_rental(rental_id: int):
    try:
        rental_completed_status: RentalStatus = rental_status_repo.get_rental_status_by_description('completed')
        car_enable_status: CarStatus = car_status_repo.get_car_status_by_description('enabled')
        
        if rentals_repo.complete_rental_by_id(rental_id, rental_completed_status.id, car_enable_status.id):
            return jsonify(message=f"rental '{rental_id}' is completed")
        
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except Exception as error:
        return jsonify({"error": f"Error when we try to complete the rental: {str(error)}"}), 500
    
@app.route("/rentals/<int:rental_id>/status", methods=["PATCH"])
def change_rental_status(rental_id: int):
    try:
        json_body_request = request.json
        rent_status_description = json_body_request["rental_status_description"]
        
        print(f"step 1 description is : {rent_status_description}")
        rent_status: RentalStatus = rental_status_repo.get_rental_status_by_description(rent_status_description)
        print("step 2")
        if rentals_repo.update_rental_status(rental_id, rent_status.id):
            return jsonify(message=f"rent id '{rental_id}' update to status {rent_status_description}")
        
    
    except(ValueError, TypeError) as error:
        return jsonify({"error": f"Validation Error: {str(error)}"}), 400     
    
    except Exception as error:
        return jsonify({"error": f"Error when we try to complete the rental: {str(error)}"}), 500
    
    
        

    