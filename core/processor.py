
import re


class TextProcessor:

    # -------------------------
    # Normalize Persian Text
    # -------------------------

    def normalize(self, text):

        text = text.strip()

        replacements = {
            "ي": "ی",
            "ك": "ک",
            "‌": " ",
            "ۀ": "ه",
        }

        for old, new in replacements.items():
            text = text.replace(old, new)

        # Remove Arabic diacritics
        text = re.sub(r"[\u064B-\u065F\u0670]", "", text)

        # Normalize punctuation
        text = re.sub(r"[،,!?؟؛;.!]", " ", text)

        # Remove extra spaces
        text = re.sub(r"\s+", " ", text)

        return text.strip()

    # -------------------------
    # Extract Target
    # -------------------------

    def clean_target(self, text):

        fillers = [
            "لطفا",
            "خواهشا",
            "برام",
            "برای من",
            "من میخوام",
            "میخوام",
            "می خواهم",
            "میخواهم",
            "برنامه",
            "اپلیکیشن",
            "نرم افزار",
            "رو",
            "را",
            "کن",
            "کنش",
            "بکن",
        ]

        text = self.normalize(text)

        for word in fillers:
            text = re.sub(
                r"(?<!\S)" + re.escape(word) + r"(?!\S)",
                " ",
                text
            )

        text = re.sub(r"\s+", " ", text)

        return text.strip()

    # -------------------------
    # Extract Search Query
    # -------------------------

    def extract_search_query(self, text):

        text = self.normalize(text)

        patterns = [
            r"سرچ کن",
            r"جستجو کن",
            r"جست و جو کن",
            r"جستجو",
            r"سرچ",
            r"بگرد",
            r"برای من سرچ کن",
            r"برای من جستجو کن",
            r"درباره",
            r"در مورد",
        ]

        for pattern in patterns:
            text = re.sub(
                pattern,
                " ",
                text
            )

        text = re.sub(r"\s+", " ", text)

        return text.strip()

    # -------------------------
    # Remove Assistant Name
    # -------------------------

    def remove_assistant_name(self, text):

        text = self.normalize(text)

        text = re.sub(
            r"^امیر\b",
            "",
            text
        )

        return text.strip()
