todo_list=[]
todo_Item=[]

def addItem(todo_list):
    print("enter the todo Item to add to the list:")
    addItem.append(todo_list)

def rename(todo_list):
    print("you are renaming your todo list:")
    new_todo_list=todo_list.rename()
    print("f{new_todo_list} is the renamed todo_list")

def delete(todo_list):
    print("enter the name of the list you want to remove:")
    todo_Item.remove(todo_list)
    print("Item removed successfully!!")
    
def createItem(todo_Item):
    Item=input("enter the todo Item:")
    print("Items created successfully:")
    
def renameItem(todo_Item):
    print("you are renaming your todo_Item")
    new_Item=rename(todo_Item)
    print("f{new_todo_Item} is the renamed todo_Item:")

def deleteItem(todo_Item):
    print("enter the todo Item to delete")
    
 
def Itemtag(todo_Item):
        print("Assigning tags for Items:")
        print("Enter some digit to view  the tag of the Item:")
        choice=int(input("please enter your choice:"))
        if choice==1:
            print("the task is urgent!!")
        elif choice==2:
            print("the task is not so important")

        else:
            print("Invalid choice entered:")


def Itemstatus(todo_Item):
        print("check the status of the Item:")
        choice=input("please enter your choice:")
        if choice=='C':
            print("The task is completed:")
        elif choice=='N': 
            print("the task is not completed:")
        else:
            print("please try again!!")

if __name__== "__main__":
    print("login to the application:")
    print("enter your name:")
    name=input("enter the name::")
    print("enter your valid email id:")
    mail_id=input("enter the mail id:")

    print("login successfull!!")
    print("This is your todo list:")
    choice=int(input("enter your choice:"))
    if choice==1:
        createItem(todo_Item)
    elif choice==2:
        Itemstatus(todo_Item)
    elif choice==3:
        Itemtag(todo_Item)
    
    




   




    