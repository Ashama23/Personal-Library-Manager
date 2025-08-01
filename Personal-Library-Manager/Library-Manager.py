import json
import os


LIBRARY_FILE = "library.txt"

def load_library():
    if not os.path.exists(LIBRARY_FILE):
        return []
    try:
        with open(LIBRARY_FILE, 'r') as file:
            return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def save_library(library):
    with open(LIBRARY_FILE, 'w') as file:
        json.dump(library, file, indent=4)

def add_book(library):
    title = input("Enter title: ").strip()
    author = input("Enter author: ").strip()
    
    while True:
        try:
            year = int(input("Enter publication year: "))
            break
        except ValueError:
            print("Invalid input. Please enter a valid year (e.g., 2023).")

    genre = input("Enter genre: ").strip()

    
    while True:
        read_status_input = input("Have you read this book? (yes/no): ").strip().lower()
        if read_status_input in ['yes', 'y']:
            read_status = True
            break
        elif read_status_input in ['no', 'n']:
            read_status = False
            break
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")

    book = {
        "title": title,
        "author": author,
        "year": year,
        "genre": genre,
        "read_status": read_status
    }
    
    library.append(book)
    print(f"\nSuccessfully added '{title}' to the library.")

def remove_book(library):
    if not library:
        print("\nThe library is empty. Nothing to remove.")
        return

    title_to_remove = input("Enter the title of the book to remove: ").strip().lower()
    
    book_found = None
    for book in library:
        if book['title'].lower() == title_to_remove:
            book_found = book
            break
    
    if book_found:
        library.remove(book_found)
        print(f"\nSuccessfully removed '{book_found['title']}'.")
    else:
        print(f"\nBook with title '{title_to_remove}' not found.")

def search_book(library):
    if not library:
        print("\nThe library is empty. Nothing to search.")
        return

    while True:
        search_by = input("Enter (1) for title and (2) for author? Enter 1 or 2: ").strip()
        if search_by in ['1', '2']:
            break
        print("Invalid choice. Please enter 1 or 2.")
    
    search_term = input("Enter the search term: ").strip().lower()
    
    results = []
    if search_by == '1': 
        results = [book for book in library if search_term in book['title'].lower()]
    else: 
        results = [book for book in library if search_term in book['author'].lower()]
        
    if results:
        print("\n--- Search Results ---")
        display_all_books(results) 
    else:
        print("\nNo books found matching your search term.")

def display_all_books(library_to_display):
    if not library_to_display:
        print("\nThe library is currently empty.")
        return

    print("\n--- Your Book Collection ---")
    for i, book in enumerate(library_to_display):
        status = "Read" if book['read_status'] else "Unread"
        print(f"{i+1}. Title: {book['title']}")
        print(f"   Author: {book['author']}")
        print(f"   Published: {book['year']}")
        print(f"   Genre: {book['genre']}")
        print(f"   Status: {status}")
        print("-" * 25)

def display_statistics(library):
    if not library:
        print("\nThe library is empty. No statistics to show.")
        return

    total_books = len(library)
    read_books = sum(1 for book in library if book['read_status'])
    
    if total_books > 0:
        percentage_read = (read_books / total_books) * 100
    else:
        percentage_read = 0

    print("\n--- Library Statistics ---")
    print(f"Total number of books: {total_books}")
    print(f"Percentage of books read: {percentage_read:.2f}%")

def print_menu():
    print("\n--- Personal Library Manager ---")
    print("1. Add a book")
    print("2. Remove a book")
    print("3. Search for a book")
    print("4. Display all books")
    print("5. Display statistics")
    print("6. Exit")
    print("---------------------------------")

def main():
    library = load_library()
    print(f"Welcome! {len(library)} book(s) loaded from {LIBRARY_FILE}.")

    while True:
        print_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            add_book(library)
        elif choice == '2':
            remove_book(library)
        elif choice == '3':
            search_book(library)
        elif choice == '4':
            display_all_books(library)
        elif choice == '5':
            display_statistics(library)
        elif choice == '6':
            save_library(library)
            print(f"Library saved to {LIBRARY_FILE}. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()