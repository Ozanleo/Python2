#Name: Ozan Sarpkaya
#Assignment: Code Classes and Numerology + Inheritance now!
#---------------------------------

###---- I copied over my Numerology python file for this inheritance assignment so I got rid of the reflection for the
#original assignment. My reflection for the inheritance part will be in my NumerologyLifePathDetails python file!

### Also, I implemented your feedback from the Numerology assignment into this file

#---------------------------------

#This will be my Numerology class that does all the calculations
#The dunders "__" are private and only used here!

class Numerology:

#I got rid of my dictionary for the letter groups because the formulas you gave in your feedback will get the numbers
#I need for any given part

#Need to make a class variable that holds my vowels still
    __VowelsOS = "AEIOU"

#Setting up my class, with __init__ to initialize the whole class and setting up my 'self' objects after
###Putting all my self variables in this class - all of the logic should be done here now!
    def __init__(self, sNameOS, sDOBOS):
#Utilizing the .upper method so it makes everything uppercase and easier to convert
        self.__sNameOS = sNameOS.upper()
        self.__sDOBOS = sDOBOS

#My variables that get the numbers from the birth date entered (either in mm/dd/yyyy or mm-dd-yyyy form)
#sumDigits will skip the separators ( '-' or '/')
#Also attempting to reduce number here, including that in the logic being done before the getters get to it
        self.__iLifePathNumberOS = self.__reduceNumber(self.__sumDigits(self.__sDOBOS))
        self.__iAttitudeNumberOS = self.__reduceNumber(self.__sumDigits(self.__sDOBOS[0:5]))
        self.__iBirthdayNumberOS = self.__reduceNumber(self.__sumDigits(self.__sDOBOS[3:5]))

#My variables that get the numbers from the name entered
#Using a for loop to loop through the name once and adding each letter's value to either the soul or personality total
#Vowel total = Soul total
#Consonant total = Personality total
        iSoulTotalOS = 0
        iPersonalityTotalOS = 0
        for sCharacterOS in self.__sNameOS:
            iValueOS = self.__convertCharToInteger(sCharacterOS)
            if sCharacterOS in self.__VowelsOS:
                iSoulTotalOS += iValueOS
            else:
                iPersonalityTotalOS += iValueOS

#Need to reduce each total to a single digit and store the results
        self.__iSoulNumberOS = self.__reduceNumber(iSoulTotalOS)
        self.__iPersonalityNumberOS = self.__reduceNumber(iPersonalityTotalOS)

#Power Name = Soul + Personality, reduced to a single digit
        self.__iPowerNameOS = self.__reduceNumber(self.__iSoulNumberOS + self.__iPersonalityNumberOS)

# ---------- Private helper methods ------------

    def __convertCharToInteger(self, sCharacterOS):
#Starting at 0 in case something that is not A-Z is given
        iValueOS = 0
        sUpperOS = sCharacterOS.upper()
#From the feedback, ord() gives the letter's ASCII code
#Subtracting 65 gives the value to the letter
#% 9 makes the letters repeat in groups of 9
# ^ I had to look this up for more details since I wasn't well versed in using this formula before
#Utilizing the .isalpha method from the feedback as well
        if sCharacterOS.isalpha():
            iValueOS = (ord(sUpperOS) - 65) % 9 + 1

        return iValueOS

    def __sumDigits(self, sTextOS):
#This will add up every digit in the text while ignoring the separators ('-' and '/')
        iTotalOS = 0
        for sCharacterOS in sTextOS:
            if sCharacterOS.isdigit():
                iTotalOS += int(sCharacterOS)
        return iTotalOS

    def __reduceNumber(self, iNumberOS):
#Using a while loop to keep adding the digits together until only one digit is left
        while iNumberOS > 9:
            iNumberOS = (iNumberOS % 10) + (iNumberOS // 10)
#iNumberOS % 10 is the last digit and iNumberOS // 10 is everything before it
        return iNumberOS

#----- My new getters, that only return a value instead of doing any logic

    def getName(self):
        return self.__sNameOS

    def getBirthdate(self):
        return self.__sDOBOS

    def getAttitude(self):
        return self.__iAttitudeNumberOS

    def getBirthDay(self):
        return self.__iBirthdayNumberOS

    def getLifePath(self):
        return self.__iLifePathNumberOS

    def getPersonality(self):
        return self.__iPersonalityNumberOS

    def getPowerName(self):
        return self.__iPowerNameOS

    def getSoul(self):
        return self.__iSoulNumberOS