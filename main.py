from tkinter import *
from tkinter import messagebox
from random import random
# ---------------------------- PASSWORD GENERATOR ------------------------------- #

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website = web_site_entry.get()
    email = email_entry.get()
    password = password_entry.get()
    is_ok = messagebox.askokcancel(title="Password_Manager", message="Is it okay to save")
    if len(website) == 0 or len(password) == 0:
        messagebox.showwarning(title="Password_Manager", message="Please not leave any entry empty")
    else:
        is_ok = messagebox.askokcancel(title="Password_Manager", message="Is it okay to save")
        with open("data.txt", "a") as data_file:
            data_file.write(f"{website} | {email} | {password}\n")
# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password_Manager")
window.config(padx=20, pady=20)
# Canvas Declartion
canva = Canvas(height=200, width=200)
image_s = PhotoImage(file="logo.png")
canva.create_image(100, 100, image=image_s)
canva.grid(column=1, row=0)
#Lable Declartion
lable = Label(text="Website:", fg="Black", font=("Arial", 12, "bold"))
lable.config(padx=20, pady=20)
lable.grid(column=0, row=1)
lable1=Label(text="Email/User Name:", fg="Black", font=("Arial",12, "bold"))
lable1.grid(column=0, row=2)
lable2 = Label(text="Passwords:", fg="Black", font=("Arial", 12, "bold"))
lable2.grid(column=0, row=3)
#Entry or taking input from the user
web_site_entry = Entry(width=35)
web_site_entry.grid(column=1,row=1, columnspan=2)
web_site_entry.focus()
email_entry = Entry(width=35)
email_entry.grid(column=1, row=2,columnspan=2)
email_entry.insert(0,"shaikmuddassir443@gmail.com")
password_entry = Entry(width=21)
password_entry.grid(column=1,row=3)
#Button Declartion
generate_password = Button(text="Generate_Password")
generate_password.grid(column=3, row=2)
add_button = Button(text="Add",width=36, command=save)
add_button.grid(column=1, row=4, columnspan=2)




window.mainloop()