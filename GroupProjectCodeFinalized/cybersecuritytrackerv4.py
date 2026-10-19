# Cybersecurity Incident Tracker
# CIST 3470 - Group Project
# Version 5
import csv
import os

# CSV file location, this is the file we need to utilize.
FILENAME = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "cybersecurity_incidents.csv"
)


# This definition saves incidents to the csv when the user is done creating them
#Michelle begins here (1)
def save_incidents(incidents):

    with open(FILENAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Incident ID",
            "Incident Type",
            "Severity",
            "Status"
        ])

        writer.writerows(incidents)


# Read incidents from CSV file
def read_incidents():

    incidents = []

    try:
        with open(FILENAME, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)

            next(reader, None)  # Skip header

            for row in reader:
                if len(row) == 4:
                    incidents.append(row)
# This serves as an indication that the file is unable to be located
    except FileNotFoundError:
        print("CSV file not found. Creating a new file.")
        save_incidents([])

    return incidents

# Validate user input and allow retries, this is crucial incase the user makes a mistake and does not want to restart the entire program.
def get_valid_input(prompt, valid_options=None, allow_empty=False):

    while True:

        user_input = input(prompt).strip()

        # Allow Enter to keep existing information
        if allow_empty and user_input == "":
            return ""

        # Check for empty input
        if user_input == "":
            print("\nInvalid input! This field cannot be empty.")

        # Check predefined options
        elif valid_options is not None:

            if user_input.lower() in valid_options:
                return user_input.capitalize()

            print("\nInvalid input!")
            print("Valid options:", ", ".join(valid_options))

        # Accept nonempty incident descriptions
        else:
            return user_input

        # Ask whether the user wants to retry, this is crucial.
        while True:

            retry = input(
                "\nWould you like to try again? (yes/no): "
            ).strip().lower()

            if retry in ["yes", "y"]:
                break

            elif retry in ["no", "n", "exit"]:
                print("\nOperation cancelled.")
                return None

            else:
                print("Invalid choice! Enter yes or no.")


# Validate incident ID
#
def get_valid_id(prompt, incidents, check_duplicate=False):

    while True:

        incident_id = input(prompt).strip()

        # Checks that ID contains only digits!
        if not incident_id.isdigit():
            print("\nInvalid ID! Please enter a number.")

        else:
            # Normalize ID to avoid 001 and 1 being different
            incident_id = str(int(incident_id))

            # Check for duplicate IDs when adding
            if check_duplicate:

                duplicate = False

                for incident in incidents:
                    if incident[0].isdigit() and int(incident[0]) == int(incident_id):
                        duplicate = True
                        break

                if duplicate:
                    print("\nIncident ID already exists!")

                else:
                    return incident_id

            # Check that ID exists when updating/deleting
            else:

                for incident in incidents:
                    if incident[0].isdigit() and int(incident[0]) == int(incident_id):
                        return incident[0]

                print("\nIncident ID not found!")

        # Ask whether user wants another attempt
        while True:

            retry = input(
                "Would you like to try again? (yes/no): "
            ).strip().lower()

            if retry in ["yes", "y"]:
                break

            elif retry in ["no", "n", "exit"]:
                print("\nOperation cancelled.")
                return None

            else:
                print("Invalid choice! Enter yes or no.")

# Display all incidents
def display_incidents(incidents):

    print("\n===== CYBERSECURITY INCIDENTS =====")

    if len(incidents) == 0:
        print("No incidents found.")
        return

    for incident in incidents:

        print("Incident ID:", incident[0])
        print("Incident Type:", incident[1])
        print("Severity:", incident[2])
        print("Status:", incident[3])
        print("-----------------------------")


# Add a new incident
def add_incident():

    print("\n===== ADD NEW INCIDENT =====")

    incidents = read_incidents()

    # Get incident ID
    incident_id = get_valid_id(
        "Enter Incident ID: ",
        incidents,
        check_duplicate=True
    )

    if incident_id is None:
        return

    # Get incident type
    incident_type = get_valid_input(
        "Enter Incident Type: "
    )

    if incident_type is None:
        return

    # Get severity
    severity = get_valid_input(
        "Enter Severity (Low/Medium/High/Critical): ",
        ["low", "medium", "high", "critical"]
    )

    if severity is None:
        return

    # Get status
    status = get_valid_input(
        "Enter Status (Open/Investigating/Resolved): ",
        ["open", "investigating", "resolved"]
    )

    if status is None:
        return

    # Create new incident
    new_incident = [
        incident_id,
        incident_type,
        severity,
        status
    ]

    incidents.append(new_incident)

    # Save incident
    save_incidents(incidents)

    print("\nIncident added successfully!")


