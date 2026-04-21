import flet as ft
from db.queries import *

def main(page: ft.Page):
    page.title = "Список покупок"

    create_table()

    input_field = ft.TextField(expand=True)

    items_column = ft.Column()

    def load_items():
        items_column.controls.clear()

        items = get_items()

        for item in items:
            item_id = item[0]
            name = item[1]
            is_done = item[2]

            checkbox = ft.Checkbox(
                label=name,
                value=bool(is_done),
                on_change=lambda e, id=item_id: change_status(e, id)
            )

            delete_btn = ft.IconButton(
                icon=ft.icons.DELETE,
                on_click=lambda e, id=item_id: remove_item(id)
            )

            items_column.controls.append(
                ft.Row([checkbox, delete_btn])
            )

        page.update()

    def add_click(e):
        if input_field.value != "":
            add_item(input_field.value)
            input_field.value = ""
            load_items()

    def remove_item(item_id):
        delete_item(item_id)
        load_items()

    def change_status(e, item_id):
        toggle_item(item_id, int(e.control.value))

    add_btn = ft.ElevatedButton("ADD", on_click=add_click)

    page.add(
        ft.Text("Список покупок", size=30),
        ft.Row([input_field, add_btn]),
        items_column
    )

    load_items()

ft.app(target=main)