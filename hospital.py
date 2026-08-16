import mysql.connector

# Connect to MySQL server
try:
    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root"
    )

    cursor = con.cursor()

    # Create database
    cursor.execute("CREATE DATABASE IF NOT EXISTS hospital_db")
    cursor.execute("USE hospital_db")

    # Create patients table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            patient_id INT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            age INT,
            gender VARCHAR(20),
            phone VARCHAR(15),
            medical_history VARCHAR(500)
        )
    """)

    con.commit()

except mysql.connector.Error as e:
    print("Database connection error:", e)
    exit()


# Add Patient
def add_patient():
    try:
        patient_id = int(input("Enter Patient ID: "))
        name = input("Enter Patient Name: ")
        age = int(input("Enter Age: "))
        gender = input("Enter Gender: ")
        phone = input("Enter Phone Number: ")
        history = input("Enter Medical History: ")

        query = """
        INSERT INTO patients
        (patient_id, name, age, gender, phone, medical_history)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (patient_id, name, age, gender, phone, history)

        cursor.execute(query, values)
        con.commit()

        print("\nPatient added successfully!")

    except mysql.connector.Error as e:
        print("\nError:", e)


# Update Patient
def update_patient():
    try:
        patient_id = int(input("Enter Patient ID to update: "))

        cursor.execute(
            "SELECT * FROM patients WHERE patient_id = %s",
            (patient_id,)
        )

        patient = cursor.fetchone()

        if patient:
            name = input("Enter New Name: ")
            age = int(input("Enter New Age: "))
            gender = input("Enter New Gender: ")
            phone = input("Enter New Phone Number: ")
            history = input("Enter Updated Medical History: ")

            query = """
            UPDATE patients
            SET name=%s, age=%s, gender=%s,
                phone=%s, medical_history=%s
            WHERE patient_id=%s
            """

            values = (
                name, age, gender, phone,
                history, patient_id
            )

            cursor.execute(query, values)
            con.commit()

            print("\nPatient details updated successfully!")

        else:
            print("\nPatient not found!")

    except mysql.connector.Error as e:
        print("\nError:", e)


# View Patient
def view_patient():
    try:
        patient_id = int(input("Enter Patient ID: "))

        cursor.execute(
            "SELECT * FROM patients WHERE patient_id = %s",
            (patient_id,)
        )

        patient = cursor.fetchone()

        if patient:
            print("\n========== PATIENT DETAILS ==========")
            print("Patient ID       :", patient[0])
            print("Name             :", patient[1])
            print("Age              :", patient[2])
            print("Gender           :", patient[3])
            print("Phone            :", patient[4])
            print("Medical History  :", patient[5])
            print("=====================================")

        else:
            print("\nPatient not found!")

    except mysql.connector.Error as e:
        print("\nError:", e)


# View All Patients
def view_all_patients():
    try:
        cursor.execute("SELECT * FROM patients")
        patients = cursor.fetchall()

        if patients:
            print("\n================ ALL PATIENTS ================")
            print("ID\tName\t\tAge\tGender\tPhone")
            print("----------------------------------------------")

            for patient in patients:
                print(
                    patient[0], "\t",
                    patient[1], "\t",
                    patient[2], "\t",
                    patient[3], "\t",
                    patient[4]
                )

            print("==============================================")

        else:
            print("\nNo patient records found!")

    except mysql.connector.Error as e:
        print("\nError:", e)


# Delete Patient
def delete_patient():
    try:
        patient_id = int(input("Enter Patient ID to delete: "))

        cursor.execute(
            "SELECT * FROM patients WHERE patient_id = %s",
            (patient_id,)
        )

        patient = cursor.fetchone()

        if patient:
            cursor.execute(
                "DELETE FROM patients WHERE patient_id = %s",
                (patient_id,)
            )

            con.commit()

            print("\nPatient record deleted successfully!")

        else:
            print("\nPatient not found!")

    except mysql.connector.Error as e:
        print("\nError:", e)


# Main Menu
while True:

    print("\n========================================")
    print("     HOSPITAL PATIENT RECORD SYSTEM")
    print("========================================")
    print("1. Add Patient")
    print("2. Update Patient")
    print("3. View Patient")
    print("4. View All Patients")
    print("5. Delete Patient")
    print("6. Exit")
    print("========================================")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_patient()

    elif choice == "2":
        update_patient()

    elif choice == "3":
        view_patient()

    elif choice == "4":
        view_all_patients()

    elif choice == "5":
        delete_patient()

    elif choice == "6":
        print("\nThank you for using Hospital Patient Record System!")
        break

    else:
        print("\nInvalid choice! Please try again.")


cursor.close()
con.close()