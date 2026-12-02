from datetime import datetime

from application.salary import calculate_salary
from application.db.people import get_employees


def main():
    current_date = datetime.now().strftime("%d.%m.%Y %H:%M:%S")

    print(" Программа «Бухгалтерия»")
    print(f" Текущая дата и время: {current_date}")

    print()
    get_employees()

    print()
    calculate_salary()

    
    print(" Программа завершена.")

if __name__ == '__main__':
    main()