from sqlalchemy.orm import Session
from app.models.user import SavedAddress, Customer

def create_saved_address(db: Session, user: Customer, data):
    address = SavedAddress(
        customer_id=user.id,
        label=data.label,
        address=data.address,
        latitude=data.latitude,
        longitude=data.longitude
    )
    db.add(address)
    db.commit()
    db.refresh(address)
    return address


def get_saved_addresses(db: Session, user: Customer):
    return db.query(SavedAddress).filter(
        SavedAddress.customer_id == user.id
    ).all()


def delete_saved_address(db: Session, user: Customer, address_id: int):
    address = db.query(SavedAddress).filter(
        SavedAddress.id == address_id,
        SavedAddress.customer_id == user.id
    ).first()

    if not address:
        return False

    db.delete(address)
    db.commit()
    return True
