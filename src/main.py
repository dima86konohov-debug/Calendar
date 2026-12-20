import calendar
import json
from datetime import datetime, timedelta
import flet as ft

STORAGE_RECORDS = "cycle_records_v2"
STORAGE_LANG = "cycle_lang_v1"
STORAGE_THEME = "cycle_theme_v1"
STORAGE_PIN = "cycle_pin_v1"
STORAGE_DISCREET = "cycle_discreet_v1"
STORAGE_REMIND_DAYS = "cycle_remind_days_v1"
STORAGE_SUPPLIES = "cycle_supplies_v1"

SYMPTOM_KEYS = ["cramps", "pms", "headache", "fatigue", "bloating", "mood"]
FLOW_KEYS = ["light", "medium", "heavy"]

DEFAULT_SUPPLIES = [
    {"id": "pads", "ru": "Прокладки / тампоны", "en": "Pads / tampons", "done": False},
    {"id": "liners", "ru": "Ежедневки", "en": "Panty liners", "done": False},
    {"id": "pain", "ru": "Обезболивающее", "en": "Pain relief", "done": False},
    {"id": "tea", "ru": "Тёплый чай / грелка", "en": "Herbal tea / heating pad", "done": False},
]

I18N = {
    "ru": {
        "app_name": "Луна",
        "discreet_name": "Заметки",
        "tagline": "Трекер цикла и самочувствия",
        "tab_today": "Сегодня",
        "tab_calendar": "Календарь",
        "tab_prep": "Закупки",
        "tab_settings": "Настройки",
        "next_period": "Следующий цикл",
        "avg_cycle": "Средний цикл",
        "avg_period": "Длительность",
        "days_short": "дн.",
        "in_days": "Через {d} дн.",
        "today_expected": "Ожидается сегодня",
        "delayed_days": "Задержка {d} дн.",
        "no_data": "Нет данных",
        "add_first": "Отметьте начало цикла, чтобы включить прогноз",
        "ovulation": "Овуляция",
        "fertile": "Фертильное окно",
        "log_btn": "Отметить цикл и симптомы",
        "history": "История",
        "empty_history": "Записей пока нет. Добавьте первую дату.",
        "edit": "Изменить",
        "save": "Сохранить",
        "cancel": "Отмена",
        "delete": "Удалить",
        "start_date": "Начало",
        "duration": "Длительность",
        "flow": "Выделения",
        "symptoms": "Симптомы",
        "note": "Заметка",
        "today": "Сегодня",
        "yesterday": "Вчера",
        "pick_date": "Выберите дату",
        "phase_menstruation": "Менструация",
        "phase_menstruation_desc": "День {day} из ~{len}. Больше отдыха и тепла.",
        "phase_fertile": "Окно фертильности",
        "phase_fertile_desc": "Пик овуляции около {date}.",
        "phase_follicular": "Фолликулярная фаза",
        "phase_follicular_desc": "Обычно выше энергия и фокус.",
        "phase_luteal": "Лютеиновая фаза",
        "phase_luteal_desc": "Возможны ПМС, отёки и усталость.",
        "phase_delay": "Возможная задержка",
        "phase_delay_desc": "Ожидалось {date}.",
        "phase_waiting": "Ожидание данных",
        "phase_waiting_desc": "Добавьте дату начала цикла.",
        "reg_stable": "Стабильный",
        "reg_few": "Мало данных",
        "reg_spread": "Разброс {d} дн.",
        "flow_light": "Лёгкие",
        "flow_medium": "Умеренные",
        "flow_heavy": "Обильные",
        "sym_cramps": "Спазмы",
        "sym_pms": "ПМС",
        "sym_headache": "Головная боль",
        "sym_fatigue": "Усталость",
        "sym_bloating": "Отёки",
        "sym_mood": "Настроение",
        "prep_title": "Напоминания и закупки",
        "remind_banner_soon": "Через {d} дн. прогноз цикла — пора пополнить запасы!",
        "remind_banner_ok": "До следующего цикла {d} дн. Напоминание сработает за {r} дн.",
        "remind_days_label": "Напоминать за (дней)",
        "add_item": "Добавить пункт...",
        "add": "Добавить",
        "reset_checks": "Сбросить отметки",
        "appearance": "Оформление и язык",
        "theme_label": "Тема",
        "theme_day": "День",
        "theme_night": "Ночь",
        "lang_label": "Язык / Language",
        "privacy": "Приватность",
        "discreet_switch": "Скрытое название («Заметки»)",
        "pin_label": "PIN-код (пусто — выкл.)",
        "unlock_title": "Вход по PIN",
        "unlock_sub": "Локальное хранилище на устройстве",
        "unlock_btn": "Открыть",
        "wrong_pin": "Неверный PIN",
        "backup": "Резервная копия (JSON)",
        "restore": "Восстановить из JSON",
        "saved_msg": "Сохранено",
        "imported_msg": "Импортировано: {n}",
        "months": [
            "", "Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
            "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь",
        ],
        "weekdays": ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"],
        "legend_period": "Цикл",
        "legend_pred": "Прогноз",
        "legend_ovu": "Овуляция",
        "legend_log": "Заметка",
    },
    "en": {
        "app_name": "Luna",
        "discreet_name": "Notes",
        "tagline": "Cycle & wellness tracker",
        "tab_today": "Today",
        "tab_calendar": "Calendar",
        "tab_prep": "Prep",
        "tab_settings": "Settings",
        "next_period": "Next period",
        "avg_cycle": "Avg cycle",
        "avg_period": "Length",
        "days_short": "d",
        "in_days": "In {d} d",
        "today_expected": "Expected today",
        "delayed_days": "{d} d late",
        "no_data": "No data",
        "add_first": "Log a period start date to unlock forecast",
        "ovulation": "Ovulation",
        "fertile": "Fertile window",
        "log_btn": "Log cycle & symptoms",
        "history": "History",
        "empty_history": "No entries yet. Add your first date.",
        "edit": "Edit",
        "save": "Save",
        "cancel": "Cancel",
        "delete": "Delete",
        "start_date": "Start",
        "duration": "Duration",
        "flow": "Flow",
        "symptoms": "Symptoms",
        "note": "Note",
        "today": "Today",
        "yesterday": "Yesterday",
        "pick_date": "Pick a date",
        "phase_menstruation": "Menstruation",
        "phase_menstruation_desc": "Day {day} of ~{len}. Rest and stay warm.",
        "phase_fertile": "Fertile window",
        "phase_fertile_desc": "Ovulation peak around {date}.",
        "phase_follicular": "Follicular phase",
        "phase_follicular_desc": "Energy and focus are often higher.",
        "phase_luteal": "Luteal phase",
        "phase_luteal_desc": "PMS, bloating, or fatigue may appear.",
        "phase_delay": "Possible delay",
        "phase_delay_desc": "Expected on {date}.",
        "phase_waiting": "Waiting for data",
        "phase_waiting_desc": "Add a cycle start date.",
        "reg_stable": "Regular",
        "reg_few": "Few entries",
        "reg_spread": "±{d} d spread",
        "flow_light": "Light",
        "flow_medium": "Medium",
        "flow_heavy": "Heavy",
        "sym_cramps": "Cramps",
        "sym_pms": "PMS",
        "sym_headache": "Headache",
        "sym_fatigue": "Fatigue",
        "sym_bloating": "Bloating",
        "sym_mood": "Mood",
        "prep_title": "Reminders & supplies",
        "remind_banner_soon": "Period forecast in {d} d — time to restock!",
        "remind_banner_ok": "Next period in {d} d. Reminder set for {r} d before.",
        "remind_days_label": "Remind before (days)",
        "add_item": "Add item...",
        "add": "Add",
        "reset_checks": "Reset checks",
        "appearance": "Appearance & language",
        "theme_label": "Theme",
        "theme_day": "Day",
        "theme_night": "Night",
        "lang_label": "Language / Язык",
        "privacy": "Privacy",
        "discreet_switch": "Discreet title («Notes»)",
        "pin_label": "PIN code (empty = off)",
        "unlock_title": "PIN unlock",
        "unlock_sub": "Stored locally on device",
        "unlock_btn": "Unlock",
        "wrong_pin": "Wrong PIN",
        "backup": "Backup (JSON)",
        "restore": "Restore from JSON",
        "saved_msg": "Saved",
        "imported_msg": "Imported: {n}",
        "months": [
            "", "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December",
        ],
        "weekdays": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
        "legend_period": "Period",
        "legend_pred": "Forecast",
        "legend_ovu": "Ovulation",
        "legend_log": "Log",
    },
}


