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

def Library_Details():   # Dialay the libraray Details
    print('Name of Library',Library_Name,'\nNo of Books: ',No_of_Books)
    if Library_Works == True:
     print('Library Is Open.')
    else:
     print('Print Library is Closed.') 
    
Library_Details()
print(Name_Books)
print(Book_Categories)

avalible_Books_count = 0
Borrowed_Books_count = 0

for book, i in Availibility_Books.items():
  if i == 'Availale':
    avalible_Books_count = avalible_Books_count + 1
  else:
    Borrowed_Books_count = Borrowed_Books_count + 1

print('Avalable Books : ',avalible_Books_count)
print('Avalable Books : ',Borrowed_Books_count)