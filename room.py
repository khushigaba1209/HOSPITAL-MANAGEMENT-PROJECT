from tkinter import*
from PIL import Image,ImageTk 
from tkinter import ttk
from time import strftime
from datetime import datetime
from tkinter import messagebox
import mysql.connector
import random
from tkcalendar import DateEntry

class Roombooking:
  def __init__(self,root):
        self.root=root
        self.root.title("HOTEL MANAGEMENT SYSTEM")
        self.root.geometry("1550x800+0+0")

        #############variable####################
        self.var_con=StringVar()
        self.var_check_in=StringVar()
        self.var_check_out=StringVar()
        self.var_room_type=StringVar()
        self.var_room_ava=StringVar()
        self.var_meal=StringVar()
        self.var_days=StringVar()
        self.var_tax=StringVar()
        self.var_total=StringVar()
        self.var_cost=StringVar()


        ######################title######################
        lbl_title=Label(self.root,text="ROOM BOOKING",font=("arial",18,"bold"),bg="black",fg="yellow",bd=4,relief=RIDGE)
        lbl_title.place(x=0,y=0,width=1295,height=50)

        ############logo############
        img2=Image.open(r"C:\Users\win 10\Desktop\Hotel management\Image\logo1.jpg")
        img2=img2.resize((100,40))
        self.photoimg2=ImageTk.PhotoImage(img2)

        lblimg=Label(self.root,image=self.photoimg2,bd=0,relief=RIDGE)
        lblimg.place(x=5,y=2,width=100,height=40)

        ##############Label frame##############
        labelframeleft=LabelFrame(self.root,bd=2,relief=RIDGE,text="ROOM BOOKING DETAILS",font=("arial",12,"bold"),padx=2)
        labelframeleft.place(x=5,y=50,width=425,height=490)

      ########### Labels and Entry###############
       #cus contact
        lbl_cust_contact=Label(labelframeleft,text="Coustmer Contact:",font=("arial",12,"bold"),padx=2,pady=6)
        lbl_cust_contact.grid(row=0,column=0,sticky=W)

        entry_contact=ttk.Entry(labelframeleft,width=20,textvariable=self.var_con,font=("arial",13,"bold"))
        entry_contact.grid(row=0,column=1,sticky=W)

       
        ############Fetch data btn######################
        btnfetch=Button(labelframeleft,text="Fetch Data",command=self.Fecth_contact,font=("arial",8,"bold"),bg="black",fg="yellow",width=8)
        btnfetch.place(x=347,y=4)


       # Check-in Date using Calendar
        check_in=Label(labelframeleft,text="Check _in Date:",font=("arial",12,"bold"),padx=2,pady=6)
        check_in.grid(row=1,column=0,sticky=W)

        txtcheck_in = DateEntry(labelframeleft, width=27, textvariable=self.var_check_in, background='white',
                        foreground='blue', borderwidth=2, date_pattern='dd/mm/yyyy', font=("arial", 13, "bold"))
        txtcheck_in.grid(row=1, column=1)

         # Check-out Date using Calendar
        check_out=Label(labelframeleft,text="Check_out Date:",font=("arial",12,"bold"),padx=2,pady=6)
        check_out.grid(row=2,column=0,sticky=W)

        txtcheck_out = DateEntry(labelframeleft, width=27, textvariable=self.var_check_out, background='white',
                         foreground='blue', borderwidth=2, date_pattern='dd/mm/yyyy', font=("arial", 13, "bold"))
        txtcheck_out.grid(row=2,column=1)
        #Room typecombobox
        roomtype=Label(labelframeleft,text="Room Type:",font=("arial",12,"bold"),padx=2,pady=6)
        roomtype.grid(row=3,column=0,sticky=W)

        conn=mysql.connector.connect(host="localhost",username="root",password="Gunjan@169",database="hotel")
        my_cursor=conn.cursor()
        my_cursor.execute("Select RoomType from detail")
        id=my_cursor.fetchall()

        combo_room=ttk.Combobox(labelframeleft,textvariable=self.var_room_type,font=("arial",12,"bold"),width=27,state="readonly")
        combo_room["value"]=id
        combo_room.current(0)
        combo_room.grid(row=3,column=1)
       
        #Available room
        ava_room =Label(labelframeleft,text="Available Room:",font=("arial",12,"bold"),padx=2,pady=6)
        ava_room.grid(row=4,column=0,sticky=W)

        conn=mysql.connector.connect(host="localhost",username="root",password="Gunjan@169",database="hotel")
        my_cursor=conn.cursor()
        my_cursor.execute("Select RoomNo from detail")
        rows=my_cursor.fetchall()

        combo_RoomNo=ttk.Combobox(labelframeleft,textvariable=self.var_room_ava,font=("arial",12,"bold"),width=27,state="readonly")
        combo_RoomNo["value"]=rows
        combo_RoomNo.current(0)
        combo_RoomNo.grid(row=4,column=1)
       
      #   txtava_room=ttk.Entry(labelframeleft,width=29,textvariable=self.var_room_ava,font=("arial",13,"bold"))
      #   txtava_room.grid(row=4,column=1)
       
         #Meal
        meal=Label(labelframeleft,text="Meal:",font=("arial",12,"bold"),padx=2,pady=6)
        meal.grid(row=5,column=0,sticky=W)
        
        
        txtmeal=ttk.Entry(labelframeleft,width=29,textvariable=self.var_meal,font=("arial",13,"bold"))
        txtmeal.grid(row=5,column=1)
       
       
        #Days
        day=Label(labelframeleft,text="No.Of Days:",font=("arial",12,"bold"),padx=2,pady=6)
        day.grid(row=6,column=0,sticky=W)

        txtday=ttk.Entry(labelframeleft,width=29,textvariable=self.var_days,font=("arial",13,"bold"))
        txtday.grid(row=6,column=1)

        #Tax
        tax=Label(labelframeleft,text="Paid Tax:",font=("arial",12,"bold"),padx=2,pady=6)
        tax.grid(row=7,column=0,sticky=W)

        txttax=ttk.Entry(labelframeleft,width=29,textvariable=self.var_tax,font=("arial",13,"bold"))
        txttax.grid(row=7,column=1)

       #Total
        total=Label(labelframeleft,text="Actual Total:",font=("arial",12,"bold"),padx=2,pady=6)
        total.grid(row=8,column=0,sticky=W)

        txttotal=ttk.Entry(labelframeleft,width=29,textvariable=self.var_total,font=("arial",13,"bold"))
        txttotal.grid(row=8,column=1)

        #cost
        cost=Label(labelframeleft,text="Total Cost:",font=("arial",12,"bold"),padx=2,pady=6)
        cost.grid(row=9,column=0,sticky=W)

        txtcost=ttk.Entry(labelframeleft,width=29,textvariable=self.var_cost,font=("arial",13,"bold"))
        txtcost.grid(row=9,column=1)

        #############Bill btn######################
        btnbill=Button(labelframeleft,text="BILL",command=self.total,font=("arial",11,"bold"),bg="black",fg="yellow",width=10)
        btnbill.grid(row=10,column=0,padx=1,sticky=W)

        btn_exit = Button(labelframeleft, text="EXIT", command=self.root.destroy, font=("arial", 11, "bold"), bg="black", fg="yellow", width=10)
        btn_exit.grid(row=10, column=1, padx=1,sticky=W)



      #############btns######################
        btn_frame=Frame(labelframeleft,bd=2,relief=RIDGE)
        btn_frame.place(x=0,y=400,width=300,height=40)

        btnAdd=Button(btn_frame,text="ADD",command=self.add_data,font=("arial",11,"bold"),bg="black",fg="yellow",width=10)
        btnAdd.grid(row=0,column=0,padx=1)

        btndlt=Button(btn_frame,text="DELETE",command=self.delete,font=("arial",11,"bold"),bg="black",fg="yellow",width=10)
        btndlt.grid(row=0,column=2,padx=1)

        btnrest=Button(btn_frame,text="RESET",command=self.reset,font=("arial",11,"bold"),bg="black",fg="yellow",width=10)
        btnrest.grid(row=0,column=3,padx=1)

       
         ############Rightside image############
        img3=Image.open(r"C:\Users\win 10\Desktop\Hotel management\Image\hotel1.jpg")
        img3=img3.resize((520,200))
        self.photoimg3=ImageTk.PhotoImage(img3)

        lblimg=Label(self.root,image=self.photoimg3,bd=0,relief=RIDGE)
        lblimg.place(x=760,y=55,width=520,height=200)


       ###################Table Frame and Search System###################
        tableframe=LabelFrame(self.root,bd=2,relief=RIDGE,text="VIEW DETAILS AND SEARCH SYSTEM",font=("arial",12,"bold"),padx=2)
        tableframe.place(x=435,y=280,width=860,height=260)

        search=Label(tableframe,text="Search By:",font=("arial",12,"bold"),bg="yellow",fg="black")
        search.grid(row=0,column=0,sticky=W)

       
        self.search_var=StringVar()
        combo_search=ttk.Combobox( tableframe,textvariable=self.search_var,font=("arial",12,"bold"),width=24,state="readonly")
        combo_search["value"]=("Contact","Room")
        combo_search.current(0)
        combo_search.grid(row=0,column=1)

        self.txtsearch=StringVar()
        txtsearch=ttk.Entry(tableframe,width=24,textvariable=self.txtsearch,font=("arial",13,"bold"))
        txtsearch.grid(row=0,column=2,padx=2)

        btnsearch=Button(tableframe,text="SEARCH",command=self.search,font=("arial",12,"bold"),bg="black",fg="yellow",width=10)
        btnsearch.grid(row=0,column=3,padx=1)

        btnshowall=Button(tableframe,text="SHOW ALL",command=self.fetch_data,font=("arial",12,"bold"),bg="black",fg="yellow",width=10)
        btnshowall.grid(row=0,column=4,padx=1)

         ###################Show Data Table######################
        details_table=Frame(tableframe,bd=2,relief=RIDGE)
        details_table.place(x=0,y=50,width=860,height=180)

        scroll_x=Scrollbar(details_table,orient=HORIZONTAL)
        scroll_y=Scrollbar(details_table,orient=VERTICAL)

        self.room_table=ttk.Treeview(details_table,column=("Contact","Check_in","Check_out","Room Type",                                                     
                                "Room Avialable","Meal","Days"), xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
                                                      
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        scroll_x.config(command=self.room_table.xview)
        scroll_y.config(command=self.room_table.yview)

        self.room_table.heading("Contact",text="Contact")
        self.room_table.heading("Check_in",text="Check_in")
        self.room_table.heading("Check_out",text="Check_out")
        self.room_table.heading("Room Type",text="Room Type")
        self.room_table.heading("Room Avialable",text="Room Avialable")
        self.room_table.heading("Meal",text="Meal")
        self.room_table.heading("Days",text="Days")
       
        self.room_table["show"]="headings"
        self.room_table.column("Contact",width=100)
        self.room_table.column("Check_in",width=100)
        self.room_table.column("Check_out",width=100)
        self.room_table.column("Room Type",width=100)
        self.room_table.column("Room Avialable",width=100)
        self.room_table.column("Meal",width=100)
        self.room_table.column("Days",width=100)
    
        self.room_table.pack(fill=BOTH,expand=1)
        self.room_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()

  def add_data(self):
          if self.var_con.get()=="" or self.var_check_in.get()=="":
               messagebox.showerror("Error","All fields are required",parent=self.root)
          else:
           try:
                conn=mysql.connector.connect(host="localhost",username="root",password="Gunjan@169",database="hotel")
                my_cursor=conn.cursor()
                my_cursor.execute("insert into data values(%s,%s,%s,%s,%s,%s,%s)",(
                                                                                            self.var_con.get(),
                                                                                            self.var_check_in.get(),
                                                                                            self.var_check_out.get(),
                                                                                            self.var_room_type.get(),
                                                                                            self.var_room_ava.get(),
                                                                                            self.var_meal.get(),
                                                                                            self.var_days.get()
                                                                                       ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Sucess","Room Booked.",parent=self.root)
           except Exception as es:
                messagebox.showwarning("Warning",f"Some thing went wrong:{str(es)}",parent=self.root)

    ############ Fetch data#######################
  def fetch_data(self):
               conn=mysql.connector.connect(host="localhost",username="root",password="Gunjan@169",database="hotel")
               my_cursor=conn.cursor()
               my_cursor.execute("Select * from data")
               rows=my_cursor.fetchall()
               if len(rows)!=0:
                    self.room_table.delete(*self.room_table.get_children())
                    for i in rows:
                         self.room_table.insert("",END,values=i)
                    conn.commit()
                    conn.close() 

  def get_cursor(self,event=""):
            cursor_row=self.room_table.focus()
            content=self.room_table.item(cursor_row)
            row=content["values"]

            self.var_con.set(row[0])
            self.var_check_in.set(row[1])
            self.var_check_out.set(row[2])
            self.var_room_type.set(row[3])
            self.var_room_ava.set(row[4])
            self.var_meal.set(row[5])
            self.var_days.set(row[6])
            
     

  def delete(self):
        delete=messagebox.askyesno("Hotel management system","Do you want delete this coustmer",parent=self.root)
        if delete>0:
              conn=mysql.connector.connect(host="localhost",username="root",password="Gunjan@169",database="hotel")
              my_cursor=conn.cursor()
              query="delete from data where Contact=%s"
              value=(self.var_con.get(),)
              my_cursor.execute(query,value)
        else:
              if not delete:
                    return
        conn.commit()
        self.fetch_data()
        conn.close()

  def reset(self):
            self.var_con.set("")
            self.var_check_in.set("")
            self.var_check_out.set("")
            self.var_room_type.set("")
            self.var_room_ava.set("")
            self.var_meal.set("")
            self.var_days.set("")
            self.var_tax.set("")
            self.var_total.set("")
            self.var_cost.set("")

            

 #####################All Data###########################
  def Fecth_contact(self): 
    if self.var_con.get=="":
                 messagebox.showerror("Error","Please Enter Contact Number",parent=self.root)
    else: 
            conn=mysql.connector.connect(host="localhost",username="root",password="Gunjan@169",database="hotel")
            my_cursor=conn.cursor()
            query=("Select Name from customer where mobile=%s")
            value=(self.var_con.get(),)
            my_cursor.execute(query,value)
            row=my_cursor.fetchone()

            if row==None:
                messagebox.showerror("Error","This number not found",parent=self.root)
            else:
                conn.commit()
                conn.close()

     ################# Name ######################
                showDataFrame=Frame(self.root,bd=4,relief=RIDGE,padx=2)
                showDataFrame.place(x=455,y=55,width=300,height=180)

                lblname=Label(showDataFrame,text="Name:",font=("arial",12,"bold"))
                lblname.place(x=0,y=0)

                lbl=Label(showDataFrame,text=row,font=("arial",12,"bold"))
                lbl.place(x=90,y=0)

     ##################### Gender #######################
                conn=mysql.connector.connect(host="localhost",username="root",password="Gunjan@169",database="hotel")
                my_cursor=conn.cursor()
                query=("Select gender from customer where mobile=%s")
                value=(self.var_con.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                
                lblgender=Label(showDataFrame,text="Gender:",font=("arial",12,"bold"))
                lblgender.place(x=0,y=30)

                lbl=Label(showDataFrame,text=row,font=("arial",12,"bold"))
                lbl.place(x=90,y=30)

        ####################### Email ###################################
                conn=mysql.connector.connect(host="localhost",username="root",password="Gunjan@169",database="hotel")
                my_cursor=conn.cursor()
                query=("Select Email from customer where mobile=%s")
                value=(self.var_con.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                
                lblgender=Label(showDataFrame,text="Email:",font=("arial",12,"bold"))
                lblgender.place(x=0,y=60)

                lbl=Label(showDataFrame,text=row,font=("arial",12,"bold"))
                lbl.place(x=60,y=60)

    ##################### Nationalty ####################################
                conn=mysql.connector.connect(host="localhost",username="root",password="Gunjan@169",database="hotel")
                my_cursor=conn.cursor()
                query=("Select Nationality from customer where mobile=%s")
                value=(self.var_con.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                
                lblgender=Label(showDataFrame,text="Nationality:",font=("arial",12,"bold"))
                lblgender.place(x=0,y=90)

                lbl=Label(showDataFrame,text=row,font=("arial",12,"bold"))
                lbl.place(x=90,y=90)

        #################### Address ###################
                conn=mysql.connector.connect(host="localhost",username="root",password="Gunjan@169",database="hotel")
                my_cursor=conn.cursor()
                query=("Select Address from customer where mobile=%s")
                value=(self.var_con.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                
                lblgender=Label(showDataFrame,text="Address:",font=("arial",12,"bold"))
                lblgender.place(x=0,y=120)

                lbl=Label(showDataFrame,text=row,font=("arial",12,"bold"))
                lbl.place(x=90,y=120)

   ################ Search System #####################
  def search(self):
              conn=mysql.connector.connect(host="localhost",username="root",password="Gunjan@169",database="hotel")
              my_cursor=conn.cursor()

              my_cursor.execute("Select * from data where "+str(self.search_var.get())+" LIKE "+str(self.txtsearch.get()))
              rows=my_cursor.fetchall()
              if len(rows)!=0:
                     self.room_table.delete(*self.room_table.get_children())
                     for i in rows:
                            self.room_table.insert("",END,values=i)
              conn.commit()
              conn.close()

  def total(self):
          inDate=self.var_check_in.get()
          outDate=self.var_check_out.get()
          inDate=datetime.strptime(inDate, "%d/%m/%Y")
          outDate=datetime.strptime(outDate, "%d/%m/%Y")
          self.var_days.set(abs(outDate-inDate).days)

          if (self.var_meal.get()=="Breakfast"and self.var_room_type.get()=="Single"):
                q1=float(300)
                q2=float(700)
                q3=float(self.var_days.get())
                q4=float(q1+q2)
                q5=float(q3+q4)
                Tax = "Rs. " + str("%.2f" % (q5 * 0.9))
                ST = "Rs. " + str("%.2f" % (q5))
                TT = "Rs. " + str("%.2f"%(q5+((q5)*0.9)))
                self.var_tax.set(Tax)
                self.var_total.set(ST)
                self.var_cost.set(TT)

          elif (self.var_meal.get()=="Lunch"and self.var_room_type.get()=="Single"):
                q1=float(300)
                q2=float(700)
                q3=float(self.var_days.get())
                q4=float(q1+q2)
                q5=float(q3+q4)
                Tax = "Rs. " + str("%.2f" % (q5 * 0.9))
                ST = "Rs. " + str("%.2f" % (q5))
                TT = "Rs. " + str("%.2f"%(q5+((q5)*0.9)))
                self.var_tax.set(Tax)
                self.var_total.set(ST)
                self.var_cost.set(TT)

          elif (self.var_meal.get()=="Dinner"and self.var_room_type.get()=="Single"):
                q1=float(300)
                q2=float(700)
                q3=float(self.var_days.get())
                q4=float(q1+q2)
                q5=float(q3+q4)
                Tax = "Rs. " + str("%.2f" % (q5 * 0.9))
                ST = "Rs. " + str("%.2f" % (q5))
                TT = "Rs. " + str("%.2f"%(q5+((q5)*0.9)))
                self.var_tax.set(Tax)
                self.var_total.set(ST)
                self.var_cost.set(TT)

          elif (self.var_meal.get()=="Breakfast"and self.var_room_type.get()=="Double"):
                q1=float(300)
                q2=float(900)
                q3=float(self.var_days.get())
                q4=float(q1+q2)
                q5=float(q3+q4)
                Tax = "Rs. " + str("%.2f" % (q5 * 0.9))
                ST = "Rs. " + str("%.2f" % (q5))
                TT = "Rs. " + str("%.2f"%(q5+((q5)*0.9)))
                self.var_tax.set(Tax)
                self.var_total.set(ST)
                self.var_cost.set(TT)
  
          elif (self.var_meal.get()=="Lunch"and self.var_room_type.get()=="Double"):
                q1=float(300)
                q2=float(900)
                q3=float(self.var_days.get())
                q4=float(q1+q2)
                q5=float(q3+q4)
                Tax = "Rs. " + str("%.2f" % (q5 * 0.9))
                ST = "Rs. " + str("%.2f" % (q5))
                TT = "Rs. " + str("%.2f"%(q5+((q5)*0.9)))
                self.var_tax.set(Tax)
                self.var_total.set(ST)
                self.var_cost.set(TT)
  
          elif (self.var_meal.get()=="Dinner"and self.var_room_type.get()=="Double"):
                q1=float(300)
                q2=float(900)
                q3=float(self.var_days.get())
                q4=float(q1+q2)
                q5=float(q3+q4)
                Tax = "Rs. " + str("%.2f" % (q5 * 0.9))
                ST = "Rs. " + str("%.2f" % (q5))
                TT = "Rs. " + str("%.2f"%(q5+((q5)*0.9)))
                self.var_tax.set(Tax)
                self.var_total.set(ST)
                self.var_cost.set(TT)

          elif (self.var_meal.get()=="Breakfast"and self.var_room_type.get()=="laxury"):
                q1=float(300)
                q2=float(1000)
                q3=float(self.var_days.get())
                q4=float(q1+q2)
                q5=float(q3+q4)
                Tax = "Rs. " + str("%.2f" % (q5 * 0.9))
                ST = "Rs. " + str("%.2f" % (q5))
                TT = "Rs. " + str("%.2f"%(q5+((q5)*0.9)))
                self.var_tax.set(Tax)
                self.var_total.set(ST)
                self.var_cost.set(TT)

          elif (self.var_meal.get()=="Lunch"and self.var_room_type.get()=="laxury"):
                q1=float(300)
                q2=float(1000)
                q3=float(self.var_days.get())
                q4=float(q1+q2)
                q5=float(q3+q4)
                Tax = "Rs. " + str("%.2f" % (q5 * 0.9))
                ST = "Rs. " + str("%.2f" % (q5))
                TT = "Rs. " + str("%.2f"%(q5+((q5)*0.9)))
                self.var_tax.set(Tax)
                self.var_total.set(ST)
                self.var_cost.set(TT)

          elif (self.var_meal.get()=="Dinner"and self.var_room_type.get()=="laxury"):
                q1=float(300)
                q2=float(1000)
                q3=float(self.var_days.get())
                q4=float(q1+q2)
                q5=float(q3+q4)
                Tax = "Rs. " + str("%.2f" % (q5 * 0.9))
                ST = "Rs. " + str("%.2f" % (q5))
                TT = "Rs. " + str("%.2f"%(q5+((q5)*0.9)))
                self.var_tax.set(Tax)
                self.var_total.set(ST)
                self.var_cost.set(TT)

          elif (self.var_meal.get()=="Breakfast"and self.var_room_type.get()=="Duplex"):
                q1=float(300)
                q2=float(2000)
                q3=float(self.var_days.get())
                q4=float(q1+q2)
                q5=float(q3+q4)
                Tax = "Rs. " + str("%.2f" % (q5 * 0.9))
                ST = "Rs. " + str("%.2f" % (q5))
                TT = "Rs. " + str("%.2f"%(q5+((q5)*0.9)))
                self.var_tax.set(Tax)
                self.var_total.set(ST)
                self.var_cost.set(TT)


          elif (self.var_meal.get()=="Lunch"and self.var_room_type.get()=="Duplex"):
                q1=float(300)
                q2=float(2000)
                q3=float(self.var_days.get())
                q4=float(q1+q2)
                q5=float(q3+q4)
                Tax = "Rs. " + str("%.2f" % (q5 * 0.9))
                ST = "Rs. " + str("%.2f" % (q5))
                TT = "Rs. " + str("%.2f"%(q5+((q5)*0.9)))
                self.var_tax.set(Tax)
                self.var_total.set(ST)
                self.var_cost.set(TT)


          elif (self.var_meal.get()=="Dinner"and self.var_room_type.get()=="Duplex"):
                q1=float(300)
                q2=float(2000)
                q3=float(self.var_days.get())
                q4=float(q1+q2)
                q5=float(q3+q4)
                Tax = "Rs. " + str("%.2f" % (q5 * 0.9))
                ST = "Rs. " + str("%.2f" % (q5))
                TT = "Rs. " + str("%.2f"%(q5+((q5)*0.9)))
                self.var_tax.set(Tax)
                self.var_total.set(ST)
                self.var_cost.set(TT)



if __name__=="__main__":
    root=Tk()
    obj=Roombooking(root)
    root.mainloop()