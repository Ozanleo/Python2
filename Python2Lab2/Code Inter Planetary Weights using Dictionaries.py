#Name: Ozan Sarpkaya
#Assignment: Inter Planetary Weights using Dictionaries
#Reflection:

#   Share what you liked about this assignment:
# I liked being able to make the assignment almost like 1 big question and answer, back and forth. It helped me
#understand how to work through each step by asking myself "how do I get there" referring to what the instructions
#were saying at any given time through the assignment.

#   Share what you struggled with:
#Because I like doing things in order of how it's listed out, I initially had the code ask if the user wanted to see
#the history even when the code first ran. I realized after the fact, while I was in my output pickle step, that that
#didn't make much sense and I had to figure out how to make it so it didn't ask if you wanted to see the history
#with the first run. It asks now when you run the program again, because of the len function I added to the
#show history step! I did utilize google searches (no AI!) to find out how to do this!
#   How did you like working with dictionaries and pickling concepts
#Dictionaries are really useful when storing and using data, and it's cool how you can pull values out to use whenever
#in your coding. That also works in line with pickling because it's incredibly useful to be able to save information
#to use later on in a different session.

#   Share exactly 2 things you learned on this assignment:
#   1: I never put two and two together but I learned that pickle only reads in binary because it stores the data from
#the files in bytes, and not in text. That's why rb and wb were necessary in this when using pickle.
#   2: It's really simple but I still find f-string formatting really satisfying when it works. I am big on organization
#and having a way to organize the output the way you can in python, is really nice!

#-------------------------

#I'm going to be following the steps from the assignment in order as best I can and commenting along the way
#though I might have to jump around some :)

#Need to import pickle so that I can pickle the file later on and save the history from the outputs

import pickle

#Everything is going to happen in my main function:
def main():

#Creating a dictionary that will have the conversion factors for each planet, assigning keys and values! I'm
#going to make it look organized so it's easier to read for myself.
#Key = planet name
#Value = surface gravity factor

    dictPlanetSurfaceGravityOS = {
        "Mercury": 0.38,
        "Venus": 0.91,
        "Moon": 0.165,
        "Mars": 0.38,
        "Jupiter": 2.34,
        "Saturn": 0.93,
        "Uranus": 0.92,
        "Neptune": 1.12,
        "Pluto": 0.066,
    }

#Opening the pickling file that stored previous values from history. Naming the file name as instructed!
    sFileNameOS = "osPlanetaryWeights.db"

#Going to use a try/except to make sure the file exists and to open it, important for first time running the code
#Because pickle files are binary and not text files, I have to use "rb" to read the binary from the file.
    try:
        fileHistoryOS = open(sFileNameOS, "rb")
#Transferring the contents of the .db into a dictionary using the load method from pickle
        dictPlanetHistoryOS = pickle.load(fileHistoryOS)
#Closing the file
        fileHistoryOS.close()
    except (FileNotFoundError, EOFError):
#Honestly, both those exception errors were something pycharm sort of autofilled for me, but I did find out that:
#FileNotFoundError means no file made yet and EOFError means the file is made but it's empty right now.

#I have to declare my history dictionary
        dictPlanetHistoryOS ={}


###--- Had to come back and add another if statement prior to the one mentioned below ---
#Using the len function to make sure it doesn't ask the user to see the history if there is none!
#Then I can ask if the user would like to see the history
    if len(dictPlanetHistoryOS) > 0:
        sShowHistoryOS = input("Would you like to see the history? (y/n): ")

#Making an if statement followed by for loops to show the history if the user requests for it.
#Utilizing the upper method so that both Y and y work when the user inputs yes.
#Utilizing the items method to search the dictionary for previous entries by giving me each key/value pair.
#My loop variable, "dictHistoryWeightsOS", isn't necessarily a dictionary; it's used to process each value that is
#pulled out of my Planet History dictionary.


        if sShowHistoryOS.upper() == "Y":
            for sHistoryNameOS, dictHistoryWeightsOS in dictPlanetHistoryOS.items():
                print(f"{sHistoryNameOS}, here are your weights on our Solar System's planets.")
#Formatted to include the ' in Solar System's
                for sPlanetsOS, fWeightsOS in dictHistoryWeightsOS.items():
                    sOutputLabelOS = f"Weight on {sPlanetsOS}:"
                    print(f"{sOutputLabelOS:<20}{fWeightsOS:10.2f}")
#f-string formatted to make the output label(planet names) be left aligned 20 characters and then the output weights
#will be taking up 10 positions rounded to 2 decimal places.

#----Going to be breaking down step 5 from the instructions to organize myself and make my comments more readable

#Starting with a while True loop that will prompt the user for a unique name
#Using the title method which makes any entry capitalize the first letter, so no duplicates of upper and lowercase names
#can happen.
    while True:
        sNameOS = input("What is your name? (Enter key to quit): ").title()

#if statement for the "enter key to quit" part, so a blank name will exit the loop
        if sNameOS == "":
            break

#Another if statement to check to see if the name is already in my Planet History dictionary;
#If it is, then continue will make it so it jumps back to the top of this loop
        if sNameOS in dictPlanetHistoryOS:
            print(f"{sNameOS} is already in the history file. Enter a unique name!")
            continue

#Prompting for user's earth weight using try/except to catch invalid numeric data, another while True loop.
#Will have it keep prompting until a valid weight is entered, anything above 0 should work.
        while True:
            try:
                fEarthWeightOS = float(input("What is your weight: "))
                if fEarthWeightOS <= 0:
                    print("Weight must be greater than zero!")
                    continue
#Also need to make sure that numeric data is entered, and not alphabetical:
                break
            except ValueError:
                print("That is not a valid number!")

#Delcaring another dictionary
        dictPersonWeightsOS = {}

#Outputting the name and making sure to use f-string formatting again to include the ' in Solar System's
        print(f"{sNameOS}, here are your weights on our Solar System's planets.")

#Utilizing my Planet Surface Gravity factor dictionary to compute and output the earth weight for each planet:
        for sPlanetsOS, fGravityFactorOS in dictPlanetSurfaceGravityOS.items():
#Computation: Planet Weight = earth weight x surface gravity factor
            fPlanetWeightOS = fEarthWeightOS * fGravityFactorOS

#Adding the person's name and dictPersonWeightsOS for each planet to dictPlanetHistoryOS
            dictPersonWeightsOS[sPlanetsOS] = fPlanetWeightOS
#Outputting the planet label now:
            sOutputLabelOS = f"Weight on {sPlanetsOS}:"
#Outputting the computed product using the same f-string formatting as before! (In my show history step)
            print(f"{sOutputLabelOS:<20}{fPlanetWeightOS:10.2f}")


#Adding the person's name and dictPersonWeightsOS to dictPlanetHistoryOS
        dictPlanetHistoryOS[sNameOS] = dictPersonWeightsOS

#Now finally, before the main function ends, going to pickle the dictPlanetHistoryOS to the db file I created before
#Need to use "wb" to write binary, because pickle only processes binary!
#pickle has a dump function that basically puts all the information requested into what follows, the file in this case.
    fileHistoryOS = open(sFileNameOS, "wb")
    pickle.dump(dictPlanetHistoryOS, fileHistoryOS)
    fileHistoryOS.close()

main()