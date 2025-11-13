import random
from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk
import pymysql as sql
from tkinter import messagebox

def main():
    # create title and object of tkinter
    top = Tk()
    top.title('Update page')
    top.geometry('1400x800')
    def ret():
        top.destroy()
        import Home
        Home.main()
    def submit():
        dba = sql.connect(host='localhost', user='root', password='system', db='pro_acc')
        cur1 = dba.cursor()
        qu = "insert into teacher values('%s','%s','%s','%s')" % (E1.get(), E2.get(),E3.get(),cb.get())
        res = cur1.execute(qu)
        if res > 0:
            messagebox.showinfo("Result", " Success")
            E2.delete(0, 'end')
            E3.delete(0, 'end')
            cb.set=''
            # new_id = random.randint(1000, 10000)
            # E1.delete(0, END)
            # E1.insert(0, new_id)  # refresh id
            top.destroy()
            main()
        else:
            messagebox.showerror("Result", "Please Check id ")
        dba.commit()


    #  Background Image
    img = Image.open(r"C:\Users\pande\Desktop\accedmy_project_windowsbase\download.jpeg")
    img = img.resize((1400, 800))
    bg_img = ImageTk.PhotoImage(img)
    l1 = Label(top, image=bg_img)
    l1.place(x=0, y=0, relwidth=1, relheight=1)

    #  Heading
    l = Label(top, text='Add New Teacher', bg='yellow', fg='red', font=('Arial', 25, 'bold'))
    l.place(relx=0.5, y=60, anchor="center")  # centered heading

    #  Teacher ID
    l2 = Label(top, text='ID', bg='yellow', fg='red', font=('Arial', 20, 'bold'))
    l2.place(relx=0.35, y=150, anchor="center")
    E1 = Entry(top, font=('Arial', 20), width=20)
    E1.place(relx=0.55, y=150, anchor="center")
    rand_id = random.randint(1000, 10000) # for random teacher id
    E1.delete(0, END)
    E1.insert(0, rand_id)

    #  Teacher name
    l3 = Label(top, text='Enter Name', bg='yellow', fg='red', font=('Arial', 20, 'bold'))
    l3.place(relx=0.35, y=230, anchor="center")
    E2 = Entry(top, font=('Arial', 20), width=20)
    E2.place(relx=0.55, y=230, anchor="center")

    # Experience
    l4 = Label(top, text='Experience', bg='yellow', fg='red', font=('Arial', 20, 'bold'))
    l4.place(relx=0.35, y=310, anchor="center")
    E3 = Entry(top, font=('Arial', 20), width=20)
    E3.place(relx=0.55, y=310, anchor="center")

    # select course
    def select_course():
        db = sql.connect(host='localhost', user='root', password='system', db='pro_acc')
        cur33 = db.cursor()
        s = "select  course_name from course_fee"
        cur33.execute(s)
        ch = cur33.fetchall()
        c = [k[0] for k in ch]
        return c

    c = select_course()
    l6 = Label(top, text='Course', bg='yellow', fg='red', font=('Arial', 20, 'bold'))
    l6.place(relx=0.35, y=390, anchor="center")
    cb = ttk.Combobox(top, values=c, font=('Arial', 14), width=25)
    cb.place(relx=0.55, y=390, anchor="center")
    cb.set('Select')

    # submit button
    b1 = Button(top, text='Submit', font=('Arial', 14), command=submit, bg='green', fg='white', width=10)
    b1.place(relx=0.45, y=500, anchor="center")

    # return button
    b2 = Button(top, text='Return', font=('Arial', 14), command=ret, bg='red', fg='white', width=10)
    b2.place(relx=0.55, y=500, anchor="center")

    # main loop
    top.mainloop()

# main()
