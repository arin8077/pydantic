from pydantic import BaseModel, EmailStr, Field, model_validator, computed_field
from typing import List, Dict, Any, Optional, Annotated

class Address(BaseModel):
    city: str
    phone: str
    emergency_contact: Annotated[Optional[str], Field(default=None)]

class Patients(BaseModel):

    name: str
    age: int = Field(gt=0, lt=150)
    address: Address



address1 = Address(**{
        'city': 'SRE',
        'phone': '45679'
    })

data_to_validate = {
    'name': 'Rahul',
    'address': address1,
    'age': 60,
}
def insert_data(patient: Patients):
    print("========patient========",patient)


insert_data(Patients(**data_to_validate))