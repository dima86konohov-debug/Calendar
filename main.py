import flet as ft
from datetime import datetime, timedelta
import json

def main(page: ft.Page):
    page.title = "Мой Цикл"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20
    page.scroll = "adaptive"

    # Загружаем историю циклов из локальной памяти устройства
    saved_data = page.client_storage.get("cycles")
    cycles = json.loads(saved_data) if saved_data else []

    status_text = ft.Text(size=18, weight=ft.FontWeight.BOLD)
    history_column = ft.Column(spacing=10)

    def save_cycles():
        page.client_storage.set("cycles", json.dumps(cycles))
        update_ui()

    def calculate_next():
        if not cycles:
            return "Добавьте дату начала первого цикла"
        # Сортируем даты от старых к новым
        dates = sorted([datetime.strptime(d, "%Y-%m-%d") for d in cycles])
        
        # Считаем среднюю длину цикла (по умолчанию 28 дней)
        if len(dates) > 1:
            diffs = [(dates[i] - dates[i-1]).days for i in range(1, len(dates))]
            # Отфильтровываем явные аномалии (меньше 15 или больше 60 дней)
            valid_diffs = [d for d in diffs if 15 <= d <= 60]
            avg_cycle = round(sum(valid_diffs) / len(valid_diffs)) if valid_diffs else 28
        else:
            avg_cycle = 28

        last_date = dates[-1]
        next_date = last_date + timedelta(days=avg_cycle)
        ovulation_date = next_date - timedelta(days=14)
        days_left = (next_date.date() - datetime.now().date()).days

        return (
            f"Средний цикл: {avg_cycle} дн.\n"
            f"Следующие месячные: {next_date.strftime('%d.%m.%Y')} (через {days_left} дн.)\n"
            f"Примерная овуляция: {ovulation_date.strftime('%d.%m.%Y')}"
        )

    def delete_cycle(date_str):
        cycles.remove(date_str)
        save_cycles()

    def update_ui():
        status_text.value = calculate_next()
        history_column.controls.clear()
        for d in sorted(cycles, reverse=True):
            formatted = datetime.strptime(d, "%Y-%m-%d").strftime("%d.%m.%Y")
            history_column.controls.append(
                ft.Row(
                    [
                        ft.Text(f"Начало цикла: {formatted}", size=16),
                        ft.IconButton(
                            ft.Icons.DELETE_OUTLINE,
                            icon_color=ft.Colors.RED_400,
                            on_click=lambda e, dt=d: delete_cycle(dt)
                        )
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                )
            )
        page.update()

    def on_date_picked(e):
        if e.control.value:
            date_str = e.control.value.strftime("%Y-%m-%d")
            if date_str not in cycles:
                cycles.append(date_str)
                save_cycles()

    date_picker = ft.DatePicker(on_change=on_date_picked)
    page.overlay.append(date_picker)

    add_btn = ft.ElevatedButton(
        "Отметить начало цикла",
        icon=ft.Icons.CALENDAR_MONTH,
        on_click=lambda _: page.open(date_picker),
        style=ft.ButtonStyle(bgcolor=ft.Colors.PINK_400, color=ft.Colors.WHITE)
    )

    page.add(
        ft.Text("Женский календарь", size=26, weight=ft.FontWeight.BOLD, color=ft.Colors.PINK_600),
        ft.Container(
            content=status_text,
            padding=15,
            bgcolor=ft.Colors.PINK_50,
            border_radius=12
        ),
        add_btn,
        ft.Divider(),
        ft.Text("История:", size=18, weight=ft.FontWeight.W_600),
        history_column
    )
    update_ui()

ft.run(main)



