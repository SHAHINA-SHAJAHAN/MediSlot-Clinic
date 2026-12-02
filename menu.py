import json
from datetime import datetime, date

def registration():
    print("Enter details for Registration")
    Name=input("Name: ").capitalize()
    Age=int(input("Age: "))
    Gender=input("Gender(F/M): ").upper()
    Phone=input("Phone no: ")
    # Email=input("Email: ")
    # Password= input("Password: ")

    with open("patients.json","r") as file:
        patients=json.load(file)
    patient_id="P"+str(len(patients) + 1).zfill(3)
    patient={
        "Patient_ID":patient_id,
        "Name": Name,
        "Age":Age,
        "Gender":Gender,
        "Phone":Phone
    }
    patients.append(patient)

    with open("patients.json","w") as file:
        json.dump(patients,file,indent=4)
    print('*'*20)
    print(f'Your Patient ID is: {patient_id}')
    print('*' * 20)
    login()
def display(patient):
    for key,value in patient.items():
        print(key,":",value)
def book_appointments(patient):
    print()
    print("======= BOOK APPOINTMENT =======")
    print()
    print("1. Cardiology")
    print("2. Dermatology")
    print("3. Orthopaedics")

    try:
        department = int(input("Select Department: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if department < 1 or department > 3:
        print("Invalid Department")
        return

    department_name = list(doctors.keys())[department - 1]

    doctor_list = doctors[department_name]

    count = 1
    for i in doctor_list:
        print(f"{count}. {i}")
        count += 1
    try:
        doctor_choice = int(input("Select Doctor: "))
    except ValueError:
        print("Please enter a valid number.")
        return
    if doctor_choice < 1 or doctor_choice > len(doctor_list):
        print("Invalid Doctor Choice")
        return

    selected_doctor = doctor_list[doctor_choice - 1]
    appointment_date = input("Enter Appointment Date (YYYY-MM-DD): ")

    try:
        selected_date = datetime.strptime(appointment_date, "%Y-%m-%d").date()

        if selected_date < date.today():
            print("Past dates are not allowed.")
            return

    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
        return
    available_slots = get_available_slots(selected_doctor, appointment_date)
    if not available_slots:
        print("No slots available for this doctor on this date.")
        return

    print("\nAvailable Slots:")

    for i, slot in enumerate(available_slots, start=1):
        print(f"{i}. {slot}")

    print()
    try:
        slot_choice = int(input("Select a slot: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if slot_choice >= 1 and slot_choice <= len(available_slots):
        selected_time = available_slots[slot_choice - 1]
        print("Selected Time:", selected_time)


        with open("appointments.json", "r") as file:
            appointments = json.load(file)
        appointment_id = "A" + str(len(appointments) + 1).zfill(3)

        appointment = {
            "Appointment_ID":appointment_id,
            "Patient_ID": patient["Patient_ID"],
            "Doctor": selected_doctor,
            "Department": department_name,
            "Date": appointment_date,
            "Time": selected_time,
            "Status": "Booked"
        }


        appointments.append(appointment)

        with open("appointments.json", "w") as file:
            json.dump(appointments, file, indent=4)

        print("\nAppointment booked successfully!")

    else:
        print("Invalid Slot")


doctors = {
    "Cardiology": ["Dr. Arun", "Dr. Meera"],
    "Dermatology": ["Dr. Neha", "Dr. Rahul"],
    "Orthopaedics": ["Dr. Vishnu", "Dr. Anjali"]
}
def generate_slots():
    slots = []

    for hour in range(9, 12):
        for minute in range(0, 60, 15):
            slots.append(f"{hour:02d}:{minute:02d} AM")

    for minute in range(0, 60, 15):
        slots.append(f"12:{minute:02d} PM")

    for hour in range(2, 5):
        for minute in range(0, 60, 15):
            slots.append(f"{hour:02d}:{minute:02d} PM")

    return slots

def get_available_slots(selected_doctor, appointment_date):
    slots = generate_slots()

    with open("appointments.json", "r") as file:
        appointments = json.load(file)

    booked_slots = []

    for appointment in appointments:
        if (appointment["Doctor"] == selected_doctor
                and appointment["Date"] == appointment_date
                and appointment["Status"] == "Booked"):
            booked_slots.append(appointment["Time"])

    available_slots = []

    for slot in slots:
        if slot not in booked_slots:
            available_slots.append(slot)

    return available_slots

def view_appointments(patient):
    print("\n======= MY APPOINTMENTS =======")

    with open("appointments.json", "r") as file:
        appointments = json.load(file)

    found = False

    for appointment in appointments:
        if appointment["Patient_ID"] == patient["Patient_ID"]:
            found = True

            for key, value in appointment.items():
                print(key, ":", value)

            print("-" * 30)

    if not found:
        print("No appointments found.")

def cancel_appointment(patient):
    print("\n======= CANCEL APPOINTMENT =======")

    with open("appointments.json", "r") as file:
        appointments = json.load(file)

    found = False

    for appointment in appointments:
        if (appointment["Patient_ID"] == patient["Patient_ID"]
            and appointment["Status"] == "Booked"):

            found = True
            print(
                appointment.get("Appointment_ID", "No ID"),
                "-", appointment["Doctor"],
                "-", appointment["Date"],
                "-", appointment["Time"]
            )

    if not found:
        print("No active appointments to cancel.")
        return

    appointment_id = input("Enter Appointment ID to cancel: ").upper()

    for appointment in appointments:
        if (appointment.get("Appointment_ID") == appointment_id
                and appointment["Patient_ID"] == patient["Patient_ID"]
                and appointment["Status"] == "Booked"):

            appointment["Status"] = "Cancelled"
            found = True
            break
    else:
        print("Invalid Appointment ID.")
        return

    with open("appointments.json", "w") as file:
        json.dump(appointments, file, indent=4)

    print("Appointment cancelled successfully!")

def menu(patient):
    while True:
        print()
        print('======= PATIENT MENU =======')
        print()
        print('1. View Profile')
        print('2. Book Appointment')
        print('3. View My Appointments')
        print('4. Cancel Appointment')
        print('5. Logout')

        try:
            option3 = int(input("Enter Option: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if option3 == 1:
            display(patient)

        elif option3 == 2:
            book_appointments(patient)

        elif option3 == 3:
            view_appointments(patient)

        elif option3 == 4:
            cancel_appointment(patient)

        elif option3 == 5:
            print("Logged out successfully!")
            break

        else:
            print("Invalid Option. Try again.")

def login():
    print("Enter details to Login")
    print()
    print("1.Login using Patient ID")
    print("2.Login using Name and Phone number")
    print()
    try:
        option2 = int(input("Enter Option: "))
    except ValueError:
        print("Please enter a valid number.")
        return
    if option2==1:
        patient_idd=input("Enter Patient ID: ").upper()
        found = False
        with open("patients.json", "r") as file:
            patients = json.load(file)
            for patient in patients:
                if patient["Patient_ID"] == patient_idd:
                    print()
                    print("Login Successful")
                    found = True
                    print()
                    menu(patient)
            if not found:
                print("User Not Found!!!")
                repeat=input("Do u want to retry using Name & Phone number(Y/N)").upper()
                if repeat=="Y":
                    login()

    elif option2==2:
        Name = input("Name: ")
        Phone = input("Phone no: ")

        with open("patients.json","r") as file:
            patients=json.load(file)
            found=False
            for patient in patients:
                if patient["Name"]==Name and patient["Phone"]==Phone:
                    print()
                    print("Login Successful")
                    found=True
                    print()
                    menu(patient)
            if not found:
                print()
                print("User Not Found!!!!")
                new_reg = input("Do u want to Register new Id (Y/N)").upper()
                if new_reg == "Y":
                    registration()
    else:
        print("Invalid Choice")

print()
print("======MEDISLOT - CLINIC APPOINTMENT SYSTEM======")
print()
print("1.New Registration")
print("2.Login")
print("3.Exit")
print()
print("What are you looking for?")
try:
    option1 = int(input("Enter Option: "))
except ValueError:
    print("Please enter a valid number.")
    exit()
print()
if option1==1:
    registration()
elif option1==2:
    login()
elif option1==3:
    print("Logging out")
    exit()
else:
    print("Invalid choice")

    