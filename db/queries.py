import sqlite3
import flet as ft

def main(page: ft.Page):
    conn = sqlite3.connect("shop.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS items (
        id INTEGER PRIMARY KEY,
        name TEXT
    )
    """)

    input_field = ft.TextField()

    def add_click(e):
        cursor.execute("INSERT INTO items (name) VALUES (?)", (input_field.value,))
        conn.commit()

    btn = ft.ElevatedButton("ADD", on_click=add_click)

    page.add(input_field, btn)

ft.app(target=main)