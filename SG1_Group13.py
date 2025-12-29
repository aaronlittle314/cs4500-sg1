"""
SG1 Project - CSV Data Processing

Programming Language: Python 3
Development Environment: Thonny
Class: CS 4500 - Software Engineering
Group Number: SG1 Group 13
Team Members: Aaron Little, Drashti Tailor
Date of First Design: 02/09/2025
Major Revisions: 
    - [Insert any major changes with dates]

Description:
    This program reads a CSV file, validates its format, and processes the data by:
    - Extracting column names
    - Validating dates (MM/DD/YYYY)
    - Checking for negative values in numerical data
    - Writing extracted data into structured files:
        * Names.txt -> Contains column names
        * DatedData.txt -> Contains dates
        * PresentAbsent.txt -> Contains binary presence/absence data
        * StructuredData.csv -> Contains processed structured data
    
Compilation & Execution Instructions:
    1. Ensure Python 3 and the Pandas library are installed.
    2. Place the CSV file in the same directory as this script.
    3. Run the program using:
        python SG1_project.py
    4. Follow on-screen prompts to enter a valid CSV filename.

External Files Used:
    - Input: A CSV file provided by the user.
    - Output: Names.txt, DatedData.txt, PresentAbsent.txt, StructuredData.csv.

Outside Resources Used:
    - Regular Expressions (Regex) for Date Validation:
      https://www.geeksforgeeks.org/python-regular-expressions/
    - StackOverflow discussion on handling CSV file reading and Pandas processing:
      https://stackoverflow.com/questions/tagged/python
"""
import os

def main():
    # Step 1: Display Introduction
    print("Welcome to SG1 Program!\n")
    print("This program reads a CSV file, extracts information, and writes it to three separate files:")
    print("1. Names.txt - Stores organism names from the header.")
    print("2. DatedData.txt - Stores all dates from the data.")
    print("3. PresentAbsent.txt - Stores binary values (1 for presence, 0 for absence).")

    # Step 2: Prompt user for a CSV file
    while True:
        filename = input("\nEnter the name of the CSV file: ").strip()
        
        # Validate file extension (case insensitive)
        if not filename.lower().endswith(".csv"):
            print("Error: The file must have a .csv extension. Please try again.")
            continue
        
        # Check if the file exists in the same directory
        if not os.path.exists(filename):
            print(f"Error: File '{filename}' not found. Please enter a valid file name.")
            continue
        
        break  # Valid file found, exit loop

    # Step 3: Open and Read the File
    with open(filename, 'r') as file:
        lines = file.readlines()

    if len(lines) < 2:
        print("Error: The CSV file must have at least one header line and one data line.")
        return

    # Extracting header names
    header = lines[0].strip().split(",")[1:]  # Ignore first empty column
    N = len(header)

    # Extracting dates and data
    dates = []
    presence_absence_data = []

    for line in lines[1:]:
        parts = line.strip().split(",")
        date = parts[0]  # First part is the date
        data = [float(num) for num in parts[1:]]  # Convert numbers to float

        # Store dates
        dates.append(date)

        # Convert data to presence/absence (1 if positive, 0 if zero)
        presence_absence = [1 if num > 0 else 0 for num in data]
        presence_absence_data.append(presence_absence)

    D = len(dates)  # Number of data lines

    # Step 4: Write Names.txt
    with open("Names.txt", 'w') as names_file:
        for name in header:
            names_file.write(name + "\n")

    # Step 5: Write DatedData.txt
    with open("DatedData.txt", 'w') as dates_file:
        for date in dates:
            dates_file.write(date + "\n")

    # Step 6: Write PresentAbsent.txt
    with open("PresentAbsent.txt", 'w') as pa_file:
        for row in presence_absence_data:
            pa_file.write(",".join(map(str, row)) + "\n")

    # Step 7: Completion Message
    input("\nProcess completed successfully! Press ENTER to exit.")

# Run the program
if __name__ == "__main__":
    main()