def parse_date(s: str) -> datetime:
    return datetime.strptime(s, "%Y-%m-%d")


def fmt_date(dt: datetime) -> str:
    return dt.strftime("%d.%m.%Y")


def normalize_records(raw_data) -> list[dict]:
    if not raw_data:
        return []
    parsed = json.loads(raw_data) if isinstance(raw_data, str) else raw_data
    out: list[dict] = []
    for item in parsed:
        if isinstance(item, str):
            out.append({"start": item, "days": 5, "flow": "medium", "symptoms": [], "note": ""})
        elif isinstance(item, dict) and "start" in item:
            out.append(
                {
                    "start": item["start"],
                    "days": max(1, min(14, int(item.get("days", 5) or 5))),
                    "flow": item.get("flow", "medium") if item.get("flow") in FLOW_KEYS else "medium",
                    "symptoms": [s for s in item.get("symptoms", []) if s in SYMPTOM_KEYS],
                    "note": str(item.get("note", "")),
                }
            )
    out.sort(key=lambda r: r["start"], reverse=True)
    return out


def normalize_supplies(raw_data) -> list[dict]:
    if not raw_data:
        return [dict(x) for x in DEFAULT_SUPPLIES]
    parsed = json.loads(raw_data) if isinstance(raw_data, str) else raw_data
    if not isinstance(parsed, list) or not parsed:
        return [dict(x) for x in DEFAULT_SUPPLIES]
    out = []
    for i, item in enumerate(parsed):
        if isinstance(item, dict):
            out.append(
                {
                    "id": item.get("id", f"item_{i}"),
                    "ru": item.get("ru", item.get("label", "Пункт")),
                    "en": item.get("en", item.get("label", "Item")),
                    "done": bool(item.get("done", False)),
                }
            )
    return out


def get_palette(is_night: bool) -> dict:
    if is_night:
        return {
            "bg": "#110D14",
            "surface": "#1B1521",
            "surface_alt": "#261D30",
            "border": "#332640",
            "text": "#F9FAFB",
            "muted": "#A197AD",
            "accent": "#F472B6",
            "accent_soft": "#3B1830",
            "hero_start": "#4C1D4B",
            "hero_end": "#831843",
            "period": "#FB7185",
            "pred": "#5C2438",
            "ovu": "#7C3AED",
            "fertile": "#2E1F47",
            "nav_bg": "#16101B",
        }
    return {
        "bg": "#FDF7FA",
        "surface": "#FFFFFF",
        "surface_alt": "#FFF1F6",
        "border": "#F3DCE7",
        "text": "#18181B",
        "muted": "#6B7280",
        "accent": "#DB2777",
        "accent_soft": "#FCE7F3",
        "hero_start": "#BE185D",
        "hero_end": "#EC4899",
        "period": "#F43F5E",
        "pred": "#FECDD3",
        "ovu": "#DDD6FE",
        "fertile": "#EDE9FE",
        "nav_bg": "#FFFFFF",
    }


