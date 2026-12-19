#Name: Ozan Sarpkaya
#Assignment: Numerology Inheritance
#Reflection is in my NumerologyLifePathDetails python file!

#----------------------------------------------------------

#Importing the child class NumerologyLifePathDetails
from NumerologyLifePathDetails import NumerologyLifePathDetails

#Copied over repeated code from my Use Numerology file and changed some variable names mainly

#Need to make a method to make sure the date entered is a valid date
#Generally, people put the date with a '/' or '-' in between the month and day as well as the day and year
#So I'm going to include those and say the dob should be 10 characters.
#Then, I can have those separators not be included in the digit check, to make sure 8 digits were entered.

def ValidDate(dateOS):

    if len(dateOS) != 10:
        return False
        #In mm/dd/yyyy format, the separators are in positions 2 and 5
    if dateOS[2] not in "-/" or dateOS[5] not in "-/":
        return False
        #All other positions should be a digit, and added together
        #Using the isdecimal method to make sure whole numbers are entered
    monthOS, dayOS, yearOS = dateOS[0:2], dateOS[3:5], dateOS[6:10]
    if not (monthOS + dayOS + yearOS).isdecimal():
        return False

    #One more check to make sure the month numbers are between 1-12 and the day numbers are between 1-31
    return 1 <= int(monthOS) <= 12 and 1 <= int(dayOS) <= 31

#Main function to gather all the information from the user
def main():
    #Using a while loop to ask the user for a name until something is given, can't be empty
    sNameOS = input("Enter your name: ")
    while sNameOS == "":
        print("You must enter a name.")
        sNameOS = input("Enter your name: ")

    #Using another while loop to make sure a birth date is entered in a valid format, calling back on my
    #previous function
    sDOBOS = input("Enter your birth date (mm-dd-yyyy or mm/dd/yyyy): ")
    while not ValidDate(sDOBOS):
        print("Invalid date. Try again. (Use mm-dd-yyyy or mm/dd/yyyy).")
        sDOBOS = input("Enter your birth date (mm-dd-yyyy or mm/dd/yyyy): ")

    #Need to make an object variable that calls on the NumerologyLifePathDetails file (__init__ line)
    userOS = NumerologyLifePathDetails(sNameOS, sDOBOS)

    # Print each result using the properties: no brackets after the names
    print()
    print("Client Name:", userOS.Name)
    print("Client DOB:", userOS.Birthdate)
    print("Life Path:", userOS.LifePath)
    print("Life Path Description:", userOS.LifePathDescription)
    print("Attitude:", userOS.Attitude)
    print("Birthday:", userOS.BirthDay)
    print("Personality:", userOS.Personality)
    print("Power Name:", userOS.PowerName)
    print("Soul:", userOS.Soul)

main()
