from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import List, Dict, Any, Optional, Annotated

class Patients(BaseModel):

    name: str = Annotated[str, Field(max_length=50, title="Name of the Patient", description="Provice the name here", default="Unknown")]
    email: EmailStr
    age: int = Field(gt=0, lt=150)
    is_married: bool = False
    weight: Annotated[float, Field(gt=0, strict=True)]
    diseases: Annotated[Optional[List[str]], Field(default=None)]
    contact: Dict[str, Any]

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        allowed_domains = ['hdfc.com', 'icici.com']

        current_domain = value.split('@')[-1]
        if current_domain not in allowed_domains:
            raise ValueError('Not a valid domain')
        
        return value
    
    @field_validator('name')
    @classmethod
    def email_validator(cls, value):
        return value.upper()

data_to_validate = {
    'name': 'Rahul',
    'email': 'arin@gmail.com',
    'age': 26,
    'weight': 45.6,
    'diseases': ['Obese', 'High BP'],
    'contact': {'phone': '12345678', 'email': 'abc@gmail.com'},
}

def insert_data(patient: Patients):
    print("========Name========",patient.name)
    print("========Age========",patient.age)


insert_data(Patients(**data_to_validate))