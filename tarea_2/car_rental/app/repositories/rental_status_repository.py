from db import PgManager
from helpers.sql_loader import load_sql
from helpers.validations import is_valid_string
from models.rental_status import RentalStatus


class RentalStatusRepository:
    def __init__(self, db_manager: PgManager):
        self.db_manager = db_manager

    def get_rental_status_by_description(self, description: str) -> RentalStatus:
        if not is_valid_string(description):
            raise ValueError("Description should be a valid string")

        query = load_sql("get_rental_status_by_description.sql")
        params = (description.strip(),)
        result = self.db_manager.execute_query(query, params)

        if not result:
            raise ValueError(f"Rental status '{description}' is not registered in our database")

        row = result[0]
        return RentalStatus(row[0], row[1])
