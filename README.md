# HOTEL-MANAGEMENT-PROJECT
📁 Project File-wise Explanation:
✅ 1. Hotel.py – Main File
"This is the main driver file. It opens the main dashboard window after login. From here, the user can access different modules like Customer, Room Booking, Room Details, Billing, and Logout. It acts as a controller to call other pages."

✅ 2. Login.py
"This file handles the login functionality. It checks the entered credentials from the database, and if matched, it opens the main hotel system window. Security validations are also added to prevent blank entries."

✅ 3. Register.py
"This page is for new user registration. Users enter their full name, email, contact, and password. It saves the data securely into the MySQL database, which is later used for login."

✅ 4. Customer.py
"This module allows the front-desk staff to enter customer details such as name, gender, nationality, address, ID proof, and phone number. All this data gets stored and can be fetched for billing and tracking purposes."

✅ 5. Rooms.py (Room Booking)
"This module allows room booking for customers. The staff can assign room numbers, check-in and check-out dates, and room types. It helps to keep track of available and booked rooms."

✅ 6. Details.py (Room Details)
"This module maintains static room information like room type, bed type, price per night, and room number. It helps the user view all available rooms and their types."

✅ 7. Billing.py
"This section calculates the customer’s total bill. It takes room charges, food charges, and any other services into account and then generates a proper formatted bill. It can also display the bill in a popup window for printing or saving."

✅ 8. Logout.py
"This file is used to safely exit the system or return to the login page. It ensures session security and prevents unauthorized access."

✅ 9. images/ folder
"I’ve also added attractive background images in the GUI by placing them inside an 'images' folder. This makes the interface more professional and user-friendly."

🌟 Key Features:
Multi-module GUI system

Room booking with calendar dates

Customer management with validations

Billing system for food + room

Login and registration system

MySQL integration for data storage

Clean file structure and reusable code

📌 Real-life Use Case:
"This system can be used in small to mid-size hotels for daily operations and record keeping. It reduces manual errors and improves efficiency."

🧠 Learning Experience:
"While building this project, I improved my Python and Tkinter skills, understood GUI design principles, and also learned how to work with databases like MySQL. I also practiced modular programming by separating code in multiple files, which helps in large-scale projects."

🔚 Conclusion:
"To conclude, this Hotel Management System project is a complete and functional application that demonstrates the practical use of Python in real-world software development. Thank you!"


