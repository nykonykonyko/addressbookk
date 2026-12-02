from tkinter import * 
from tkinter.ttk import * 
screen = Tk()
screen.geometry("600x800")
screen.config(background="gray",border=10,borderwidth=10,relief="raised")
screen.title("Address Book")

AddressBook = {}
def clear_entries():
    NameEntry.delete(0, END)
    AddressEntry.delete(0, END)
    PhoneEntry.delete(0, END)
    EmailEntry.delete(0, END)
    BirthdayEntry.delete(0, END)

def add_contact():
    name = NameEntry.get()
    address = AddressEntry.get()
    phone = PhoneEntry.get()
    email = EmailEntry.get()
    birthday = BirthdayEntry.get()

    if name and address and phone and email and birthday:
        AddressBook[name] = {
            "address": address,
            "phone": phone,
            "email": email,
            "birthday": birthday
        }
        ContactList.insert(END, name)
        clear_entries()
    else:
        messagebox.showwarning("Input Error", "Please fill in all fields.")

def delete_contact():
    selected_contact = ContactList.curselection()
    if selected_contact:
        name = ContactList.get(selected_contact)
        del AddressBook[name]
        ContactList.delete(selected_contact)
        clear_entries()
    else:
        messagebox.showwarning("Selection Error", "Please select a contact to delete.")        

def edit_contact():
    clear_entries()
    index = ContactList.curselection()
    if index:
        name = ContactList.get(index)
        contact = AddressBook[name]
        NameEntry.insert(0, name)
        AddressEntry.insert(0, contact["address"])
        PhoneEntry.insert(0, contact["phone"])
        EmailEntry.insert(0, contact["email"])
        BirthdayEntry.insert(0, contact["birthday"])
    else:
        messagebox.showwarning("Selection Error", "Please select a contact to edit.")

def update_contact():
    key = NameEntry.get()
    if key in AddressBook:
        AddressBook[key] = {
            "address": AddressEntry.get(),
            "phone": PhoneEntry.get(),
            "email": EmailEntry.get(),
            "birthday": BirthdayEntry.get()
        }
        clear_entries()
    else:
        messagebox.showwarning("Update Error", "Contact not found. Please add the contact first.")

def display_contact(event):
    clear_entries()
    index = ContactList.curselection()
    smallwindow = Toplevel(screen)

    if index:
        name = ContactList.get(index)
        contact = AddressBook[name]
        NameEntry.insert(0, name)
        AddressEntry.insert(0, contact["address"])
        PhoneEntry.insert(0, contact["phone"])
        EmailEntry.insert(0, contact["email"])
        BirthdayEntry.insert(0, contact["birthday"])
    lab = Label(smallwindow,text="Name")
    lab.grid(row=0,column=0,pady=10,padx=10)
    lab.configure(font=("Arial",15),text=contact)
    print("Displayed contact:", contact)

          

a = Label(screen,text="Welcome to the address book")
a.grid(row=0,column=1,pady=10,columnspan=3,padx=30)
#open addressbook
OpenButton = Button(screen,text="Open Address Book",)
OpenButton.grid(row=0,column=4,pady=10,columnspan=3,padx=20)
ContactList = Listbox(screen,font="Arial 15 bold")
ContactList.grid(row=1,column=2,columnspan=3,rowspan=5,padx=20,pady=20)


#textbox for display contant information 
nameLabel = Label(screen,text="Name")
nameLabel.grid(row=1,column=5,pady=10,padx=10)
NameEntry = Entry(screen)
NameEntry.grid(row=1,column=6,padx=10,pady=10)

addressLabel = Label(screen,text="Address")
addressLabel.grid(row=2,column=5,pady=10,padx=10)
AddressEntry = Entry(screen)
AddressEntry.grid(row=2,column=6,padx=10,pady=10)

phoneLabel = Label(screen,text="Phone number")
phoneLabel.grid(row=3,column=5,pady=10,padx=10)
PhoneEntry = Entry(screen)
PhoneEntry.grid(row=3,column=6,padx=10,pady=10)

emailLabel = Label(screen,text="Email address")
emailLabel.grid(row=4,column=5,pady=10,padx=10)
EmailEntry = Entry(screen)
EmailEntry.grid(row=4,column=6,padx=10,pady=10)

birthdayLabel = Label(screen,text="Birthday")
birthdayLabel.grid(row=5,column=5,pady=10,padx=10)
BirthdayEntry = Entry(screen)
BirthdayEntry.grid(row=5,column=6,padx=10,pady=10)

EditButton = Button(screen,text="Edit",command=edit_contact)
EditButton.grid(row=6,column=2,pady=10,padx=20)

DeleteButton = Button(screen,text="Delete",command=delete_contact)
DeleteButton.grid(row=6,column=3,pady=10,padx=20)

UpdateButton = Button(screen,text="Update",command=update_contact)
UpdateButton.grid(row=6,column=6,pady=10,padx=20)

SaveButton = Button(screen,text="Save",command=add_contact)
SaveButton.grid(row=7,column=2,pady=10,padx=20)

screen.mainloop()