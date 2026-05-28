from pydantic import BaseModel, Field, model_validator, computed_field
from typing import Optional, Annotated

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

    serialized_patient = patient.model_dump()
    print("========serialized_patient=========",serialized_patient)

    # Only some fields
    serialized_patient_1 = patient.model_dump(include=['name', 'address'])
    serialized_patient_2 = patient.model_dump(exclude=['name', 'address'])
    print("========serialized_patient_1=========",serialized_patient_1)
    print("========serialized_patient_2=========",serialized_patient_2)

    # Include exclude nested fields
    serialized_patient_3 = patient.model_dump(
        exclude={
            'name': True,
            'address': {
                'phone': True
            }
        }
    )

    serialized_patient_4 = patient.model_dump(
        include={
            'name': True,
            'address': {
                'phone': True
            }
        }
    )

    print("========serialized_patient_3=========",serialized_patient_3)
    print("========serialized_patient_4=========",serialized_patient_4)

    # Exclude some fields that are not set at the time of object creation
    # patient_json = patient.model_dump(exclude_unset=True)
    patient_json = patient.model_dump_json()
    print("=======patient_json=======",patient_json)


insert_data(Patients(**data_to_validate))