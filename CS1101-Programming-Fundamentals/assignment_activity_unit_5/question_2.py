# Question 2: Storing a borrower's details in a tuple
borrower = ("John Doe", "B1023", "2025-10-15")
print("Borrower:", borrower)

# Try to change the library ID
try:
    borrower[1] = "B2000"
except TypeError as error:
    print("Error:", error)

print("Number of data fields:", len(borrower))

for item in borrower:
    print(item)
