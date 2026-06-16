class Book :
    def __init__(self , name , author):
        self.name = name
        self.author = author



class Library :
    def __init__(self):
        self.__books = []


    def add_book(self) :

        name = input("Enter the name : ")
        author = input("Enter the author name : ")

        obj = Book(name , author)

        self.__books.append(obj)

        print(name , " added successfully ")


    def list_books(self) :

        for i in range(len(self.__books)) :
            print(f"{i} {self.__books[i].name}  {self.__books[i].author}")    


    def remove_book(self) :

        choice =  int(input("Enter the number of book : "))

        self.__books.pop(choice)        








l = Library()

l.add_book()
l.add_book()

l.list_books()

l.remove_book()


l.list_books()


