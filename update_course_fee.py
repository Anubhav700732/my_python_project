from tkinter import *  # For GUI components (Tk, Label, Button, etc.)
from tkinter import messagebox, ttk  # For The Popup message
import pymysql as sql  # For MySQL database connection
from PIL import Image, ImageTk  # For handling and displaying images

def main():
    # create title and object of tkinter
    top = Tk()
    top.title('Update Fee')  # project title
    top.geometry('800x500')
    #  Background Image
    top.img = Image.open(r"C:\Users\pande\Desktop\accedmy_project_windowsbase\download.jpeg")  # load image
    top.img = top.img.resize((1400, 800))  # resize image to window size
    top.bg_img = ImageTk.PhotoImage(top.img)  # convert image for tkinter
    l1 = Label(top, image=top.bg_img)  # label for image
    l1.place(x=0, y=0, relwidth=1, relheight=1)  # stretch background full window

    #  Heading
    l = Label(top, text='Fee update Portal', bg='yellow', fg='red', font=('Arial', 25, 'bold'))
    l.place(relx=0.5, y=50, anchor="center")  # center heading at top

    # MySQL connection for update fee table
    def submit():
            if cb.get()=='Select':
                messagebox.showerror("Result", "Select any subject")
                return
            dbs = sql.connect(host='localhost', user='root', password='system', db='pro_acc')  # create connection
            cur = dbs.cursor()  # Create a cursor object (used to execute SQL queries)
            result = cur.execute("update course_fee set total_fee=%s where course_name=%s",(E1.get(),cb.get()))  # Execute SQL query

            if result > 0:
                messagebox.showinfo("Result", "Fee Update Success")
                top.destroy()
                import Home  # jump home page if home page not have any main function
                Home.main()  # jump home page
            else:
                messagebox.showerror("Result", "Not Update")
            dbs.commit()
    # for return home page
    def ret():
        top.destroy()
        import Home
        Home.main()
    # for add new course page
    def add_course():
        top2 = Toplevel(top)  # New window
        top2.geometry('600x400')
        top2.title("Add Course")
        # for return course fee page
        # def ret1():
        #     top2.destroy()
        #     main()
        # submit new course
        def add_new_course():
            db2 = sql.connect(host='localhost', user='root', password='system', db='pro_acc')
            cur31 = db2.cursor()
            s31 = "select  course_name from course_fee"
            cur31.execute(s31)
            ch1 = cur31.fetchall()
            c1 = [k[0] for k in ch1]
            if e1.get().strip() == "" or e2.get().strip() == "":
                messagebox.showerror("Result", "Enter the New Course name and Fee")
                return
            elif e1.get() in c1:
                messagebox.showerror("Result", "Course already present in list")
                return
            else :
                dba = sql.connect(host='localhost', user='root', password='system', db='pro_acc')
                cur1 = dba.cursor()
                qu = "insert into course_fee values('%s','%s')"%(e1.get(),e2.get())
                res=cur1.execute(qu)
                if res > 0:
                    messagebox.showinfo("Result", " Success")
                    e2.delete(0, 'end')
                    e1.delete(0, 'end')
                    main()
                else:
                    messagebox.showerror("Result", "Please Check id ")
                dba.commit()

        # Background Image
        img1 = Image.open(r"C:\Users\pande\Desktop\accedmy_project_windowsbase\download.jpeg")
        img1 = img1.resize((600, 400))
        bg_img1 = ImageTk.PhotoImage(img1)
        top2.bg_img1 = bg_img1  # for reference hold
        L12 = Label(top2, image=bg_img1)
        L12.place(x=0, y=0, relwidth=1, relheight=1)
        l2 = Label(top2, text='Add New Course', bg='yellow', fg='red', font=('Arial', 25, 'bold')) # add level
        l2.place(relx=0.5, y=50, anchor="center")  # center heading at top

        # Add Course Name
        Label(top2, text="Course Name :", font=("Arial", 14,'bold'), bg="yellow").place(relx=0.50, rely=0.24,anchor="center")
        e1 = Entry(top2, font=("Arial", 14))
        e1.place(relx=0.5, rely=0.34,anchor="center")

        # Add course Fee
        Label(top2, text="Course Fee:", font=("Arial", 14,'bold'), bg="yellow").place(relx=0.50, rely=0.44,anchor="center")
        e2 = Entry(top2, font=("Arial", 14))
        e2.place(relx=0.50, rely=0.54,anchor="center")

        #submit button
        Button(top2, text="   Save   ", font=("Arial", 12), bg="green", fg="white", command=add_new_course).place(relx=0.5, rely=0.66,anchor="center")
        # return  button
        # Button(top2, text="  Return  ", font=("Arial", 12), bg="Red", fg="white", command=ret1).place(relx=0.5, rely=0.76,anchor="center")

        top2.mainloop() # mainloop for run GUI

    #  Course
    def select_course():
        db = sql.connect(host='localhost', user='root', password='system', db='pro_acc')
        cur33 = db.cursor()
        s = "select  course_name from course_fee"
        cur33.execute(s)
        ch = cur33.fetchall()
        c = [k[0] for k in ch]
        return c
    c = select_course()
    # c = ['Select', 'Java', 'Python', 'Excel', 'DSA', 'PHP', 'SQL']
    l6 = Label(top, text='Course', bg='yellow', fg='red', font=('Arial', 14, 'bold'))
    l6.place(relx=0.5, y=100,anchor="center")
    cb = ttk.Combobox(top, values=c, font=('Arial', 14), width=25)
    cb.place(relx=0.5, y=150,anchor="center")
    cb.set('Select')

    #  New fee
    l5 = Label(top, text='New Course Fee', bg='yellow', fg='red', font=('Arial', 14,'bold'))
    l5.place(relx=0.5, y=200, anchor="center")
    E1 = Entry(top, font=('Arial', 14), width=27)
    E1.place(relx=0.5, y=250, anchor="center")

    # Update button
    b2 = Button(top, text='  Submit  ', font=('Arial', 14), command=submit, bg='green')
    b2.place(relx=0.5, rely=0.6, anchor="center")

    # Add new course
    b4 = Button(top, text='Add new Course', font=('Arial', 14), bg='red', command=add_course)
    b4.place(relx=0.5, rely=0.78, anchor="center")

    # return button
    b4 = Button(top, text='   Return   ', font=('Arial', 14), bg='red', command=ret)
    b4.place(relx=0.5, rely=0.69, anchor="center")
    #  Main Loop
    top.mainloop()
# main()