async def main(page: ft.Page):
    prefs = ft.SharedPreferences()

    records = normalize_records(await prefs.get(STORAGE_RECORDS))
    lang = (await prefs.get(STORAGE_LANG)) or "ru"
    if lang not in I18N:
        lang = "ru"
    theme_mode_key = (await prefs.get(STORAGE_THEME)) or "day"
    pin_code = str((await prefs.get(STORAGE_PIN)) or "")
    discreet_mode = (await prefs.get(STORAGE_DISCREET)) == "1"
    raw_remind = await prefs.get(STORAGE_REMIND_DAYS)
    try:
        remind_days = max(1, min(14, int(raw_remind))) if raw_remind is not None else 3
    except (ValueError, TypeError):
        remind_days = 3
    supplies = normalize_supplies(await prefs.get(STORAGE_SUPPLIES))

    unlocked = not bool(pin_code)
    current_tab = 0
    view_month = datetime.now().replace(day=1)
    selected_day_str = datetime.now().strftime("%Y-%m-%d")

    page.padding = 0
    page.scroll = ft.ScrollMode.ADAPTIVE

    def t(key: str, **kwargs) -> str:
        val = I18N[lang].get(key, key)
        return val.format(**kwargs) if kwargs else val

    def palette() -> dict:
        return get_palette(theme_mode_key == "night")

    def sync_page_meta():
        p = palette()
        page.theme_mode = ft.ThemeMode.DARK if theme_mode_key == "night" else ft.ThemeMode.LIGHT
        page.bgcolor = p["bg"]
        page.title = t("discreet_name") if discreet_mode else t("app_name")

    sync_page_meta()

    async def persist_records():
        records.sort(key=lambda r: r["start"], reverse=True)
        await prefs.set(STORAGE_RECORDS, json.dumps(records, ensure_ascii=False))

    async def persist_supplies():
        await prefs.set(STORAGE_SUPPLIES, json.dumps(supplies, ensure_ascii=False))

    def get_metrics():
        if not records:
            return {
                "has_data": False,
                "avg_cycle": 28,
                "avg_period": 5,
                "regularity": t("reg_few"),
                "phase": t("phase_waiting"),
                "phase_desc": t("phase_waiting_desc"),
                "next_start": None,
                "days_left": None,
                "ovulation": None,
                "fertile_start": None,
                "fertile_end": None,
            }

        asc = sorted(records, key=lambda r: r["start"])
        dates = [parse_date(r["start"]) for r in asc]
        periods = [max(1, min(14, int(r.get("days", 5)))) for r in asc]
        avg_period = round(sum(periods) / len(periods))

        diffs = [(dates[i] - dates[i - 1]).days for i in range(1, len(dates))]
        valid_diffs = [d for d in diffs if 15 <= d <= 60]
        avg_cycle = round(sum(valid_diffs) / len(valid_diffs)) if valid_diffs else 28

        if len(valid_diffs) < 2:
            regularity = t("reg_few")
        else:
            spread = max(valid_diffs) - min(valid_diffs)
            regularity = t("reg_stable") if spread <= 6 else t("reg_spread", d=spread)

        last_start = dates[-1]
        next_start = last_start + timedelta(days=avg_cycle)
        ovulation = next_start - timedelta(days=14)
        fertile_start = ovulation - timedelta(days=4)
        fertile_end = ovulation + timedelta(days=1)

        today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        cycle_day = (today - last_start).days + 1
        days_left = (next_start - today).days

        if 1 <= cycle_day <= avg_period:
            phase = t("phase_menstruation")
            desc = t("phase_menstruation_desc", day=cycle_day, len=avg_period)
        elif fertile_start <= today <= fertile_end:
            phase = t("phase_fertile")
            desc = t("phase_fertile_desc", date=fmt_date(ovulation))
        elif cycle_day < (avg_cycle - 14):
            phase = t("phase_follicular")
            desc = t("phase_follicular_desc")
        elif cycle_day > avg_cycle:
            phase = t("phase_delay")
            desc = t("phase_delay_desc", date=fmt_date(next_start))
        else:
            phase = t("phase_luteal")
            desc = t("phase_luteal_desc")

        return {
            "has_data": True,
            "avg_cycle": avg_cycle,
            "avg_period": avg_period,
            "regularity": regularity,
            "phase": phase,
            "phase_desc": desc,
            "next_start": next_start,
            "days_left": days_left,
            "ovulation": ovulation,
            "fertile_start": fertile_start,
            "fertile_end": fertile_end,
        }

    def day_markers(target: datetime) -> set[str]:
        markers = set()
        t_str = target.strftime("%Y-%m-%d")
        for r in records:
            s = parse_date(r["start"])
            e = s + timedelta(days=max(1, int(r.get("days", 5))) - 1)
            if s <= target <= e:
                markers.add("period")
            if r["start"] == t_str and (r.get("symptoms") or r.get("note")):
                markers.add("log")
        m = get_metrics()
        if m["has_data"]:
            ns = m["next_start"]
            ne = ns + timedelta(days=m["avg_period"] - 1)
            if ns <= target <= ne:
                markers.add("pred")
            if target.date() == m["ovulation"].date():
                markers.add("ovu")
            elif m["fertile_start"] <= target <= m["fertile_end"]:
                markers.add("fertile")
        return markers

    # --- Модалка записи цикла и симптомов (со встроенным выбором даты) ---
    def open_record_sheet(record: dict | None = None):
        p = palette()
        base = record or next((r for r in records if r["start"] == selected_day_str), None)
        state = {
            "start": base["start"] if base else selected_day_str,
            "days": int(base.get("days", get_metrics()["avg_period"])) if base else get_metrics()["avg_period"],
            "flow": base.get("flow", "medium") if base else "medium",
            "symptoms": list(base.get("symptoms", [])) if base else [],
            "note": base.get("note", "") if base else "",
            "picker_open": False,
        }
        picker_month = [parse_date(state["start"]).replace(day=1)]

        note_field = ft.TextField(
            label=t("note"),
            value=state["note"],
            multiline=True,
            min_lines=2,
            max_lines=3,
            border_radius=12,
        )
        date_btn_text = ft.Text(fmt_date(parse_date(state["start"])), weight=ft.FontWeight.W_600)
        days_text = ft.Text(f"{state['days']} {t('days_short')}", weight=ft.FontWeight.BOLD)
        flow_row = ft.Row(spacing=6, wrap=True)
        sym_row = ft.Row(spacing=6, wrap=True)
        picker_box = ft.Container(
            visible=False,
            padding=10,
            bgcolor=p["surface_alt"],
            border_radius=14,
            border=ft.Border.all(1, p["border"]),
        )

        def rebuild_picker():
            m_dt = picker_month[0]
            rows = []
            for week in calendar.monthcalendar(m_dt.year, m_dt.month):
                cells = []
                for d_num in week:
                    if d_num == 0:
                        cells.append(ft.Container(expand=True, height=32))
                        continue
                    ds = f"{m_dt.year:04d}-{m_dt.month:02d}-{d_num:02d}"
                    is_sel = ds == state["start"]

                    def pick_day(e, s=ds):
                        state["start"] = s
                        state["picker_open"] = False
                        date_btn_text.value = fmt_date(parse_date(s))
                        picker_box.visible = False
                        page.update()

                    cells.append(
                        ft.Container(
                            content=ft.Text(
                                str(d_num),
                                size=12,
                                weight=ft.FontWeight.W_600,
                                color="#FFFFFF" if is_sel else p["text"],
                            ),
                            height=32,
                            expand=True,
                            border_radius=8,
                            bgcolor=p["accent"] if is_sel else "transparent",
                            alignment=ft.Alignment.CENTER,
                            on_click=pick_day,
                        )
                    )
                rows.append(ft.Row(cells, spacing=2))

            def shift_month(delta: int):
                y, m = m_dt.year, m_dt.month + delta
                if m < 1:
                    m, y = 12, y - 1
                elif m > 12:
                    m, y = 1, y + 1
                picker_month[0] = datetime(y, m, 1)
                rebuild_picker()
                page.update()

            today_s = datetime.now().strftime("%Y-%m-%d")
            yest_s = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")

            def pick_quick(e, s):
                state["start"] = s
                state["picker_open"] = False
                picker_month[0] = parse_date(s).replace(day=1)
                date_btn_text.value = fmt_date(parse_date(s))
                picker_box.visible = False
                page.update()

            picker_box.content = ft.Column(
                [
                    ft.Row(
                        [
                            ft.IconButton(ft.Icons.CHEVRON_LEFT, icon_size=18, on_click=lambda e: shift_month(-1)),
                            ft.Text(f"{t('months')[m_dt.month]} {m_dt.year}", size=13, weight=ft.FontWeight.BOLD, color=p["text"]),
                            ft.IconButton(ft.Icons.CHEVRON_RIGHT, icon_size=18, on_click=lambda e: shift_month(1)),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    ft.Row(
                        [
                            ft.Container(
                                content=ft.Text(w, size=10, color=p["muted"]),
                                expand=True,
                                alignment=ft.Alignment.CENTER,
                            )
                            for w in t("weekdays")
                        ]
                    ),
                    *rows,
                    ft.Row(
                        [
                            ft.TextButton(t("today"), on_click=lambda e: pick_quick(e, today_s)),
                            ft.TextButton(t("yesterday"), on_click=lambda e: pick_quick(e, yest_s)),
                        ],
                        alignment=ft.MainAxisAlignment.END,
                    ),
                ],
                tight=True,
                spacing=4,
            )

        def toggle_picker(e):
            state["picker_open"] = not state["picker_open"]
            picker_box.visible = state["picker_open"]
            if state["picker_open"]:
                picker_month[0] = parse_date(state["start"]).replace(day=1)
                rebuild_picker()
            page.update()

        def rebuild_chips():
            flow_row.controls.clear()
            for fk in FLOW_KEYS:
                active = state["flow"] == fk

                def set_flow(e, k=fk):
                    state["flow"] = k
                    rebuild_chips()
                    page.update()

                flow_row.controls.append(
                    ft.Container(
                        content=ft.Text(
                            t(f"flow_{fk}"),
                            size=12,
                            color="#FFFFFF" if active else p["text"],
                            weight=ft.FontWeight.W_600,
                        ),
                        padding=ft.Padding.symmetric(horizontal=12, vertical=7),
                        bgcolor=p["accent"] if active else p["surface_alt"],
                        border_radius=18,
                        on_click=set_flow,
                    )
                )
            sym_row.controls.clear()
            for sk in SYMPTOM_KEYS:
                active = sk in state["symptoms"]

                def toggle_sym(e, k=sk):
                    if k in state["symptoms"]:
                        state["symptoms"].remove(k)
                    else:
                        state["symptoms"].append(k)
                    rebuild_chips()
                    page.update()

                sym_row.controls.append(
                    ft.Container(
                        content=ft.Text(
                            t(f"sym_{sk}"),
                            size=12,
                            color=p["accent"] if active else p["muted"],
                            weight=ft.FontWeight.W_600 if active else ft.FontWeight.NORMAL,
                        ),
                        padding=ft.Padding.symmetric(horizontal=10, vertical=6),
                        bgcolor=p["accent_soft"] if active else p["surface_alt"],
                        border=ft.Border.all(1, p["accent"] if active else p["border"]),
                        border_radius=16,
                        on_click=toggle_sym,
                    )
                )

        rebuild_chips()

        def step_days(delta: int):
            state["days"] = max(1, min(14, state["days"] + delta))
            days_text.value = f"{state['days']} {t('days_short')}"
            page.update()

        async def do_save(e):
            rec = {
                "start": state["start"],
                "days": state["days"],
                "flow": state["flow"],
                "symptoms": list(state["symptoms"]),
                "note": (note_field.value or "").strip(),
            }
            records[:] = [r for r in records if r["start"] != rec["start"]]
            records.append(rec)
            await persist_records()
            page.pop_dialog()
            render()

        dlg = ft.AlertDialog(
            modal=True,
            bgcolor=p["surface"],
            title=ft.Text(t("log_btn")),
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Text(t("start_date"), color=p["muted"]),
                            ft.TextButton(
                                content=ft.Row(
                                    [ft.Icon(ft.Icons.CALENDAR_MONTH, size=16), date_btn_text],
                                    spacing=6,
                                ),
                                on_click=toggle_picker,
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    picker_box,
                    ft.Row(
                        [
                            ft.Text(t("duration"), color=p["muted"]),
                            ft.Row(
                                [
                                    ft.IconButton(ft.Icons.REMOVE_CIRCLE_OUTLINE, on_click=lambda e: step_days(-1)),
                                    days_text,
                                    ft.IconButton(ft.Icons.ADD_CIRCLE_OUTLINE, on_click=lambda e: step_days(1)),
                                ],
                                spacing=0,
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    ft.Text(t("flow"), size=12, color=p["muted"]),
                    flow_row,
                    ft.Text(t("symptoms"), size=12, color=p["muted"]),
                    sym_row,
                    note_field,
                ],
                tight=True,
                spacing=10,
                scroll=ft.ScrollMode.ADAPTIVE,
            ),
            actions=[
                ft.TextButton(t("cancel"), on_click=lambda e: page.pop_dialog()),
                ft.Button(
                    t("save"),
                    on_click=do_save,
                    style=ft.ButtonStyle(bgcolor=p["accent"], color="#FFFFFF"),
                ),
            ],
        )
        page.show_dialog(dlg)

    # --- Экран PIN ---
    def build_lock():
        p = palette()
        pin_field = ft.TextField(
            label=t("pin_label"),
            password=True,
            can_reveal_password=True,
            keyboard_type=ft.KeyboardType.NUMBER,
            max_length=6,
            border_radius=14,
        )
        err = ft.Text("", size=12, color="#EF4444")

        def unlock_cb(e):
            nonlocal unlocked
            if (pin_field.value or "").strip() == pin_code:
                unlocked = True
                render()
            else:
                err.value = t("wrong_pin")
                page.update()

        return ft.Container(
            content=ft.Column(
                [
                    ft.Container(
                        content=ft.Icon(ft.Icons.LOCK_OUTLINE, size=34, color="#FFFFFF"),
                        width=72,
                        height=72,
                        border_radius=24,
                        bgcolor=p["accent"],
                        alignment=ft.Alignment.CENTER,
                    ),
                    ft.Text(t("unlock_title"), size=22, weight=ft.FontWeight.BOLD, color=p["text"]),
                    ft.Text(t("unlock_sub"), size=13, color=p["muted"]),
                    pin_field,
                    err,
                    ft.Button(
                        t("unlock_btn"),
                        on_click=unlock_cb,
                        style=ft.ButtonStyle(
                            bgcolor=p["accent"],
                            color="#FFFFFF",
                            padding=ft.Padding.symmetric(horizontal=28, vertical=12),
                        ),
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=12,
            ),
            padding=32,
            margin=ft.Margin.only(top=70),
        )

    # --- Вкладка 0: Сегодня ---
    def build_today():
        p = palette()
        m = get_metrics()
        next_str = fmt_date(m["next_start"]) if m["next_start"] else t("no_data")
        if m["days_left"] is None:
            sub_str = t("add_first")
        elif m["days_left"] > 0:
            sub_str = t("in_days", d=m["days_left"])
        elif m["days_left"] == 0:
            sub_str = t("today_expected")
        else:
            sub_str = t("delayed_days", d=abs(m["days_left"]))

        ovu_str = fmt_date(m["ovulation"]) if m["ovulation"] else "—"
        fertile_str = (
            f"{m['fertile_start'].strftime('%d.%m')} – {m['fertile_end'].strftime('%d.%m')}"
            if m["fertile_start"]
            else "—"
        )

        reminder_banner = None
        if m["days_left"] is not None and m["days_left"] <= remind_days:
            reminder_banner = ft.Container(
                content=ft.Row(
                    [
                        ft.Icon(ft.Icons.SHOPPING_BAG_OUTLINED, color=p["accent"]),
                        ft.Text(
                            t("remind_banner_soon", d=max(0, m["days_left"])),
                            size=13,
                            weight=ft.FontWeight.W_600,
                            color=p["text"],
                            expand=True,
                        ),
                        ft.TextButton(t("tab_prep"), on_click=lambda e: switch_tab(2)),
                    ]
                ),
                padding=12,
                bgcolor=p["accent_soft"],
                border_radius=16,
                border=ft.Border.all(1, p["accent"]),
            )

        hero = ft.Container(
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Column(
                                [
                                    ft.Text(page.title, size=26, weight=ft.FontWeight.BOLD, color="#FFFFFF"),
                                    ft.Text(m["phase"], size=13, color="#FCE7F3", weight=ft.FontWeight.W_600),
                                ],
                                spacing=2,
                            ),
                            ft.Container(
                                content=ft.Text(m["regularity"], size=11, weight=ft.FontWeight.W_600, color="#FFFFFF"),
                                padding=ft.Padding.symmetric(horizontal=10, vertical=5),
                                bgcolor="#FFFFFF26",
                                border_radius=20,
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Row(
                                    [
                                        ft.Column(
                                            [
                                                ft.Text(t("next_period"), size=12, color=p["muted"]),
                                                ft.Text(next_str, size=22, weight=ft.FontWeight.BOLD, color=p["text"]),
                                                ft.Text(sub_str, size=12, color=p["accent"], weight=ft.FontWeight.W_600),
                                            ],
                                            spacing=2,
                                        ),
                                        ft.Column(
                                            [
                                                ft.Text(t("avg_cycle"), size=11, color=p["muted"]),
                                                ft.Text(
                                                    f"{m['avg_cycle']} {t('days_short')}",
                                                    size=20,
                                                    weight=ft.FontWeight.BOLD,
                                                    color=p["text"],
                                                ),
                                                ft.Text(
                                                    f"{t('avg_period')}: {m['avg_period']} {t('days_short')}",
                                                    size=12,
                                                    color=p["muted"],
                                                ),
                                            ],
                                            horizontal_alignment=ft.CrossAxisAlignment.END,
                                            spacing=2,
                                        ),
                                    ],
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                ),
                                ft.Text(m["phase_desc"], size=12, color=p["muted"]),
                            ],
                            spacing=8,
                        ),
                        padding=16,
                        bgcolor=p["surface"],
                        border_radius=20,
                    ),
                ],
                spacing=14,
            ),
            padding=ft.Padding.only(left=20, right=20, top=24, bottom=24),
            gradient=ft.LinearGradient(
                begin=ft.Alignment.TOP_LEFT,
                end=ft.Alignment.BOTTOM_RIGHT,
                colors=[p["hero_start"], p["hero_end"]],
            ),
            border_radius=ft.BorderRadius.only(bottom_left=30, bottom_right=30),
        )

        stat_row = ft.Row(
            [
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text(t("ovulation"), size=12, color=p["muted"]),
                            ft.Text(ovu_str, size=16, weight=ft.FontWeight.W_600, color=p["text"]),
                        ]
                    ),
                    padding=14,
                    bgcolor=p["surface"],
                    border_radius=18,
                    border=ft.Border.all(1, p["border"]),
                    expand=True,
                ),
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text(t("fertile"), size=12, color=p["muted"]),
                            ft.Text(fertile_str, size=15, weight=ft.FontWeight.W_600, color=p["text"]),
                        ]
                    ),
                    padding=14,
                    bgcolor=p["surface"],
                    border_radius=18,
                    border=ft.Border.all(1, p["border"]),
                    expand=True,
                ),
            ],
            spacing=12,
        )

        cta = ft.Button(
            content=ft.Row(
                [
                    ft.Icon(ft.Icons.ADD_CIRCLE_OUTLINE, color="#FFFFFF"),
                    ft.Text(t("log_btn"), size=15, weight=ft.FontWeight.W_600, color="#FFFFFF"),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=8,
            ),
            on_click=lambda e: open_record_sheet(),
            style=ft.ButtonStyle(
                bgcolor=p["accent"],
                padding=ft.Padding.symmetric(vertical=14),
                shape=ft.RoundedRectangleBorder(radius=18),
            ),
        )

        def make_del_handler(key: str):
            async def _del(e):
                records[:] = [item for item in records if item["start"] != key]
                await persist_records()
                render()
            return _del

        history_cards = []
        if not records:
            history_cards.append(
                ft.Container(
                    content=ft.Text(t("empty_history"), color=p["muted"], text_align=ft.TextAlign.CENTER),
                    padding=22,
                    bgcolor=p["surface"],
                    border_radius=18,
                    border=ft.Border.all(1, p["border"]),
                )
            )
        else:
            for r in records[:10]:
                sym_names = [t(f"sym_{s}") for s in r.get("symptoms", [])]
                meta = f"{r.get('days', 5)} {t('days_short')} • {t('flow_' + r.get('flow', 'medium'))}"
                if sym_names:
                    meta += " • " + ", ".join(sym_names[:3])
                if r.get("note"):
                    meta += f" • {r['note']}"

                history_cards.append(
                    ft.Container(
                        content=ft.Row(
                            [
                                ft.Column(
                                    [
                                        ft.Text(
                                            fmt_date(parse_date(r["start"])),
                                            size=15,
                                            weight=ft.FontWeight.W_600,
                                            color=p["text"],
                                        ),
                                        ft.Text(meta, size=12, color=p["muted"], max_lines=2),
                                    ],
                                    spacing=2,
                                    expand=True,
                                ),
                                ft.IconButton(
                                    icon=ft.Icons.EDIT_OUTLINED,
                                    icon_color=p["muted"],
                                    on_click=lambda e, rec=r: open_record_sheet(rec),
                                ),
                                ft.IconButton(
                                    icon=ft.Icons.DELETE_OUTLINE,
                                    icon_color="#EF4444",
                                    on_click=make_del_handler(r["start"]),
                                ),
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        ),
                        padding=ft.Padding.symmetric(horizontal=14, vertical=10),
                        bgcolor=p["surface"],
                        border_radius=18,
                        border=ft.Border.all(1, p["border"]),
                    )
                )

        body_items = [cta]
        if reminder_banner:
            body_items.append(reminder_banner)
        body_items.extend(
            [
                stat_row,
                ft.Text(t("history"), size=17, weight=ft.FontWeight.W_600, color=p["text"]),
                *history_cards,
            ]
        )

        return ft.Column([hero, ft.Container(content=ft.Column(body_items, spacing=12), padding=18)], spacing=0)

    # --- Вкладка 1: Календарь ---
    def build_calendar():
        nonlocal view_month, selected_day_str
        p = palette()

        def shift(delta: int):
            nonlocal view_month
            y, m = view_month.year, view_month.month + delta
            if m < 1:
                m, y = 12, y - 1
            elif m > 12:
                m, y = 1, y + 1
            view_month = datetime(y, m, 1)
            render()

        weeks = []
        for week in calendar.monthcalendar(view_month.year, view_month.month):
            cells = []
            for d_num in week:
                if d_num == 0:
                    cells.append(ft.Container(expand=True, height=44))
                    continue
                dt = datetime(view_month.year, view_month.month, d_num)
                ds = dt.strftime("%Y-%m-%d")
                markers = day_markers(dt)
                bg, fg = p["surface"], p["text"]
                if "period" in markers:
                    bg, fg = p["period"], "#FFFFFF"
                elif "pred" in markers:
                    bg, fg = p["pred"], "#881337" if theme_mode_key == "day" else "#FFFFFF"
                elif "ovu" in markers:
                    bg, fg = p["ovu"], "#4C1D95" if theme_mode_key == "day" else "#FFFFFF"
                elif "fertile" in markers:
                    bg, fg = p["fertile"], p["text"]

                def select_d(e, k=ds):
                    nonlocal selected_day_str
                    selected_day_str = k
                    render()

                cells.append(
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text(str(d_num), size=13, weight=ft.FontWeight.W_600, color=fg),
                                ft.Container(
                                    width=5,
                                    height=5,
                                    border_radius=3,
                                    bgcolor=p["accent"] if "log" in markers else "transparent",
                                ),
                            ],
                            alignment=ft.MainAxisAlignment.CENTER,
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=1,
                        ),
                        height=46,
                        expand=True,
                        border_radius=13,
                        bgcolor=bg,
                        border=(
                            ft.Border.all(2, p["accent"])
                            if ds == selected_day_str
                            else ft.Border.all(1, p["border"])
                        ),
                        on_click=select_d,
                    )
                )
            weeks.append(ft.Row(cells, spacing=4))

        rec = next((r for r in records if r["start"] == selected_day_str), None)
        details = [f"{fmt_date(parse_date(selected_day_str))}"]
        if rec:
            details.append(
                f"{t('duration')}: {rec.get('days', 5)} {t('days_short')} • {t('flow_' + rec.get('flow', 'medium'))}"
            )
            if rec.get("symptoms"):
                details.append(f"{t('symptoms')}: " + ", ".join(t(f"sym_{s}") for s in rec["symptoms"]))
            if rec.get("note"):
                details.append(f"{t('note')}: {rec['note']}")

        return ft.Container(
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.IconButton(ft.Icons.CHEVRON_LEFT, on_click=lambda e: shift(-1)),
                            ft.Text(
                                f"{t('months')[view_month.month]} {view_month.year}",
                                size=19,
                                weight=ft.FontWeight.BOLD,
                                color=p["text"],
                            ),
                            ft.IconButton(ft.Icons.CHEVRON_RIGHT, on_click=lambda e: shift(1)),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    ft.Row(
                        [
                            ft.Container(
                                content=ft.Text(w, size=11, color=p["muted"]),
                                expand=True,
                                alignment=ft.Alignment.CENTER,
                            )
                            for w in t("weekdays")
                        ]
                    ),
                    *weeks,
                    ft.Row(
                        [
                            ft.Text(f"■ {t('legend_period')}", size=11, color=p["period"]),
                            ft.Text(f"■ {t('legend_pred')}", size=11, color=p["accent"]),
                            ft.Text(f"■ {t('legend_ovu')}", size=11, color="#8B5CF6"),
                            ft.Text(f"• {t('legend_log')}", size=11, color=p["accent"]),
                        ],
                        spacing=10,
                        wrap=True,
                    ),
                    ft.Container(
                        content=ft.Column([ft.Text(x, size=13, color=p["text"]) for x in details], spacing=4),
                        padding=14,
                        bgcolor=p["surface"],
                        border_radius=18,
                        border=ft.Border.all(1, p["border"]),
                    ),
                    ft.Button(
                        t("log_btn"),
                        on_click=lambda e: open_record_sheet(),
                        style=ft.ButtonStyle(
                            bgcolor=p["accent"],
                            color="#FFFFFF",
                            padding=ft.Padding.symmetric(vertical=12),
                        ),
                    ),
                ],
                spacing=10,
            ),
            padding=18,
        )

    # --- Вкладка 2: Напоминания и закупки ---
    def build_prep():
        nonlocal remind_days
        p = palette()
        m = get_metrics()
        new_item_field = ft.TextField(label=t("add_item"), expand=True, border_radius=12)
        remind_label = ft.Text(f"{t('remind_days_label')}: {remind_days}", weight=ft.FontWeight.W_600, color=p["text"])

        def make_remind_handler(delta: int):
            async def _chg(e):
                nonlocal remind_days
                remind_days = max(1, min(14, remind_days + delta))
                await prefs.set(STORAGE_REMIND_DAYS, str(remind_days))
                render()
            return _chg

        async def add_supply(e):
            txt = (new_item_field.value or "").strip()
            if not txt:
                return
            supplies.append({"id": f"custom_{len(supplies)}_{txt[:6]}", "ru": txt, "en": txt, "done": False})
            await persist_supplies()
            render()

        async def reset_supplies(e):
            for item in supplies:
                item["done"] = False
            await persist_supplies()
            render()

        if m["days_left"] is not None and m["days_left"] <= remind_days:
            banner_txt = t("remind_banner_soon", d=max(0, m["days_left"]))
        elif m["days_left"] is not None:
            banner_txt = t("remind_banner_ok", d=m["days_left"], r=remind_days)
        else:
            banner_txt = t("add_first")

        def make_toggle_handler(idx: int):
            async def _toggle(e):
                supplies[idx]["done"] = not supplies[idx]["done"]
                await persist_supplies()
                render()
            return _toggle

        items_ui = []
        for idx, item in enumerate(supplies):
            label = item.get(lang) or item.get("ru") or item.get("en") or ""
            items_ui.append(
                ft.Container(
                    content=ft.Row(
                        [
                            ft.Checkbox(
                                value=item["done"],
                                active_color=p["accent"],
                                on_change=make_toggle_handler(idx),
                            ),
                            ft.Text(
                                label,
                                size=14,
                                color=p["muted"] if item["done"] else p["text"],
                                style=ft.TextStyle(
                                    decoration=ft.TextDecoration.LINE_THROUGH if item["done"] else None
                                ),
                                expand=True,
                            ),
                        ]
                    ),
                    padding=ft.Padding.symmetric(horizontal=8, vertical=4),
                    bgcolor=p["surface"],
                    border_radius=14,
                    border=ft.Border.all(1, p["border"]),
                )
            )

        return ft.Container(
            content=ft.Column(
                [
                    ft.Text(t("prep_title"), size=22, weight=ft.FontWeight.BOLD, color=p["text"]),
                    ft.Container(
                        content=ft.Text(banner_txt, size=13, color=p["text"]),
                        padding=14,
                        bgcolor=p["accent_soft"],
                        border_radius=16,
                        border=ft.Border.all(1, p["accent"]),
                    ),
                    ft.Container(
                        content=ft.Row(
                            [
                                remind_label,
                                ft.Row(
                                    [
                                        ft.IconButton(
                                            ft.Icons.REMOVE_CIRCLE_OUTLINE,
                                            on_click=make_remind_handler(-1),
                                        ),
                                        ft.IconButton(
                                            ft.Icons.ADD_CIRCLE_OUTLINE,
                                            on_click=make_remind_handler(1),
                                        ),
                                    ],
                                    spacing=0,
                                ),
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        ),
                        padding=12,
                        bgcolor=p["surface"],
                        border_radius=16,
                        border=ft.Border.all(1, p["border"]),
                    ),
                    ft.Row(
                        [
                            new_item_field,
                            ft.Button(
                                t("add"),
                                on_click=add_supply,
                                style=ft.ButtonStyle(bgcolor=p["accent"], color="#FFFFFF"),
                            ),
                        ]
                    ),
                    *items_ui,
                    ft.TextButton(t("reset_checks"), on_click=reset_supplies),
                ],
                spacing=10,
            ),
            padding=18,
        )

    # --- Вкладка 3: Настройки ---
    def build_settings():
        nonlocal lang, theme_mode_key, pin_code, discreet_mode, unlocked
        p = palette()
        pin_field = ft.TextField(
            label=t("pin_label"),
            value=pin_code,
            password=True,
            keyboard_type=ft.KeyboardType.NUMBER,
            max_length=6,
            border_radius=12,
        )
        backup_field = ft.TextField(
            label=t("backup"),
            value=json.dumps(records, ensure_ascii=False, indent=2),
            multiline=True,
            min_lines=4,
            max_lines=7,
            border_radius=12,
        )
        status = ft.Text("", size=12, color="#10B981")

        def make_lang_handler(new_lang: str):
            async def _set(e):
                nonlocal lang
                lang = new_lang
                await prefs.set(STORAGE_LANG, lang)
                sync_page_meta()
                render()
            return _set

        def make_theme_handler(new_theme: str):
            async def _set(e):
                nonlocal theme_mode_key
                theme_mode_key = new_theme
                await prefs.set(STORAGE_THEME, theme_mode_key)
                sync_page_meta()
                render()
            return _set

        discreet_sw = ft.Switch(
            label=t("discreet_switch"),
            value=discreet_mode,
            active_color=p["accent"],
        )

        async def save_privacy(e):
            nonlocal pin_code, discreet_mode, unlocked
            pin_code = (pin_field.value or "").strip()
            discreet_mode = bool(discreet_sw.value)
            unlocked = True
            await prefs.set(STORAGE_PIN, pin_code)
            await prefs.set(STORAGE_DISCREET, "1" if discreet_mode else "0")
            render()
            page.show_dialog(ft.SnackBar(ft.Text(t("saved_msg"))))

        async def restore_json(e):
            try:
                imported = normalize_records(backup_field.value or "[]")
                records[:] = imported
                await persist_records()
                status.value = t("imported_msg", n=len(records))
                status.color = "#10B981"
            except Exception as ex:
                status.value = str(ex)
                status.color = "#EF4444"
            page.update()

        return ft.Container(
            content=ft.Column(
                [
                    ft.Text(t("tab_settings"), size=22, weight=ft.FontWeight.BOLD, color=p["text"]),
                    ft.Text(t("appearance"), size=14, weight=ft.FontWeight.W_600, color=p["muted"]),
                    ft.Row(
                        [
                            ft.Button(
                                "RU",
                                on_click=make_lang_handler("ru"),
                                style=ft.ButtonStyle(
                                    bgcolor=p["accent"] if lang == "ru" else p["surface"],
                                    color="#FFFFFF" if lang == "ru" else p["text"],
                                ),
                            ),
                            ft.Button(
                                "EN",
                                on_click=make_lang_handler("en"),
                                style=ft.ButtonStyle(
                                    bgcolor=p["accent"] if lang == "en" else p["surface"],
                                    color="#FFFFFF" if lang == "en" else p["text"],
                                ),
                            ),
                            ft.Button(
                                t("theme_day"),
                                icon=ft.Icons.LIGHT_MODE,
                                on_click=make_theme_handler("day"),
                                style=ft.ButtonStyle(
                                    bgcolor=p["accent"] if theme_mode_key == "day" else p["surface"],
                                    color="#FFFFFF" if theme_mode_key == "day" else p["text"],
                                ),
                            ),
                            ft.Button(
                                t("theme_night"),
                                icon=ft.Icons.DARK_MODE,
                                on_click=make_theme_handler("night"),
                                style=ft.ButtonStyle(
                                    bgcolor=p["accent"] if theme_mode_key == "night" else p["surface"],
                                    color="#FFFFFF" if theme_mode_key == "night" else p["text"],
                                ),
                            ),
                        ],
                        wrap=True,
                        spacing=8,
                    ),
                    ft.Divider(),
                    ft.Text(t("privacy"), size=14, weight=ft.FontWeight.W_600, color=p["muted"]),
                    discreet_sw,
                    pin_field,
                    ft.Button(
                        t("save"),
                        on_click=save_privacy,
                        style=ft.ButtonStyle(bgcolor=p["accent"], color="#FFFFFF"),
                    ),
                    ft.Divider(),
                    backup_field,
                    ft.Button(t("restore"), on_click=restore_json),
                    status,
                ],
                spacing=10,
            ),
            padding=18,
        )

    def switch_tab(idx: int):
        nonlocal current_tab
        current_tab = idx
        render()

    def render():
        sync_page_meta()
        p = palette()
        page.controls.clear()
        if not unlocked:
            page.add(ft.SafeArea(build_lock()))
            page.update()
            return

        tabs = [build_today, build_calendar, build_prep, build_settings]
        content = tabs[current_tab]()

        nav_items = [
            (0, t("tab_today"), ft.Icons.FAVORITE_BORDER),
            (1, t("tab_calendar"), ft.Icons.CALENDAR_MONTH),
            (2, t("tab_prep"), ft.Icons.SHOPPING_BAG_OUTLINED),
            (3, t("tab_settings"), ft.Icons.TUNE),
        ]
        nav = ft.Container(
            content=ft.Row(
                [
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Icon(icon, size=20, color=p["accent"] if current_tab == idx else p["muted"]),
                                ft.Text(
                                    label,
                                    size=11,
                                    weight=ft.FontWeight.W_600 if current_tab == idx else ft.FontWeight.NORMAL,
                                    color=p["accent"] if current_tab == idx else p["muted"],
                                ),
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=2,
                        ),
                        padding=ft.Padding.symmetric(vertical=6, horizontal=10),
                        border_radius=14,
                        bgcolor=p["accent_soft"] if current_tab == idx else "transparent",
                        on_click=lambda e, i=idx: switch_tab(i),
                    )
                    for idx, label, icon in nav_items
                ],
                alignment=ft.MainAxisAlignment.SPACE_AROUND,
            ),
            bgcolor=p["nav_bg"],
            border=ft.Border.only(top=ft.BorderSide(1, p["border"])),
            padding=ft.Padding.symmetric(vertical=6, horizontal=8),
        )

        page.add(ft.SafeArea(ft.Column([content, nav], spacing=0)))
        page.update()

    render()


ft.run(main)
