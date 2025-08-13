from patient import add_Patient,delete_patient,display_patients,save_patient,updata_patient,patients

from visit import add_visit,calculate_total_fee,view_patient_visits


def main():
    print("Hola")
    while True:
        print("1-Add Patient\n" \
            "2-View All patient\n" \
            "3-Update Patient Info\n" \
            "4-Delete Patient\n" \
            "5-Add Visit to Patient\n" \
            "6-View Patient Visits\n" \
            "7-View Patient Billing\n" \
            "8-Save Data\n" \
            "9-Exit\n")
    

        press=int(input("Enter Your Choose : "))
        if press==1:
            add_Patient()
        if press==2:
            display_patients()
        if press==3:
            updata_patient(patients)
        if press==4:
            delete_patient()
        if press==5:
            add_visit(patients)
        if press==6:
            view_patient_visits()
        if press==7:
            calculate_total_fee()
        if press==8:
            save_patient(patients)
        if press==9:
            break

main()
print("Thanks")