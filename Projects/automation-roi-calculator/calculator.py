
def mycalc():
    # Validation and input

    while True:
        try:
            numemp = int(input("Enter number of employees: "))
            if numemp > 0:
                print("Valid number of employees")
                break
            else:
                print("Invalid number. Must be greater than 0.")
        except ValueError:
            print("Please enter a valid whole number.")

    while True:
        try:
            empmin = int(input("Enter minimum minutes: "))
            if empmin > 0:
                print("Valid minimum minutes")
                break
            else:
                print("Invalid number. Must be greater than 0.")
        except ValueError:
            print("Please enter a valid whole number.")

    while True:
        try:
            workdays = int(input("Enter number of workdays: "))
            if 1 <= workdays <= 31:
                print("Valid number of workdays")
                break
            else:
                print("Invalid number. Enter between 1 and 31.")
        except ValueError:
            print("Please enter a valid whole number.")

    while True:
        try:
            taskpercent = float(input("Enter task percentage: "))
            if 0 <= taskpercent <= 100:
                print("Valid task percentage")
                break
            else:
                print("Invalid percentage. Enter between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")

    return numemp, empmin, workdays, taskpercent

# Calculations
def calculate_roi(numemp, empmin, workdays, taskpercent):

    # NEW VALIDATION 1: Employees
    if numemp <= 0:
        raise ValueError("Employees must be greater than zero")

    # NEW VALIDATION 2: Minutes
    if empmin <= 0:
        raise ValueError("Minutes must be greater than zero")

    # NEW VALIDATION 3: Working days
    if not 1 <= workdays <= 31:
        raise ValueError("Working days must be between 1 and 31")

    # NEW VALIDATION 4: Automation percentage
    if not 0 <= taskpercent <= 100:
        raise ValueError("Automation percentage must be between 0 and 100")

    # Calculations
    total_min = numemp * empmin * workdays
    total_hours = total_min / 60

    hours_saved = total_hours * (taskpercent / 100)
    working_hours_remaining = total_hours - hours_saved

    # Avoid division by zero
    if total_hours > 0:
        percent_saved = (hours_saved / total_hours) * 100
    else:
        percent_saved = 0

    return (
        total_min,
        total_hours,
        hours_saved,
        working_hours_remaining,
        percent_saved
    )

# Main program
if __name__ == "__main__":
    employees, minutes, days, percentage = mycalc()

    results = calculate_roi(employees, minutes, days, percentage)

    total_min, total_hours, hours_saved, remaining_hours, percent_saved = results

    print("\n----- AUTOMATION ROI REPORT -----")
    print(f"Total monthly minutes: {total_min}")
    print(f"Total monthly hours: {total_hours:.2f}")
    print(f"Monthly hours saved: {hours_saved:.2f}")
    print(f"Human hours remaining: {remaining_hours:.2f}")
    print(f"Percentage of hours saved: {percent_saved:.2f}%")