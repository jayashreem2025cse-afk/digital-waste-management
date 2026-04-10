from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["digital_waste_db"]
collection = db["complaints"]

def add_complaint():
    location = input("Enter location: ")
    description = input("Enter waste description: ")
    
    complaint = {
        "location": location,
        "description": description,
        "status": "Pending"
    }
    
    collection.insert_one(complaint)
    print("Complaint added to MongoDB!\n")

def view_complaints():
    complaints = list(collection.find())

    if not complaints:
        print("\nNo complaints available.\n")
    else:
        print("\n----- Complaint List -----")
        for i, comp in enumerate(complaints):
            print(f"\nComplaint ID: {i+1}")
            print(f"Location     : {comp['location']}")
            print(f"Description  : {comp['description']}")
            print(f"Status       : {comp['status']}")
        print("\n---------------------------\n")

def update_status():
    complaints = list(collection.find())
    view_complaints()

    if complaints:
        index = int(input("Enter complaint number to update: ")) - 1

        if 0 <= index < len(complaints):
            collection.update_one(
                {"_id": complaints[index]["_id"]},
                {"$set": {"status": "Completed"}}
            )
            print("Status updated in MongoDB!\n")
        else:
            print("Invalid number.\n")

def delete_complaint():
    complaints = list(collection.find())
    view_complaints()

    if complaints:
        index = int(input("Enter complaint number to delete: ")) - 1

        if 0 <= index < len(complaints):
            collection.delete_one({"_id": complaints[index]["_id"]})
            print("Complaint deleted successfully!\n")
        else:
            print("Invalid number.\n")

def search_complaint():
    keyword = input("Enter location or keyword to search: ").lower()
    complaints = list(collection.find())

    found = False
    print("\n----- Search Results -----")

    for i, comp in enumerate(complaints):
        if keyword in comp["location"].lower() or keyword in comp["description"].lower():
            print(f"\nComplaint ID: {i+1}")
            print(f"Location     : {comp['location']}")
            print(f"Description  : {comp['description']}")
            print(f"Status       : {comp['status']}")
            found = True

    if not found:
        print("\nNo matching complaints found.\n")

    print("\n--------------------------\n")

while True:
    print("\n===== Digital Waste Management System =====")
    print("1. Add Complaint")
    print("2. View Complaints")
    print("3. Update Status")
    print("4. Delete Complaint")
    print("5. Search Complaint")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_complaint()
    elif choice == "2":
        view_complaints()
    elif choice == "3":
        update_status()
    elif choice == "4":
        delete_complaint()
    elif choice == "5":
        search_complaint()
    elif choice == "6":
        print("Exiting...")
        break
    else:
        print("Invalid choice. Try again.\n")