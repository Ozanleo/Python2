#Name: Ozan Sarpkaya
#Assignment: Python SQL Database Interaction
#Reflection:
#   Share what you liked about this assignment?
#I liked being able to relate this code to something really useful in real life, tracking your retirement fund!
#   Share what you struggled with?
#Honestly, this assignment clicked with me. I was looking through all the SQL examples on Blackboard through the
#whole thing, and I was able to relate almost all of this assignment to something Prof C. showed there through pdf files,
#videos, and even the past real estate assignment.
#   In your own words describe how decoration works $ how does it help coders write better code?
#I think this is a repeat question from the last assignment:
#Decoration makes it so the method turns into something that can be read like a variable sort of. This makes it easier
#on coders because it eliminates a lot of redundancy while also being able to utilize the methods they need.
#   In your own words how does the DDL and DML Statements work and how you used them?
#I used DDL statements to create the table, that's all that DDL is used for here.
#I used DML statements to insert the data into the table.
#   In your own words describe how the SQL Select Joins work in your code?
#So, because I made 3 different tables for each text file and pieces of information provided, I had to join all that
#data into one table in the end. SQL "Select" is used to select the columns I wanted from each table, "From" names the
#3 tables I'm joining, "Where" joins my Employee and Pay data together, "And" joins my Pay and Social Security Minimum
#data together, and "Order" sorts the results of the join by name and then by year.
#   Share exactly 2 things you learned in this assignment:
#1. The use of DDL and DML statements in SQL to create and then add data to a table inside a database file.
#2. Being able to join the tables I created from this file into another file and then output that data fully.
#---------------------------------------------------------------------------

###This is part 1 of the assignment - the data creation, import and insertion.

import sqlite3
#I think pycharm might have sqlite imported by default but I'm writing this out just in case!
import csv
#I need to import csv because the text files are comma separated values!

#Establishing a connection and creating the database
dbConnection = sqlite3.connect("RetirementOS.db")
dbCursor = dbConnection.cursor()

#Creating the database tables using DDL statements
dbConnection.execute("CREATE TABLE IF NOT EXISTS Employee(EmployeeID integer, Name text)")
dbConnection.execute("CREATE TABLE IF NOT EXISTS Pay(EmployeeID integer, Year integer, Earnings real)")
dbConnection.execute("CREATE TABLE IF NOT EXISTS SocialSecurityMin(Year integer, Minimum real)")

#Insert the Employee data using DML(SQL) statements
dbCursor.execute("SELECT COUNT(*) FROM Employee")
#Making it so it only inserts if the table is empty, so it doesn't insert it twice
iCountOS = dbCursor.fetchone()[0]
#Using csv to read the files and using the "next" method so that it skips the headings when reading
if iCountOS == 0:
    fileEmployeeOS = open("Employee.txt", "r")
    csvEmployeeOS = csv.reader(fileEmployeeOS)
    next(csvEmployeeOS)

#Need a for loop to go through the Employee file and insert the data from it
#Having it make a list from each comma separated value
    for lstFieldsOS in csvEmployeeOS:
        if len(lstFieldsOS) > 0:        #This should make it so it skips any blank lines while reading through the file
#Making sure to start at column #0
            iEmployeeIDOS = int(lstFieldsOS[0])
            sNameOS = lstFieldsOS[1]
            sSQLStatementOS = f"INSERT INTO Employee(EmployeeID, Name) values({iEmployeeIDOS}, '{sNameOS}')"
            print(sSQLStatementOS)
            dbConnection.execute(sSQLStatementOS)
    fileEmployeeOS.close()
else:
    print("Employee Data already inserted.")

#Insert the Pay data using DML statements - same thing as above except using the Pay text file now
dbCursor.execute("SELECT COUNT(*) FROM Pay")
iCountOS = dbCursor.fetchone()[0]

if iCountOS == 0:
    filePayOS = open("Pay.txt", "r")
    csvPayOS = csv.reader(filePayOS)
    next(csvPayOS)

    for lstFieldsOS in csvPayOS:
        if len(lstFieldsOS) > 0:
            iEmployeeIDOS = int(lstFieldsOS[0])
            iYearOS = int(lstFieldsOS[1])
            fEarningsOS = float(lstFieldsOS[2])
            sSQLStatementOS = f"INSERT INTO Pay(EmployeeID, Year, Earnings) values({iEmployeeIDOS},{iYearOS},{fEarningsOS})"
            print(sSQLStatementOS)
            dbConnection.execute(sSQLStatementOS)
    filePayOS.close()
else:
    print("Pay Data already inserted.")

#Insert the Social Security Minimum data using DML statements
#Same thing as above again, except using the Social Security Minimum text file now
dbCursor.execute("SELECT COUNT(*) FROM SocialSecurityMin")
iCountOS = dbCursor.fetchone()[0]

if iCountOS == 0:
    fileSSMinOS = open("SocialSecurityMinimum.txt", "r")
    csvSSMinOS = csv.reader(fileSSMinOS)
    next(csvSSMinOS)

    for lstFieldsOS in csvSSMinOS:
        if len(lstFieldsOS) > 0:
            iYearOS = int(lstFieldsOS[0])
            fMinimumOS = float(lstFieldsOS[1])
            sSQLStatementOS = f"INSERT INTO SocialSecurityMin(Year, Minimum) values({iYearOS},{fMinimumOS})"
            print(sSQLStatementOS)
            dbConnection.execute(sSQLStatementOS)
    fileSSMinOS.close()
else:
    print("Social Security Minimum Data already inserted.")

#Committing all the data above and then closing the connection - that should be it for part 1!
dbConnection.commit()
dbConnection.close()
