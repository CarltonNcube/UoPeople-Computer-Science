# Question 4: Weekly borrowing statistics
borrowed_books = [23, 19, 31, 27, 22, 30, 25]
print("Original list:", borrowed_books)

# Weeks 2 to 5 are at indexes 1 to 4
weeks_2_to_5 = borrowed_books[1:5]

# Week 1 is at index 0
borrowed_books[0] = 20

print("Updated list:", borrowed_books)
print("Weeks 2 to 5:", weeks_2_to_5)
