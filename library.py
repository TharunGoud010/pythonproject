from tkinter import*
from tkinter import ttk
import mysql.connector
from tkinter import messagebox
import tkinter
import datetime

class LibraryManagementSystem:
    def __init__(self,root):
        self.root = root
        self.root.title('Library Management System')
        self.root.geometry('1520x800+0+0')

        #-------------------variable-------------------------
        self.member_var=StringVar()
        self.prn_var=StringVar()
        self.id_var=StringVar()
        self.firstname_var=StringVar()
        self.lastname_var=StringVar()
        self.address1_var=StringVar()
        self.address2_var=StringVar()
        self.postcode_var=StringVar()
        self.mobile_var=StringVar()
        self.bookid_var=StringVar()
        self.booktitle_var=StringVar()
        self.auther_var=StringVar()
        self.dateborrowed_var=StringVar()
        self.datedue_var=StringVar()
        self.daysonbook=StringVar()
        self.lateratefine_var=StringVar()
        self.dateoverdue=StringVar()
        self.finallprice=StringVar()
                
        labeltitle = Label(self.root, text='Library Management System', bg= "#E0F3F0", fg = "#023B3D",bd = 10,relief=RIDGE,font=('times new roman', 40, 'bold'), padx=2,pady=6) 
        labeltitle.pack(side=TOP, fill=X)

        frame = Frame(self.root, bg="#98D9EB",bd = 10, relief=RIDGE,padx=10)
        frame.place(x=0, y=100, width=1520, height=430)

        DataFrameLeft = LabelFrame(frame, text='Library Membership Information', bg='lightblue',fg = 'green',bd = 10,relief=RIDGE,font=('times new roman', 18, 'bold'), padx=6)
        DataFrameLeft.place(x=0,y=20,width=900, height=360)

        # -------------info and inputs----------------------
        lblmember = Label(DataFrameLeft,text='Member Type', bg='lightblue', font=('times new roman', 12, 'bold'), padx=2).grid(row=0,column=0,sticky=W)
        lblbox =ttk.Combobox(DataFrameLeft, font=('times new roman', 13, 'bold'),width=27, state='readonly',textvariable=self.member_var)
        lblbox['values'] = ('Admin staff','Student', 'Lecturer')
        lblbox.grid(row=0,column=1)

        lblPRN_NO = Label(DataFrameLeft,text='PNR NO:', bg='lightblue', font=('times new roman', 12, 'bold'), padx=2,pady=6).grid(row=1,column=0, sticky=W)
        txtPRN_NO = Entry(DataFrameLeft,font=('times new roman', 13, 'bold'),width=29,textvariable=self.prn_var).grid(row=1,column=1)

        lbltitle = Label(DataFrameLeft,text='ID NO:', bg='lightblue', font=('times new roman', 12, 'bold'), padx=2,pady=6).grid(row=2,column=0, sticky=W)
        txttitle = Entry(DataFrameLeft,font=('times new roman', 13, 'bold'),width=29,textvariable=self.id_var).grid(row=2,column=1)

        lblFirstName = Label(DataFrameLeft,text='First Name:', bg='lightblue', font=('times new roman', 12, 'bold'), padx=2,pady=6).grid(row=3,column=0, sticky=W)
        txtFirstName = Entry(DataFrameLeft,font=('times new roman', 13, 'bold'),width=29,textvariable=self.firstname_var).grid(row=3,column=1)

        lblLastName = Label(DataFrameLeft,text='LastName:', bg='lightblue', font=('times new roman', 12, 'bold'), padx=2,pady=6).grid(row=4,column=0, sticky=W)
        txtLastName = Entry(DataFrameLeft,font=('times new roman', 13, 'bold'),width=29,textvariable=self.lastname_var).grid(row=4,column=1)

        lblAddress1 = Label(DataFrameLeft,text='Address1:', bg='lightblue', font=('times new roman', 12, 'bold'), padx=2,pady=6).grid(row=5,column=0, sticky=W)
        txtAddress1 = Entry(DataFrameLeft,font=('times new roman', 13, 'bold'),width=29,textvariable=self.address1_var).grid(row=5,column=1)
       
        lblAddress2 = Label(DataFrameLeft,text='Address2:', bg='lightblue', font=('times new roman', 12, 'bold'), padx=2,pady=6).grid(row=6,column=0, sticky=W)
        txtAddress2 = Entry(DataFrameLeft,font=('times new roman', 13, 'bold'),width=29,textvariable=self.address2_var).grid(row=6,column=1)

        lblPostCode = Label(DataFrameLeft,text='PostCode:', bg='lightblue', font=('times new roman', 12, 'bold'), padx=2,pady=6).grid(row=7,column=0, sticky=W)
        txtPostCode = Entry(DataFrameLeft,font=('times new roman', 13, 'bold'),width=29,textvariable=self.postcode_var).grid(row=7,column=1)
       
        lblMobile = Label(DataFrameLeft,text='Mobile:', bg='lightblue', font=('times new roman', 12, 'bold'), padx=2,pady=6).grid(row=8,column=0, sticky=W)
        txtMobile = Entry(DataFrameLeft,font=('times new roman', 13, 'bold'),width=29,textvariable=self.mobile_var).grid(row=8,column=1)

        lblBookId = Label(DataFrameLeft,text='BookId:', bg='lightblue', font=('times new roman', 12, 'bold'), padx=2,pady=6).grid(row=0,column=2, sticky=W)
        txtBookId = Entry(DataFrameLeft,font=('times new roman', 13, 'bold'),width=29,textvariable=self.bookid_var).grid(row=0,column=3)

        lblBookTitle = Label(DataFrameLeft,text='BookTitle:', bg='lightblue', font=('times new roman', 12, 'bold'), padx=2,pady=6).grid(row=1,column=2, sticky=W)
        txtBookTitle = Entry(DataFrameLeft,font=('times new roman', 13, 'bold'),width=29,textvariable=self.booktitle_var).grid(row=1,column=3)

        lblAuther = Label(DataFrameLeft,text='Auther:', bg='lightblue', font=('times new roman', 12, 'bold'), padx=2,pady=6).grid(row=2,column=2, sticky=W)
        txtAuther = Entry(DataFrameLeft,font=('times new roman', 13, 'bold'),width=29,textvariable=self.auther_var).grid(row=2,column=3)

        lblDataBorrowed = Label(DataFrameLeft,text='DataBarrowed:', bg='lightblue', font=('times new roman', 12, 'bold'), padx=2,pady=6).grid(row=3,column=2, sticky=W)
        txtDataBarrowed = Entry(DataFrameLeft,font=('times new roman', 13, 'bold'),width=29,textvariable=self.dateborrowed_var).grid(row=3,column=3)

        lblDateDue = Label(DataFrameLeft,text='DateDue:', bg='lightblue', font=('times new roman', 12, 'bold'), padx=2,pady=6).grid(row=4,column=2, sticky=W)
        txtDateDue = Entry(DataFrameLeft,font=('times new roman', 13, 'bold'),width=29,textvariable=self.datedue_var).grid(row=4,column=3)

        lblDaysOnBook = Label(DataFrameLeft,text='DaysOnBook:', bg='lightblue', font=('times new roman', 12, 'bold'), padx=2,pady=6).grid(row=5,column=2, sticky=W)
        txtDaysOnBook = Entry(DataFrameLeft,font=('times new roman', 13, 'bold'),width=29,textvariable=self.daysonbook).grid(row=5,column=3)

        lblLateReturnFine = Label(DataFrameLeft,text='LateReturnFine:', bg='lightblue', font=('times new roman', 12, 'bold'), padx=2,pady=6).grid(row=6,column=2, sticky=W)
        txtLateReturnFine = Entry(DataFrameLeft,font=('times new roman', 13, 'bold'),width=29,textvariable=self.lateratefine_var).grid(row=6,column=3)

        lblDateOverDate = Label(DataFrameLeft,text='DateOverDate:', bg='lightblue', font=('times new roman', 12, 'bold'), padx=2,pady=6).grid(row=7,column=2, sticky=W)
        txtDateOverDate = Entry(DataFrameLeft,font=('times new roman', 13, 'bold'),width=29,textvariable=self.dateoverdue).grid(row=7,column=3)

        lblActualPrice = Label(DataFrameLeft,text='ActualPrice:', bg='lightblue', font=('times new roman', 12, 'bold'), padx=2,pady=6).grid(row=8,column=2, sticky=W)
        txtActualPrice = Entry(DataFrameLeft,font=('times new roman', 13, 'bold'),width=29,textvariable=self.finallprice).grid(row=8,column=3)


        DataFrameright = LabelFrame(frame, text='Book Details', bg='lightblue',fg = 'green',bd = 12,relief=RIDGE,font=('times new roman', 18, 'bold'), padx=2,pady=6)
        DataFrameright.place(x=910,y=20,width=540,height=360)

        self.txtBox = Text(DataFrameright, font=('times new roman', 12, 'bold'), width=37, height=15, padx=2, pady=6)
        self.txtBox.grid(row=0,column=2)

        self.listScrollbar = Scrollbar(DataFrameright)
        self.listScrollbar.grid(row=0,column=1,sticky='ns')

        listBooks = ['Head Firt Book', 'Learn Python The Hard Way', 'Python Programming', "Secrete Rahshy", 'Python CookBook', 'Into to Machine Learning', 'Fluent Python', 'Machine tecno', 'My Python', 'Joss Ellif guru', 'Elite Jungle python', 'Jungli Python', 'Mumbai Python', 'Pune Python', 'Machine python', 'Advance Python','Inton Python', 'RedChilli Python','Ishq Python']

        def SelectBook(event=""): 
            value=str(self.listBox.get(self.listBox.curselection())) 
            x=value
            if (x=="Head Firt Book"):
                self.bookid_var.set("BKID5454")
                self.booktitle_var.set("Python Manual")
                self.auther_var.set("Paul Berry")
                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.dateborrowed_var.set(d1)
                self.datedue_var.set(d3)
                self.daysonbook.set(15)
                self.lateratefine_var.set("Rs.50")
                self.dateoverdue.set("NO")
                self.finallprice.set("Rs.788")

        self.listBox = Listbox(DataFrameright, font=('times new roman', 12, 'bold'), width=20, height=15, yscrollcommand=self.listScrollbar.set)
        self.listBox.bind('<<ListboxSelect>>',SelectBook)
        self.listBox.grid(row=0,column=0,padx=4)
        self.listScrollbar.config(command=self.listBox.yview)

        for item in listBooks:
            self.listBox.insert(END, item)

        # ------------------button frame---------------------
        framebutton = Frame(self.root, bg='lightblue', bd = 10,relief=RIDGE, padx=20)
        framebutton.place(x=0,y=530,width=1518,height=70)

        btnAddData = Button(framebutton,command=self.add_data, text='Add Data', font=('times new roman', 12, 'bold'), width=26,bg='#0277BD',fg='white').grid(row=0,column=0,pady=6)
        btnAddData = Button(framebutton,command=self.showData, text='Show Data', font=('times new roman', 12, 'bold'), width=26,bg='Navy Blue',fg='white').grid(row=0,column=1)
        btnAddData = Button(framebutton,command=self.update, text='Update', font=('times new roman', 12, 'bold'), width=26,bg='#00897B',fg='white').grid(row=0,column=2)
        btnAddData = Button(framebutton,command=self.delete, text='Delete', font=('times new roman', 12, 'bold'), width=26,bg='#D32F2F',fg='white').grid(row=0,column=3)
        btnAddData = Button(framebutton, command=self.reset, text='Reset', font=('times new roman', 12, 'bold'), width=26,bg="#F9A825",fg='white').grid(row=0,column=4)
        btnAddData = Button(framebutton,command=self.iExit, text='Exit', font=('times new roman', 12, 'bold'), width=26,bg='#8B0000',fg='white').grid(row=0,column=5)

        # ------------------information frame-----------------
        framedetails = Frame(self.root, bg='lightblue',bd = 10,relief=RIDGE, padx=20)
        framedetails.place(x=0,y=600,width=1518,height=180)

        Table_frame = Frame(framedetails, bd = 6, relief=RIDGE, bg="powder blue")
        Table_frame.place(x = 0, y = 2, width=1460, height=160)

        xscroll = ttk.Scrollbar(Table_frame,orient=HORIZONTAL)
        yscroll = ttk.Scrollbar(Table_frame,orient=VERTICAL)

        self.library_table=ttk.Treeview(Table_frame,column=("membertype","prnno", "title", "firtname", "lastname", "adress1", "adress2", "postid", "mobile", "bookid", "booktitle", "auther", "dateborrowed", "datedue", "days","latereturnfine", "dateoverdue", "finalprice"),xscrollcommand=xscroll.set,yscrollcommand=yscroll.set)

        xscroll.pack(side=BOTTOM,fill=X)
        yscroll.pack(side=RIGHT,fill=Y)
        
        xscroll.config(command=self.library_table.xview)
        yscroll.config(command=self.library_table.yview)

        self.library_table.heading("membertype", text="Member Type")
        self.library_table.heading("prnno", text="PRN No.")
        self.library_table.heading("title", text="Title")
        self.library_table.heading("firtname", text="First Name")
        self.library_table.heading("lastname", text="Last Name")
        self.library_table.heading("adress1", text="Address1")
        self.library_table.heading("adress2", text="Address2")
        self.library_table.heading("postid", text="Post ID")
        self.library_table.heading("mobile",text="Mobile Number")
        self.library_table.heading("bookid", text="Book ID")
        self.library_table.heading("booktitle", text="Book Title")
        self.library_table.heading("auther", text="Auther")
        self.library_table.heading("dateborrowed", text="Date Of Borrowed")
        self.library_table.heading("datedue", text="Date Due")
        self.library_table.heading("days", text="DaysOnBook")
        self.library_table.heading("latereturnfine", text="LateReturnFine")
        self.library_table.heading("dateoverdue", text="DateOverDue")
        self.library_table.heading("finalprice", text="Final Price")
        self.library_table["show"]="headings"
        self.library_table.pack(fill=BOTH, expand=1)

        self.library_table.column("membertype", width=100)
        self.library_table.column("prnno", width=100)
        self.library_table.column("title", width=100)
        self.library_table.column("firtname", width=100)
        self.library_table.column("lastname", width=100)
        self.library_table.column("adress1", width=100)
        self.library_table.column("adress2", width=100)
        self.library_table.column("postid", width=100)
        self.library_table.column("mobile", width=100)
        self.library_table.column("bookid", width=100)
        self.library_table.column("booktitle", width=100)
        self.library_table.column("auther", width=100)
        self.library_table.column("dateborrowed", width=100)
        self.library_table.column("datedue", width=100)
        self.library_table.column("days", width=100)
        self.library_table.column("latereturnfine", width=100)
        self.library_table.column("dateoverdue", width=100)
        self.library_table.column("finalprice", width=100)

        self.fatch_data()
        self.library_table.bind("<ButtonRelease-1>",self.get_cursor)

    def add_data(self):
        conn = mysql.connector.connect(
        host = 'localhost',
        user = 'root',
        password = 'Tarun#0123456789',
        database = 'pythonproject',
        port = 3306 ,
        # autocommit = False
    )
        my_cursor = conn.cursor()
        my_cursor.execute('''insert into library values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)''',(
        self.member_var.get(),
        self.prn_var.get(),
        self.id_var.get(),
        self.firstname_var.get(),
        self.lastname_var.get(),
        self.address1_var.get(),
        self.address2_var.get(),
        self.postcode_var.get(),
        self.mobile_var.get(),
        self.bookid_var.get(),
        self.booktitle_var.get(),
        self.auther_var.get(),
        self.dateborrowed_var.get(),
        self.datedue_var.get(),
        self.daysonbook.get(),
        self.lateratefine_var.get(),
        self.dateoverdue.get(),
        self.finallprice.get()
        ))

        conn.commit()
        self.fatch_data()
        conn.close()

        messagebox.showinfo("Success","Member has been inserted successfully")
    
    def update(self):
        if not self.prn_var.get():
            messagebox.showerror("Error", "Please select a member (PRN No.) to update.")
            return
        try:
            conn = mysql.connector.connect(
                host = 'localhost',
                user = 'root',
                password = 'Tarun#0123456789',
                database = 'pythonproject',
                port = 3306 ,
            )
            my_cursor = conn.cursor()
            
            # The column for ID No. is 'Title' in your MySQL table, not 'ID'.
            # PRN_NO is REMOVED from the SET list.
            sql_query = """
                UPDATE library SET 
                    Member=%s, ID=%s, FirstNmae=%s, LastName=%s, Address1=%s, 
                    Address2=%s, PostId=%s, Mobile=%s, BookId=%s, BookTitle=%s, 
                    Auther=%s, DataBorrowed=%s, Datedue=%s, DaysOnBook=%s, 
                    LateReturnFine=%s, DateOverDate=%s, FinalPrice=%s 
                WHERE PRN_NO=%s
            """
            # The variables are mapped correctly to the new column order (Title replaces ID).
            values = (
                self.member_var.get(),    # 1. Member
                self.id_var.get(),        # 2. Title (MAPPED from self.id_var)
                self.firstname_var.get(), # 3. FirstName
                self.lastname_var.get(),  # 4. LastName
                self.address1_var.get(),  # 5. Address1
                self.address2_var.get(),  # 6. Address2
                self.postcode_var.get(),  # 7. PostId
                self.mobile_var.get(),    # 8. Mobile
                self.bookid_var.get(),    # 9. BookId
                self.booktitle_var.get(), # 10. BookTitle
                self.auther_var.get(),    # 11. Auther
                self.dateborrowed_var.get(), # 12. DataBorrowed
                self.datedue_var.get(),   # 13. Datedue
                self.daysonbook.get(),    # 14. DaysOnBook
                self.lateratefine_var.get(), # 15. LateReturnFine
                self.dateoverdue.get(),   # 16. DateOverDate
                self.finallprice.get(),   # 17. FinalPrice
                
                self.prn_var.get()        # 18. PRN_NO for WHERE clause
            )
            my_cursor.execute(sql_query, values)
            conn.commit()
            self.fatch_data()
            self.reset()
            conn.close()
            messagebox.showinfo("Success","Member has been updated successfully!")

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Failed to update data: {err}")
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred: {e}")

    def fatch_data(self):
        conn = mysql.connector.connect(host = 'localhost',user = 'root',password = 'Tarun#0123456789',database = 'pythonproject',port = 3306)
        my_cursor=conn.cursor()
        my_cursor.execute("select * from library")
        rows=my_cursor.fetchall()
        if len(rows)!=0:
            self.library_table.delete(*self.library_table.get_children())
            for i in rows:
                self.library_table.insert("", END, values=i)
            conn.commit()
        conn.close()

    def get_cursor(self,event=""):
        cursor_row=self.library_table.focus()
        content=self.library_table.item(cursor_row)
        row=content['values']
        self.member_var.set(row[0]),
        self.prn_var.set(row[1]),
        self.id_var.set(row[2]),
        self.firstname_var.set(row[3]),
        self.lastname_var.set(row[4]),
        self.address1_var.set(row[5]),
        self.address2_var.set(row[6]),
        self.postcode_var.set(row[7]),
        self.mobile_var.set(row[8]),
        self.bookid_var.set(row[9]),
        self.booktitle_var.set(row[10]),
        self.auther_var.set(row[11]),
        self.dateborrowed_var.set(row[12]),
        self.datedue_var.set(row[13]),
        self.daysonbook.set(row[14]),
        self.lateratefine_var.set(row[15]),
        self.dateoverdue.set(row[16]),
        self.finallprice.set(row[17])

    def showData(self):
        self.txtBox.insert(END, "Member Type:\t\t"+ self.member_var.get() + "\n")
        self.txtBox.insert(END, "PRN No:\t\t"+ self.prn_var.get() + "\n") 
        self.txtBox.insert(END, "ID No:\t\t"+ self.id_var.get() + "\n")
        self.txtBox.insert(END,"FirstName:\t\t"+ self.firstname_var.get() + "\n")
        self.txtBox.insert(END, "LastName:\t\t"+ self.lastname_var.get() + "\n")
        self.txtBox.insert(END,"Address1:\t\t"+ self.address1_var.get() + "\n")
        self.txtBox.insert(END,"Address2:\t\t"+ self.address2_var.get() + "\n")
        self.txtBox.insert(END, "Post Code:\t\t"+ self.postcode_var.get() + "\n") 
        self.txtBox.insert(END, "Mobile No:\t\t"+ self.mobile_var.get() + "\n")
        self.txtBox.insert(END, "Book ID:\t\t"+ self.bookid_var.get() + "\n")
        self.txtBox.insert(END, "Book Title:\t\t" + self.booktitle_var.get() + "\n")
        self.txtBox.insert(END, "Auther:\t\t"+ self.auther_var.get() + "\n")
        self.txtBox.insert(END, "DateBorrowed:\t\t"+ self.dateborrowed_var.get() + "\n")
        self.txtBox.insert(END, "DateDue: \t\t"+ self.datedue_var.get() + "\n")
        self.txtBox.insert(END, "DaysOnBook:\t\t"+ self.daysonbook.get() + "\n")
        self.txtBox.insert(END, "LateRateFine:\t\t"+ self.lateratefine_var.get() + "\n")
        self.txtBox.insert(END, "DateOverDue:\t\t"+ self.dateoverdue.get() + "\n")
        self.txtBox.insert(END, "FinallPrice:\t\t"+ self.finallprice.get() + "\n")

    def reset(self):
        self.member_var.set("")
        self.prn_var.set("")
        self.id_var.set("")
        self.firstname_var.set("")
        self.lastname_var.set("")
        self.address1_var.set("")
        self.address2_var.set("")
        self.postcode_var.set("")
        self.mobile_var.set("")
        self.bookid_var.set("")
        self.booktitle_var.set("")
        self.auther_var.set("")
        self.dateborrowed_var.set("")
        self.datedue_var.set("")
        self.daysonbook.set("")
        self.lateratefine_var.set("")
        self.dateoverdue.set("")
        self.finallprice.set("")
        self.txtBox.delete("1.0", END) 

    def iExit(self):
        iExit = tkinter.messagebox.askyesno('Library management sytem','Do you want to exit')
        if iExit>0:
            self.root.destroy()
            return
        
    def delete(self):
        if self.prn_var.get()=="" or self.id_var.get()=="":
            messagebox.showerror("Error", "First Selct the Member")
        else:
            conn=mysql.connector.connect(host = 'localhost',user = 'root',password = 'Tarun#0123456789',database = 'pythonproject',port = 3306)
            my_cursor=conn.cursor()
            query="delete from library where PRN_NO=%s"
            value=(self.prn_var.get(),)
            my_cursor.execute(query, value)
            conn.commit()
            self.fatch_data()
            self.reset()
            conn.close()

            messagebox.showinfo("Success", "Memeber has been Deleted")

if __name__ == "__main__":
    root = Tk()
    obj = LibraryManagementSystem(root)
    root.mainloop()