# Delete an incident
def delete_incident():

    print("\n===== DELETE INCIDENT =====")

    incidents = read_incidents()

    incident_id = get_valid_id(
        "Enter Incident ID to delete: ",
        incidents
    )

    if incident_id is None:
        return

    for incident in incidents:

        if incident[0] == incident_id:

            print("\nIncident Found:")
            print("Incident ID:", incident[0])
            print("Incident Type:", incident[1])
            print("Severity:", incident[2])
            print("Status:", incident[3])

            confirm = input(
                "\nAre you sure you want to delete this incident? (yes/no): "
            ).strip().lower()

            if confirm in ["yes", "y"]:

                incidents.remove(incident)

                save_incidents(incidents)

                print("\nIncident deleted successfully!")

            else:
                print("\nDeletion cancelled.")

            return


# Update an incident
def update_incident():

    print("\n===== UPDATE INCIDENT =====")

    incidents = read_incidents()

    incident_id = get_valid_id(
        "Enter Incident ID to update: ",
        incidents
    )

    if incident_id is None:
        return

    for incident in incidents:

        if incident[0] == incident_id:

            print("\nCurrent Incident Information:")
            print("Incident ID:", incident[0])
            print("Current Type:", incident[1])
            print("Current Severity:", incident[2])
            print("Current Status:", incident[3])

            print("\nPress Enter to keep existing information.")

            # Update incident type
            incident_type = get_valid_input(
                "Enter New Incident Type: ",
                allow_empty=True
            )

            if incident_type is None:
                return

            # Update severity
            severity = get_valid_input(
                "Enter New Severity (Low/Medium/High/Critical): ",
                ["low", "medium", "high", "critical"],
                allow_empty=True
            )

            if severity is None:
                return

            # Update status
            status = get_valid_input(
                "Enter New Status (Open/Investigating/Resolved): ",
                ["open", "investigating", "resolved"],
                allow_empty=True
            )

            if status is None:
                return

            # Update fields
            if incident_type:
                incident[1] = incident_type

            if severity:
                incident[2] = severity

            if status:
                incident[3] = status

            # Display updated information
            print("\n===== UPDATED INCIDENT INFORMATION =====")
            print("Incident ID:", incident[0])
            print("Incident Type:", incident[1])
            print("Severity:", incident[2])
            print("Status:", incident[3])

            # Confirm changes
            confirm = input(
                "\nWould you like to save these changes? (yes/no): "
            ).strip().lower()

            if confirm in ["yes", "y"]:

                save_incidents(incidents)

                print("\nIncident updated successfully!")

            else:
                print("\nChanges cancelled. No updates saved.")

            return


# Main function
def main():

    while True:

        print("\n====================================")
        print("     CYBERSECURITY INCIDENT TRACKER")
        print("====================================")

        print("\n===== MANAGE INCIDENTS =====")
        print("list   - Display all incidents")
        print("add    - Add a new incident")
        print("update - Update an existing incident")
        print("del    - Delete an existing incident")
        print("exit   - Close the program")

        choice = input(
            "\nEnter your choice: "
        ).strip().lower()

        # READ
        if choice == "list":

            incidents = read_incidents()
            display_incidents(incidents)

        # CREATE
        elif choice == "add":

            add_incident()

        # UPDATE
        elif choice == "update":

            update_incident()

        # DELETE
        elif choice == "del":

            delete_incident()

        # EXIT
        elif choice == "exit":

            print(
                "\nThank you for using Cybersecurity Incident Tracker!"
            )

            break

        # INVALID COMMAND
        else:

            print(
                "\nInvalid command! Please type list, add, update, del, or exit."
            )


# Start the program
if __name__ == "__main__":
    main()
