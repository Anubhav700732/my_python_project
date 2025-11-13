from tkinter import *  # For GUI components (Tk, Label, Button, etc.)
from tkinter import messagebox  # For The Popup message
import pymysql as sql  # For MySQL database connection
from PIL import Image, ImageTk  # For handling and displaying images

def main():
    # create title and object of tkinter
    top = Tk()
    top.title('Login page')  # project title
    top.geometry('1400x800')
    #  Background Image
    img = Image.open(r"C:\Users\pande\Desktop\accedmy_project_windowsbase\download.jpeg")  # load image
    img = img.resize((1400, 800))  # resize image to window size
    bg_img = ImageTk.PhotoImage(img)  # convert image for tkinter
    l1 = Label(top, image=bg_img)  # label for image
    l1.place(x=0, y=0, relwidth=1, relheight=1)  # stretch background full window

    #  Heading
    l = Label(top, text='Admin login Portal', bg='yellow', fg='red', font=('Arial', 25, 'bold'))
    l.place(relx=0.5, y=50, anchor="center")  # center heading at top

    # MySQL connection
    def login():
        if E2.get().strip() == "":
            messagebox.showerror("Result", "Enter the name ")
        elif E4.get().strip() == "":
            messagebox.showerror("Result", "Enter password ")
        else:
            db = sql.connect(host='localhost', user='root', password='system', db='pro_acc')  # create connection
            cur = db.cursor()  # Create a cursor object (used to execute SQL queries)
            cur.execute("select * from admin where name=%s and password=%s", (E2.get(), E4.get()))  # Execute SQL query
            result = cur.fetchone()  # Fetch one row (returns list of tuples)
            if result != None:
                messagebox.showinfo("Result", "Login Success")
                top.destroy()
                import Home  # jump home page if home page not have any main function
                Home.main()  # jump home page
            else:
                messagebox.showerror("Result", "Login Fail")

    # show and hide password
    def show_password():
        if E4.cget('show') == "*":
            E4.config(show='')
        else:
            E4.config(show="*")

    #  Name
    l3 = Label(top, text='Name', bg='yellow', fg='red', font=('Arial', 20, 'bold'))
    l3.place(relx=0.3, rely=0.3, anchor="center")
    E2 = Entry(top, font=('Arial', 20), width=20)
    E2.place(relx=0.5, rely=0.3, anchor="center")

    #  Password
    l5 = Label(top, text='Password', bg='yellow', fg='red', font=('Arial', 20, 'bold'))
    l5.place(relx=0.3, rely=0.4, anchor="center")
    E4 = Entry(top, font=('Arial', 20), show="*", width=20)
    E4.place(relx=0.5, rely=0.4, anchor="center")
    c = Checkbutton(top, command=show_password, bg='black', font=('Arial', 14))
    c.place(relx=0.611, rely=0.4, anchor="center")

    # login button
    b2 = Button(top, text='  Login  ', font=('Arial', 14), command=login, bg='green')
    b2.place(relx=0.5, rely=0.6, anchor="center")

    #  Main Loop
    top.mainloop()