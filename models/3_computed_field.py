from pydantic import BaseModel, EmailStr, Field, model_validator, computed_field
from typing import List, Dict, Any, Optional, Annotated

class Patients(BaseModel):

    name: str
    email: EmailStr
    age: int = Field(gt=0, lt=150)
    weight: float
    height: float

    @computed_field
    @property
    def bmi(self) -> float:
        return round((self.weight / (self.height/100)**2) ,2)


data_to_validate = {
    'name': 'Rahul',
    'email': 'arin@gmail.com',
    'age': 60,
    'weight': 45.6,
    'height': 189
}

def insert_data(patient: Patients):
    print("========BMI========",patient.bmi)


insert_data(Patients(**data_to_validate))