import flet as ft
from datetime import datetime, timedelta
import json


async def main(page: ft.Page):
    page.title = "Мой Цикл"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20
    page.scroll = "adaptive"

    prefs = ft.SharedPreferences()

    saved_data = await prefs.get("cycles")
    cycles = json.loads(saved_data) if saved_data else []

    status_text = ft.Text(size=18, weight=ft.FontWeight.BOLD)
    history_column = ft.Column(spacing=10)

    async def save_cycles():
        await prefs.set("cycles", json.dumps(cycles))
        update_ui()

    def calculate_next():
        if not cycles:
            return "Добавьте дату начала первого цикла"
        dates = sorted([datetime.strptime(d, "%Y-%m-%d") for d in cycles])

        if len(dates) > 1:
            diffs = [(dates[i] - dates[i - 1]).days for i in range(1, len(dates))]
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

    async def delete_cycle(date_str):
        cycles.remove(date_str)
        await save_cycles()

    def update_ui():
        status_text.value = calculate_next()
        history_column.controls.clear()
        for d in sorted(cycles, reverse=True):
            formatted = datetime.strptime(d, "%Y-%m-%d").strftime("%d.%m.%Y")

            async def on_delete(e, dt=d):
                await delete_cycle(dt)

            history_column.controls.append(
                ft.Row(
                    [
                        ft.Text(f"Начало цикла: {formatted}", size=16),
                        ft.IconButton(
                            ft.Icons.DELETE_OUTLINE,
                            icon_color=ft.Colors.RED_400,
                            on_click=on_delete,
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                )
            )
        page.update()

    async def on_date_picked(e):
        if e.control.value:
            date_str = e.control.value.strftime("%Y-%m-%d")
            if date_str not in cycles:
                cycles.append(date_str)
                await save_cycles()

    date_picker = ft.DatePicker(on_change=on_date_picked)
    page.overlay.append(date_picker)

    async def open_picker(e):
        await page.show_dialog(date_picker) if hasattr(page, "show_dialog") else page.open(date_picker)

    add_btn = ft.ElevatedButton(
        "Отметить начало цикла",
        icon=ft.Icons.CALENDAR_MONTH,
        on_click=open_picker,
        style=ft.ButtonStyle(bgcolor=ft.Colors.PINK_400, color=ft.Colors.WHITE),
    )

    page.add(
        ft.Text("Женский календарь", size=26, weight=ft.FontWeight.BOLD, color=ft.Colors.PINK_600),
        ft.Container(
            content=status_text,
            padding=15,
            bgcolor=ft.Colors.PINK_50,
            border_radius=12,
        ),
        add_btn,
        ft.Divider(),
        ft.Text("История:", size=18, weight=ft.FontWeight.W_600),
        history_column,
    )
    update_ui()


ft.run(main)
