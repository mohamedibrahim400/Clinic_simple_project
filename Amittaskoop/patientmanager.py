import uuid
import patients as pt
import json
import os
class PatientManager():
    def __init__(self):
        self.patient={}
        # self.auto_save=False #To auto save
    
    def generate_id(self):
        return str(uuid.uuid4().int)[:4]
    
    def add_patient(self):
        name=input("Enter patient name: ")
        age=int(input("Enter patient age: "))
        phone=input("Enter patient phone number: ")
        pid=self.generate_id()
        patient_info=pt.patients(pid,name,age,phone)
        self.patient[pid]=patient_info
        print(f"Patient {name} with ID :{pid} has Added")
        
    
    def save_data(self):
        if os.path.exists("oop.json"):
            try:
                with open("oop.json","r") as file:
                    jsonfile=json.load(file)
            except json.JSONDecodeError:
                jsonfile={}
        else:
            jsonfile={}
        for pid , pt in self.patient.items():
            saved={
                "id":pid,
                "name":pt.name,
                "age":pt.age,
                "phone":pt.phone
            }
        jsonfile.update(saved)
        with open("oop.json","w")as file:
            json.dump(jsonfile,file,indent=4)



    def update_patient(self):
    
        check_id=input("Enter ID to Check if it Found ? \n")
        if check_id not in self.patient:
            print("ID Not Found")
            return
        changes=input("what do you want to Change ? (Name / Age / Phone) \n").lower()
        if changes=="name":
            new_name=input("Enter New Name : \n")
            self.patient[check_id].name=new_name
        if changes=="age":
            new_age=int(input("Enter New Age : \n"))
            self.patient[check_id].age=new_age
        if changes=="phone":
            new_phone=input("Enter New Phone : \n")
            self.patient[check_id].phone=new_phone
    
    
            
        print(f"Patient New Info name : {self.patient[check_id].name} , Age : {self.patient[check_id].age} , Phone : {self.patient[check_id].phone}")

    def display_all_patient(self):
        # if os.path.exists("oop.json"):
        #     with open("oop.json","r") as ff:
        #         jsonfile=json.load(ff)
        #     for pid,pt in jsonfile.items():
        #         print(f"Patient ID : {pid} , Name : {pt.name} , Age : {pt.age} " )
        for pid,pt in self.patient.items():
            print(f"Patient ID : {pid} , Name : {pt.name} , Age : {pt.age} " )

    def delete_patient(self):
        # if os.path.exists("oop.json"):
        #     with open("oop.json","r")as ff:
        #         jsonfile=json.load(ff)
        #     check_id=input("Enter Patient ID you want to delete ? \n")
        #     if check_id not in jsonfile:
        #         print("This patient ID Not Found")
        #     del jsonfile.pid
        #     with open("oop.json", "w") as ff:
        #         json.dump(jsonfile, ff, indent=4)
        #         print(f"Patient ID {check_id} has been deleted successfully.")
        check_id=input("Enter Patient ID you want to delete ? \n")
        if check_id not in self.patient:
            print("This patient ID Not Found")
            return
        del self.patient[check_id]
    
    
        





        
    
        
