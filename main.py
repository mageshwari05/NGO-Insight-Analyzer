# ----------------------------------------
# NGO INSIGHT ANALYZER
# Developed using Python, Pandas and Matplotlib
# ----------------------------------------

# Import required libraries
import pandas as pd
import matplotlib.pyplot as plt

# Read NGO data from CSV file
df = pd.read_csv("NGO_DATA.csv")

# ----------------------------------------
# Display all NGO records
# ----------------------------------------
def display():
    print(df)

# ----------------------------------------
# Search NGO by Name, State, District or Sector
# ----------------------------------------
def search():
    print("1.Name 2.State 3.District 4.Sector")

    c = input("Choice: ")

    # Select the column based on user choice
    col = {
        "1": "NGO Name",
        "2": "State",
        "3": "District",
        "4": "Sector"
    }.get(c)

    if not col:
        print("Invalid")
        return

    # Take search value from user
    key = input(f"Enter {col}: ")

    # Display matching records
    print(df[df[col].astype(str).str.contains(key, case=False, na=False)])

# ----------------------------------------
# Filter NGO records
# ----------------------------------------
def filter_data():

    print("1.State 2.Sector 3.Volunteers > 4.Beneficiaries >")

    c = input("Choice: ")

    # Filter by State
    if c == "1":
        print(df[df["State"] == input("State: ")])

    # Filter by Sector
    elif c == "2":
        print(df[df["Sector"] == input("Sector: ")])

    # Filter by Volunteer Count
    elif c == "3":
        print(df[df["Volunteers"] > int(input("Minimum Volunteers: "))])

    # Filter by Beneficiaries
    elif c == "4":
        print(df[df["Beneficiaries"] > int(input("Minimum Beneficiaries: "))])

# ----------------------------------------
# Display statistics
# ----------------------------------------
def statistics():

    # Summary statistics
    print(df.describe())

    # Count NGOs by State
    print("\nNGOs by State")
    print(df.groupby("State")["NGO Name"].count())

    # Count NGOs by Sector
    print("\nNGOs by Sector")
    print(df.groupby("Sector")["NGO Name"].count())

# ----------------------------------------
# Generate Charts
# ----------------------------------------
def charts():

    while True:

        print("1.Bar 2.Pie 3.Line 4.Back")

        c = input("Choice: ")

        # Bar Chart
        if c == "1":

            s = df["State"].value_counts()

            plt.figure(figsize=(8,5))
            plt.bar(s.index, s.values)
            plt.xticks(rotation=45)
            plt.title("NGOs by State")
            plt.tight_layout()
            plt.show()

        # Pie Chart
        elif c == "2":

            s = df["Sector"].value_counts()

            plt.figure(figsize=(7,7))
            plt.pie(s.values,
                    labels=s.index,
                    autopct="%1.1f%%")
            plt.title("NGOs by Sector")
            plt.show()

        # Line Chart
        elif c == "3":

            plt.figure(figsize=(10,5))
            plt.plot(df["NGO Name"],
                     df["Beneficiaries"],
                     marker="o")
            plt.xticks(rotation=90)
            plt.tight_layout()
            plt.show()

        # Return to Main Menu
        else:
            break

# ----------------------------------------
# Add a New NGO Record
# ----------------------------------------
def add():

    global df

    # Take user input
    rec = {
        "NGO Name": input("NGO Name: "),
        "State": input("State: "),
        "District": input("District: "),
        "Sector": input("Sector: "),
        "Volunteers": int(input("Volunteers: ")),
        "Beneficiaries": int(input("Beneficiaries: "))
    }

    # Add new record
    df.loc[len(df)] = rec

    print("Added Successfully.")

# ----------------------------------------
# Update Volunteer Count
# ----------------------------------------
def update():

    global df

    name = input("NGO Name: ")

    # Check NGO exists
    if name in df["NGO Name"].values:

        df.loc[df["NGO Name"] == name,
               "Volunteers"] = int(input("New Volunteers: "))

        print("Updated Successfully.")

    else:
        print("NGO Not Found.")

# ----------------------------------------
# Delete NGO Record
# ----------------------------------------
def delete():

    global df

    name = input("NGO Name: ")

    # Delete selected NGO
    if name in df["NGO Name"].values:

        df.drop(df[df["NGO Name"] == name].index,
                inplace=True)

        df.reset_index(drop=True,
                       inplace=True)

        print("Deleted Successfully.")

    else:
        print("NGO Not Found.")

# ----------------------------------------
# Save Data to CSV File
# ----------------------------------------
def save():

    df.to_csv("NGO_DATA.csv",
              index=False)

    print("Data Saved Successfully.")

# ----------------------------------------
# Main Menu
# ----------------------------------------
while True:

    print("\n========== NGO INSIGHT ANALYZER ==========")

    print("1. Display")
    print("2. Search")
    print("3. Filter")
    print("4. Statistics")
    print("5. Charts")
    print("6. Add")
    print("7. Update")
    print("8. Delete")
    print("9. Save")
    print("10. Exit")

    ch = input("Enter your Choice: ")

    # Call Display Function
    if ch == "1":
        display()

    # Call Search Function
    elif ch == "2":
        search()

    # Call Filter Function
    elif ch == "3":
        filter_data()

    # Call Statistics Function
    elif ch == "4":
        statistics()

    # Call Charts Function
    elif ch == "5":
        charts()

    # Call Add Function
    elif ch == "6":
        add()

    # Call Update Function
    elif ch == "7":
        update()

    # Call Delete Function
    elif ch == "8":
        delete()

    # Call Save Function
    elif ch == "9":
        save()

    # Exit Program
    elif ch == "10":
        print("Thank You for Using NGO Insight Analyzer!")
        break

    # Invalid Choice
    else:
        print("Invalid Choice. Please Try Again.")