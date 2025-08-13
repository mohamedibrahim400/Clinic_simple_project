import uuid
import json
import os

patients= {}
auto_save=False         #Change it if you want to Autosave Changes
def generate_id():
    return str(uuid.uuid4().int)[:4]

def add_Patient():
    
    name=input("Enter patient name: ")
    age=int(input("Enter patient age: "))
    phone=input("Enter patient phone number: ")
    pid= generate_id()
    visit=[]
    
    patients[pid] = {
        "name": name,
        "age": age,
        "phone": phone,
        "visits": visit
    }
    
    print("Current patients:", patients)
    if auto_save==True:
        save_patient(patients)
    return patients


def save_patient(patients):
    if os.path.exists("patients.json"):
        try:
            with open("patients.json", "r") as file:
                jsondata = json.load(file)
        except json.JSONDecodeError:
            jsondata = {}
    else:
        jsondata = {}
    
    jsondata.update(patients) 
    with open("patients.json", "w") as file:
        json.dump(jsondata, file, indent=4)
    
    

def updata_patient(patients):
    if auto_save==True:
        if os.path.exists("patients.json"):
            with open("patients.json", "r") as file:
                patient_file = json.load(file)
        else:
            print("No patient data found.")
            return
        
        check_id = input("Enter patient ID to update: ")
        
            
        if check_id not in patient_file:
            print("Patient ID not found.")
            return
        
        check_update=input("what do you want to update? (name/age/phone): ")
        if check_update == "name":
            new_name = input("Enter new name: ")
            patient_file[check_id]["name"] = new_name
            with open("patients.json", "w") as file:
                json.dump(patient_file, file, indent=4)
            
        if check_update == "age":
            new_age = int(input("Enter new age: "))
            patient_file[check_id]["age"] = new_age
            with open("patients.json", "w") as file:
                json.dump(patient_file, file, indent=4)
        
        if check_update == "phone":
            new_phone = input("Enter new phone number: ")
            patient_file[check_id]["phone"] = new_phone
            with open("patients.json", "w") as file:
                json.dump(patient_file, file, indent=4)
        print(f"{patient_file[check_id]} has been updated successfully.")

    elif auto_save==False:
        update_in_current_patients= input("what do you want to update in current patient? (name/age/phone): ")
        for p in patients.values():
            if update_in_current_patients == "name":
                new_name = input("Enter new name: ")
                p["name"] = new_name
            elif update_in_current_patients == "age":
                new_age = int(input("Enter new age: "))
                p["age"] = new_age
            elif update_in_current_patients == "phone":
                new_phone = input("Enter new phone number: ")
                p["phone"] = new_phone
        print(patients)

    
        

def display_patients():
    if os.path.exists("patients.json"):
        with open("patients.json", "r") as file:
            patient_file = json.load(file)
        for pid, patient in patient_file.items():
            print(f"Patient ID: {pid}, Name: {patient['name']}, Age: {patient['age']}, Phone: {patient['phone']}")

def delete_patient():
    if os.path.exists("patients.json"):
        with open("patients.json", "r") as file:
            patient_file = json.load(file)
    else:
        print("No patient data found.")
        return
    
    check_id = input("Enter patient ID to delete: ")
    
    if check_id not in patient_file:
        print("Patient ID not found.")
        return
    
    del patient_file[check_id]
    with open("patients.json", "w") as file:
        json.dump(patient_file, file, indent=4)
    print(f"Patient ID {check_id} has been deleted successfully.")


# add_Patient()
# save_patient(patients)
# updata_patient(patients)
# display_patients()
# delete_patient()
# add_visit(patients)
# view_patient_visits()
# calculate_total_fee()