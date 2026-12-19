#Name: Ozan Sarpkaya
#Assignment: Password Validator
#Reflection:

#   Share what you liked about this assignment: I liked how this assignment felt like I was putting puzzle pieces
#together. Once I figured out how to properly use my for loops with if statements,while making sure my indents were
#correct, it was like I was just filling in a big puzzle.
#   Share what you struggled with: I had to look around the internet (no AI) to learn more about the split method when
#splitting the first and last name into the initials. I was trying to do it using only one variable at first.
#Another struggle was the very last check, the duplicate character check, for me. I had to try different iterations
#and break it down to pieces while also searching the internet for resources on breaking it down as well (no AI!)
#   How did you write your code to be efficient and reduce redundancy: I think I reduced redundancy by not making all
#the checks as a big if/elif chain because that was my original idea but after trying that for a bit, I realized how
#long the code would be and I didn't like it. I liked splitting up each check for each different step and using a
#boolean flag instead, it seemed much simpler.
#   Share exactly 2 things you learned on this assignment:
#   1: The use of the split method because I don't think I've used it before while being aware of it at least.
#   2: I don't remember using booleans flags much in python 1, it's possible I could have, but I think I understood
#the use of them way more in this assignment!


#I'm going to be following the steps from the assignment in order as best I can and commenting along the way
#though I might have to jump around some :)
def main():

#First step is to ask for a first and last name and store it in a variable
    sNameOS = input("Enter your first and last name, such as John Smith: ")

#Making a flag that will control my while loop below it, this flag and while loop makes it so
#a password isn't valid until all checks are cleared. It's also a bool data type since it's either True or False
    bValidPasswordOS = False
    while bValidPasswordOS == False:

#Asking user to enter a password and then storing that in a variable
        sPasswordOS = input("Enter your new password: ")

#Extracting the initials from sNameOS using the split method which puts the initials into a list
        sNameSplitOS = sNameOS.split()
        sInitialsOS = sNameSplitOS[0][0] + sNameSplitOS[1][0]

#Instead of using an if/elif chain, I'm going to use more boolean flags that basically assumes the password is true
#until it fails one of the checks.
#So I'm declaring it true for now and then false *after each check* when the check doesn't clear

        bCheckFlagOS = True

#Going to use the len function in an if loop to make sure the password length is between 8 and 12 characters
        if len(sPasswordOS) < 8 or len(sPasswordOS) > 12:
            print("Password must be between 8 and 12 characters!")
            bCheckFlagOS = False

#Using the startswith method in an if loop to check if the password starts with "pass" or "Pass"
        if sPasswordOS.startswith("Pass") or sPasswordOS.startswith("pass"):
            print("Password can't start with Pass or pass!")
            bCheckFlagOS = False

#Making a for loop to loop through each character to make sure at least one letter is uppercase, and then doing the
#same for lowercase.
#Making another boolean flag before the for loop to start off on False, since it hasn't detected an uppercase yet

        bUpperFlagOS = False
        for sCharOS in sPasswordOS:
            if sCharOS >= "A" and sCharOS <= "Z":
                bUpperFlagOS = True
        if bUpperFlagOS == False:
            print ("Password must contain at least 1 uppercase letter!")
            bCheckFlagOS = False

#Doing the same for lowercase letters now

        bLowerFlagOS = False
        for sCharOS in sPasswordOS:
            if sCharOS >= "a" and sCharOS <= "z":
                bLowerFlagOS = True
        if bLowerFlagOS == False:
            print("Password must contain at least 1 lowercase letter!")
            bCheckFlagOS = False

#Using the same for loop as I did above for the numbers check here! Utilizing another boolean flag!

        bNumberFlagOS = False
        for sCharOS in sPasswordOS:
            if sCharOS >= "0" and sCharOS <= "9":
                bNumberFlagOS = True
        if bNumberFlagOS == False:
            print("Password must contain at least 1 number!")
            bCheckFlagOS = False

#Need to make a variable defining all the special characters. I can call back on it in the following for loop
#for the special characters check. Another boolean flag check too!

        sSpecialCharsOS = "!@#$%^"
        bSpecialFlagOS = False
        for sCharOS in sPasswordOS:
            if sCharOS in sSpecialCharsOS:
                bSpecialFlagOS = True
        if bSpecialFlagOS == False:
            print("Password must contain at least 1 of these special characters: ! @ # $ % ^")
            bCheckFlagOS = False

#Using the lower method to convert the initials of the user and the password to lowercase, that way I can have it
#check to see if the initials are used in the password at all.

        if sInitialsOS.lower() in sPasswordOS.lower():
            print("Password must not contain user initials!")
            bCheckFlagOS = False

#Using the same lower method to check for duplicates in the password. It's easier to convert it all to lowercase to
#check for duplicates.

#Conversion:
        sPasswordLowerOS = sPasswordOS.lower()

#Need a list that will store the checked characters as the code checks through the provided password:
        sCheckedOS = []

#Another boolean flag that starts off as false:
        bDupeCharsOS = False

#Start the for loop, will use the append method so it adds each character to the Checked list as it goes through
#Using the count method to keep track of each character occurrence and trying to print that out to the user:
        for sCharOS in sPasswordLowerOS:
            if sCharOS not in sCheckedOS:
                sCheckedOS.append(sCharOS)
                iCharCountOS = sPasswordLowerOS.count(sCharOS)

#Establishing that any occurrence of a character more than once is a duplicate and will fail the check if so:
                if iCharCountOS >1:
                    if bDupeCharsOS == False:
                        print("These characters appear more than once: ")
                        bDupeCharsOS = True
                    print(sCharOS + " appears " + str(iCharCountOS) + " times!")
        if bDupeCharsOS ==True:
            bCheckFlagOS = False

#Had to add a second print statement that showed how many times a character duplicated if there was one
#Also had to convert the iCharCount variable to a string in that print statement

#Finishing off the code by calling back my boolean check flag in one final if/else statement
#Also closing out my while loop from the beginning of all the checks

        if bCheckFlagOS == True:
            print("Password is valid and OK to use!")
            bValidPasswordOS = True

        else:
            print()

main()