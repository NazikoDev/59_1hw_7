import flet as ft
from db.main_db import add_task, get_tasks, init_db

MAX_LEN = 100

def main(page: ft.Page):
    page.title = "Список задач"
    filter_type = "all"

    init_db()

    warning = ft.Text(color="pink")
    tasks_column = ft.Column()

    def load_tasks():
        tasks_column.controls.clear()
        for task_id, task, completed in get_tasks(filter_type):
            tasks_column.controls.append(ft.Text(task))
        page.update()

    load_tasks()

    task_input = ft.TextField(label="Введите задачу", width=400)

    def on_text_change(e):
        if len(task_input.value) > MAX_LEN:   #type: ignore
            warning.value = f"Максимум {MAX_LEN} символов!"
            task_input.value = task_input.value[:MAX_LEN]    #type: ignore 
        else:
            warning.value = ""
        page.update()

    task_input.on_change = on_text_change

    def add_click(e):
        text = task_input.value.strip()   #type: ignore
        if not text:
            warning.value = "Поле пустое!"
            page.update()
            return

        add_task(text)
        task_input.value = ""
        warning.value = ""
        load_tasks()

    page.add(
        task_input,
        warning,
        ft.ElevatedButton("Добавить", on_click=add_click),
        tasks_column
    )

ft.app(target=main)
