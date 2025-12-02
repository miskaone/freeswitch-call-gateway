from pydantic import BaseModel
from datetime import datetime

class TenantBase(BaseModel):
    name: str

class TenantCreate(TenantBase):
    api_key: str

class TenantResponse(TenantBase):
    id: str
    created_at: datetime

    class Config:
        from_attributes = True
