# Project : Library Management System

books=[]
borrowed_books=set()
categories=("Fiction", "Non-Fiction", "Sci-Fi")


def add_book():
    try:
        ids=int(input("Enter Book ID:"))
        for book in books:
            if book["id"]==ids:
                print("Duplicte Book ID")
                return
        title=input("Enter Book Title:")
        author=input("Enter Book Author:")

        books.append({"id":ids,"Title":title,"Author":author,"Availability":True})
        print("\nSuccessfuly Added...")
    except:
        print("\nInvalid Input..")


def remove_book():
    if len(books)==0:
        print("\nNo book availbel..")
        return
    else:
        ids=int(input("Enter Book ID you want to remove.:"))
        for book in books:
            if ids==book["id"]:
                books.remove(book)
                print("Remove Book..")
                return
        print("THis book id is not found.")



def view_book():
        try:
            if len(books)==0:
                print("\nNo book availbel..")
            else:
                print("Books in Library:\n")
                for book in books:
                    print(book)
                    
        except:
            print("\nInvalid Input..")
            

def borrow_book():
    try:
        ids=int(input("Enter Book ID you want to Borrow,..:"))
        
        if ids in borrowed_books:
            print("Already borrowed")
            return
        
        for book in books:     
            if book["id"]==ids:
                if book["Availability"]==False:
                    print("book is already borrowed..")
                    return
                book["Availability"]=False

                borrowed_books.add(ids)
                print(" Succesfully  Borrowed..")
                return
        print("Id is not found")        
    except:
        print("Inalid input....")



def return_book():
    try:
        ids=int(input("Enter Book ID you want to return,..:"))
        if ids not in borrowed_books:
            print("book is not borrowed.")
            return
        
        for book in books:
            if book["id"]==ids:
                book["Availability"]=True
                borrowed_books.remove(ids)
                print("successfully return")
                return
        
        print("book Id is not found")
        return
    except:
        print("Inalid input....")
    

def view_avail_book():
    try:
        if len(books)==0:
            print("\nNo book available..")
            return
        else:
            print("Available Books:\n")
            for book in books:
                print("Book id:",book["id"])
                print("Title:",book["Title"])
                print("Author:",book["Author"])
                if book["Availability"]==True:
                    print("Availability: Available")
                else:
                    print("Availability: Borrowed..")

                print("----------------------------------")
    except:
        print("\nInvalid Input..")



while True:
    print("\n----------------   Welcome to library  ----------")
    print("1. Admin")
    print("2. User")
    print("3. exit")
    choice=int(input("Enter choice:"))

    if choice==1:
        while True:
            print("\n--  ADMIN menu  ---") 
            print("1. Add a new book")
            print("2. Remove a book")
            print("3. View all books")
            print("4. back")
            admin_menu=int(input("ENTER admin choice:"))
            if admin_menu==1:
                add_book()
            elif admin_menu==2:
                remove_book()
            elif admin_menu==3:
                view_book()
            elif admin_menu==4:
                break
            else:
                print("Invalid Choice")

    elif choice==2:
        while True:
            print("\n--  User menu  ---") 
            print("1. Borrow a book")
            print("2. Return a book")
            print("3. View available books")
            print("4. Back")
            user_menu=int(input("Enter User choice:"))
            if user_menu==1:
                borrow_book()
            elif user_menu==2:
                return_book()
            elif user_menu==3:
                view_avail_book()
            elif user_menu==4:
                break
            else:
                print("Invalid choice")
                
    elif choice==3:
        print("Thank you...")
        break

    else:
        print("Invalid Choice")


