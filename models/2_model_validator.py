from pydantic import BaseModel, EmailStr, Field, model_validator
from typing import List, Dict, Any, Optional, Annotated

class Patients(BaseModel):

    name: str
    email: EmailStr
    age: int = Field(gt=0, lt=150)
    is_married: bool = False
    weight: Annotated[float, Field(gt=0, strict=True)]
    diseases: Annotated[Optional[List[str]], Field(default=None)]
    contact: Dict[str, Any]

    @model_validator(mode='after')
    def validate_age_and_contact_detail(self):
        if self.age > 60 and 'emergency_contact' not in self.contact:
            raise ValueError("Emergency Contact required")
        
        return self

data_to_validate = {
    'name': 'Rahul',
    'email': 'arin@gmail.com',
    'age': 60,
    'weight': 45.6,
    'diseases': ['Obese', 'High BP'],
    'contact': {'phone': '12345678', 'email': 'abc@gmail.com'},
}

def insert_data(patient: Patients):
    print("========Name========",patient.name)
    print("========Age========",patient.age)


insert_data(Patients(**data_to_validate))