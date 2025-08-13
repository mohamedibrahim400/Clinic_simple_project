import patientmanager as pm
import visitmanager as vm
pm= pm.PatientManager()
vm= vm.visitmanager(pm)
def main():
    while True:
        choose= input("Choose an option: (1) Add Patient, (2) View Patients, (3) Update Patient, (4) Add Visit, (5) View Visits, (6) Delete Patient , (7) Calculate Fees , (8) Saved Data , (9) Exit: ")
        if choose == "1":
            pm.add_patient()
        elif choose == "2":
            pm.display_all_patient()
        elif choose == "3":
            pm.update_patient()
        elif choose == "4":
            vm.add_visit()
        elif choose == "5":
            vm.view_visits()
        elif choose=="6":
            pm.delete_patient()
        elif choose=="8":
            pm.save_data()
        elif choose=="7":
            vm.calculate_total_fee()
        elif choose == "9":
            print("Exiting the program.")
            break

main()