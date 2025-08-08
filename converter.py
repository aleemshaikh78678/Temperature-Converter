import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from tkcalendar import DateEntry
import calendar

def calculate_age():
    try:
        dob = dob_entry.get_date()
        today = datetime.today()

        # Calculate age in years, months, and days
        age_years = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        age_months = age_years * 12 + today.month - dob.month
        age_days = (today - dob).days

        # Calculate next birthday
        next_birthday = datetime(today.year, dob.month, dob.day)
        if next_birthday < today:
            next_birthday = datetime(today.year + 1, dob.month, dob.day)
        weekday = calendar.day_name[next_birthday.weekday()]

        # Update result labels
        result_age.config(text=f"AGE : {age_years} Years")
        result_months.config(text=f"MONTHS : {age_months} Months")
        result_days.config(text=f"DAYS : {age_days}")
        result_birthday.config(text=f"Next Birthday On: {weekday}")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {str(e)}")

# Main window setup
def setup_main_window():
    root = tk.Tk()
    root.title("Age Calculator")
    root.geometry("400x350")
    root.resizable(False, False)

    # Heading
    tk.Label(root, text="AGE CALCULATOR", font=("Arial", 16, 'bold')).pack(pady=10)

    # Date of Birth Selector
    tk.Label(root, text="Select your Date of Birth:", font=("Arial", 10)).pack()
    dob_entry = DateEntry(root, width=20, font=("Arial", 12), year=2005, 
                          background='lightblue', foreground='black', 
                          borderwidth=2, date_pattern='dd/mm/yyyy')
    dob_entry.pack(pady=5)

    # Button
    tk.Button(root, text="CALCULATE AGE", command=calculate_age, 
              bg="lightblue", font=("Arial", 12)).pack(pady=10)

    # Output Labels
    global result_age, result_months, result_days, result_birthday
    result_age = tk.Label(root, text="", font=("Arial", 12))
    result_age.pack()

    result_months = tk.Label(root, text="", font=("Arial", 12))
    result_months.pack()

    result_days = tk.Label(root, text="", font=("Arial", 12))
    result_days.pack()

    result_birthday = tk.Label(root, text="", font=("Arial", 12, 'italic'))
    result_birthday.pack(pady=10)

    return root

if __name__ == "__main__":
    root = setup_main_window()
    root.mainloop()
