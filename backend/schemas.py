from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field

# --- Rack Schemas ---


class RackBase(BaseModel):
    name: str
    location_label: str
    x: int
    y: int
    height_u: int = 42


class RackCreate(RackBase):
    pass  # Data needed to create a rack


class Rack(RackBase):
    id: int
    created_at: datetime
    model_config = {"from_attributes": True}


# --- Device Schemas ---


class DeviceBase(BaseModel):
    hostname: str
    position_u: int
    device_type: str


class DeviceCreate(DeviceBase):
    rack_id: int


class Device(DeviceBase):
    id: int
    rack_id: int
    created_at: datetime
    model_config = {"from_attributes": True}
