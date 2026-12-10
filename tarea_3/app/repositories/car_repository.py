from db.database import SessionLocal
from sqlalchemy.exc import SQLAlchemyError
from db.models import Car
from typing import Any

class CarRepository:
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

                return {
                    "id": new_car.id,
                    "license_plate": new_car.license_plate,
                    "user_id": new_car.user_id
                }
                
            except SQLAlchemyError:
                session.rollback()
                raise
