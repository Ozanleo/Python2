#Name: Ozan Sarpkaya
#Assignment: Lists and Real Estate Analyzer
#Reflection:

#   Share what you liked about this assignment:
#I liked having real world data, or at least data that looked real, to work with! It helped with understanding the use
#of code like this in the working world, I liked drawing that comparison from assignment work to work in the field.
#   Share what you struggled with:
#There were a few little things throughout the process that I forgot about or slipped my mind, such as modular division,
#how useful the len function is, and skipping the header column when extracting data from files. I had to go back and
#look through blackboard resources because I had trouble retaining some of that information! I also tried finding a way
#to make one of my functions a lambda function, but I couldn't figure out how to simplify them to one line like that.
#   Which approach did you use to import data and why did you choose it?
#I used the csv.reader after importing csv because the file we were working with is a .csv and that made the most
#sense to use for this assignment
#   Share exactly 2 things you learned on this assignment:
#   1: I learned about the csv.reader function in the csv module and how to utilize it to read the csv file for me!
#   2: I furthered my knowledge on storing data in dictionaries and being able to pull that data out to use wherever
#else I needed it! Especially when extracting the data from the columns in the file, that was cool!
#-------------------------

#I'm going to be following the steps from the assignment in order as best I can and commenting along the way
#though I might have to jump around some :)

import csv

#Unsure if I need to put my initials in function names too, but I am just in case

#Making my getDataInput function with my FileName argument
#Will utilize the 'with' statement this time to open and then close the file automatically, instead of manually doing so
#Also, I chose to import csv and use csv.reader to read my file since it's a csv file we're working with, and it made
#the most sense to me.
def getDataInputOS(sFileNameOS):
    with open(sFileNameOS, "r") as sFileDataOS:
        csvReaderOS = csv.reader(sFileDataOS)
#The csv reader will pull each row from the file and make it into a list for me
        listDataOS = list(csvReaderOS)
    return listDataOS

#Need to code a function getMedian that receives a list and returns a float without using the python statistics module:
#I need to sort the list first since the median is the middle value, it needs to be in order
#Using the sorted built-in function for this!
def getMedianOS(listDataOS):
    listSortedDataOS = sorted(listDataOS)
    iCountOS = len(listSortedDataOS)

#Finding the median if the number of entries is odd and if the number of entries is even
#Math: Using integer division to see if the number of entries is odd or even
    iMiddleOS = iCountOS // 2
#Math: Using modular division to see if there is exactly one item in the middle; meaning the number of entries is odd
    if iCountOS % 2 == 1:
        fMedianOS = float(listSortedDataOS[iMiddleOS])
    else:
#The other option is if the number of entries is even, so;
#Math: Using addition to add the two middle entries (middle entry + middle entry - 1) and then using float division
#to get the average of them both (divide by 2), making that total the median
        fMedianOS = (listSortedDataOS[iMiddleOS] + listSortedDataOS[iMiddleOS - 1]) / 2
    return float(fMedianOS)

#My main function will call my getDataInput function and the csv file with the data
def main():
    listDataOS = getDataInputOS("RealEstateData.csv")

#Need a list that will extract each price, which will then be used to get summary functions such as:
#Min, Max, Avg and Median
    listPricesOS = []

#I'll need dictionaries because I need to match each key(city, zip, property type totals) to a value (prices)
    dictCityTotalOS = {}
    dictZipTotalOS = {}
    dictPropertyTypeTotalOS = {}

#For loop that will read each record from the list, not sorted
#Using [1:] to skip reading the header since that's not information that's needed
    for listFieldsOS in listDataOS[1:]:
        if len(listFieldsOS) == 0:    #Added this on after because of an "index out of range" error that pycharm caught
            continue

#Extracting the columns from the data file:
#Column 1 = city (0 = street)
#Column 2 = zip
#Column 7 = property type
#Column 8 = price
        sCityOS = listFieldsOS[1]
        sZipOS = listFieldsOS[2]
        sPropertyTypeOS = listFieldsOS[7]
#Price must be converted to a float!
        fPriceOS = float(listFieldsOS[8])

#I have to add these prices to my list once they are extracted, using append
        listPricesOS.append(fPriceOS)

#Using if/else statements with my dictionaries to get the total price for city, zip, and property types
#If the key is already in the dictionary, it adds to the running total
#If the key is not already in the dictionary, it starts the total at that price
#City total:
        if sCityOS in dictCityTotalOS:
            dictCityTotalOS[sCityOS] = dictCityTotalOS[sCityOS] + fPriceOS
        else:
            dictCityTotalOS[sCityOS] = fPriceOS
#Zip total:
        if sZipOS in dictZipTotalOS:
            dictZipTotalOS[sZipOS] = dictZipTotalOS[sZipOS] + fPriceOS
        else:
            dictZipTotalOS[sZipOS] = fPriceOS
#Property type total:
        if sPropertyTypeOS in dictPropertyTypeTotalOS:
            dictPropertyTypeTotalOS[sPropertyTypeOS] = dictPropertyTypeTotalOS[sPropertyTypeOS] + fPriceOS
        else:
            dictPropertyTypeTotalOS[sPropertyTypeOS] = fPriceOS

#---Beginning of outputs
#Minimum, Maximum, Total(Sum), Average(Avg), and Median [from my getMedian function]
#f-string formatting!!
#Average will divide the total by how many prices there are

    fMinimumOS = min(listPricesOS)
    print(f"{'Minimum':<20}{fMinimumOS:>15,.2f}")

    fMaximumOS = max(listPricesOS)
    print(f"{'Maximum':<20}{fMaximumOS:>15,.2f}")

    fTotalOS = sum(listPricesOS)
    print(f"{'Sum':<20}{fTotalOS:>15,.2f}")

    fAverageOS = fTotalOS / len(listPricesOS)
    print(f"{'Avg':<20}{fAverageOS:>15,.2f}")

    fMedianOS = getMedianOS(listPricesOS)
    print(f"{'Median':<20}{fMedianOS:>15,.2f}")

#Outputting all summaries by city, zip, and property types
#Doing this using a for loop over each of their respective dictionary


#Summary by City:
    print()
    print("Summary by City:")
    for sCityOS in dictCityTotalOS:
        print(f"{sCityOS:<20}{dictCityTotalOS[sCityOS]:>16,.2f}")
#Summary by Zip:
    print()
    print("Summary by Zip:")
    for sZipOS in dictZipTotalOS:
        print(f"{sZipOS:<20}{dictZipTotalOS[sZipOS]:>16,.2f}")
#Summary by Property Type:
    print()
    print("Summary by Property Type:")
    for sPropertyTypeOS in dictPropertyTypeTotalOS:
        print(f"{sPropertyTypeOS:<20}{dictPropertyTypeTotalOS[sPropertyTypeOS]:>16,.2f}")

#Added a blank print() statement over each of the last 3 outputs to add some separation, makes the output look better

main()