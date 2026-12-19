#Name: Ozan Sarpkaya
#Assignment: Code Classes and Numerology
#Reflection:

#   Share what you liked about this assignment:
#I liked being able to work between 2 different python files while working towards the same objective. Like it was
#really cool being able to go back and forth and match what I was connecting and using between each file
#   Share what you struggled with:
#I kept getting a NameError error message for a bit because I had forgotten to make an object variable in the
#Use Numerology file that calls back to this file's class being initialized
#I also just feel like I'm getting the vernacular confused, between calling things methods or classes or functions.
#   Think back to a previous assignment how could you rewrite it to use Python Classes?
#We could have used classes similar to these in the planetary weights assignment. We could have made each planet have
#their own private class method with their gravity factor and have the computations done in that class itself.
#Then we could have called on it in another file if we wanted to make it really similar to this assignment too.
#   Share exactly 2 things you learned on this assignment:
#   1: Public and private class methods and their use cases for each.
#   2: Properly using getters between files to get the information I need, when I need it.
#
#-------------------------

#This will be my Numerology class that does all the calculations
#The dunders "__" are private and only used here!

class Numerology:

#I'm putting my conversion grid in a dictionary up here so that I can call on it later on
#Key = number
#Value = string of letters that convert

    __LetterGroupsOS = {
        1: "AJS",
        2: "BKT",
        3: "CLU",
        4: "DMV",
        5: "ENW",
        6: "FOX",
        7: "GPY",
        8: "HQZ",
        9: "IR"
    }
#Need to make another class variable that holds my vowels since different parts of the numerology need them
    __VowelsOS = "AEIOU"

#Setting up my class now, with __init__ to initialize the whole class and setting up my 'self' objects after
    def __init__(self, sNameOS, sDOBOS):
        #Utilizing the .upper method so it makes everything uppercase and easier to convert
        self.__name = sNameOS.upper()
        self.__dob = sDOBOS

#-------- Private methods that my Use Numerology python file does not need --------

    def __sumDigits(self, digitsOS):
    #Using a for loop to add all the digits together, ignoring separators like '-' and '/' by using the .isdigit method
        total = 0
        for digit in digitsOS:
            if digit.isdigit():
                total += int(digit)
        return total

    def __reduce(self, numberOS):
        #Using a while loop that will add the numbers together until one number is left
        while numberOS > 9:
            numberOS = self.__sumDigits(str(numberOS))
        return numberOS

    def __letterValue(self, letterOS):
        #Need to find the group containing this letter and return its number from my dictionary
        #Using a for loop for this as well as the .items method to read and pull from the dictionary
        for value, letters in self.__LetterGroupsOS.items():
            if letterOS in letters:
                return value
    #If it isnt a letter then it should return a 0 instead
        return 0

    def __sumName(self, needVowelsOS):
        #This method is for the soul and personality numbers that require vowels to compute
        #If needVowelsOS is set to True, then it adds the vowels (soul)
        #If its set to False, then it just adds the consonants (personality)
        total = 0
        for letter in self.__name:
            isVowel = letter in self.__VowelsOS
            if isVowel == needVowelsOS:
                total += self.__letterValue(letter)
        #Will need to reduce the total to a single digit
        return self.__reduce(total)

#-------- Public methods that my Use Numerology python file will need --------

    def getName(self):
        return self.__name  #Returns the subjects name

    def getBirthdate(self):
        return self.__dob   #Returns the subjects date of birth

    def getAttitude(self):
        return self.__reduce(self.__sumDigits(self.__dob[0:5])) #Returns computed attitude number
    #Need to reduce just in case the first 5 digits are above 9 when added together

    def getBirthday(self):
        return self.__reduce(self.__sumDigits(self.__dob[3:5]))   #Returns computed birthday number
    #Also reducing just in case the 2 'day' numbers are above 9 when added together

    def getLifePath(self):
        return self.__reduce(self.__sumDigits(self.__dob))  #Returns computed life path number
    #Reducing again because the dob numbers could be above 9 when added together

    def getPersonality(self):
        return self.__sumName(False)    #Returns computed personality number
    #Setting my sumName method to false will not include the vowels

    def getSoul(self):
        return self.__sumName(True)     #Returns computed soul number
    #Setting my sumName method to true will add the vowels only

    def getPowerName(self):
        return self.__reduce(self.getSoul() + self.getPersonality())    #Returns computed power name number
    #Adding personality and soul numbers, while reducing them
