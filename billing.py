from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from PIL import Image,ImageTk 
import csv

class BillWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("HOTEL MANAGEMENT SYSTEM")
        self.root.geometry("1550x800+0+0")

        self.root.config(bg="white")

        title = Label(self.root, text="CUSTOMER BILLING", font=("times new roman", 20, "bold"), bg="black", fg="yellow", bd=3, relief=RIDGE)
        title.pack(side=TOP, fill=X)

        # ========== Variables ==========
        self.var_contact = StringVar()
        self.var_room = StringVar()
        self.var_meal = StringVar()
        self.var_days = StringVar()
        self.var_room_cost = StringVar()
        self.var_meal_cost = StringVar()
        self.var_tax = StringVar()
        self.var_total = StringVar()

        # ====== Frame for Form ======
        bill_frame = Frame(self.root, bd=3, relief=RIDGE, padx=10, bg="white")
        bill_frame.place(x=10, y=60, width=500, height=485)

        # Customer Contact
        lbl_contact = Label(bill_frame, text="Customer Contact:", font=("arial", 12, "bold"), bg="white")
        lbl_contact.grid(row=0, column=0, sticky=W)
        entry_contact = Entry(bill_frame, textvariable=self.var_contact, font=("arial", 12), width=22)
        entry_contact.grid(row=0, column=1)

        # Room No.
        lbl_room = Label(bill_frame, text="Room No:", font=("arial", 12, "bold"), bg="white")
        lbl_room.grid(row=1, column=0, sticky=W)
        entry_room = Entry(bill_frame, textvariable=self.var_room, font=("arial", 12), width=22)
        entry_room.grid(row=1, column=1)

        # Meal Type
        lbl_meal = Label(bill_frame, text="Meal Type:", font=("arial", 12, "bold"), bg="white")
        lbl_meal.grid(row=2, column=0, sticky=W)
        combo_meal = ttk.Combobox(bill_frame, textvariable=self.var_meal, font=("arial", 12), width=20, state="readonly")
        combo_meal['values'] = ("Breakfast", "Lunch", "Dinner")
        combo_meal.current(0)
        combo_meal.grid(row=2, column=1)

        # No. of Days
        lbl_days = Label(bill_frame, text="No. of Days:", font=("arial", 12, "bold"), bg="white")
        lbl_days.grid(row=3, column=0, sticky=W)
        entry_days = Entry(bill_frame, textvariable=self.var_days, font=("arial", 12), width=22)
        entry_days.grid(row=3, column=1)

        # Room Cost
        lbl_rcost = Label(bill_frame, text="Room Cost (per day):", font=("arial", 12, "bold"), bg="white")
        lbl_rcost.grid(row=4, column=0, sticky=W)
        entry_rcost = Entry(bill_frame, textvariable=self.var_room_cost, font=("arial", 12), width=22)
        entry_rcost.grid(row=4, column=1)

        # Meal Cost
        lbl_meal_cost = Label(bill_frame, text="Meal Cost (per day):", font=("arial", 12, "bold"), bg="white")
        lbl_meal_cost.grid(row=5, column=0, sticky=W)
        entry_meal_cost = Entry(bill_frame, textvariable=self.var_meal_cost, font=("arial", 12), width=22)
        entry_meal_cost.grid(row=5, column=1)

        # Tax
        lbl_tax = Label(bill_frame, text="Paid Tax :", font=("arial", 12, "bold"), bg="white")
        lbl_tax.grid(row=6, column=0, sticky=W)
        entry_tax = Entry(bill_frame, textvariable=self.var_tax, font=("arial", 12), width=22, state='readonly')
        entry_tax.grid(row=6, column=1)

        # Total
        lbl_total = Label(bill_frame, text="Total Bill:", font=("arial", 12, "bold"), bg="white")
        lbl_total.grid(row=7, column=0, sticky=W)
        entry_total = Entry(bill_frame, textvariable=self.var_total, font=("arial", 12), width=22, state='readonly')
        entry_total.grid(row=7, column=1)

        # Buttons
        btn_frame = Frame(bill_frame, bg="white")
        btn_frame.place(x=0, y=320, width=480)

        btn_calc = Button(btn_frame, text="CALCULATE", command=self.calculate_total, font=("arial", 12, "bold"), bg="black", fg="yellow", width=12)
        btn_calc.grid(row=0, column=0, padx=5)

        btn_reset = Button(btn_frame, text="RESET", command=self.reset_data, font=("arial", 12, "bold"), bg="black", fg="yellow", width=12)
        btn_reset.grid(row=0, column=1, padx=5)

        btn_print = Button(btn_frame, text="PRINT", command=self.print_bill, font=("arial", 12, "bold"), bg="black", fg="yellow", width=12)
        btn_print.grid(row=1, column=1, pady=10)


        btn_exit = Button(btn_frame, text="EXIT", command=self.root.destroy, font=("arial", 12, "bold"), bg="black", fg="yellow", width=12)
        btn_exit.grid(row=0, column=2, padx=5)

         ################### Bill Frame ###################
        tableframe=LabelFrame(self.root,bd=2,text="BILLING ",relief=RIDGE,font=("arial",12,"bold"),padx=2)
        tableframe.place(x=435,y=50,width=860,height=490)

        img3=Image.open(r"C:\Users\win 10\Desktop\Hotel management\Image\bill.jpg")
        img3=img3.resize((860,490))
        self.photoimg3=ImageTk.PhotoImage(img3)

        lblimg=Label(tableframe,image=self.photoimg3,bd=0,relief=RIDGE)
        lblimg.place(x=0,y=0)



    # ====== Function to calculate total ======
    def calculate_total(self):
        
            days = int(self.var_days.get())
            room_cost = float(self.var_room_cost.get())
            meal_cost = float(self.var_meal_cost.get())

            subtotal = (room_cost + meal_cost) * days
            tax = subtotal * 0.09
            total = subtotal + tax

            self.var_tax.set(f"{tax:.2f}")
            self.var_total.set(f"{total:.2f}")

            self.save_bill_to_file(self)


            # ====== Reset Function ======
    def reset_data(self):
        self.var_contact.set("")
        self.var_room.set("")
        self.var_meal.set("")
        self.var_days.set("")
        self.var_room_cost.set("")
        self.var_meal_cost.set("")
        self.var_tax.set("")
        self.var_total.set("")


    def print_bill(self):
        if self.var_contact.get() == "" or self.var_total.get() == "":
            messagebox.showerror("Error", "Please fill the form and calculate the bill before printing")
            return

        print_win = Toplevel(self.root)
        print_win.title("Bill Print Preview")
        print_win.geometry("500x500")
        print_win.config(bg="white")

        title = Label(print_win, text="P.K.G HOTEL BILL RECEIPT", font=("times new roman", 16, "bold"), bg="black", fg="yellow", pady=10)
        title.pack(fill=X)

        bill_text = Text(print_win, font=("courier", 12), bg="white")
        bill_text.pack(fill=BOTH, expand=1, padx=10, pady=10)

        bill_data = f"""
        -------------------------------
              CUSTOMER BILL DETAILS
        -------------------------------

        Customer Contact : {self.var_contact.get()}
        Room Number      : {self.var_room.get()}
        Meal Type        : {self.var_meal.get()}
        Number of Days   : {self.var_days.get()}

        Room Cost (per day): ₹ {self.var_room_cost.get()}
        Meal Cost (per day): ₹ {self.var_meal_cost.get()}

        -------------------------------
        Paid Tax    : ₹ {self.var_tax.get()}
        Total Bill       : ₹ {self.var_total.get()}
        -------------------------------
        Thank You for staying with us!
        -------------------------------
        """

        bill_text.insert(END, bill_data)
        bill_text.config(state=DISABLED)



if __name__ == "__main__":
    root = Tk()
    obj = BillWindow(root)
    root.mainloop()
