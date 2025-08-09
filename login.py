import tkinter as tk
from tkinter import messagebox
import csv
import os
import subprocess
from PIL import Image,ImageTk

# CSV file create if not exist
if not os.path.exists("user_data.csv"):
    with open("user_data.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Username", "Password", "Email"])

class LoginSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Login System")
        self.root.geometry("1550x800+0+0")
     
        frame = tk.Frame(self.root, bg="black")
        frame.place(x=600, y=200, width=350, height=350)

       

         # ===== Background Image =====
        self.bg_image = Image.open(r"D:\hotelmanagement\images\login_form1.png")
        self.bg_image = self.bg_image.resize((2000, 1000))
        self.bg_photo = ImageTk.PhotoImage(self.bg_image)

        self.bg_label = tk.Label(self.root, image=self.bg_photo)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.username_var = tk.StringVar()
        self.password_var = tk.StringVar()


   # ====== Center Frame ======
        self.login_frame = tk.Frame(self.root, bg="black", bd=5)
        self.login_frame.place(relx=0.5, rely=0.5, anchor="center")  # CENTERED

        tk.Label(self.login_frame, text="Login", font=("Arial", 22, "bold"), bg="black", fg="white").pack(pady=10)

        tk.Label(self.login_frame, text="Username", font=("Arial", 12), bg="black", fg="white").pack(pady=5)
        self.username_entry = tk.Entry(self.login_frame, textvariable=self.username_var, font=("Arial", 12))
        self.username_entry.pack(pady=5, ipadx=30)

        tk.Label(self.login_frame, text="Password", font=("Arial", 12), bg="black", fg="white").pack(pady=5)
        self.password_entry = tk.Entry(self.login_frame, show='*', textvariable=self.password_var, font=("Arial", 12))
        self.password_entry.pack(pady=5, ipadx=30)

        tk.Button(self.login_frame, text="Login", bg="red", fg="white", font=("Arial", 12), command=self.login).pack(pady=10)
        tk.Button(self.login_frame, text="Register Now", command=self.register_window, font=("Arial", 10)).pack()
        tk.Button(self.login_frame, text="Forgot Password", command=self.forgot_password, font=("Arial", 10)).pack(pady=10)


    def login(self):
        username = self.username_var.get()
        password = self.password_var.get()
        found = False

        with open("user_data.csv", "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row["Username"] == username and row["Password"] == password:
                    found = True
                    break

        if found:
            self.open_dashboard()
        else:
            messagebox.showerror("Error", "Invalid Username or Password")

    def open_dashboard(self):
            self.root.withdraw()  # Hide login window
            subprocess.Popen(["python", "hotel.py"])

    def register_window(self):
        reg_win = tk.Toplevel(self.root)
        reg_win.title("Register")
        reg_win.geometry("350x300")
        reg_win.configure(bg="black")

        username = tk.StringVar()
        password = tk.StringVar()
        email = tk.StringVar()


        tk.Label(reg_win, text="Register", font=("Arial", 18), bg="black", fg="white").pack(pady=10)

        tk.Label(reg_win, text="Username", bg="black", fg="white").pack()
        tk.Entry(reg_win, textvariable=username).pack()

        tk.Label(reg_win, text="Password", bg="black", fg="white").pack()
        tk.Entry(reg_win, textvariable=password, show='*').pack()

        tk.Label(reg_win, text="Email", bg="black", fg="white").pack()
        tk.Entry(reg_win, textvariable=email).pack()

        def save_user():
            if username.get() == "" or password.get() == "" or email.get() == "":
                messagebox.showerror("Error", "All fields are required")
                return

            with open("user_data.csv", "a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([username.get(), password.get(), email.get()])
            messagebox.showinfo("Success", "Registered Successfully")

        tk.Button(reg_win, text="Register", bg="red", fg="white", command=save_user).pack(pady=10)

    def forgot_password(self):
        forgot_win = tk.Toplevel(self.root)
        forgot_win.title("Forgot Password")
        forgot_win.geometry("350x200")
        forgot_win.configure(bg="black")

        email = tk.StringVar()

        tk.Label(forgot_win, text="Forgot Password", font=("Arial", 16), bg="black", fg="white").pack(pady=10)
        tk.Label(forgot_win, text="Enter your registered Email", bg="black", fg="white").pack()
        tk.Entry(forgot_win, textvariable=email).pack()

        def recover():
            with open("user_data.csv", "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    if row["Email"] == email.get():
                        messagebox.showinfo("Password Found", f"Your password is: {row['Password']}")
                        return
            messagebox.showerror("Error", "Email not found")

        tk.Button(forgot_win, text="Recover Password", bg="red", fg="white", command=recover).pack(pady=10)

           
# Run the App
if __name__ == "__main__":
    root = tk.Tk()
    app = LoginSystem(root)
    root.mainloop()
