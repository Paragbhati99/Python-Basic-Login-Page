
from tkinter import*
from tkinter import messagebox

def login():
    username = entry1.get()
    password = entry2.get()
    if username == "" and password == "":
        messagebox.showerror("Error", "All fields are required")
        
    elif username == "admin" and password == "admin":
        messagebox.showinfo("Success", "Welcome Admin")
    
        root.destroy()
        top = Tk()
        top.title("Login Form")
        top.geometry("400x400+300+300")
        top.config(bg="White")
        
        label4 = Label(top, text = 'Welcome This Is You First Login Page!', bg='White',font=('Areal', 30))
        label4.place(x=300, y=300)
    else:
        messagebox.showerror("Error", "Invalid username or password")
        
root = Tk()
root.configure(bg='cyan4')
global entry1
global entry2

label1 = Label(root, text='login page', bg='cyan4', fg='cyan', font=('Areal', 20))
label1.place(x=500, y=20)

label2 = Label(root, text='UserName : ', bg='cyan4', fg='white', font=('Areal', 20))
label2.place(x=310, y=190)

label3 = Label(root, text='Password : ', bg='cyan4', fg='white', font=('Areal', 20))
label3.place(x=310, y=340)

entry1 =Entry(root, font=('Arial', 15))
entry1.place(x=600, y=200)

entry2 =Entry(root, font=('Arial', 15), show='*')
entry2.place(x=600, y=350)

button = Button(root,bg='cyan4', text = 'Login', fg='white', font=('Areal', 15), bd=5, command=login)
button.place(x=700, y=500)


root.mainloop()
