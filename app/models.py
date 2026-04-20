from pydantic import BaseModel, Field
from typing import List


class Truck(BaseModel):
    id: str
    max_weight_lbs: int = Field(gt=0)
    max_volume_cuft: int = Field(gt=0)


class Order(BaseModel):
    id: str
    payout_cents: int = Field(ge=0)
    weight_lbs: int = Field(gt=0)
    volume_cuft: int = Field(gt=0)
    origin: str
    destination: str
    pickup_date: str
    delivery_date: str
    is_hazmat: bool


class OptimizeRequest(BaseModel):
    truck: Truck
    orders: List[Order]