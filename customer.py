from tkinter import*
from PIL import Image,ImageTk 
from tkinter import ttk
from tkinter import messagebox
import mysql.connector
import random

class Cust_Win:
  def __init__(self,root):
        self.root=root
        self.root.title("HOTEL MANAGEMENT SYSTEM")
        self.root.geometry("1550x800+0+0")

   #################variables####################
        self.var_ref=StringVar()
        x=random.randint(1000,9999)
        self.var_ref.set(str(x))

        self.var_cust_name=StringVar()
        self.var_mother=StringVar()
        self.var_gender=StringVar()
        self.var_post=StringVar()
        self.var_mobile=StringVar()
        self.var_email=StringVar()
        self.var_national=StringVar()
        self.var_id_proof=StringVar()
        self.var_id_number=StringVar()
        self.var_address=StringVar()
       
       
    ######################title######################
        lbl_title=Label(self.root,text="ADD COUSTMER DETAILS",font=("arial",18,"bold"),bg="black",fg="yellow",bd=4,relief=RIDGE)
        lbl_title.place(x=0,y=0,width=1295,height=50)

    ############logo############
        img2=Image.open(r"C:\Users\win 10\Desktop\Hotel management\Image\logo1.jpg")
        img2=img2.resize((100,40))
        self.photoimg2=ImageTk.PhotoImage(img2)

        lblimg=Label(self.root,image=self.photoimg2,bd=0,relief=RIDGE)
        lblimg.place(x=5,y=2,width=100,height=40)

      ##############Labelframe##############
        labelframeleft=LabelFrame(self.root,bd=2,relief=RIDGE,text="Coustmer Details",font=("arial",12,"bold"),padx=2)
        labelframeleft.place(x=5,y=50,width=425,height=550)

      ###########Labels and Entry###############
       #cus ref
       
        lbl_cust_ref=Label(labelframeleft,text="Coustmer Ref:",font=("arial",12,"bold"),padx=2,pady=6)
        lbl_cust_ref.grid(row=0,column=0,sticky=W)

        entry_ref=ttk.Entry(labelframeleft,width=29,textvariable=self.var_ref,font=("arial",13,"bold"),state="readonly")
        entry_ref.grid(row=0,column=1)

        #cust name
        cname=Label(labelframeleft,text="Coustmer Name:",font=("arial",12,"bold"),padx=2,pady=6)
        cname.grid(row=1,column=0,sticky=W)

        txtcname=ttk.Entry(labelframeleft,width=29,textvariable=self.var_cust_name,font=("arial",13,"bold"))
        txtcname.grid(row=1,column=1)

        #mother name
        mname=Label(labelframeleft,text="Mother Name:",font=("arial",12,"bold"),padx=2,pady=6)
        mname.grid(row=2,column=0,sticky=W)

        txtmname=ttk.Entry(labelframeleft,width=29,textvariable=self.var_mother,font=("arial",13,"bold"))
        txtmname.grid(row=2,column=1)

        #gender combobox
        gender=Label(labelframeleft,text="Gender:",font=("arial",12,"bold"),padx=2,pady=6)
        gender.grid(row=3,column=0,sticky=W)
        combo_gender=ttk.Combobox(labelframeleft,textvariable=self.var_gender,font=("arial",12,"bold"),width=27,state="readonly")
        combo_gender["value"]=("Male","Female","other")
        combo_gender.current(0)
        combo_gender.grid(row=3,column=1)
       
        #postcode
        postcode =Label(labelframeleft,text="PostCode:",font=("arial",12,"bold"),padx=2,pady=6)
        postcode.grid(row=4,column=0,sticky=W)

        txtpostcode=ttk.Entry(labelframeleft,width=29,textvariable=self.var_post,font=("arial",13,"bold"))
        txtpostcode.grid(row=4,column=1)

         #mobile number
        num=Label(labelframeleft,text="Mobile No:",font=("arial",12,"bold"),padx=2,pady=6)
        num.grid(row=5,column=0,sticky=W)

        txtnum=ttk.Entry(labelframeleft,width=29,textvariable=self.var_mobile,font=("arial",13,"bold"))
        txtnum.grid(row=5,column=1)

        #email
        email=Label(labelframeleft,text="Email:",font=("arial",12,"bold"),padx=2,pady=6)
        email.grid(row=6,column=0,sticky=W)

        txtemail=ttk.Entry(labelframeleft,width=29,textvariable=self.var_email,font=("arial",13,"bold"))
        txtemail.grid(row=6,column=1)

        #nationality
        national=Label(labelframeleft,text="Nationality:",font=("arial",12,"bold"),padx=2,pady=6)
        national.grid(row=7,column=0,sticky=W)

        combo_nationality=ttk.Combobox(labelframeleft,textvariable=self.var_national,font=("arial",12,"bold"),width=27,state="readonly")
        combo_nationality["value"]=("Indian","American","Britist")
        combo_nationality.current(0)
        combo_nationality.grid(row=7,column=1)
       
        #idproof type combo
        id=Label(labelframeleft,text="IdProofType:",font=("arial",12,"bold"),padx=2,pady=6)
        id.grid(row=8,column=0,sticky=W)

        combo_id=ttk.Combobox(labelframeleft,textvariable=self.var_id_proof,font=("arial",12,"bold"),width=27,state="readonly")
        combo_id["value"]=("AdharCard","DrivingLicence","Passport")
        combo_id.current(0)
        combo_id.grid(row=8,column=1)
       
        #id number
        idnum=Label(labelframeleft,text="Id Number:",font=("arial",12,"bold"),padx=2,pady=6)
        idnum.grid(row=9,column=0,sticky=W)

        txtidnum=ttk.Entry(labelframeleft,width=29,textvariable=self.var_id_number,font=("arial",13,"bold"))
        txtidnum.grid(row=9,column=1)

        #address
        add=Label(labelframeleft,text="Address:",font=("arial",12,"bold"),padx=2,pady=6)
        add.grid(row=10,column=0,sticky=W)

        txtadd=ttk.Entry(labelframeleft,width=29,textvariable=self.var_address,font=("arial",13,"bold"))
        txtadd.grid(row=10,column=1)

       
       
        btn_exit = Button(labelframeleft, text="EXIT", command=self.root.destroy, font=("arial", 12, "bold"), bg="black", fg="yellow", width=10)
        btn_exit.grid(row=25, column=1)


        ###############Btns###########################
        btn_frame=Frame(labelframeleft,bd=2,relief=RIDGE)
        btn_frame.place(x=0,y=400,width=412,height=40)
        
        btnAdd=Button(btn_frame,text="ADD",command=self.add_data,font=("arial",11,"bold"),bg="black",fg="yellow",width=10)
        btnAdd.grid(row=0,column=0,padx=1)

        btnupdate=Button(btn_frame,text="UPDATE",command=self.update,font=("arial",11,"bold"),bg="black",fg="yellow",width=10)
        btnupdate.grid(row=0,column=1,padx=1)

        btndlt=Button(btn_frame,text="DELETE",command=self.delete,font=("arial",11,"bold"),bg="black",fg="yellow",width=10)
        btndlt.grid(row=0,column=2,padx=1)

        btnrest=Button(btn_frame,text="RESET",command=self.reset,font=("arial",11,"bold"),bg="black",fg="yellow",width=10)
        btnrest.grid(row=0,column=3,padx=1)

       

        ###################Table Frame and Search###################
        tableframe=LabelFrame(self.root,bd=2,relief=RIDGE,text="VIEW DETAILS AND SEARCH SYSTEM",font=("arial",12,"bold"),padx=2)
        tableframe.place(x=435,y=50,width=860,height=490)

        search=Label(tableframe,text="Search By:",font=("arial",12,"bold"),bg="yellow",fg="black")
        search.grid(row=0,column=0,sticky=W)

        self.search_var=StringVar()
        combo_search=ttk.Combobox( tableframe,textvariable=self.search_var,font=("arial",12,"bold"),width=24,state="readonly")
        combo_search["value"]=("Mobile","Ref")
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
        details_table.place(x=0,y=50,width=860,height=350)

        scroll_x=Scrollbar(details_table,orient=HORIZONTAL)
        scroll_y=Scrollbar(details_table,orient=VERTICAL)

        self.Cust_Details_table=ttk.Treeview(details_table,column=("ref","name","mothername","gender","post","mobile",
            "email","nationality","idproof","idnumber","address"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        scroll_x.config(command=self.Cust_Details_table.xview)
        scroll_y.config(command=self.Cust_Details_table.yview)

        self.Cust_Details_table.heading("ref",text="Refer No")
        self.Cust_Details_table.heading("name",text="Name")
        self.Cust_Details_table.heading("mothername",text="Mother Name")
        self.Cust_Details_table.heading("gender",text="Gender")
        self.Cust_Details_table.heading("post",text="PostCode")
        self.Cust_Details_table.heading("mobile",text="Mobile")
        self.Cust_Details_table.heading("email",text="Email")
        self.Cust_Details_table.heading("nationality",text="Nationality")
        self.Cust_Details_table.heading("idproof",text="Id Proof")
        self.Cust_Details_table.heading("idnumber",text="Id Number")
        self.Cust_Details_table.heading("address",text="Address")

        self.Cust_Details_table["show"]="headings"
        self.Cust_Details_table.column("ref",width=100)
        self.Cust_Details_table.column("name",width=100)
        self.Cust_Details_table.column("mothername",width=100)
        self.Cust_Details_table.column("gender",width=100)
        self.Cust_Details_table.column("post",width=100)
        self.Cust_Details_table.column("mobile",width=100)
        self.Cust_Details_table.column("email",width=100)
        self.Cust_Details_table.column("nationality",width=100)
        self.Cust_Details_table.column("idproof",width=100)
        self.Cust_Details_table.column("idnumber",width=100)
        self.Cust_Details_table.column("address",width=100)
       

        self.Cust_Details_table.pack(fill=BOTH,expand=1)
        self.Cust_Details_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()
        
  def add_data(self):
          if self.var_mobile.get()=="" or self.var_mother.get()=="":
               messagebox.showerror("Error","All fields are required",parent=self.root)
          else:
           try:
                        conn=mysql.connector.connect(host="localhost",username="root",password="Gunjan@169",database="hotel")
                        my_cursor=conn.cursor()
                        my_cursor.execute("insert into customer values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(
                                                                                                self.var_ref.get(),
                                                                                                self.var_cust_name.get(),
                                                                                                self.var_mother.get(),
                                                                                                self.var_gender.get(),
                                                                                                self.var_post.get(),
                                                                                                self.var_mobile.get(),
                                                                                                self.var_email.get(),
                                                                                                self.var_national.get(),
                                                                                                self.var_id_proof.get(),
                                                                                                self.var_id_number.get(),
                                                                                                self.var_address.get()
                                                                                                ))
                        conn.commit()
                        self.fetch_data()
                        conn.close()
                        messagebox.showinfo("Sucess","Coustomer has been added",parent=self.root)
           except Exception as es:
                messagebox.showwarning("Warning",f"Some thing went wrong:{str(es)}",parent=self.root)

  def fetch_data(self):
               conn=mysql.connector.connect(host="localhost",username="root",password="Gunjan@169",database="hotel")
               my_cursor=conn.cursor()
               my_cursor.execute("Select * from customer")
               rows=my_cursor.fetchall()
               if len(rows)!=0:
                    self.Cust_Details_table.delete(*self.Cust_Details_table.get_children())
                    for i in rows:
                         self.Cust_Details_table.insert("",END,values=i)
                    conn.commit()
                    conn.close() 

  def get_cursor(self,event=""):
            cursor_row=self.Cust_Details_table.focus()
            content=self.Cust_Details_table.item(cursor_row)
            row=content["values"]

            self.var_ref.set(row[0])
            self.var_cust_name.set(row[1])
            self.var_mother.set(row[2])
            self.var_gender.set(row[3])
            self.var_post.set(row[4])
            self.var_mobile.set(row[5])
            self.var_email.set(row[6])
            self.var_national.set(row[7])
            self.var_id_proof.set(row[8])
            self.var_id_number.set(row[9])
            self.var_address.set(row[10])

  def update(self):
        if self.var_mobile.get()=="":
              messagebox.showerror("Error","Please enter mobile number",parent=self.root)
        else:
              conn=mysql.connector.connect(host="localhost",username="root",password="Gunjan@169",database="hotel")
              my_cursor=conn.cursor(buffered=True)
              my_cursor.execute("select * from customer")
            #   results = my_cursor.fetchall()
              my_cursor.execute("Update customer " \
              "                    set Name=%s," \
              "                        `Mother Name`=%s," \
              "                        Gender=%s," \
              "                        Postcode=%s," \
              "                     Mobile=%s," \
                                    "Email=%s," \
                                    "Nationality=%s," \
                                    "`Id Proof`=%s," \
                                    "`Id Number`=%s," \
                                    "Address=%s " \
                                    "where Ref=%s",(
                                                            self.var_cust_name.get(),
                                                            self.var_mother.get(),
                                                            self.var_gender.get(),
                                                            self.var_post.get(),
                                                            self.var_mobile.get(),
                                                            self.var_email.get(),
                                                            self.var_national.get(),
                                                            self.var_id_proof.get(),
                                                            self.var_id_number.get(),
                                                            self.var_address.get(),
                                                            self.var_ref.get()
                                                                  )) 
        conn.commit()
        self.fetch_data()
        conn.close()
        messagebox.showinfo("Update","Couster detail has been updated sucessfully",parent=self.root)                               
                     
  def delete(self):
        delete=messagebox.askyesno("Hotel management system","Do you want delete this coustmer",parent=self.root)
        if delete>0:
              conn=mysql.connector.connect(host="localhost",username="root",password="Gunjan@169",database="hotel")
              my_cursor=conn.cursor()
              query="delete from customer where Ref=%s"
              value=(self.var_ref.get(),)
              my_cursor.execute(query,value)
        else:
              if not delete:
                    return
        conn.commit()
        self.fetch_data()
        conn.close()
        

  def reset(self):
       # self.var_ref.set("")
        self.var_cust_name.set("")
        self.var_mother.set("")
        #self.var_gender.set("")
        self.var_post.set("")
        self.var_mobile.set("")
        self.var_email.set("")
        #self.var_national.set("")
        #self.var_id_proof.set("")
        self.var_id_number.set("")
        self.var_address.set("")

        x=random.randint(1000,9999)
        self.var_ref.set(str(x))

  def search(self):
              conn=mysql.connector.connect(host="localhost",username="root",password="Gunjan@169",database="hotel")
              my_cursor=conn.cursor()

              my_cursor.execute("Select * from customer where "+str(self.search_var.get())+" LIKE "+str(self.txtsearch.get()))
              rows = my_cursor.fetchall()
              if rows:
                     self.Cust_Details_table.delete(*self.Cust_Details_table.get_children())
                     for i in rows:
                            self.Cust_Details_table.insert("",END,values=i)
              conn.commit()
              conn.close()

if __name__=="__main__":
    root=Tk()
    obj=Cust_Win(root)
    root.mainloop()