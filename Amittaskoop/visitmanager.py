# import patients
import visitss as vt
class visitmanager():

    def __init__(self,ptmanager):
        self.patientmanager=ptmanager
    
    def add_visit(self):
        checkid=input("Enter patient ID you want to access to Add visit ? \n")
        patientt=self.patientmanager.patient.get(checkid)
        if not patientt:
            print("Not Available")
            return
        visit_data=input("Enter visit data ? (DD/MM/YY) \n")
        visit_reason=input("enter Visit reason ? \n")
        visit_tretment=input("enter Visit tretement ? \n")
        visit_fee=float(input("Enter Visit fees ? \n"))
        visit=vt.visits(visit_data,visit_reason,visit_tretment,visit_fee)
        patientt.aadd_visit(visit)
        print(f"Visit Add for Patient ID : {checkid}")
        
        

    def view_visits(self):
        checkid=input("Enter patient ID you want to access to Add visit ? \n")
        patientt=self.patientmanager.patient.get(checkid)
        if not patientt:
            print("Not Available")
            return
        for v in patientt.visits:
            print(f"Visit Date: {v.visit_data}, Diagnosis: {v.visit_reason}, Treatments: {v.visit_treatment}, Fee: {v.visit_fee}")
    
    def calculate_total_fee(self):
        checkid=input("Enter patient ID you want to access to Add visit ? \n")
        patientt=self.patientmanager.patient.get(checkid)
        if not patientt:
            print("Not Available")
            return
        tot=sum(v.visit_fee for v in patientt.visits)
        print(f"Total Billing for Patient {patientt.name} is {tot}")


