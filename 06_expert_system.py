def medical_expert_system():

    print("======================================")
    print(" HOSPITAL EXPERT SYSTEM ")
    print("======================================")

    fever = input("Do you have fever? (yes/no): ").lower()
    cough = input("Do you have cough? (yes/no): ").lower()
    headache = input("Do you have headache? (yes/no): ").lower()
    body_pain = input("Do you have body pain? (yes/no): ").lower()
    breathing = input("Do you have breathing difficulty? (yes/no): ").lower()

    print("\n----- Diagnosis Result -----")

    # Rule 1
    if fever == "yes" and cough == "yes" and breathing == "yes":
        print("Possible Disease: COVID-19")
        print("Advice: Isolate yourself and consult a doctor immediately.")

    # Rule 2
    elif fever == "yes" and headache == "yes" and body_pain == "yes":
        print("Possible Disease: Malaria")
        print("Advice: Take blood test and consult physician.")

    # Rule 3
    elif cough == "yes" and fever == "yes":
        print("Possible Disease: Common Cold / Viral Fever")
        print("Advice: Take rest and drink plenty of fluids.")

    # Rule 4
    elif headache == "yes":
        print("Possible Disease: Stress or Migraine")
        print("Advice: Take proper rest and stay hydrated.")

    # Default Rule
    else:
        print("No major illness detected.")
        print("Advice: Maintain healthy lifestyle.")

    print("\nThank you for using Hospital Expert System.")


# Run program
medical_expert_system()