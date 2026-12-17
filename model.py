from datetime import date
from enum import Enum
from typing import List, Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator, model_validator

class Course(str,Enum):
    python="python"
    java="java"
    data_science="data_science"

class Address(BaseModel):
    city: str = Field(..., min_length=2, max_length=50)
    pincode: str = Field(..., pattern=r"^[1-9][0-9]{5}$", description="6 digit pincode")

class StudentCreate(BaseModel):
    model_config=ConfigDict(str_strip_whitespace=True,extra="forbid")
    name: str = Field(..., min_length=3, max_length=50)
    age: int = Field(..., ge=18, le=60)
    email:EmailStr
    phone: str = Field(..., pattern=r"^[6-9][0-9]{9}$", description="10 digit mobile number")
    course:Course
    percentage: float = Field(..., ge=0, le=100)
    skills: List[str] = Field(..., min_length=1, max_length=5)
    address:Address
    password: str = Field(..., min_length=8)
    confirm_password: str
    joining_date: date
    nickname: Optional[str] = Field(None, max_length=20)

    # field validator check the field
    @field_validator("name")
    @classmethod
    def validate_name(cls,value:str) ->str:
        if not value.replace(" ","").isalpha():
            raise ValueError("Name must contain only letters and spaces")
        return value.title()

    @field_validator("password")
    @classmethod
    def validate_password(cls,value:str) ->str:
        if not any(c.isupper() for c in value):
            raise ValueError("Password needs at least one uppercase letter")
        if not any(c.isdigit() for c in value):
            raise ValueError("Password needs at least one digit")
        return value

    # model validator - compares multiple field
    @model_validator(mode="after")
    def password_match(self):
        if self.password!=self.confirm_password:
            raise ValueError("Password and confirm_password do not match")
        return self

class StudentResponse(BaseModel):
    """Response model: password is never returned."""
    id: int
    name: str
    age: int
    email: EmailStr
    phone: str
    course: Course
    percentage: float
    skills: List[str]
    address: Address
    joining_date: date
    nickname: Optional[str] = None