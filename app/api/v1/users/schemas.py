from pydantic import BaseModel

class SavedAddressCreateSchema(BaseModel):
    label: str
    address: str
    latitude: float
    longitude: float


class SavedAddressResponseSchema(BaseModel):
    id: int
    label: str
    address: str
    latitude: float
    longitude: float

    class Config:
        from_attributes = True
