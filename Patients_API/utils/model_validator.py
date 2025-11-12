from pydantic import BaseModel, EmailStr, AnyUrl, Field, ValidationError, model_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: str
    age : int 
    email : EmailStr
    weight : float
    married : bool
    allergies : List[str]
    contact_details : Dict[str, str]

    @model_validator(mode ='after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and'emergency' not in model.contact_details:
            raise ValueError('Patients older than 60 must have an emergency contact')
        return model
 

def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print("Updated")

patient_info = {
    'name': 'nitish',
    'email' : "abc@gmail.com",
    'age' : '30',
    'weight' : '75.2',
    'contact_details' : '32648499',
    'married' : True
}
