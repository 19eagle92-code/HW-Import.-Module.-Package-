from application.salary import calculate_salary
from application.db.people import get_employees
from datetime import datetime
from rich.progress import track
from rich import print
import time

a = datetime.now()

if __name__ == "__main__":
    print("[bold green]Начинаем проверку импортов[/bold green]")
    print(f"[bold cyan]Сегодня:[/bold cyan] {a: %d.%m.%Y}")

    print("\n[bold yellow]Инициализация системы...[/bold yellow]")

    # Прогресс-бар c имитацией загрузки через Rich

    for step in track(range(100), description="Загрузка модулей..."):
        time.sleep(0.01)

    print("\n[bold magenta]Расчет заработной платы:[/bold magenta]")
    for i in track(range(10), description="Прогресс расчета"):
        time.sleep(0.5)
    calculate_salary()

    print("\n[bold magenta]Получение данных сотрудников:[/bold magenta]")
    for i in track(range(100), description="Загрузка данных"):
        time.sleep(0.02)
    get_employees()

    print("\n[bold green]✓ Все операции завершены успешно![/bold green]")
