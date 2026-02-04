from fastapi import APIRouter, Depends, HTTPException, status


from sqlalchemy.orm import Session

from app.config.database import get_db
from app.utils.jwt import get_current_user
from app.models.user import Customer

from app.api.v1.users.schemas import (
    SavedAddressCreateSchema,
    SavedAddressResponseSchema
)
from app.api.v1.users.services import (
    create_saved_address,
    get_saved_addresses,
    delete_saved_address
)

router = APIRouter(prefix="/location", tags=["Location"])


router = APIRouter(prefix="/user", tags=["User"])



@router.get("/autocomplete")
def autocomplete(q: str):
    return {"results": []}

@router.get("/geocode")
def geocode():
    return {}

@router.get("/reverse-geocode")
def reverse_geocode():
    return {}

@router.get("/distance-matrix")
def distance_matrix():
    return {}

@router.get("/driver/nearby")
def nearby_drivers(lat: float, lng: float):
    return {"drivers": []}




@router.post("/saved-address", response_model=SavedAddressResponseSchema)
def add_saved_address(
    data: SavedAddressCreateSchema,
    db: Session = Depends(get_db),
    current_user: Customer = Depends(get_current_user)
):
    return create_saved_address(db, current_user, data)


@router.get("/saved-addresses", response_model=list[SavedAddressResponseSchema])
def list_saved_addresses(
    db: Session = Depends(get_db),
    current_user: Customer = Depends(get_current_user)
):
    return get_saved_addresses(db, current_user)


@router.delete("/saved-address/{address_id}")
def remove_saved_address(
    address_id: int,
    db: Session = Depends(get_db),
    current_user: Customer = Depends(get_current_user)
):
    success = delete_saved_address(db, current_user, address_id)

    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Address not found"
        )

    return {"message": "Address deleted successfully"}
