Library_Name = 'Ashirvad'
No_of_Books = 5
Library_Works = True


Name_Books = ['Goat Life','Harry Potter','Mathilukal','Balarama','Kalikudukka']
Book_Categories = ('Novel','Novel','Novel','Shot Stories','Short Storys')
Availibility_Books = {'Goat Life':'Availale',
                     'Harry Potter':'Availale',
                     'Mathilukal':'Not Avalible',
                     'Balarama': 'Availale',
                     'Kalikudukka':'Not Avalable'}

Borrowing_Book = input('Enter a Book Name : ')

if Borrowing_Book in Availibility_Books:
    if Availibility_Books[Borrowing_Book] == "Availale":
        print("Book is available. You can borrow it.")
        # Availibility_Books[Borrowing_Book] = "Not Avalable"
    else:
        print("Book is not available. It is already borrowed.")
else:
    print("Book not found in the library.")

# print("\nUpdated Book Status:")
# print(Availibility_Books)

User = input('Enter the user name : ')
user_borrow = 0


max_limit = 3

while True:

    Borrowing_Book = input("\nEnter the book name you want to borrow: ")

    if Borrowing_Book.lower() == "exit":
        break

    if user_borrow >= max_limit:
        print("Maximum limit reached! You can borrow only 3 books.")
    
    elif Borrowing_Book in Availibility_Books:

        if Availibility_Books[Borrowing_Book] == "Availale":
            Availibility_Books[Borrowing_Book] = "Not Avalable"
            user_borrow += 1
            print("Book borrowed successfully!")

        else:
            print("Book is not available.")

    else:
        print("Book not found.")

print("\nTotal books borrowed:", user_borrow)
print("Updated book status:", Availibility_Books)
