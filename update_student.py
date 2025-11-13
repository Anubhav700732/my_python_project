from tkinter import *     # For GUI components (Tk, Label, Button, etc.)
from PIL import Image, ImageTk  # For handling and displaying images
from tkinter import ttk         # For Treeview (table,dropdown-like widget)
import pymysql as sql # for database connection
from tkinter import messagebox #for popup the message



def main():
    def up():
        col = cb.get()
        if col == "Select":
            messagebox.showinfo("Error", "Please select a field to update")
            return

        # SQL connection
        db = sql.connect(host='localhost', user='root', password='system', db='pro_acc')
        cur = db.cursor()

        # Get list of valid course names
        s2 = "SELECT course_name FROM course_fee"
        cur.execute(s2)
        li = cur.fetchall()
        li1 = [c[0] for c in li]

        # Validation: course check
        if cb.get() == 'course' and E2.get() not in li1:
            messagebox.showerror("Result", "Please select correct course")
            return
        else:
            # If updating course, recalculate pending fee
            if col == 'course':
                s2 = "SELECT total_fee FROM course_fee WHERE course_name=%s"
                cur.execute(s2,(E2.get(),))
                res1 = cur.fetchone()
                total_fee = res1[0] if res1 else 0

                s3 = "SELECT depositefee FROM pro_acc WHERE id=%s"
                cur.execute(s3, (E1.get(),))
                res2 = cur.fetchone()
                deposit_fee = res2[0] if res2 and res2[0] is not None else 0

                pending_fee = total_fee - deposit_fee

                s4 = "UPDATE pro_acc SET pendingfee=%s WHERE id=%s"
                cur.execute(s4, (pending_fee, E1.get()))

            # Update main field
            s = f"UPDATE pro_acc SET {col}=%s WHERE id=%s"
            res = cur.execute(s, (E2.get(), E1.get()))

            db.commit()

        # Confirmation and reset
        if res > 0:
            messagebox.showinfo("Result", f"{col} updated successfully")
            E2.delete(0, 'end')
            E1.delete(0, 'end')
            cb.current(0)
            top.destroy()
            import Home
            Home.main()
        else:
            messagebox.showerror("Result", "Please Check ID")

    def ret():
        top.destroy()
        import Home
        Home.main()


    # create title and object of tkinter
    top = Tk()
    top.title('Update page')  # project title
    top.geometry('1400x800')  # window size fixed

    #  Background Image
    img = Image.open(r"C:\Users\pande\Desktop\accedmy_project_windowsbase\download.jpeg")  # load image
    img = img.resize((1400, 800))  # resize image to window size
    bg_img = ImageTk.PhotoImage(img)  # convert image for tkinter
    l1 = Label(top, image=bg_img)  # label for image
    l1.place(x=0, y=0, relwidth=1, relheight=1)  # stretch background full window

    #  Heading
    l = Label(top, text='Student Update Portal', bg='yellow', fg='red', font=('Arial', 25, 'bold'))
    l.place(relx=0.5, y=50, anchor="center")  # center heading at top

    #  for search id
    l3 = Label(top, text='Enter Update Id', bg='yellow', fg='red', font=('Arial', 20, 'bold'))
    l3.place(x=400, y=150)
    E1 = Entry(top, font=('Arial', 20), width=20)
    E1.place(x=400, y=200)

    #  update field
    c = ['Select', 'name', 'last_name', 'password', 'course', 'dob','gender', 'email', 'mobile_no', 'reg_date', 'address']
    l6 = Label(top, text='Choose update field', bg='yellow', fg='red', font=('Arial', 20, 'bold'))
    l6.place(x=400, y=250)
    cb = ttk.Combobox(top, values=c, font=('Arial', 14), width=25)
    cb.place(x=400, y=300)
    cb.current(0)
    #  for new value
    l3 = Label(top, text='Enter New value', bg='yellow', fg='red', font=('Arial', 20, 'bold'))
    l3.place(x=400, y=350)
    E2 = Entry(top, font=('Arial', 20), width=20)
    E2.place(x=400, y=400)

    #button for update
    b3 = Button(top, text='   Update   ', font=('Arial', 10), bg='red', command=up)
    b3.place(x=500, y=500)

    #return button
    b4= Button(top, text='   Return   ', font=('Arial', 10), bg='red', command=ret)
    b4.place(x=600, y=500)
    #  Main Loop
    top.mainloop()
