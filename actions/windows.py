
import os
import shutil
import subprocess
import webbrowser
import winreg
from pathlib import Path
from urllib.parse import quote_plus
import ctypes


class WindowsActions:

    APP_ALIASES = {
        "vs code": "code",
        "vscode": "code",
        "visual studio code": "code",
        "کد": "code",
        "نوت پد": "notepad",
        "notepad": "notepad",
        "ماشین حساب": "calc",
        "calculator": "calc",
        "کروم": "chrome",
        "گوگل کروم": "chrome",
        "chrome": "chrome",
        "فایرفاکس": "firefox",
        "firefox": "firefox",
        "تلگرام": "telegram",
        "telegram": "telegram",
        "پایتون": "python",
        "python": "python",
        "فایل اکسپلورر": "explorer",
        "اکسپلورر": "explorer",
        "explorer": "explorer",
    }

    def __init__(self):
        self.start_menu_paths = [
            Path(os.environ.get("APPDATA", "")) /
            "Microsoft/Windows/Start Menu/Programs",

            Path(os.environ.get("PROGRAMDATA", "")) /
            "Microsoft/Windows/Start Menu/Programs",
        ]

    def open_app(self, app_name):
        name = app_name.strip().lower()
        name = self.APP_ALIASES.get(name, name)

        # ابتدا بررسی مسیرهای اجرایی ویندوز
        executable = shutil.which(name)

        if executable:
            subprocess.Popen([executable])
            return True, f"برنامه {app_name} باز شد."

        # بررسی کلیدهای App Paths در رجیستری
        app_path = self.find_in_registry(name)

        if app_path:
            subprocess.Popen([app_path])
            return True, f"برنامه {app_name} باز شد."

        # جستجو در میان‌برهای منوی Start
        shortcut = self.find_shortcut(name)

        if shortcut:
            os.startfile(str(shortcut))
            return True, f"برنامه {app_name} باز شد."

        return False, f"برنامه «{app_name}» پیدا نشد."

    def find_in_registry(self, name):
        registry_paths = [
            (winreg.HKEY_CURRENT_USER,
             r"Software\Microsoft\Windows\CurrentVersion\App Paths"),

            (winreg.HKEY_LOCAL_MACHINE,
             r"Software\Microsoft\Windows\CurrentVersion\App Paths"),

            (winreg.HKEY_LOCAL_MACHINE,
             r"Software\WOW6432Node\Microsoft\Windows\CurrentVersion\App Paths"),
        ]

        for root, base_path in registry_paths:
            try:
                with winreg.OpenKey(root, base_path) as key:
                    index = 0

                    while True:
                        try:
                            subkey_name = winreg.EnumKey(key, index)
                            index += 1

                            if Path(subkey_name).stem.lower() != name:
                                continue

                            with winreg.OpenKey(key, subkey_name) as app_key:
                                value, _ = winreg.QueryValueEx(app_key, "")

                            value = os.path.expandvars(value.strip('"'))

                            if Path(value).is_file():
                                return value

                        except OSError:
                            break

            except OSError:
                continue

        return None

    def find_shortcut(self, name):
        for folder in self.start_menu_paths:
            if not folder.exists():
                continue

            try:
                for shortcut in folder.rglob("*.lnk"):
                    if shortcut.stem.lower() == name:
                        return shortcut
            except OSError:
                continue

        return None

    def change_volume(self, direction):
        if direction == "up":
            key = 0xAF
        else:
            key = 0xAE

        ctypes.windll.user32.keybd_event(key, 0, 0, 0)
        ctypes.windll.user32.keybd_event(key, 0, 2, 0)

        if direction == "up":
            return True, "صدای سیستم افزایش پیدا کرد."

        return True, "صدای سیستم کاهش پیدا کرد."

    def close_active_window(self):
        user32 = ctypes.windll.user32

        # Alt + F4
        user32.keybd_event(0x12, 0, 0, 0)
        user32.keybd_event(0x73, 0, 0, 0)
        user32.keybd_event(0x73, 0, 2, 0)
        user32.keybd_event(0x12, 0, 2, 0)

        return True, "فرمان بستن پنجره ارسال شد."

    def search_web(self, query):
        if not query.strip():
            return False, "موضوع جستجو مشخص نیست."

        url = "https://www.google.com/search?q=" + quote_plus(query)
        opened = webbrowser.open(url)

        if opened:
            return True, f"نتایج جستجوی «{query}» در مرورگر باز شد."

        return False, "مرورگر باز نشد."
