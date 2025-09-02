#Library Book Management Program
#This program allows the user to add books (with title and author),search for a book by its title, and display all books in the library.
#Define a Book class to represent each book in the library
class Book:
    def __init__(self, title, author):
        #Initialize a Book object with a title and an author
        self.title = title
        self.author = author

    def __str__(self):
        #Define how to print a Book object (string representation)
        return f"Title: {self.title}, Author: {self.author}"


#Define a Library class to manage the collection of books
class Library:
    def __init__(self):
        #Initialize an empty list to store Book objects
        self.books = []

    def add_book(self, title, author):
        #Create a new Book object and add it to the books list
        new_book = Book(title, author)
        self.books.append(new_book)
        print(f'Book "{title}" added!')

    def search_by_title(self, title):
        #Search for books with a matching title (case-insensitive)
        found_books = [book for book in self.books if book.title.lower() == title.lower()]
        if found_books:
            print("Book(s) found:")
            for book in found_books:
                print(book)
        else:
            print("No book found with that title.")

    def show_all_books(self):
        #Display all books in the library, or a message if there are none
        if not self.books:
            print("No books in the library.")
        else:
            print("Books in the library:")
            for book in self.books:
                print(book)


#Main function to provide a simple menu for user interaction
def main():
    #Create an instance of the Library class
    library = Library()

    while True:
        #Print the menu options
        print("\nLibrary Menu:")
        print("1. Add Book")
        print("2. Search Book by Title")
        print("3. Show All Books")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            #Option to add a new book
            title = input("Enter book title: ")
            author = input("Enter author name: ")
            library.add_book(title, author)
        elif choice == '2':
            #Option to search for a book by its title
            title = input("Enter title to search: ")
            library.search_by_title(title)
        elif choice == '3':
            #Option to display all books in the library
            library.show_all_books()
        elif choice == '4':
            #Exit the program
            print("Goodbye!")
            break
        else:
            #Handle non-numeric or other invalid input
            print("Invalid input, please enter a valid option (1-4).")


#Check if this script is being run directly (not imported)
if __name__ == "__main__":
    main()
