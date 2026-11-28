
import re

from core.processor import TextProcessor
from core.learning import AmirLearning


class AmirBrain:

    def __init__(self):
        self.processor = TextProcessor()
        self.learning = AmirLearning()

        self.commands = {
            "open_app": [
                "باز کن", "بازش کن", "اجرا کن",
                "اجراش کن", "بالا بیار", "راه بنداز",
            ],
            "volume_down": [
                "صدا رو کم کن", "صدا را کم کن",
                "صدا کم کن", "کم کن صدا",
                "ولوم رو کم کن", "ولوم را کم کن",
            ],
            "volume_up": [
                "صدا رو زیاد کن", "صدا را زیاد کن",
                "صدا زیاد کن", "زیاد کن صدا",
                "ولوم رو زیاد کن", "ولوم را زیاد کن",
            ],
            "close_window": [
                "این صفحه رو ببند", "این صفحه را ببند",
                "این پنجره رو ببند", "این پنجره را ببند",
                "پنجره فعال رو ببند", "پنجره فعال را ببند",
                "ببند"
            ],
            "search_web": [
                "سرچ کن", "جستجو کن", "جست و جو کن",
                "سرچ", "بگرد",
            ],
        }

    def result(self, success, intent, message, target=None, extra=None):
        return {
            "success": success,
            "intent": intent,
            "target": target,
            "message": message,
            "extra": extra,
        }

    def process(self, raw_text):
        text = self.processor.normalize(raw_text)

        if not re.match(r"^امیر(?:\s|$)", text):
            return self.result(
                False, "unknown", "این فرمان خطاب به امیر نیست."
            )

        command = re.sub(r"^امیر(?=\s|$)\s*", "", text).strip()

        if not command:
            return self.result(
                False, "unknown", "بله، چه کاری انجام دهم؟"
            )

        # آموزش واژه جدید:
        # امیر یاد بگیر vscode مساوی است با کد
        learn_match = re.match(
            r"^یاد بگیر\s+(.+?)\s+(?:مساوی است با|یعنی|معادل است با)\s+(.+)$",
            command
        )

        if learn_match:
            app_name = learn_match.group(1).strip()
            alias = learn_match.group(2).strip()

            success, message = self.learning.add_word(alias, app_name)

            return self.result(
                success, "learning", message
            )

        # نمایش آموزش‌ها
        if command in (
            "آموزش هام رو نشون بده",
            "آموزش های من",
            "آموزش ها",
            "یادگیری هام رو نشون بده",
        ):
            return self.result(
                True, "show_learning", "فهرست آموزش‌ها"
            )

        intent = self.detect_intent(command)

        if intent is None:
            return self.result(
                False, "unknown", "متوجه نوع درخواست نشدم."
            )

        target = None

        if intent == "open_app":
            target = self.extract_app(command)

            if not target:
                return self.result(
                    False, intent, "نام برنامه مشخص نیست."
                )

            # بررسی حافظه یادگیری
            learned_target = self.learning.get_target(target)

            if learned_target:
                target = learned_target

        elif intent == "search_web":
            target = self.processor.extract_search_query(command)

            if not target:
                return self.result(
                    False, intent, "موضوع جستجو مشخص نیست."
                )

        return self.result(
            True, intent, "فرمان با موفقیت تشخیص داده شد.", target
        )

    def detect_intent(self, command):
        command = self.processor.normalize(command)

        priorities = [
            "volume_down",
            "volume_up",
            "close_window",
            "search_web",
            "open_app",
        ]

        for intent in priorities:
            for keyword in self.commands[intent]:
                if keyword in command:
                    return intent

        return None

    def extract_app(self, command):
        text = command

        for keyword in self.commands["open_app"]:
            text = text.replace(keyword, " ")

        return self.processor.clean_target(text).strip()
