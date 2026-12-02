from datetime import datetime

import requests

from application.salary import calculate_salary
from application.db.people import get_employees

def get_usd_rate():
    try:
        response = requests.get("https://www.cbr-xml-daily.ru/daily_json.js", timeout=5)
        data = response.json()
        rate = data["Valute"]["USD"]["Value"]
        print(f" Актуальный курс USD: {rate:.2f} руб.")
    except Exception as e:
        print(f" Не удалось получить курс валюты: {e}")

def main():
    current_date = datetime.now().strftime("%d.%m.%Y %H:%M:%S")

    print(" Программа «Бухгалтерия»")
    print(f" Текущая дата и время: {current_date}")

    print()
    get_employees()

    print()
    calculate_salary()

    print()
    get_usd_rate()
    
    print(" Программа завершена.")

if __name__ == '__main__':
    main()