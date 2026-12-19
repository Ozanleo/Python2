#Name: Ozan Sarpkaya
#Assignment: Python SQL Database Interaction

### My reflection is in the part 1 python file!!
#----------------------------------------------------------------

###This is part 2 of the assignment - the data reporting.

import sqlite3
#I think pycharm might have sqlite imported by default but I'm writing this out just in case!

#Establishing a connection to the database
dbConnection = sqlite3.connect("RetirementOS.db")
dbCursor = dbConnection.cursor()

#Using SQL Select statements to Join the data:
#Employee -> Pay (EmployeeID column)
#Pay -> Social Security Minimum (Year column)
sSQLSelectOS = "SELECT Employee.Name, Pay.Year, Pay.Earnings, SocialSecurityMin.Minimum \
              FROM Employee, Pay, SocialSecurityMin \
              WHERE Employee.EmployeeID = Pay.EmployeeID \
              AND Pay.Year = SocialSecurityMin.Year \
              ORDER BY Employee.Name, Pay.Year"
dbCursor.execute(sSQLSelectOS)

#Printing out the data with f-string formatting by aligning the outputs
#Using the fetchall method to get all the data back in a list
#Each row in that list should now be a tuple because they are fixed values
#Naming the last column "Include" to match the sample output, but my variable for it will be called 'sCheckOS'
print(f"{'Employee Name':<20} {'Year':<10} {'Earnings':>15} {'Minimum':>15} {'Include':<10}")
for tupSQLRowsOS in dbCursor.fetchall():
    sNameOS = tupSQLRowsOS[0]
    iYearOS = tupSQLRowsOS[1]
    fEarningsOS = tupSQLRowsOS[2]
    fMinimumOS = tupSQLRowsOS[3]

#The last check, if Earnings >= Minimum, then that year counts towards retirement
    if fEarningsOS >= fMinimumOS:
        sCheckOS = "Yes"
    else:
        sCheckOS = "No"

#Inlcuding rounding of decimal points in the f-string formatting
    print(f"{sNameOS:<20} {iYearOS:<10} {fEarningsOS:>15,.2f} {fMinimumOS:>15,.2f} {sCheckOS:<10}")

#Close the connection
dbConnection.close()
