import json
import os
import patient as pt
def add_visit(patients):
    if pt.auto_save==True:
        if os.path.exists("patients.json"):
            with open("patients.json", "r") as file:
                patient_file = json.load(file)
        else:
            print("No patient data found.")
            return
        
        check_id = input("Enter patient ID to add visit: ")
        if check_id not in patient_file:
            print("Patient ID not found.")
            return
        vsit_date = input("Enter visit date: ")
        visit_reason = input("Enter visit reason: ")
        visit_treatment = input("Enter visit treatment: ")
        visit_fee=float(input("Enter visit fee: "))
        visit_info={"visit data":vsit_date,"reason":visit_reason,"treatment":visit_treatment, "fee": visit_fee}
        patient_file[check_id]["visits"].append(visit_info)
        with open("patients.json", "w") as file:
            json.dump(patient_file, file, indent=4)
        print(f"Visit added for patient {patient_file[check_id]['name']}")
    elif pt.auto_save==False:
        vsit_date = input("Enter visit date: ")
        visit_reason = input("Enter visit reason: ")
        visit_treatment = input("Enter visit treatment: ")
        visit_fee=float(input("Enter visit fee: "))
        visit_info={"visit data":vsit_date,"reason":visit_reason,"treatment":visit_treatment, "fee": visit_fee}
        for p in patients.values():
            p['visits'].append(visit_info)
        print(patients)
    

def view_patient_visits():
    if os.path.exists("patients.json"):
        with open("patients.json", "r") as file:
            patient_file = json.load(file)
    else:
        print("No patient data found.")
        return
    
    check_id = input("Enter patient ID to add visit: ")
    if check_id not in patient_file:
        print("Patient ID not found.")
        return
    visits=patient_file[check_id]["visits"]
    print(f"Visits for patient name {patient_file[check_id]['name']} is {visits}:")

def calculate_total_fee():
    if os.path.exists("patients.json"):
        with open("patients.json", "r") as file:
            patient_file = json.load(file)
    else:
        print("No patient data found.")
        return
    
    check_id = input("Enter patient ID to calculate total fee: ")
    if check_id not in patient_file:
        print("Patient ID not found.")
        return
    
    total_fee = sum(v["fee"] for v in patient_file[check_id]["visits"])
    print(f"Total fee for patient {patient_file[check_id]['name']} is {total_fee}")