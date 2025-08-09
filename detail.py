from tkinter import*
from PIL import Image,ImageTk 
from tkinter import ttk
from time import strftime
from datetime import datetime
from tkinter import messagebox
import mysql.connector
import random

class details:
  def __init__(self,root):
        self.root=root
        self.root.title("HOTEL MANAGEMENT SYSTEM")
        self.root.geometry("1550x800+0+0")

 ######################title######################
        lbl_title=Label(self.root,text="ROOM ADDING DEPARTMENT",font=("arial",18,"bold"),bg="black",fg="yellow",bd=4,relief=RIDGE)
        lbl_title.place(x=0,y=0,width=1295,height=50)

    ############logo############
        img2=Image.open(r"C:\Users\win 10\Desktop\Hotel management\Image\logo1.jpg")
        img2=img2.resize((100,40))
        self.photoimg2=ImageTk.PhotoImage(img2)

        lblimg=Label(self.root,image=self.photoimg2,bd=0,relief=RIDGE)
        lblimg.place(x=5,y=2,width=100,height=40)

      
        ##############Label frame##############
        labelframeleft=LabelFrame(self.root,bd=2,relief=RIDGE,text="NEW ROOM ADD",font=("arial",12,"bold"),padx=2)
        labelframeleft.place(x=5,y=50,width=540,height=350)

         ########### Labels and Entry###############
       #Floor
        lbl_floor=Label(labelframeleft,text="Floor:",font=("arial",12,"bold"),padx=2,pady=6)
        lbl_floor.grid(row=0,column=0,sticky=W)

        self.var_floor=StringVar()
        entry_floor=ttk.Entry(labelframeleft,width=20,textvariable=self.var_floor,font=("arial",13,"bold"))
        entry_floor.grid(row=0,column=1,sticky=W)

        # RoomNo
        room_no=Label(labelframeleft,text="Room No:",font=("arial",12,"bold"),padx=2,pady=6)
        room_no.grid(row=2,column=0,sticky=W)

        self.var_room_no=StringVar()
        txtroom_no=ttk.Entry(labelframeleft,width=29,textvariable=self.var_room_no,font=("arial",13,"bold"))
        txtroom_no.grid(row=2,column=1)

        #Room Type
        room_type=Label(labelframeleft,text="Room Type:",font=("arial",12,"bold"),padx=2,pady=6)
        room_type.grid(row=3,column=0,sticky=W)

        self.var_room_type=StringVar()
        txtroom_type=ttk.Entry(labelframeleft,width=29,textvariable=self.var_room_type,font=("arial",13,"bold"))
        txtroom_type.grid(row=3,column=1)

        ###############Btns###########################
        btn_frame=Frame(labelframeleft,bd=2,relief=RIDGE)
        btn_frame.place(x=0,y=200,width=300,height=40)

        btnAdd=Button(btn_frame,text="ADD",command=self.add_data,font=("arial",11,"bold"),bg="black",fg="yellow",width=10)
        btnAdd.grid(row=0,column=0,padx=1)


        btnrest=Button(btn_frame,text="RESET",command=self.reset,font=("arial",11,"bold"),bg="black",fg="yellow",width=10)
        btnrest.grid(row=0,column=2,padx=1)

        
        btn_exit = Button(btn_frame, text="EXIT", command=self.root.destroy, font=("arial", 12, "bold"), bg="black", fg="yellow", width=12)
        btn_exit.grid(row=0, column=4, padx=1)


      ###################Table Frame and Search###################
        tableframe=LabelFrame(self.root,bd=2,relief=RIDGE,text="SHOW ROOM DETAILS",font=("arial",12,"bold"),padx=2)
        tableframe.place(x=600,y=55,width=600,height=350)

        scroll_x=Scrollbar(tableframe,orient=HORIZONTAL)
        scroll_y=Scrollbar(tableframe,orient=VERTICAL)

        self.room_table=ttk.Treeview(tableframe,column=("floor","roomno","roomType")
                                     ,xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        scroll_x.config(command=self.room_table.xview)
        scroll_y.config(command=self.room_table.yview)

        self.room_table.heading("floor",text="Floor")
        self.room_table.heading("roomno",text="RoomNo")
        self.room_table.heading("roomType",text="RoomType")
       
        self.room_table["show"]="headings"
        self.room_table.column("floor",width=100)
        self.room_table.column("roomno",width=100)
        self.room_table.column("roomType",width=100)
        self.room_table.pack(fill=BOTH,expand=1)
        self.room_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()


  def add_data(self):
          if self.var_floor.get()=="" or self.var_room_type.get()=="":
               messagebox.showerror("Error","All fields are required",parent=self.root)
          else:
           try:
                        conn=mysql.connector.connect(host="localhost",username="root",password="Gunjan@169",database="hotel")
                        my_cursor=conn.cursor()
                        my_cursor.execute("insert into detail values(%s,%s,%s)",(
                                                                                                self.var_floor.get(),
                                                                                                self.var_room_no.get(),
                                                                                                self.var_room_type.get()
                                                                                                ))
                        conn.commit()
                        self.fetch_data()
                        conn.close()
                        messagebox.showinfo("Sucess","New Room Added Sucessfull.",parent=self.root)
           except Exception as es:
                messagebox.showwarning("Warning",f"Some thing went wrong:{str(es)}",parent=self.root)

     

  def fetch_data(self):
               conn=mysql.connector.connect(host="localhost",username="root",password="Gunjan@169",database="hotel")
               my_cursor=conn.cursor()
               my_cursor.execute("Select * from detail")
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

            self.var_floor.set(row[0])
            self.var_room_no.set(row[1])
            self.var_room_type.set(row[2])

 
  def reset(self):
            self.var_floor.set("")
            self.var_room_no.set("")
            self.var_room_type.set("")
             

           






























































if __name__=="__main__":
    root=Tk()
    obj=details(root)
    root.mainloop()