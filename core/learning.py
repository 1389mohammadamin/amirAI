
import json
from pathlib import Path


class AmirLearning:

    def __init__(self):
        self.data_dir = Path(__file__).resolve().parents[1] / "data"
        self.data_file = self.data_dir / "learned_words.json"
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.words = {}
        self.load()

    def normalize(self, text):
        text = str(text).strip().lower()
        text = text.replace("ي", "ی").replace("ك", "ک")
        text = text.replace("‌", " ")
        return " ".join(text.split())

    def load(self):
        if not self.data_file.exists():
            self.save()
            return

        try:
            with open(self.data_file, "r", encoding="utf-8") as file:
                data = json.load(file)
                self.words = data if isinstance(data, dict) else {}
        except (json.JSONDecodeError, OSError):
            self.words = {}

    def save(self):
        self.data_dir.mkdir(parents=True, exist_ok=True)
        temp_file = self.data_file.with_suffix(".tmp")

        with open(temp_file, "w", encoding="utf-8") as file:
            json.dump(self.words, file, ensure_ascii=False, indent=4)

        temp_file.replace(self.data_file)

    def add_word(self, alias, target):
        alias = self.normalize(alias)
        target = self.normalize(target)

        if not alias or not target:
            return False, "نام مستعار و برنامه نباید خالی باشند."

        if alias in self.words:
            return False, "این نام مستعار قبلاً ثبت شده است."

        self.words[alias] = target
        self.save()
        return True, f"«{alias}» برای برنامه «{target}» یاد گرفته شد."

    def edit_word(self, old_alias, new_alias, new_target):
        old_alias = self.normalize(old_alias)
        new_alias = self.normalize(new_alias)
        new_target = self.normalize(new_target)

        if old_alias not in self.words:
            return False, "این آموزش پیدا نشد."

        if not new_alias or not new_target:
            return False, "اطلاعات جدید نباید خالی باشند."

        if new_alias != old_alias and new_alias in self.words:
            return False, "نام مستعار جدید قبلاً ثبت شده است."

        updated = dict(self.words)
        del updated[old_alias]
        updated[new_alias] = new_target
        self.words = updated
        self.save()

        return True, "آموزش با موفقیت ویرایش شد."

    def delete_word(self, alias):
        alias = self.normalize(alias)

        if alias not in self.words:
            return False, "این آموزش پیدا نشد."

        del self.words[alias]
        self.save()
        return True, f"آموزش «{alias}» حذف شد."

    def get_target(self, alias):
        return self.words.get(self.normalize(alias))

    def get_all(self):
        return self.words.copy()
