from datetime import datetime

from application.salary import *
from application.db.people import *


def main():
    current_date = datetime.now().strftime("%d.%m.%Y %H:%M:%S")

    
    print(" dirty_main.py")
    print(f" Дата: {current_date}")
    
    print()

    
    get_employees()
    print()
    calculate_salary()

    print()
    
    print(" Готово.")


if __name__ == '__main__':
    main()