from core.brain import AmirBrain
from voice.listener import VoiceListener
from actions.windows import WindowsActions
from PySide6.QtWidgets import QMessageBox, QInputDialog
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QFrame, QLabel,
    QPushButton, QLineEdit, QVBoxLayout,
    QHBoxLayout, QScrollArea, QSizePolicy
)
from PySide6.QtCore import Qt

from gui.style import STYLESHEET


class AmirWindow(QMainWindow):
    def handle_voice_command(self, command):
        self.command_input.setText(command)
        self.send_command()


    def handle_voice_error(self, error):
        self.add_message(
            "AMIR AI",
            f"مشکل در سیستم تشخیص صدا: {error}",
            False
        )

    def closeEvent(self, event):
        if hasattr(self, "voice_listener"):
            self.voice_listener.stop()
            self.voice_listener.wait(3000)

        event.accept()

    def __init__(self):
        super().__init__()
        self.brain = AmirBrain()
        self.actions = WindowsActions()

        self.voice_listener = VoiceListener(self)
        self.voice_listener.command_received.connect(
            self.handle_voice_command
        )
        self.voice_listener.error_occurred.connect(
            self.handle_voice_error
        )
        self.voice_listener.start()

        self.setWindowTitle("Amir AI | Neural Interface")
        self.resize(1250, 780)
        self.setMinimumSize(950, 620)

        self.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.setStyleSheet(STYLESHEET)

        self.setup_ui()

    # -------------------------
    # Main UI
    # -------------------------

    def setup_ui(self):

        central = QWidget()
        central.setObjectName("Central")
        self.setCentralWidget(central)

        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        sidebar = self.create_sidebar()
        content = self.create_main_content()

        main_layout.addWidget(sidebar)
        main_layout.addWidget(content, 1)

    # -------------------------
    # Sidebar - LEFT
    # -------------------------

    def create_sidebar(self):

        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(235)

        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(18, 28, 18, 22)
        layout.setSpacing(13)

        logo = QLabel("AMIR AI")
        logo.setObjectName("Logo")

        subtitle = QLabel("NEURAL INTERFACE")
        subtitle.setObjectName("Subtitle")

        layout.addWidget(logo)
        layout.addWidget(subtitle)
        layout.addSpacing(25)

        section = QLabel("NAVIGATION")
        section.setObjectName("Muted")
        layout.addWidget(section)

        navigation = [
            ("◈   Dashboard", "dashboard"),
            ("⌘   Commands", "commands"),
            ("◷   History", "history"),
            ("⚙   Settings", "settings"),
        ]

        for title, page in navigation:

            button = QPushButton(title)
            button.setObjectName("NavButton")

            button.clicked.connect(
                lambda checked=False, p=page:
                self.change_page(p)
            )

            layout.addWidget(button)

        layout.addStretch()

        system_panel = QFrame()
        system_panel.setObjectName("Panel")

        system_layout = QVBoxLayout(system_panel)

        title = QLabel("SYSTEM STATUS")
        title.setObjectName("Subtitle")

        status = QLabel("●  SYSTEM ONLINE")
        status.setStyleSheet(
            "color: #55DDB0; font-weight: bold;"
        )

        version = QLabel("AMIR AI  |  V1.0")
        version.setObjectName("Muted")

        system_layout.addWidget(title)
        system_layout.addWidget(status)
        system_layout.addWidget(version)

        layout.addWidget(system_panel)

        return sidebar

    # -------------------------
    # Main Content
    # -------------------------

    def create_main_content(self):

        container = QWidget()

        layout = QVBoxLayout(container)
        layout.setContentsMargins(28, 20, 28, 22)
        layout.setSpacing(18)

        layout.addWidget(self.create_header())

        self.page_title = QLabel("داشبورد")
        self.page_title.setObjectName("SectionTitle")

        self.page_description = QLabel(
            "مرکز ارتباط و کنترل Amir AI"
        )
        self.page_description.setObjectName("Muted")

        layout.addWidget(self.page_title)
        layout.addWidget(self.page_description)

        self.chat_area = self.create_chat_area()
        layout.addWidget(self.chat_area, 1)

        layout.addWidget(self.create_command_input())

        return container

    # -------------------------
    # Header
    # -------------------------

    def create_header(self):

        header = QFrame()
        header.setObjectName("Header")
        header.setFixedHeight(65)

        layout = QHBoxLayout(header)
        layout.setContentsMargins(15, 5, 15, 5)

        title = QLabel("AMIR AI / CONTROL CENTER")
        title.setObjectName("Subtitle")

        layout.addWidget(title)
        layout.addStretch()

        self.status_label = QLabel("●  SYSTEM ONLINE")
        self.status_label.setObjectName("Status")

        layout.addWidget(self.status_label)

        return header

    # -------------------------
    # Chat Area
    # -------------------------

    def create_chat_area(self):

        frame = QFrame()
        frame.setObjectName("ChatArea")

        layout = QVBoxLayout(frame)
        layout.setContentsMargins(22, 20, 22, 20)
        layout.setSpacing(15)

        header = QHBoxLayout()

        title = QLabel("محیط ارتباط با امیر")
        title.setStyleSheet(
            "font-size: 16px; font-weight: bold;"
            "color: #C8A4FF;"
        )

        subtitle = QLabel("AI COMMAND CENTER")
        subtitle.setObjectName("Subtitle")

        header.addWidget(title)
        header.addStretch()
        header.addWidget(subtitle)

        layout.addLayout(header)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)

        self.messages_widget = QWidget()

        self.messages_layout = QVBoxLayout(
            self.messages_widget
        )

        self.messages_layout.setAlignment(
            Qt.AlignmentFlag.AlignTop
        )

        self.messages_layout.setSpacing(16)

        self.add_message(
            "AMIR AI",
            "سیستم آماده دریافت دستورات شماست.",
            False
        )

        self.scroll.setWidget(self.messages_widget)

        layout.addWidget(self.scroll, 1)

        return frame

    # -------------------------
    # Message Bubble
    # -------------------------

    def add_message(self, sender, message, is_user):

        bubble = QFrame()

        if is_user:
            bubble.setStyleSheet("""
                QFrame {
                    background-color: rgba(75, 43, 112, 190);
                    border: 1px solid #9461CC;
                    border-radius: 14px;
                }
            """)
        else:
            bubble.setStyleSheet("""
                QFrame {
                    background-color: rgba(35, 24, 53, 220);
                    border: 1px solid #65468A;
                    border-radius: 14px;
                }
            """)

        bubble.setMaximumWidth(650)
        bubble.setSizePolicy(
            QSizePolicy.Policy.Maximum,
            QSizePolicy.Policy.Preferred
        )

        bubble_layout = QVBoxLayout(bubble)
        bubble_layout.setContentsMargins(16, 12, 16, 12)

        name = QLabel(sender)
        name.setStyleSheet(
            "color: #C29AFF; font-size: 11px;"
            "font-weight: bold; border: none;"
        )

        text = QLabel(message)
        text.setWordWrap(True)
        text.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )

        text.setStyleSheet(
            "color: #EDE5FC; font-size: 13px;"
            "border: none;"
        )

        bubble_layout.addWidget(name)
        bubble_layout.addWidget(text)

        row = QHBoxLayout()

        if is_user:
            row.addStretch()
            row.addWidget(bubble)
        else:
            row.addWidget(bubble)
            row.addStretch()

        self.messages_layout.addLayout(row)

        self.scroll.verticalScrollBar().setValue(
            self.scroll.verticalScrollBar().maximum()
        
        )

    # -------------------------
    # Command Input
    # -------------------------

    def create_command_input(self):

        frame = QFrame()
        frame.setObjectName("Panel")

        layout = QHBoxLayout(frame)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(10)

        self.command_input = QLineEdit()

        self.command_input.setPlaceholderText(
            "دستور خود را برای امیر بنویسید..."
        )

        self.command_input.returnPressed.connect(
            self.send_command
        )

        mic_button = QPushButton("🎙")
        mic_button.setFixedWidth(48)
        mic_button.setEnabled(False)
        mic_button.setToolTip(
            "دریافت صدا در نسخه آینده"
        )

        send_button = QPushButton("ارسال  ➤")
        send_button.setObjectName("PrimaryButton")
        send_button.clicked.connect(self.send_command)

        layout.addWidget(self.command_input, 1)
        layout.addWidget(mic_button)
        layout.addWidget(send_button)

        return frame

    # -------------------------
    # Actions
    # -------------------------


    def manage_learning(self):
        learning = self.brain.learning
        words = learning.get_all()

        if not words:
            QMessageBox.information(
                self,
                "حافظه امیر",
                "هنوز هیچ آموزشی ثبت نشده است."
            )
            return

        items = [
            f"{alias}  ←  {target}"
            for alias, target in words.items()
        ]

        selected, ok = QInputDialog.getItem(
            self,
            "حافظه یادگیری",
            "آموزشی را برای ویرایش یا حذف انتخاب کن:",
            items,
            0,
            False
        )

        if not ok or not selected:
            return

        alias = selected.split("  ←  ", 1)[0]

        action, ok = QInputDialog.getItem(
            self,
            "مدیریت آموزش",
            f"عملیات برای «{alias}»:",
            ["ویرایش", "حذف"],
            0,
            False
        )

        if not ok:
            return

        if action == "حذف":
            answer = QMessageBox.question(
                self,
                "حذف آموزش",
                f"آیا آموزش «{alias}» حذف شود؟",
                QMessageBox.StandardButton.Yes |
                QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No
            )

            if answer == QMessageBox.StandardButton.Yes:
                success, message = learning.delete_word(alias)
                self.add_message("AMIR AI", message, False)

        elif action == "ویرایش":
            old_target = learning.get_target(alias)

            new_alias, ok = QInputDialog.getText(
                self,
                "ویرایش نام",
                "نام مستعار جدید:",
                text=alias
            )

            if not ok:
                return

            new_target, ok = QInputDialog.getText(
                self,
                "ویرایش برنامه",
                "نام اصلی برنامه:",
                text=old_target
            )

            if not ok:
                return

            success, message = learning.edit_word(
                alias,
                new_alias,
                new_target
            )

            self.add_message("AMIR AI", message, False)


    def send_command(self):
        command = self.command_input.text().strip()

        if not command:
            return

        self.add_message("YOU", command, True)

        result = self.brain.process(command)

        if not result["success"]:
            self.add_message("AMIR AI", result["message"], False)
            self.command_input.clear()
            return

        intent = result["intent"]
        target = result["target"]
        if intent == "learning":
            self.add_message("AMIR AI", result["message"], False)
            self.command_input.clear()
            return

        if intent == "show_learning":
            self.manage_learning()
            self.command_input.clear()
            return

        try:
            if intent == "open_app":
                success, message = self.actions.open_app(target)

            elif intent == "volume_down":
                success, message = self.actions.change_volume("down")

            elif intent == "volume_up":
                success, message = self.actions.change_volume("up")

            elif intent == "close_window":
                answer = QMessageBox.question(
                    self,
                    "تأیید بستن پنجره",
                    "آیا مطمئنی می‌خواهی پنجره فعال بسته شود؟",
                    QMessageBox.StandardButton.Yes |
                    QMessageBox.StandardButton.No,
                    QMessageBox.StandardButton.No
                )

                if answer == QMessageBox.StandardButton.Yes:
                    success, message = self.actions.close_active_window()
                else:
                    success = False
                    message = "عملیات بستن پنجره لغو شد."

            elif intent == "search_web":
                success, message = self.actions.search_web(target)

            else:
                success = False
                message = "این دستور هنوز پشتیبانی نمی‌شود."

        except Exception as error:
            success = False
            message = f"خطا هنگام اجرای دستور: {error}"

        self.add_message("AMIR AI", message, False)
        self.command_input.clear()
