#Name: Ozan Sarpkaya
#Assignment: Code Classes and Numerology
#Reflection is in my Numerology python file!
#----------------------------------------------

from Numerology import Numerology
#Importing my Numerology class from the Numerology file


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
    nameOS = input("Enter your name: ")
    while nameOS == "":
        print("You must enter a name.")
        nameOS = input("Enter your name: ")

    #Using another while loop to make sure a birth date is entered in a valid format, calling back on my
    #previous function
    dobOS = input("Enter your birth date (mm-dd-yyyy or mm/dd/yyyy): ")
    while not ValidDate(dobOS):
        print("Invalid date. Try again. (Use mm-dd-yyyy or mm/dd/yyyy).")
        dobOS = input("Enter your birth date (mm-dd-yyyy or mm/dd/yyyy): ")

    #Need to make an object variable that calls on the Numerology file (__init__ line)
    userOS = Numerology(nameOS, dobOS)

    #Now I just call on all my public methods from Numerology using getters and print the result for each
    #First print() just for a space in the output

    print()
    print("Client Name: ", userOS.getName())
    print("Client DOB: ", userOS.getBirthdate())
    print("Life Path Number: ", userOS.getLifePath())
    print("Attitude Number: ", userOS.getAttitude())
    print("Birthday Number: ", userOS.getBirthday())
    print("Personality Number: ", userOS.getPersonality())
    print("Power Name Number: ", userOS.getPowerName())
    print("Soul Number: ", userOS.getSoul())

main()
