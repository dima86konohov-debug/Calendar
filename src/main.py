import calendar
import json
from datetime import datetime, timedelta
import flet as ft

STORAGE_RECORDS = "cycle_records_v2"
STORAGE_LANG = "cycle_lang_v1"
STORAGE_THEME = "cycle_theme_v1"
STORAGE_PALETTE = "cycle_palette_v1"
STORAGE_PIN = "cycle_pin_v1"
STORAGE_DISCREET = "cycle_discreet_v1"
STORAGE_REMIND_DAYS = "cycle_remind_days_v1"
STORAGE_SUPPLIES = "cycle_supplies_v1"

SYMPTOM_KEYS = ["cramps", "pms", "headache", "fatigue", "bloating", "mood"]
FLOW_KEYS = ["light", "medium", "heavy"]

PALETTE_ORDER = ["rose", "peach", "lavender", "sage", "cherry"]

THEMES = {
    "rose": {
        "ru": "Роза",
        "en": "Rose",
        "day": {
            "bg": "#FCF4F6",
            "surface": "#FFFFFF",
            "surface_alt": "#F9EAEF",
            "border": "#EED8DF",
            "text": "#3D2230",
            "muted": "#8A6B78",
            "accent": "#D97595",
            "accent_soft": "#F9E2EA",
            "hero_start": "#D46E90",
            "hero_end": "#EB9AB2",
            "period": "#DC6B89",
            "pred": "#F9DCE5",
            "pred_text": "#7D2E49",
            "ovu": "#E5DCF8",
            "ovu_text": "#4C357D",
            "fertile": "#F1ECFC",
            "nav_bg": "#FFFFFF",
            "shadow": "#D97595",
        },
        "night": {
            "bg": "#181116",
            "surface": "#241920",
            "surface_alt": "#31222C",
            "border": "#422E3B",
            "text": "#F7EBEF",
            "muted": "#B69AA6",
            "accent": "#EE95B2",
            "accent_soft": "#3D2331",
            "hero_start": "#5C2C43",
            "hero_end": "#8A4665",
            "period": "#E87A9A",
            "pred": "#4F2739",
            "pred_text": "#F9DCE5",
            "ovu": "#6D54A3",
            "ovu_text": "#F1ECFC",
            "fertile": "#2E2542",
            "nav_bg": "#1E151B",
            "shadow": "#000000",
        },
    },
    "peach": {
        "ru": "Персик",
        "en": "Peach",
        "day": {
            "bg": "#FFF7F2",
            "surface": "#FFFFFF",
            "surface_alt": "#FDEEE5",
            "border": "#F2DDD0",
            "text": "#452C22",
            "muted": "#917265",
            "accent": "#DF8668",
            "accent_soft": "#FCE6DC",
            "hero_start": "#DC7F62",
            "hero_end": "#F2AE91",
            "period": "#DC7162",
            "pred": "#FCE2D7",
            "pred_text": "#7E3A28",
            "ovu": "#E6E0F5",
            "ovu_text": "#4B3A73",
            "fertile": "#F2EFFB",
            "nav_bg": "#FFFFFF",
            "shadow": "#DF8668",
        },
        "night": {
            "bg": "#1A1310",
            "surface": "#261C18",
            "surface_alt": "#342620",
            "border": "#47342C",
            "text": "#F8EEE9",
            "muted": "#BA9F93",
            "accent": "#F1A68B",
            "accent_soft": "#402820",
            "hero_start": "#613528",
            "hero_end": "#8F523E",
            "period": "#E68273",
            "pred": "#522D23",
            "pred_text": "#FCE2D7",
            "ovu": "#6A5B99",
            "ovu_text": "#F2EFFB",
            "fertile": "#2D273B",
            "nav_bg": "#201714",
            "shadow": "#000000",
        },
    },
    "lavender": {
        "ru": "Лаванда",
        "en": "Lavender",
        "day": {
            "bg": "#F7F4FC",
            "surface": "#FFFFFF",
            "surface_alt": "#EEE8F9",
            "border": "#E0D7F2",
            "text": "#2F2547",
            "muted": "#7A6D94",
            "accent": "#9879D6",
            "accent_soft": "#EBE2FA",
            "hero_start": "#8C6CC9",
            "hero_end": "#BA9FE8",
            "period": "#D97496",
            "pred": "#E7DEF8",
            "pred_text": "#452E7A",
            "ovu": "#F9E2EC",
            "ovu_text": "#7D2E50",
            "fertile": "#FBF0F5",
            "nav_bg": "#FFFFFF",
            "shadow": "#9879D6",
        },
        "night": {
            "bg": "#14111C",
            "surface": "#1F1A2B",
            "surface_alt": "#2B243B",
            "border": "#3A3150",
            "text": "#F1ECF9",
            "muted": "#A698C2",
            "accent": "#BAA0EE",
            "accent_soft": "#302447",
            "hero_start": "#43316B",
            "hero_end": "#6B4F9E",
            "period": "#E283A4",
            "pred": "#3B2D59",
            "pred_text": "#E7DEF8",
            "ovu": "#854566",
            "ovu_text": "#F9E2EC",
            "fertile": "#382433",
            "nav_bg": "#191524",
            "shadow": "#000000",
        },
    },
    "sage": {
        "ru": "Шалфей",
        "en": "Sage",
        "day": {
            "bg": "#F3F8F6",
            "surface": "#FFFFFF",
            "surface_alt": "#E5F1EC",
            "border": "#D1E3DC",
            "text": "#233A33",
            "muted": "#67827A",
            "accent": "#66A38E",
            "accent_soft": "#DDF0E9",
            "hero_start": "#5B9783",
            "hero_end": "#8DC2B0",
            "period": "#DC7A88",
            "pred": "#F6DEE2",
            "pred_text": "#78323D",
            "ovu": "#DFE9F7",
            "ovu_text": "#2C4C78",
            "fertile": "#EDF3FB",
            "nav_bg": "#FFFFFF",
            "shadow": "#66A38E",
        },
        "night": {
            "bg": "#101715",
            "surface": "#192420",
            "surface_alt": "#23322D",
            "border": "#31453E",
            "text": "#EBF4F1",
            "muted": "#93ADA4",
            "accent": "#88C9B2",
            "accent_soft": "#213830",
            "hero_start": "#2B5246",
            "hero_end": "#467D6C",
            "period": "#E58B98",
            "pred": "#472C31",
            "pred_text": "#F6DEE2",
            "ovu": "#435F82",
            "ovu_text": "#DFE9F7",
            "fertile": "#22303D",
            "nav_bg": "#141D1A",
            "shadow": "#000000",
        },
    },
    "cherry": {
        "ru": "Сакура",
        "en": "Blossom",
        "day": {
            "bg": "#FEF5F8",
            "surface": "#FFFFFF",
            "surface_alt": "#FCE8F0",
            "border": "#F3D3E1",
            "text": "#452132",
            "muted": "#8F6578",
            "accent": "#E66D92",
            "accent_soft": "#FCE0EA",
            "hero_start": "#DF668C",
            "hero_end": "#F7A1BB",
            "period": "#E35F82",
            "pred": "#FBD9E5",
            "pred_text": "#852848",
            "ovu": "#E9DDF8",
            "ovu_text": "#50317A",
            "fertile": "#F3ECFC",
            "nav_bg": "#FFFFFF",
            "shadow": "#E66D92",
        },
        "night": {
            "bg": "#181015",
            "surface": "#251820",
            "surface_alt": "#33212C",
            "border": "#462E3D",
            "text": "#F8EAF1",
            "muted": "#B895A6",
            "accent": "#F593B2",
            "accent_soft": "#402132",
            "hero_start": "#612945",
            "hero_end": "#944369",
            "period": "#ED789A",
            "pred": "#52253A",
            "pred_text": "#FBD9E5",
            "ovu": "#6D519E",
            "ovu_text": "#E9DDF8",
            "fertile": "#2F2440",
            "nav_bg": "#1E141A",
            "shadow": "#000000",
        },
    },
}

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
        "tab_today": "Сегодня",
        "tab_calendar": "Календарь",
        "tab_prep": "Закупки",
        "tab_settings": "Настройки",
        "next_period": "Следующий цикл",
        "avg_cycle": "Средний цикл",
        "avg_period": "Длительность",
        "days_short": "дн.",
        "day_of_cycle": "День {d}",
        "in_days": "Через {d} дн.",
        "today_expected": "Ожидается сегодня",
        "delayed_days": "Задержка {d} дн.",
        "upcoming": "Скоро старт",
        "welcome_title": "Привет!",
        "welcome_sub": "Отметь первый день\nдля прогноза",
        "ovulation": "Овуляция",
        "fertile": "Фертильное окно",
        "log_btn": "Отметить цикл и симптомы",
        "history": "История",
        "empty_history": "Здесь появятся твои записи и заметки о самочувствии.",
        "save": "Сохранить",
        "cancel": "Отмена",
        "start_date": "Начало",
        "duration": "Длительность",
        "flow": "Выделения",
        "symptoms": "Симптомы",
        "note": "Заметка",
        "today": "Сегодня",
        "yesterday": "Вчера",
        "phase_menstruation": "Менструация",
        "phase_menstruation_desc": "День {day} из ~{len}. Больше отдыха, тепла и воды.",
        "phase_fertile": "Окно фертильности",
        "phase_fertile_desc": "Пик овуляции ожидается около {date}.",
        "phase_follicular": "Фолликулярная фаза",
        "phase_follicular_desc": "Обычно сейчас больше энергии, лёгкости и фокуса.",
        "phase_luteal": "Лютеиновая фаза",
        "phase_luteal_desc": "Хорошее время для заботы о себе — возможны ПМС и усталость.",
        "phase_delay": "Возможная задержка",
        "phase_delay_desc": "Прогноз был на {date}. Прислушайся к себе.",
        "phase_waiting": "Готова к прогнозу",
        "phase_waiting_desc": "Добавь дату начала цикла — я рассчитаю фазы и овуляцию.",
        "reg_stable": "Стабильный",
        "reg_few": "Новый цикл",
        "reg_spread": "±{d} дн.",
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
        "remind_banner_ok": "До следующего цикла {d} дн. Напомню за {r} дн.",
        "remind_empty": "Отметь дату цикла, чтобы включить отсчёт напоминаний.",
        "remind_days_label": "Напоминать за (дней)",
        "add_item": "Добавить пункт...",
        "add": "Добавить",
        "reset_checks": "Сбросить отметки",
        "appearance": "Оформление",
        "palette_label": "Цветовая тема",
        "mode_label": "Режим",
        "theme_day": "День",
        "theme_night": "Ночь",
        "theme_changed": "Тема: {name}",
        "lang_label": "Язык / Language",
        "privacy": "Приватность",
        "discreet_switch": "Скрытое название («Заметки»)",
        "pin_label": "PIN-код (пусто — выкл.)",
        "unlock_title": "Вход по PIN",
        "unlock_sub": "Данные хранятся только на устройстве",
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
        "months_gen": [
            "", "января", "февраля", "марта", "апреля", "мая", "июня",
            "июля", "августа", "сентября", "октября", "ноября", "декабря",
        ],
        "weekdays": ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"],
        "weekdays_full": [
            "Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"
        ],
        "legend_period": "Цикл",
        "legend_pred": "Прогноз",
        "legend_ovu": "Овуляция",
        "legend_log": "Заметка",
    },
    "en": {
        "app_name": "Luna",
        "discreet_name": "Notes",
        "tab_today": "Today",
        "tab_calendar": "Calendar",
        "tab_prep": "Prep",
        "tab_settings": "Settings",
        "next_period": "Next period",
        "avg_cycle": "Avg cycle",
        "avg_period": "Length",
        "days_short": "d",
        "day_of_cycle": "Day {d}",
        "in_days": "In {d} d",
        "today_expected": "Expected today",
        "delayed_days": "{d} d late",
        "upcoming": "Starting soon",
        "welcome_title": "Hello!",
        "welcome_sub": "Log your first day\nfor forecast",
        "ovulation": "Ovulation",
        "fertile": "Fertile window",
        "log_btn": "Log cycle & symptoms",
        "history": "History",
        "empty_history": "Your cycle entries and wellness notes will appear here.",
        "save": "Save",
        "cancel": "Cancel",
        "start_date": "Start",
        "duration": "Duration",
        "flow": "Flow",
        "symptoms": "Symptoms",
        "note": "Note",
        "today": "Today",
        "yesterday": "Yesterday",
        "phase_menstruation": "Menstruation",
        "phase_menstruation_desc": "Day {day} of ~{len}. Rest, warmth, and hydration.",
        "phase_fertile": "Fertile window",
        "phase_fertile_desc": "Ovulation peak is expected around {date}.",
        "phase_follicular": "Follicular phase",
        "phase_follicular_desc": "Energy, lightness, and focus are often higher.",
        "phase_luteal": "Luteal phase",
        "phase_luteal_desc": "A gentle time for self-care — PMS or fatigue may appear.",
        "phase_delay": "Possible delay",
        "phase_delay_desc": "Expected on {date}. Listen to your body.",
        "phase_waiting": "Ready for forecast",
        "phase_waiting_desc": "Add a cycle start date to unlock phases and ovulation.",
        "reg_stable": "Regular",
        "reg_few": "New cycle",
        "reg_spread": "±{d} d",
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
        "remind_empty": "Log a cycle date to enable reminder countdown.",
        "remind_days_label": "Remind before (days)",
        "add_item": "Add item...",
        "add": "Add",
        "reset_checks": "Reset checks",
        "appearance": "Appearance",
        "palette_label": "Color theme",
        "mode_label": "Mode",
        "theme_day": "Day",
        "theme_night": "Night",
        "theme_changed": "Theme: {name}",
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
        "months_gen": [
            "", "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December",
        ],
        "weekdays": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
        "weekdays_full": [
            "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"
        ],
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


def fmt_short(dt: datetime) -> str:
    return dt.strftime("%d.%m")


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


async def main(page: ft.Page):
    prefs = ft.SharedPreferences()

    records = normalize_records(await prefs.get(STORAGE_RECORDS))
    lang = (await prefs.get(STORAGE_LANG)) or "ru"
    if lang not in I18N:
        lang = "ru"
    theme_mode_key = (await prefs.get(STORAGE_THEME)) or "day"
    if theme_mode_key not in ("day", "night"):
        theme_mode_key = "day"
    palette_key = (await prefs.get(STORAGE_PALETTE)) or "rose"
    if palette_key not in THEMES:
        palette_key = "rose"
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
        return THEMES[palette_key][theme_mode_key]

    def card_shadow(p: dict, opacity: float = 0.08, blur: int = 16, dy: int = 6):
        return ft.BoxShadow(
            spread_radius=0,
            blur_radius=blur,
            color=ft.Colors.with_opacity(opacity if theme_mode_key == "day" else 0.28, p["shadow"]),
            offset=ft.Offset(0, dy),
        )

    def sync_page_meta():
        p = palette()
        page.theme = ft.Theme(color_scheme_seed=p["accent"])
        page.dark_theme = ft.Theme(color_scheme_seed=p["accent"])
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
                "cycle_day": None,
                "progress": 0.0,
                "avg_cycle": 28,
                "avg_period": 5,
                "regularity": t("reg_few"),
                "phase": t("phase_waiting"),
                "phase_key": "waiting",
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

        if cycle_day < 1:
            phase_key = "waiting"
            phase = t("upcoming")
            desc = t("phase_waiting_desc")
            progress = 0.0
        elif 1 <= cycle_day <= avg_period:
            phase_key = "menstruation"
            phase = t("phase_menstruation")
            desc = t("phase_menstruation_desc", day=cycle_day, len=avg_period)
            progress = max(0.05, min(1.0, cycle_day / max(1, avg_cycle)))
        elif fertile_start <= today <= fertile_end:
            phase_key = "fertile"
            phase = t("phase_fertile")
            desc = t("phase_fertile_desc", date=fmt_date(ovulation))
            progress = max(0.05, min(1.0, cycle_day / max(1, avg_cycle)))
        elif cycle_day < (avg_cycle - 14):
            phase_key = "follicular"
            phase = t("phase_follicular")
            desc = t("phase_follicular_desc")
            progress = max(0.05, min(1.0, cycle_day / max(1, avg_cycle)))
        elif cycle_day > avg_cycle:
            phase_key = "delay"
            phase = t("phase_delay")
            desc = t("phase_delay_desc", date=fmt_date(next_start))
            progress = 1.0
        else:
            phase_key = "luteal"
            phase = t("phase_luteal")
            desc = t("phase_luteal_desc")
            progress = max(0.05, min(1.0, cycle_day / max(1, avg_cycle)))

        return {
            "has_data": True,
            "cycle_day": cycle_day,
            "progress": progress,
            "avg_cycle": avg_cycle,
            "avg_period": avg_period,
            "regularity": regularity,
            "phase": phase,
            "phase_key": phase_key,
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
            border_radius=14,
        )
        date_btn_text = ft.Text(fmt_date(parse_date(state["start"])), weight=ft.FontWeight.W_600, color=p["accent"])
        days_text = ft.Text(f"{state['days']} {t('days_short')}", weight=ft.FontWeight.BOLD, color=p["text"])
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
                            border_radius=9,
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
                            ft.Text(
                                f"{t('months')[m_dt.month]} {m_dt.year}",
                                size=13,
                                weight=ft.FontWeight.BOLD,
                                color=p["text"],
                            ),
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
            title=ft.Text(t("log_btn"), color=p["text"], weight=ft.FontWeight.BOLD, size=18),
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Text(t("start_date"), color=p["muted"], expand=True),
                            ft.TextButton(
                                content=ft.Row(
                                    [ft.Icon(ft.Icons.CALENDAR_MONTH, size=16, color=p["accent"]), date_btn_text],
                                    spacing=6,
                                    tight=True,
                                ),
                                on_click=toggle_picker,
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    picker_box,
                    ft.Row(
                        [
                            ft.Text(t("duration"), color=p["muted"], expand=True),
                            ft.Row(
                                [
                                    ft.IconButton(ft.Icons.REMOVE_CIRCLE_OUTLINE, icon_color=p["accent"], on_click=lambda e: step_days(-1)),
                                    days_text,
                                    ft.IconButton(ft.Icons.ADD_CIRCLE_OUTLINE, icon_color=p["accent"], on_click=lambda e: step_days(1)),
                                ],
                                spacing=0,
                                tight=True,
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
                    style=ft.ButtonStyle(
                        bgcolor=p["accent"],
                        color="#FFFFFF",
                        shape=ft.RoundedRectangleBorder(radius=14),
                    ),
                ),
            ],
        )
        page.show_dialog(dlg)

    async def cycle_palette(e):
        nonlocal palette_key
        idx = PALETTE_ORDER.index(palette_key) if palette_key in PALETTE_ORDER else 0
        palette_key = PALETTE_ORDER[(idx + 1) % len(PALETTE_ORDER)]
        await prefs.set(STORAGE_PALETTE, palette_key)
        render()
        theme_name = THEMES[palette_key][lang]
        page.show_dialog(ft.SnackBar(ft.Text(t("theme_changed", name=theme_name))))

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
        err = ft.Text("", size=12, color="#E05263")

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
                        width=76,
                        height=76,
                        border_radius=26,
                        gradient=ft.LinearGradient(
                            begin=ft.Alignment.TOP_LEFT,
                            end=ft.Alignment.BOTTOM_RIGHT,
                            colors=[p["hero_start"], p["hero_end"]],
                        ),
                        alignment=ft.Alignment.CENTER,
                        shadow=card_shadow(p, 0.25, 18, 8),
                    ),
                    ft.Text(t("unlock_title"), size=22, weight=ft.FontWeight.BOLD, color=p["text"]),
                    ft.Text(t("unlock_sub"), size=13, color=p["muted"], text_align=ft.TextAlign.CENTER),
                    pin_field,
                    err,
                    ft.Button(
                        t("unlock_btn"),
                        on_click=unlock_cb,
                        style=ft.ButtonStyle(
                            bgcolor=p["accent"],
                            color="#FFFFFF",
                            padding=ft.Padding.symmetric(horizontal=32, vertical=14),
                            shape=ft.RoundedRectangleBorder(radius=18),
                        ),
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=14,
            ),
            padding=32,
            margin=ft.Margin.only(top=70),
        )

    # --- Мини-карточка метрики с иконкой ---
    def metric_tile(p: dict, icon, icon_bg: str, icon_color: str, title: str, value: str):
        return ft.Container(
            content=ft.Row(
                [
                    ft.Container(
                        content=ft.Icon(icon, size=18, color=icon_color),
                        width=38,
                        height=38,
                        border_radius=13,
                        bgcolor=icon_bg,
                        alignment=ft.Alignment.CENTER,
                    ),
                    ft.Column(
                        [
                            ft.Text(title, size=11, color=p["muted"], max_lines=1, overflow=ft.TextOverflow.ELLIPSIS),
                            ft.Text(value, size=15, weight=ft.FontWeight.W_600, color=p["text"], max_lines=1, overflow=ft.TextOverflow.ELLIPSIS),
                        ],
                        spacing=1,
                        expand=True,
                    ),
                ],
                spacing=10,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            padding=12,
            bgcolor=p["surface"],
            border_radius=18,
            border=ft.Border.all(1, p["border"]),
            shadow=card_shadow(p, 0.06, 12, 4),
            expand=True,
        )

    # --- Вкладка 0: Сегодня ---
    def build_today():
        nonlocal selected_day_str
        p = palette()
        m = get_metrics()
        today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        date_line = f"{t('weekdays_full')[today.weekday()]}, {today.day} {t('months_gen')[today.month]}"

        # Полоска текущей недели
        monday = today - timedelta(days=today.weekday())
        week_cells = []
        for i in range(7):
            d_dt = monday + timedelta(days=i)
            ds = d_dt.strftime("%Y-%m-%d")
            is_today = d_dt.date() == today.date()
            markers = day_markers(d_dt)
            dot_color = "transparent"
            if "period" in markers:
                dot_color = "#FFFFFF" if is_today else p["period"]
            elif "ovu" in markers:
                dot_color = "#FFFFFF" if is_today else p["ovu_text"]
            elif "pred" in markers:
                dot_color = "#FFFFFF" if is_today else p["accent"]
            elif "fertile" in markers:
                dot_color = "#FFFFFF" if is_today else p["muted"]

            def tap_week_day(e, key=ds):
                nonlocal selected_day_str
                selected_day_str = key
                open_record_sheet()

            week_cells.append(
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text(
                                t("weekdays")[i],
                                size=10,
                                weight=ft.FontWeight.W_600 if is_today else ft.FontWeight.NORMAL,
                                color="#FFFFFF" if is_today else ft.Colors.with_opacity(0.85, ft.Colors.WHITE),
                            ),
                            ft.Text(
                                str(d_dt.day),
                                size=14,
                                weight=ft.FontWeight.BOLD,
                                color="#FFFFFF",
                            ),
                            ft.Container(
                                width=5,
                                height=5,
                                border_radius=3,
                                bgcolor=dot_color,
                            ),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=2,
                    ),
                    expand=True,
                    padding=ft.Padding.symmetric(vertical=7),
                    border_radius=14,
                    bgcolor=ft.Colors.with_opacity(0.28, ft.Colors.WHITE) if is_today else "transparent",
                    border=(
                        ft.Border.all(1, ft.Colors.with_opacity(0.55, ft.Colors.WHITE))
                        if is_today
                        else None
                    ),
                    on_click=tap_week_day,
                )
            )

        hero = ft.Container(
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Column(
                                [
                                    ft.Text(page.title, size=26, weight=ft.FontWeight.BOLD, color="#FFFFFF"),
                                    ft.Text(
                                        date_line,
                                        size=12,
                                        color=ft.Colors.with_opacity(0.9, ft.Colors.WHITE),
                                    ),
                                ],
                                spacing=2,
                                expand=True,
                            ),
                            ft.Container(
                                content=ft.Text(
                                    m["regularity"],
                                    size=11,
                                    weight=ft.FontWeight.W_600,
                                    color="#FFFFFF",
                                ),
                                padding=ft.Padding.symmetric(horizontal=11, vertical=6),
                                bgcolor=ft.Colors.with_opacity(0.22, ft.Colors.WHITE),
                                border_radius=20,
                                border=ft.Border.all(1, ft.Colors.with_opacity(0.32, ft.Colors.WHITE)),
                            ),
                            ft.IconButton(
                                icon=ft.Icons.PALETTE_OUTLINED,
                                icon_color="#FFFFFF",
                                icon_size=21,
                                tooltip=t("palette_label"),
                                on_click=cycle_palette,
                            ),
                        ],
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=6,
                    ),
                    ft.Row(week_cells, spacing=4),
                ],
                spacing=14,
            ),
            padding=ft.Padding.only(left=20, right=14, top=18, bottom=20),
            gradient=ft.LinearGradient(
                begin=ft.Alignment.TOP_LEFT,
                end=ft.Alignment.BOTTOM_RIGHT,
                colors=[p["hero_start"], p["hero_end"]],
            ),
            border_radius=ft.BorderRadius.only(bottom_left=30, bottom_right=30),
            shadow=card_shadow(p, 0.22, 20, 8),
        )

        # Круглое кольцо цикла
        ring_color = p["period"] if m["phase_key"] == "menstruation" else p["accent"]
        if not m["has_data"]:
            ring_center = ft.Column(
                [
                    ft.Container(
                        content=ft.Icon(ft.Icons.SPA_OUTLINED, size=26, color=p["accent"]),
                        width=46,
                        height=46,
                        border_radius=23,
                        bgcolor=p["accent_soft"],
                        alignment=ft.Alignment.CENTER,
                    ),
                    ft.Text(t("welcome_title"), size=20, weight=ft.FontWeight.BOLD, color=p["text"]),
                    ft.Text(
                        t("welcome_sub"),
                        size=12,
                        color=p["muted"],
                        text_align=ft.TextAlign.CENTER,
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=5,
                tight=True,
            )
            ring_value = 0.0
        else:
            if m["cycle_day"] < 1:
                main_lbl = t("upcoming")
                sub_lbl = fmt_date(parse_date(records[0]["start"]))
            else:
                main_lbl = t("day_of_cycle", d=m["cycle_day"])
                if m["days_left"] > 0:
                    sub_lbl = t("in_days", d=m["days_left"])
                elif m["days_left"] == 0:
                    sub_lbl = t("today_expected")
                else:
                    sub_lbl = t("delayed_days", d=abs(m["days_left"]))

            ring_center = ft.Column(
                [
                    ft.Container(
                        content=ft.Text(
                            m["phase"],
                            size=11,
                            weight=ft.FontWeight.W_600,
                            color=ring_color,
                            max_lines=1,
                            overflow=ft.TextOverflow.ELLIPSIS,
                        ),
                        padding=ft.Padding.symmetric(horizontal=10, vertical=3),
                        bgcolor=p["accent_soft"],
                        border_radius=12,
                    ),
                    ft.Text(main_lbl, size=28, weight=ft.FontWeight.BOLD, color=p["text"]),
                    ft.Text(
                        sub_lbl,
                        size=12,
                        weight=ft.FontWeight.W_600,
                        color=p["muted"],
                        text_align=ft.TextAlign.CENTER,
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=4,
                tight=True,
            )
            ring_value = m["progress"]

        cycle_card = ft.Container(
            content=ft.Column(
                [
                    ft.Stack(
                        [
                            ft.ProgressRing(
                                value=ring_value,
                                width=192,
                                height=192,
                                stroke_width=14,
                                color=ring_color,
                                bgcolor=p["surface_alt"],
                                stroke_cap=ft.StrokeCap.ROUND,
                                year_2023=True,
                            ),
                            ft.Container(
                                width=192,
                                height=192,
                                alignment=ft.Alignment.CENTER,
                                padding=ft.Padding.all(20),
                                content=ring_center,
                            ),
                        ],
                        width=192,
                        height=192,
                    ),
                    ft.Text(
                        m["phase_desc"],
                        size=13,
                        color=p["muted"],
                        text_align=ft.TextAlign.CENTER,
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=12,
            ),
            padding=ft.Padding.symmetric(horizontal=16, vertical=20),
            bgcolor=p["surface"],
            border_radius=26,
            border=ft.Border.all(1, p["border"]),
            shadow=card_shadow(p, 0.08, 18, 6),
        )

        cta = ft.Button(
            content=ft.Row(
                [
                    ft.Icon(ft.Icons.ADD, color="#FFFFFF", size=20),
                    ft.Text(t("log_btn"), size=15, weight=ft.FontWeight.W_600, color="#FFFFFF"),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=8,
            ),
            on_click=lambda e: open_record_sheet(),
            style=ft.ButtonStyle(
                bgcolor=p["accent"],
                padding=ft.Padding.symmetric(vertical=15),
                shape=ft.RoundedRectangleBorder(radius=20),
                elevation=2,
            ),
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
                border_radius=18,
                border=ft.Border.all(1, p["accent"]),
            )

        next_val = fmt_short(m["next_start"]) if m["next_start"] else "—"
        avg_val = f"{m['avg_cycle']} {t('days_short')}" if m["has_data"] else f"~28 {t('days_short')}"
        ovu_val = fmt_short(m["ovulation"]) if m["ovulation"] else "—"
        fert_val = (
            f"{fmt_short(m['fertile_start'])}–{fmt_short(m['fertile_end'])}"
            if m["fertile_start"]
            else "—"
        )

        metrics_grid = ft.Column(
            [
                ft.Row(
                    [
                        metric_tile(p, ft.Icons.CALENDAR_MONTH_OUTLINED, p["pred"], p["pred_text"], t("next_period"), next_val),
                        metric_tile(p, ft.Icons.LOOP, p["surface_alt"], p["accent"], t("avg_cycle"), avg_val),
                    ],
                    spacing=10,
                ),
                ft.Row(
                    [
                        metric_tile(p, ft.Icons.AUTO_AWESOME_OUTLINED, p["ovu"], p["ovu_text"], t("ovulation"), ovu_val),
                        metric_tile(p, ft.Icons.FAVORITE_OUTLINE, p["fertile"], p["accent"], t("fertile"), fert_val),
                    ],
                    spacing=10,
                ),
            ],
            spacing=10,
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
                    content=ft.Row(
                        [
                            ft.Icon(ft.Icons.WATER_DROP_OUTLINED, color=p["accent"], size=22),
                            ft.Text(
                                t("empty_history"),
                                size=13,
                                color=p["muted"],
                                expand=True,
                            ),
                        ],
                        spacing=12,
                    ),
                    padding=16,
                    bgcolor=p["surface"],
                    border_radius=18,
                    border=ft.Border.all(1, p["border"]),
                )
            )
        else:
            for r in records[:10]:
                dt_r = parse_date(r["start"])
                sym_names = [t(f"sym_{s}") for s in r.get("symptoms", [])]
                meta = f"{r.get('days', 5)} {t('days_short')} • {t('flow_' + r.get('flow', 'medium'))}"
                if sym_names:
                    meta += " • " + ", ".join(sym_names[:3])
                if r.get("note"):
                    meta += f"\n{r['note']}"

                history_cards.append(
                    ft.Container(
                        content=ft.Row(
                            [
                                ft.Container(
                                    content=ft.Column(
                                        [
                                            ft.Text(str(dt_r.day), size=16, weight=ft.FontWeight.BOLD, color=p["accent"]),
                                            ft.Text(t("months")[dt_r.month][:3], size=10, color=p["muted"]),
                                        ],
                                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                        alignment=ft.MainAxisAlignment.CENTER,
                                        spacing=0,
                                        tight=True,
                                    ),
                                    width=46,
                                    height=46,
                                    border_radius=14,
                                    bgcolor=p["accent_soft"],
                                    alignment=ft.Alignment.CENTER,
                                ),
                                ft.Column(
                                    [
                                        ft.Text(fmt_date(dt_r), size=14, weight=ft.FontWeight.W_600, color=p["text"]),
                                        ft.Text(meta, size=12, color=p["muted"], max_lines=2, overflow=ft.TextOverflow.ELLIPSIS),
                                    ],
                                    spacing=2,
                                    expand=True,
                                ),
                                ft.IconButton(
                                    icon=ft.Icons.EDIT_OUTLINED,
                                    icon_color=p["muted"],
                                    icon_size=20,
                                    on_click=lambda e, rec=r: open_record_sheet(rec),
                                ),
                                ft.IconButton(
                                    icon=ft.Icons.DELETE_OUTLINE,
                                    icon_color="#E05263",
                                    icon_size=20,
                                    on_click=make_del_handler(r["start"]),
                                ),
                            ],
                            spacing=8,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        padding=ft.Padding.symmetric(horizontal=12, vertical=10),
                        bgcolor=p["surface"],
                        border_radius=18,
                        border=ft.Border.all(1, p["border"]),
                        shadow=card_shadow(p, 0.05, 10, 3),
                    )
                )

        body_items = [cycle_card, cta]
        if reminder_banner:
            body_items.append(reminder_banner)
        body_items.extend(
            [
                metrics_grid,
                ft.Text(t("history"), size=17, weight=ft.FontWeight.BOLD, color=p["text"]),
                *history_cards,
            ]
        )

        return ft.Column(
            [
                hero,
                ft.Container(
                    content=ft.Column(body_items, spacing=14),
                    padding=ft.Padding.only(left=16, right=16, top=16, bottom=24),
                ),
            ],
            spacing=0,
        )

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
                    bg, fg = p["pred"], p["pred_text"]
                elif "ovu" in markers:
                    bg, fg = p["ovu"], p["ovu_text"]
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
        details = [fmt_date(parse_date(selected_day_str))]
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
                            ft.IconButton(ft.Icons.CHEVRON_LEFT, icon_color=p["accent"], on_click=lambda e: shift(-1)),
                            ft.Text(
                                f"{t('months')[view_month.month]} {view_month.year}",
                                size=19,
                                weight=ft.FontWeight.BOLD,
                                color=p["text"],
                            ),
                            ft.IconButton(ft.Icons.CHEVRON_RIGHT, icon_color=p["accent"], on_click=lambda e: shift(1)),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    ft.Row(
                        [
                            ft.Container(
                                content=ft.Text(w, size=11, color=p["muted"], weight=ft.FontWeight.W_600),
                                expand=True,
                                alignment=ft.Alignment.CENTER,
                            )
                            for w in t("weekdays")
                        ]
                    ),
                    *weeks,
                    ft.Row(
                        [
                            ft.Text(f"● {t('legend_period')}", size=11, color=p["period"], weight=ft.FontWeight.W_600),
                            ft.Text(f"● {t('legend_pred')}", size=11, color=p["accent"], weight=ft.FontWeight.W_600),
                            ft.Text(f"● {t('legend_ovu')}", size=11, color=p["ovu_text"], weight=ft.FontWeight.W_600),
                            ft.Text(f"• {t('legend_log')}", size=11, color=p["accent"], weight=ft.FontWeight.W_600),
                        ],
                        spacing=12,
                        wrap=True,
                    ),
                    ft.Container(
                        content=ft.Column(
                            [ft.Text(x, size=13, color=p["text"]) for x in details],
                            spacing=4,
                        ),
                        padding=16,
                        bgcolor=p["surface"],
                        border_radius=18,
                        border=ft.Border.all(1, p["border"]),
                        shadow=card_shadow(p, 0.06, 12, 4),
                    ),
                    ft.Button(
                        t("log_btn"),
                        on_click=lambda e: open_record_sheet(),
                        style=ft.ButtonStyle(
                            bgcolor=p["accent"],
                            color="#FFFFFF",
                            padding=ft.Padding.symmetric(vertical=14),
                            shape=ft.RoundedRectangleBorder(radius=18),
                        ),
                    ),
                ],
                spacing=12,
            ),
            padding=ft.Padding.only(left=16, right=16, top=12, bottom=24),
        )

    # --- Вкладка 2: Напоминания и закупки ---
    def build_prep():
        nonlocal remind_days
        p = palette()
        m = get_metrics()
        new_item_field = ft.TextField(label=t("add_item"), expand=True, border_radius=14)
        remind_label = ft.Text(
            f"{t('remind_days_label')}: {remind_days}",
            weight=ft.FontWeight.W_600,
            color=p["text"],
            expand=True,
        )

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
            banner_txt = t("remind_empty")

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
                    border_radius=16,
                    border=ft.Border.all(1, p["border"]),
                )
            )

        return ft.Container(
            content=ft.Column(
                [
                    ft.Text(t("prep_title"), size=22, weight=ft.FontWeight.BOLD, color=p["text"]),
                    ft.Container(
                        content=ft.Row(
                            [
                                ft.Icon(ft.Icons.SHOPPING_BAG_OUTLINED, color=p["accent"]),
                                ft.Text(banner_txt, size=13, color=p["text"], expand=True),
                            ],
                            spacing=10,
                        ),
                        padding=14,
                        bgcolor=p["accent_soft"],
                        border_radius=18,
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
                                            icon_color=p["accent"],
                                            on_click=make_remind_handler(-1),
                                        ),
                                        ft.IconButton(
                                            ft.Icons.ADD_CIRCLE_OUTLINE,
                                            icon_color=p["accent"],
                                            on_click=make_remind_handler(1),
                                        ),
                                    ],
                                    spacing=0,
                                    tight=True,
                                ),
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        ),
                        padding=ft.Padding.symmetric(horizontal=14, vertical=8),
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
                                style=ft.ButtonStyle(
                                    bgcolor=p["accent"],
                                    color="#FFFFFF",
                                    shape=ft.RoundedRectangleBorder(radius=14),
                                    padding=ft.Padding.symmetric(horizontal=18, vertical=14),
                                ),
                            ),
                        ],
                        spacing=8,
                    ),
                    *items_ui,
                    ft.TextButton(t("reset_checks"), on_click=reset_supplies),
                ],
                spacing=12,
            ),
            padding=ft.Padding.only(left=16, right=16, top=16, bottom=24),
        )

    # --- Вкладка 3: Настройки ---
    def build_settings():
        nonlocal lang, theme_mode_key, palette_key, pin_code, discreet_mode, unlocked
        p = palette()
        pin_field = ft.TextField(
            label=t("pin_label"),
            value=pin_code,
            password=True,
            keyboard_type=ft.KeyboardType.NUMBER,
            max_length=6,
            border_radius=14,
        )
        backup_field = ft.TextField(
            label=t("backup"),
            value=json.dumps(records, ensure_ascii=False, indent=2),
            multiline=True,
            min_lines=4,
            max_lines=7,
            border_radius=14,
        )
        status = ft.Text("", size=12, color="#10B981")

        def make_lang_handler(new_lang: str):
            async def _set(e):
                nonlocal lang
                lang = new_lang
                await prefs.set(STORAGE_LANG, lang)
                render()
            return _set

        def make_theme_handler(new_theme: str):
            async def _set(e):
                nonlocal theme_mode_key
                theme_mode_key = new_theme
                await prefs.set(STORAGE_THEME, theme_mode_key)
                render()
            return _set

        def make_palette_handler(new_key: str):
            async def _set(e):
                nonlocal palette_key
                palette_key = new_key
                await prefs.set(STORAGE_PALETTE, palette_key)
                render()
            return _set

        palette_cards = []
        for pk in PALETTE_ORDER:
            meta = THEMES[pk]
            sw = meta[theme_mode_key]
            is_active = pk == palette_key
            palette_cards.append(
                ft.Container(
                    content=ft.Row(
                        [
                            ft.Container(
                                width=26,
                                height=26,
                                border_radius=13,
                                gradient=ft.LinearGradient(
                                    begin=ft.Alignment.TOP_LEFT,
                                    end=ft.Alignment.BOTTOM_RIGHT,
                                    colors=[meta["day"]["hero_start"], meta["day"]["hero_end"]],
                                ),
                                content=(
                                    ft.Icon(ft.Icons.CHECK, size=14, color="#FFFFFF")
                                    if is_active
                                    else None
                                ),
                                alignment=ft.Alignment.CENTER,
                            ),
                            ft.Text(
                                meta[lang],
                                size=13,
                                weight=ft.FontWeight.W_600 if is_active else ft.FontWeight.NORMAL,
                                color=p["text"],
                            ),
                        ],
                        spacing=8,
                        tight=True,
                    ),
                    padding=ft.Padding.symmetric(horizontal=12, vertical=9),
                    bgcolor=p["accent_soft"] if is_active else p["surface"],
                    border_radius=18,
                    border=ft.Border.all(2 if is_active else 1, p["accent"] if is_active else p["border"]),
                    on_click=make_palette_handler(pk),
                )
            )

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
                status.color = "#E05263"
            page.update()

        return ft.Container(
            content=ft.Column(
                [
                    ft.Text(t("tab_settings"), size=22, weight=ft.FontWeight.BOLD, color=p["text"]),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text(t("palette_label"), size=14, weight=ft.FontWeight.W_600, color=p["text"]),
                                ft.Row(palette_cards, wrap=True, spacing=8, run_spacing=8),
                                ft.Divider(color=p["border"]),
                                ft.Text(t("mode_label"), size=13, color=p["muted"]),
                                ft.Row(
                                    [
                                        ft.Button(
                                            t("theme_day"),
                                            icon=ft.Icons.LIGHT_MODE_OUTLINED,
                                            on_click=make_theme_handler("day"),
                                            style=ft.ButtonStyle(
                                                bgcolor=p["accent"] if theme_mode_key == "day" else p["surface_alt"],
                                                color="#FFFFFF" if theme_mode_key == "day" else p["text"],
                                                shape=ft.RoundedRectangleBorder(radius=14),
                                            ),
                                            expand=True,
                                        ),
                                        ft.Button(
                                            t("theme_night"),
                                            icon=ft.Icons.DARK_MODE_OUTLINED,
                                            on_click=make_theme_handler("night"),
                                            style=ft.ButtonStyle(
                                                bgcolor=p["accent"] if theme_mode_key == "night" else p["surface_alt"],
                                                color="#FFFFFF" if theme_mode_key == "night" else p["text"],
                                                shape=ft.RoundedRectangleBorder(radius=14),
                                            ),
                                            expand=True,
                                        ),
                                    ],
                                    spacing=10,
                                ),
                                ft.Text(t("lang_label"), size=13, color=p["muted"]),
                                ft.Row(
                                    [
                                        ft.Button(
                                            "RU",
                                            on_click=make_lang_handler("ru"),
                                            style=ft.ButtonStyle(
                                                bgcolor=p["accent"] if lang == "ru" else p["surface_alt"],
                                                color="#FFFFFF" if lang == "ru" else p["text"],
                                                shape=ft.RoundedRectangleBorder(radius=14),
                                            ),
                                            expand=True,
                                        ),
                                        ft.Button(
                                            "EN",
                                            on_click=make_lang_handler("en"),
                                            style=ft.ButtonStyle(
                                                bgcolor=p["accent"] if lang == "en" else p["surface_alt"],
                                                color="#FFFFFF" if lang == "en" else p["text"],
                                                shape=ft.RoundedRectangleBorder(radius=14),
                                            ),
                                            expand=True,
                                        ),
                                    ],
                                    spacing=10,
                                ),
                            ],
                            spacing=10,
                        ),
                        padding=16,
                        bgcolor=p["surface"],
                        border_radius=20,
                        border=ft.Border.all(1, p["border"]),
                        shadow=card_shadow(p, 0.06, 12, 4),
                    ),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text(t("privacy"), size=14, weight=ft.FontWeight.W_600, color=p["text"]),
                                discreet_sw,
                                pin_field,
                                ft.Button(
                                    t("save"),
                                    on_click=save_privacy,
                                    style=ft.ButtonStyle(
                                        bgcolor=p["accent"],
                                        color="#FFFFFF",
                                        shape=ft.RoundedRectangleBorder(radius=14),
                                    ),
                                ),
                            ],
                            spacing=10,
                        ),
                        padding=16,
                        bgcolor=p["surface"],
                        border_radius=20,
                        border=ft.Border.all(1, p["border"]),
                        shadow=card_shadow(p, 0.06, 12, 4),
                    ),
                    ft.Container(
                        content=ft.Column(
                            [
                                backup_field,
                                ft.Button(
                                    t("restore"),
                                    on_click=restore_json,
                                    style=ft.ButtonStyle(
                                        bgcolor=p["surface_alt"],
                                        color=p["text"],
                                        shape=ft.RoundedRectangleBorder(radius=14),
                                    ),
                                ),
                                status,
                            ],
                            spacing=10,
                        ),
                        padding=16,
                        bgcolor=p["surface"],
                        border_radius=20,
                        border=ft.Border.all(1, p["border"]),
                        shadow=card_shadow(p, 0.06, 12, 4),
                    ),
                ],
                spacing=14,
            ),
            padding=ft.Padding.only(left=16, right=16, top=16, bottom=24),
        )

    def switch_tab(idx: int):
        nonlocal current_tab
        current_tab = idx
        render()

    def on_nav_change(e):
        nonlocal current_tab
        current_tab = int(e.control.selected_index)
        render()

    def render():
        sync_page_meta()
        p = palette()
        page.controls.clear()
        if not unlocked:
            page.navigation_bar = None
            page.add(ft.SafeArea(build_lock()))
            page.update()
            return

        tabs = [build_today, build_calendar, build_prep, build_settings]
        content = tabs[current_tab]()

        page.navigation_bar = ft.NavigationBar(
            selected_index=current_tab,
            bgcolor=p["nav_bg"],
            indicator_color=p["accent_soft"],
            on_change=on_nav_change,
            destinations=[
                ft.NavigationBarDestination(
                    icon=ft.Icons.FAVORITE_OUTLINE,
                    selected_icon=ft.Icons.FAVORITE,
                    label=t("tab_today"),
                ),
                ft.NavigationBarDestination(
                    icon=ft.Icons.CALENDAR_MONTH_OUTLINED,
                    selected_icon=ft.Icons.CALENDAR_MONTH,
                    label=t("tab_calendar"),
                ),
                ft.NavigationBarDestination(
                    icon=ft.Icons.SHOPPING_BAG_OUTLINED,
                    selected_icon=ft.Icons.SHOPPING_BAG,
                    label=t("tab_prep"),
                ),
                ft.NavigationBarDestination(
                    icon=ft.Icons.TUNE,
                    selected_icon=ft.Icons.TUNE,
                    label=t("tab_settings"),
                ),
            ],
        )

        page.add(ft.SafeArea(content))
        page.update()

    render()


ft.run(main)
