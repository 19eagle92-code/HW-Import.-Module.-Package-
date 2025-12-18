from application.salary import calculate_salary
from application.db.people import get_employees
from datetime import datetime

a = datetime.now()

if __name__ == "__main__":
    print("Начинаем проверку импортов")
    print(f"Сегодня: {a: %d.%m.%Y}")

    calculate_salary()
    get_employees()
