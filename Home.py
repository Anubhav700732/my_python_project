from tkinter import *  # For GUI components (Tk, Label, Button, etc.)
from tkinter import ttk, messagebox  # For Treeview (table-like widget)
from PIL import Image, ImageTk  # For handling and displaying images
import pymysql as sql  # For MySQL database connection
from tkcalendar import DateEntry


#main function
def main():
    # create title and object of tkinter
    top = Tk()
    top.title('Home page')  # project title
    top.geometry('1400x800')

    def show(): # for show record
        # Clear old data from Treeview before loading new
        tv.delete(*tv.get_children())
        db = sql.connect(host='localhost', user='root', password='system', db='pro_acc')
        cur = db.cursor()  # Create a cursor object (used to execute SQL queries)
        s = "select * from pro_acc"
        cur.execute(s)  # Execute SQL query
        result = cur.fetchall()  # Fetch all rows (returns list of tuples)
        # Loop through each row of the result
        for col in result:
            id = col[0]  # ID (first column)
            name = col[1]  # Name
            last_name = col[2]  # Last name
            password = col[3]  # Password
            course = col[4]  # Course
            dob = col[5]  # Date of birth
            gender = col[6]  # Gender
            email = col[7]  # Email
            mobile_no = col[8]  # Mobile number
            reg_date = col[9]  # Registration date
            address = col[10]  # Address
            depositefee = col[11]
            pendingfee = col[12]
            depositday = col[13]
            # Insert the data into Treeview (table widget)
            tv.insert("", 'end',
                      values=(id, name, last_name, password, course, dob, gender, email, mobile_no, reg_date, address,depositefee,pendingfee,depositday))

    # search data
    def search():
        # Clear old data from Treeview before loading new
        tv.delete(*tv.get_children())
        db = sql.connect(host='localhost', user='root', password='system', db='pro_acc')
        cur = db.cursor()  # Create a cursor object (used to execute SQL queries)
        s = "select * from pro_acc where id = %s"
        cur.execute(s,E1.get())  # Execute SQL query
        result = cur.fetchall()  # Fetch all rows (returns list of tuples)
        # Loop through each row of the result
        for col in result:
            id = col[0]  # ID (first column)
            name = col[1]  # Name
            last_name = col[2]  # Last name
            password = col[3]  # Password
            course = col[4]  # Course
            dob = col[5]  # Date of birth
            gender = col[6]  # Gender
            email = col[7]  # Email
            mobile_no = col[8]  # Mobile number
            reg_date = col[9]  # Registration date
            address = col[10]  # Address
            depositefee = col[11]
            pendingfee = col[12]
            depositday = col[13]
            # Insert the data into Treeview (table widget)
            tv.insert("", 'end',values=(id, name, last_name, password, course, dob, gender, email, mobile_no, reg_date, address,depositefee,pendingfee,depositday))
            E1.delete(0,'end')

    # for delete record
    def delete():
        db = sql.connect(host='localhost', user='root', password='system', db='pro_acc')
        cur = db.cursor()  # Create a cursor object (used to execute SQL queries)
        s = "delete from pro_acc where id = %s"
        res= cur.execute(s,E2.get())  # Execute SQL query
        db.commit()  # Save changes to database
        if res > 0:
            messagebox.showinfo("Result", "Delete Success")
            E2.delete(0,'end')
            show() # for print refresh data
        else :
            messagebox.showerror("Result", "Please Check id ")

    # for update record
    def st_update():
        top.destroy()
        import update_student
        update_student.main()

    # for add new teacher
    def add_teacher():
        top.destroy()
        import Add_teacher
        Add_teacher.main()

    # for course fee update
    def new_update_fee():
        top.destroy()
        import update_course_fee
        update_course_fee.main()

    # for fee
    def update_fee():
        top2 = Toplevel(top)  # New window
        top2.geometry('800x500')
        top2.title("Update Fee")

        # Background Image
        img1 = Image.open(r"C:\Users\pande\Desktop\accedmy_project_windowsbase\download.jpeg")
        img1 = img1.resize((800, 500))
        bg_img1 = ImageTk.PhotoImage(img1)
        top2.bg_img1 = bg_img1  # for reference hold
        L12 = Label(top2, image=bg_img1)
        L12.place(x=0, y=0, relwidth=1, relheight=1)
        #  Heading
        l11 = Label(top2, text='Fee Update Page', bg='yellow', fg='red', font=('Arial', 25, 'bold'))
        l11.place(relx=0.5, y=50, anchor="center")  # center heading at top
        # def ret1():
        #     top2.destroy()
        #     main()

        def fee():
            db = sql.connect(host='localhost', user='root', password='system', db='pro_acc')
            cur1 = db.cursor()
            s = "select pendingfee from pro_acc where id =%s"
            cur1.execute(s, e1.get())
            res = cur1.fetchone()
            if res is None:
                messagebox.showerror("Result", "your Fee is not declare")
                return
            if int(e2.get()) >res[0]:
                messagebox.showerror("Result", "Deposit Fee is higher then Pending fee")
            else :
                cur = db.cursor()  # Create a cursor object (used to execute SQL queries)
                s = " UPDATE pro_acc  SET depositefee = IFNULL(depositefee,0)+ %s,depositday = %s,pendingfee = pendingfee - %s WHERE id = %s AND pendingfee  > 0"
                result = cur.execute(s, (e2.get(), cal.get(), e2.get(),e1.get()))  # Execute SQL query
                db.commit()
                if result > 0:
                    messagebox.showinfo("Result", " Success")
                    e2.delete(0, 'end')
                    e1.delete(0, 'end')
                else:
                    messagebox.showerror("Result", "Please Check id ")

        # student id entry
        Label(top2, text="Student ID:", font=("Arial", 14,'bold'), bg="lightyellow").place(relx=0.5, y=100, anchor="center")
        e1 = Entry(top2, font=("Arial", 12))
        e1.place(relx=0.5, y=140, anchor="center")

        # Deposit Fee
        Label(top2, text="Deposit Fee:", font=("Arial", 14,'bold'), bg="lightyellow").place(relx=0.5, y=180, anchor="center")
        e2 = Entry(top2, font=("Arial", 12))
        e2.place(relx=0.5, y=220, anchor="center")

        # Deposit Date
        Label(top2, text="Deposit Date:", font=("Arial", 14,'bold'), bg="lightyellow").place(relx=0.5, y=260, anchor="center")
        cal = DateEntry(top2, width=18, background='darkblue',oreground='white', borderwidth=2, font=("Arial", 12),date_pattern='yyyy/mm/dd')
        cal.place(relx=0.5, y=300, anchor="center")

        # submit button
        Button(top2, text="   Save   ", font=("Arial", 12), bg="green", fg="white", command=fee).place(relx=0.5, rely=0.67, anchor="center")
        # return  button
        # Button(top2, text="  Return  ", font=("Arial", 12), bg="Red", fg="white", command=ret1).place(relx=0.5,rely=0.76,anchor="center")

    #  Background Image
    img = Image.open(r"C:\Users\pande\Desktop\accedmy_project_windowsbase\download.jpeg")  # load image
    img = img.resize((1400, 800))  # resize image to window size
    bg_img = ImageTk.PhotoImage(img)  # convert image for tkinter
    l1 = Label(top, image=bg_img)  # label for image
    l1.place(x=0, y=0, relwidth=1, relheight=1)  # stretch background full window

    #  Heading
    l = Label(top, text='Admin Home page', bg='yellow', fg='red', font=('Arial', 25, 'bold'))
    l.place(relx=0.5, y=50, anchor="center")  # center heading at top

    # Treeview (Table Widget)
    tv = ttk.Treeview(top, height=15)

    # Define columns (names must match your table structure)
    tv['columns'] = ('id', 'name', 'last_name', 'password', 'course', 'dob', 'gender', 'email', 'mobile_no', 'reg_date',
                     'address','depositefee','pendingfee','depositday')
    tv.column('#0', width=0, stretch=NO)  # Remove first default empty column

    # Set column width and alignment for each column
    tv.column('id', anchor=CENTER, width=40)
    tv.column('name', anchor=CENTER, width=90)
    tv.column('last_name', anchor=CENTER, width=90)
    tv.column('password', anchor=CENTER, width=100)
    tv.column('course', anchor=CENTER, width=70)
    tv.column('dob', anchor=CENTER, width=70)
    tv.column('gender', anchor=CENTER, width=60)
    tv.column('email', anchor=CENTER, width=145)
    tv.column('mobile_no', anchor=CENTER, width=80)
    tv.column('reg_date', anchor=CENTER, width=70)
    tv.column('address', anchor=CENTER, width=145)
    tv.column('depositefee', anchor=CENTER, width=90)
    tv.column('pendingfee', anchor=CENTER, width=90)
    tv.column('depositday', anchor=CENTER, width=90)

    # Set table heading (column titles)
    tv.heading('id', text='Id', anchor=CENTER)
    tv.heading('name', text='Name', anchor=CENTER)
    tv.heading('last_name', text='Lastname', anchor=CENTER)
    tv.heading('password', text='Password', anchor=CENTER)
    tv.heading('course', text='Course', anchor=CENTER)
    tv.heading('dob', text='DoB', anchor=CENTER)
    tv.heading('gender', text='Gender', anchor=CENTER)
    tv.heading('email', text='Email id', anchor=CENTER)
    tv.heading('mobile_no', text='Mobile No', anchor=CENTER)
    tv.heading('reg_date', text='Reg. Date', anchor=CENTER)
    tv.heading('address', text='Address', anchor=CENTER)
    tv.heading('depositefee',text='Deposite fee', anchor=CENTER)
    tv.heading('pendingfee', text='Pending fee',anchor=CENTER)
    tv.heading('depositday', text='Deposite Date',anchor=CENTER)
    tv.place(x=15, y=250)  # Place table at position (x=100,y=150) on window

    # Show data  button
    b2 = Button(top, text='Show Record', font=('Arial', 14), bg='green', command=show)
    b2.place(x=570, rely=0.15, anchor="center")

    # for searching
    E1=Entry(top,font=('Arial', 14))
    E1.place(relx=0.48, rely=0.21, anchor="center")
    b2 = Button(top, text='  Search   ', font=('Arial', 10), bg='green',command=search)
    b2.place(relx=0.6, rely=0.21, anchor="center")

    # for delete section
    E2 = Entry(top, font=('Arial', 14))
    E2.place(relx=0.48, rely=0.26, anchor="center")
    b3 = Button(top, text='   Delete   ', font=('Arial', 10), bg='red', command=delete)
    b3.place(relx=0.6, rely=0.26, anchor="center")

    #  for update student
    b3 = Button(top, text='Update Record', font=('Arial', 14), bg='red', command=st_update)
    b3.place(x=737, rely=0.15, anchor="center")

    #update student fee
    b4 = Button(top, text='Update Fee ', font=('Arial', 14), bg='red', command=update_fee)
    b4.place(relx=0.38, rely=0.87, anchor="center")

    #update course fee
    b5 = Button(top, text='Add new course & update fee  ', font=('Arial', 14), command=new_update_fee, bg='green')
    b5.place(relx=0.54, rely=0.87, anchor="center")

    # Add teacher
    b5 = Button(top, text='Add Teacher  ', font=('Arial', 14), command=add_teacher, bg='green')
    b5.place(relx=0.72, rely=0.87, anchor="center")

    #  Main Loop
    top.mainloop()
# main()