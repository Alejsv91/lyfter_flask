from db.models import Address
from typing import Any
from db.database import SessionLocal
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import select
from helpers.queries_helper import apply_filters, apply_update_fields

class AddressRepository:
    def to_dict(self, address: Address) -> dict:
        return {
            "id": address.id,
            "description": address.description,
            "user_id": address.user_id
        }
        
    def create_address(self, json_body: dict[str, Any]) -> dict:
        description = json_body.get("description")
        user_id = json_body.get("user_id")
        
        if not isinstance(description, str) or not description.strip():
            raise ValueError("Address shoud be a valid str and not empty")
        
        if not isinstance(user_id, int):
            raise ValueError("User id should be a valid int")
        
        with SessionLocal() as session:
            try:
                new_address = Address(description=description.strip(), 
                                      user_id=user_id)
                session.add(new_address)
                session.commit()
                session.refresh(new_address)
                
                return self.to_dict(new_address)
        
            except SQLAlchemyError:
                session.rollback()
                raise
            
    def get_addresses(self, filters: dict[dict, Any]) -> list: 
        ALLOWED_FILTERS = {
            "id": (Address.id, int),
            "description": (Address.description, str),
            "user_id": (Address.user_id, int)
        }
        
        with SessionLocal() as session:
            if not filters:
                stmt = select(Address)
            else:
                stmt = apply_filters(ALLOWED_FILTERS, filters, Address)
                
            stmt = stmt.order_by(Address.id)
            
            addresses = list(session.scalars(stmt).all())
            addresses_data = [self.to_dict(address) for address in addresses]
            
            return addresses_data
    
    def update_address_by_id(self, address_id: int, json_body: dict[str, Any]) -> dict[str, Any]:
        print("Starting update")
        if not isinstance(json_body, dict):
            raise ValueError("Body should be a dictionary")
        
        ALLOWED_FIELDS = {
            "description": str,
            "user_id": int
        }
        
        with SessionLocal() as session:
            try:
                stmt = select(Address).where(Address.id == int(address_id))
                address = session.scalar(stmt)
                
                if address is None:
                    raise ValueError(f"Address id {address_id} not found")
                
                print("updating")
                apply_update_fields(ALLOWED_FIELDS, json_body, address)
                session.commit()
                session.refresh(address)
                
                return self.to_dict(address)
            
            except SQLAlchemyError:
                session.rollback()
                raise
    
    def delete_address(self, address_id: int) -> bool:
        with SessionLocal() as session:
            try:
                address = session.get(Address, address_id)
                
                if not address:
                    raise ValueError(f"Address id: {address_id} not found!")
                
                session.delete(address)
                session.commit()
                return True
                
            except SQLAlchemyError as e:
                session.rollback()
                raise
            
    