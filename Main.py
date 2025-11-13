from datetime import date
from tkinter import *     # For GUI components (Tk, Label, Button, etc.)
from PIL import Image, ImageTk  # For handling and displaying images
from tkinter import ttk         # For Treeview (table,dropdown-like widget)
from tkcalendar import DateEntry  # for calendar & date entry widget
import random # for random number
import pymysql as sql # for database connection
from tkinter import messagebox #for popup the message

# create title and object of tkinter
top = Tk()
top.title('Welcome')  # project title
top.geometry('1400x800')  # window size fixed
var = StringVar()  # variable declare

#create connection with sql database
def insert():
    #s=random.randint(1000,10000) # random id if not use random function in id box
    # Collect data from form
    s1 = E1.get()  # random ID (already generated in box)
    k = E2.get()  # Name
    k2 = E3.get()  # Last Name
    k3 = E4.get()  # Password
    k4 = cb.get()  # Course
    # format='%m/%d/%y' # old date version change
    k5 = db1.get()  # DOB (in 'yyyy-mm-dd' format already)
    # date=datetime.datetime.strptime(k5,format)
    # n=date.strftime('%y/%m/%d')
    k6 = var.get()  # Gender
    k7 = E5.get()  # Email
    k8 = E6.get()  # Mobile
    # format2 = '%m/%d/%y'
    k9 = reg_date.get()  # Registration Date
    # date = datetime.datetime.strptime(k9, format2)
    # n2 = date.strftime('%y/%m/%d')
    k10 = E7.get("1.0", END).strip()  # Address (Text widget)

    # MySQL connection
    dbs=sql.connect(host='localhost',user='root',password='system',db='pro_acc')
    cur1 = dbs.cursor()
    s2 = "select  total_fee  from course_fee where course_name =%s"
    cur1.execute(s2, k4)
    res = cur1.fetchone()
    cur = dbs.cursor()
    q="insert into pro_acc (id, name, last_name, password, course, dob, gender, email, mobile_no, reg_date, address,pendingfee)values('%s','%s','%s','%s','%s','%s','%s','%s','%s','%s','%s','%s')"%(s1,k,k2,k3,k4,k5,k6,k7,k8,k9,k10,res[0])
    result=cur.execute(q)
    if result >0:
        messagebox.showinfo("Result","record insert")
    else :
        messagebox.showinfo("Result", "record not insert")
    E2.delete(0,'end') # reset name
    E3.delete(0, 'end') # reset last name
    E4.delete(0, 'end') # reset password
    E5.delete(0, 'end') #reset email
    E6.delete(0, 'end')# reset mobile number
    E7.delete('1.0', END) # reset Address messagebox
    cb.current(0) # reset course
    var.set("")  # reset gender
    dbs.commit()
    new_id = random.randint(1000, 10000)
    E1.delete(0, END)
    E1.insert(0, new_id) # refresh id
    reg_date.set_date(date.today()) # reset reg_date
    db1.set_date(date.today()) # reset DOB

# show and hide password
def show_password():
    if E4.cget('show')=="*":
        E4.config(show='')
    else :
        E4.config(show="*")
def login():
    top.destroy()
    import login
    login.main()

#  Background Image
img = Image.open(r"C:\Users\pande\Desktop\accedmy_project_windowsbase\download.jpeg")  # load image
img = img.resize((1400, 800))  # resize image to window size
bg_img = ImageTk.PhotoImage(img)  # convert image for tkinter
l1 = Label(top, image = bg_img)  # label for image
l1.place(x=0, y=0, relwidth=1, relheight=1)  # stretch background full window
#top.configure(bg="lightblue") # use to background color
#  Heading
l = Label(top, text='Student Registration Portal', bg='yellow', fg='red', font=('Arial', 25, 'bold'))
l.place(relx=0.5, y=50, anchor="center")  # center heading at top

# Left Part
#  ID
l2 = Label(top, text='ID', bg='yellow', fg='red', font=('Arial', 20, 'bold'))
l2.place(x=100, y=150)
E1 = Entry(top, font=('Arial', 20), width=20)
E1.place(x=300, y=150)
rand_id = random.randint(1000, 10000)
E1.delete(0, END)  # remove old value
E1.insert(0, rand_id)  # add new random ID

