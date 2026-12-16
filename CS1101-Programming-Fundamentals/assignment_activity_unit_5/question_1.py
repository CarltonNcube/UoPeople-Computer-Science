# Question 1: Managing the library's book list
books = ["The Alchemist", "1984", "Moby Dick", "Pride and Prejudice"]
print("Original list:", books)

# Add two more books
books.append("To Kill a Mockingbird")
books.append("Things Fall Apart")
print("After adding:", books)

# Remove a damaged book
books.remove("Moby Dick")
print("After removing:", books)

# Sort alphabetically
books.sort()
print("Final sorted list:", books)
