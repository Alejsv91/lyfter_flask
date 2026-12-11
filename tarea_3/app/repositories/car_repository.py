from db.database import SessionLocal
from sqlalchemy.exc import SQLAlchemyError
from db.models import Car
from typing import Any
from sqlalchemy import select
from helpers.queries_helper import apply_filters, apply_update_fields

class CarRepository:
    def to_dict(self, car: Car) -> dict:
        return {
            "id": car.id,
            "license_plate": car.license_plate,
            "user_id": car.user_id            
        }
        
    def get_car_by_id(self, id: int) -> Car:
        with SessionLocal() as session:
            stmt = select(Car).where(Car.id == id)
            car: Car = session.scalar(stmt)
            
            if car is None:
                raise ValueError(f"Car id: {id} not found")
            
            return car
        
    def create_car(self, json_body: dict[str, Any]) -> dict[str, Any]:
        license_plate = json_body.get("license_plate")
        user_id = json_body.get("user_id")

        if not isinstance(license_plate, str) or not license_plate.strip():
            raise ValueError("License plate is required and cannot be empty")

        if user_id is not None and (isinstance(user_id, bool) or not isinstance(user_id, int)):
            raise ValueError("user_id must be None or a valid int")

        with SessionLocal() as session:
            try:
                new_car = Car(
                    license_plate=license_plate.strip(),
                    user_id=user_id
                )
                session.add(new_car)
                session.commit()
                session.refresh(new_car)

                return self.to_dict(new_car)
                
            except SQLAlchemyError:
                session.rollback()
                raise
            
    def get_user_lists(self, filters: dict[str, any]):
        ALLOWED_FILTERS = {
            "id": (Car.id, int),
            "license_plate": (Car.license_plate, str),
            "user_id": (Car.user_id)
        }
        
        with SessionLocal() as session:
            if not filters:
                stmt = select(Car)
            else:
                stmt = apply_filters(ALLOWED_FILTERS, filters, Car)
            
            stmt = stmt.order_by(Car.id)
            
            cars = list(session.scalars(stmt).all())
            cars_data =  [self.to_dict(car) for car in cars]
            
            return cars_data
        
    def update_car_by_id(self, car_id: int, json_body: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(json_body, dict):
            raise ValueError("Body should be a dictionary")

        ALLOWED_FIELDS = {
            "license_plate": str,
            "user_id": int
        }

        with SessionLocal() as session:
            try:
                stmt = select(Car).where(Car.id == int(car_id))
                car = session.scalar(stmt)

                if car is None:
                    raise ValueError(f"Car with id {car_id} not found")

                apply_update_fields(ALLOWED_FIELDS, json_body, car)
                session.commit()
                session.refresh(car)

                return self.to_dict(car)

            except SQLAlchemyError:
                session.rollback()
                raise
            
    def delete_car(self, car_id: int) -> bool:
        with SessionLocal() as session:
            try:
                car = session.get(Car, car_id)
                if not car:
                    raise ValueError(f"car id: {car_id} not found!")
                
                session.delete(car)
                session.commit()
                return True
            
            except SQLAlchemyError as e:
                session.rollback()
                raise
                    