#  Name
l3 = Label(top, text='Name', bg='yellow', fg='red', font=('Arial', 20, 'bold'))
l3.place(x=100, y=200)
E2 = Entry(top, font=('Arial', 20), width=20)
E2.place(x=300, y=200)

#  Last Name
l4 = Label(top, text='Last Name', bg='yellow', fg='red', font=('Arial', 20, 'bold'))
l4.place(x=100, y=250)
E3 = Entry(top, font=('Arial', 20), width=20)
E3.place(x=300, y=250)

#  Password
l5 = Label(top, text='Password', bg='yellow', fg='red', font=('Arial', 20, 'bold'))
l5.place(x=100, y=300)
E4 = Entry(top, font=('Arial', 20), show="*", width=20)
E4.place(x=300, y=300)
c=Checkbutton(top,command=show_password,font=('Arial', 14),bg='black')
c.place(x=590, y=300)

#  Course
def select_course():
    db = sql.connect(host='localhost', user='root', password='system', db='pro_acc')
    cur33 = db.cursor()
    s = "select  course_name from course_fee"
    cur33.execute(s)
    ch = cur33.fetchall()
    c = [k[0] for k in ch]
    return c
c=select_course()
#c = ['Select', 'Java', 'Python', 'Excel', 'DSA', 'PHP', 'SQL']
l6 = Label(top, text='Course', bg='yellow', fg='red', font=('Arial', 20, 'bold'))
l6.place(x=100, y=350)
cb = ttk.Combobox(top, values=c, font=('Arial', 14), width=25)
cb.place(x=300, y=350)
cb.set('Select')

#  DOB
l7 = Label(top, text='DOB', bg='yellow', fg='red', font=('Arial', 20, 'bold'))
l7.place(x=100, y=400)
db1 = DateEntry(top, font=('Arial', 14, 'bold'), date_pattern='yyyy/mm/dd', showweeknumbers=False,width=25)
db1.place(x=300, y=400)


# ---------- Right Part ----------
#  Gender
l8 = Label(top, text='Gender', bg='yellow', fg='red', font=('Arial', 20, 'bold'))
l8.place(x=650, y=150)
r1 = Radiobutton(top, text='Male', value='Male', variable=var, font=('Arial', 14, 'bold'),bg='white')
r1.place(x=850, y=150)
r2 = Radiobutton(top, text='Female', value='Female', variable=var, font=('Arial', 14, 'bold'),bg='white')
r2.place(x=950, y=150)
r3 = Radiobutton(top, text='Other', value='Other', variable=var, font=('Arial', 14, 'bold'),bg='white')
r3.place(x=1070, y=150)

#  Email ID
l9 = Label(top, text='Email ID', bg='yellow', fg='red', font=('Arial', 20, 'bold'))
l9.place(x=650, y=200)
E5 = Entry(top, font=('Arial', 20), width=20)
E5.place(x=850, y=200)

#  Mobile Number
l10 = Label(top, text='Mobile No.', bg='yellow', fg='red', font=('Arial', 20, 'bold'))
l10.place(x=650, y=250)
E6 = Entry(top, font=('Arial', 20), width=20)
E6.place(x=850, y=250)

#  Registration Date
l11 = Label(top, text='Reg. Date', bg='yellow', fg='red', font=('Arial', 20, 'bold'))
l11.place(x=650, y=300)
reg_date = DateEntry(top, font=('Arial', 14, 'bold'), date_pattern='yyyy/mm/dd', width=25)
reg_date.place(x=850, y=300)

#  Address
l12 = Label(top, text='Address', bg='yellow', fg='red', font=('Arial', 20, 'bold'))
l12.place(x=650, y=350)
E7 = Text(top, font=('Arial', 14), height=2, width=27, bg='white')
E7.place(x=850, y=350)

#submit button
b1=Button(top,text=' Submit ',font=('Arial', 14),command=insert)
b1.place(relx=0.5, rely=0.7, anchor="center")

#login button
b2=Button(top,text='  Admin Login  ',font=('Arial', 14),command=login)
b2.place(relx=0.5, rely=0.8, anchor="center")

#  Main Loop
top.mainloop()
