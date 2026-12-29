
# Author: Darya Kordeh
# یک برنامه ساده برای محاسبه معدل کل بر اساس نمره (از ۲۰) و تعداد واحد هر درس


def get_number(message, min_value, max_value):
    """از کاربر یک عدد می‌گیرد و چک می‌کند در بازه مجاز باشد."""
    while True:
        try:
            value = float(input(message))
            if min_value <= value <= max_value:
                return value
            print(f"Please enter a number between {min_value} and {max_value}.")
        except ValueError:
            # اگر کاربر حرف یا چیز نامعتبر وارد کرد
            print("Invalid input. Please enter a number.")


def calculate_gpa(courses):
    """معدل وزنی = مجموع (نمره × واحد) تقسیم بر مجموع واحدها"""
    total_points = 0
    total_units = 0

    for course in courses:
        total_points += course["grade"] * course["units"]
        total_units += course["units"]

    if total_units == 0:
        return 0
    return total_points / total_units


def get_level(gpa):
    """یک پیام ساده بر اساس معدل برمی‌گرداند."""
    if gpa >= 17:
        return "Excellent"
    elif gpa >= 14:
        return "Good"
    elif gpa >= 12:
        return "Fair"
    else:
        return "Needs improvement"


def print_report(courses, gpa):
    """جدول درس‌ها و معدل نهایی را چاپ می‌کند."""
    print("\n" + "=" * 40)
    print(f"{'Course':<20}{'Units':<8}{'Grade':<8}")
    print("-" * 40)
    for course in courses:
        print(f"{course['name']:<20}{course['units']:<8.0f}{course['grade']:<8.2f}")
    print("=" * 40)
    print(f"Total units: {sum(c['units'] for c in courses):.0f}")
    print(f"Your GPA: {gpa:.2f} / 20  ({get_level(gpa)})")


def main():
    print("Welcome to the GPA Calculator!")
    courses = []

    while True:
        name = input("\nCourse name (press Enter to finish): ").strip()
        if name == "":
            break
        units = get_number("Units (1-6): ", 1, 6)
        grade = get_number("Grade (0-20): ", 0, 20)
        courses.append({"name": name, "units": units, "grade": grade})

    if len(courses) == 0:
        print("No courses entered.")
        return

    gpa = calculate_gpa(courses)
    print_report(courses, gpa)


# برنامه از اینجا شروع می‌شود
if __name__ == "__main__":
    main()
