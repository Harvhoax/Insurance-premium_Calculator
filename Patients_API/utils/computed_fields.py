from pydantic import BaseModel, EmailStr, AnyUrl, Field, ValidationError, computed_field, model_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: str
    age : int 
    email : EmailStr
    weight : float
    height: float
    married : bool
    allergies : List[str]
    contact_details : Dict[str, str]

    @computed_field
    @property
    def calculate_bmi(self) -> float:
        bmi = round(self.weight/ (self.height**2),2)
        return bmi
    

def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print("BMI", patient.calculate_bmi)
    print("Updated")

patient_info = {
    'name': 'nitish',
    'email' : "abc@gmail.com",
    'age' : 68,
    'weight' : 75.6,
    'contact_details' : { 'address' : 'chembur'},
    'married' : True
}

patient1 = Patient(**patient_info)

update_patient_data(patient_info)