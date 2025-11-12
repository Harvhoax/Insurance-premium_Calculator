from pydantic import BaseModel, EmailStr, AnyUrl, Field, ValidationError
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: Annotated[str, Field(max_length = 50, title= ' Name of patient ', description = "give the name of the patient in ess than 50 chars", examples  = ['Nitish', 'Amit'])]
    age : int = Field(gt = 0, lt =120)
    email : EmailStr
    weight : Annotated[float , Field(gt = 0, strict = True)]
    linkedin_url : AnyUrl
    married : Annotated[bool, Field(default = None, description = 'Is the patient married or not')]
    allergies : Annotated[Optional[List[str]] , Field(max_length =5)]
    contact_details : Dict[str, str]

def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print("Updated")

patient_info = {
    'name': 'nitish',
    'email' : "abc@gmail.com",
    'linkedin_url' : "http://linkedin.com/26382",
    'age' : '30',
    'weight' : '75.2',
    'contact_details' : '32648499'
}
patient1 = Patient(**patient_info)

update_patient_data(patient1)