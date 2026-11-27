import sys
import json
import queue
import re
import time
from pathlib import Path

import sounddevice as sd
from vosk import Model, KaldiRecognizer
from PySide6.QtCore import QThread, Signal


class VoiceListener(QThread):

    command_received = Signal(str)
    error_occurred = Signal(str)

    SAMPLE_RATE = 16000
    WAKE_TIMEOUT = 7

    def __init__(self, parent=None):
        super().__init__(parent)

        self.running = True
        self.audio_queue = queue.Queue(maxsize=30)

        self.model_path = (
            Path(__file__).resolve().parents[1]
            / "models"
            / "vosk-model-small-fa-0.42"
        )

    def normalize(self, text):
        text = text.replace("ي", "ی")
        text = text.replace("ك", "ک")
        text = text.replace("‌", " ")
        text = re.sub(r"\s+", " ", text)
        return text.strip()

    def run(self):
        try:
            if not self.model_path.exists():
                raise FileNotFoundError(
                    f"مدل فارسی پیدا نشد: {self.model_path}"
                )

            model = Model(str(self.model_path))
            recognizer = KaldiRecognizer(model, self.SAMPLE_RATE)

            awaiting_command = False
            wake_time = 0

            def audio_callback(indata, frames, timing, status):
                if not self.running:
                    return

                try:
                    self.audio_queue.put_nowait(bytes(indata))
                except queue.Full:
                    pass

            with sd.RawInputStream(
                samplerate=self.SAMPLE_RATE,
                blocksize=8000,
                dtype="int16",
                channels=1,
                callback=audio_callback,
            ):
                while self.running:

                    try:
                        audio_data = self.audio_queue.get(timeout=0.2)
                    except queue.Empty:
                        continue

                    if recognizer.AcceptWaveform(audio_data):
                        result = json.loads(recognizer.Result())
                        text = self.normalize(result.get("text", ""))

                        if not text:
                            continue

                        # اگر زمان انتظار فرمان تمام شده باشد
                        if awaiting_command:
                            if time.monotonic() - wake_time > self.WAKE_TIMEOUT:
                                awaiting_command = False

                        # تشخیص کلمه بیدارباش
                        if re.match(r"^امیر(?:\s|$)", text):

                            command = re.sub(
                                r"^امیر\s*",
                                "",
                                text
                            ).strip()

                            if command:
                                self.command_received.emit(
                                    "امیر " + command
                                )
                                awaiting_command = False

                            else:
                                awaiting_command = True
                                wake_time = time.monotonic()

                        # فرمان بعد از شنیدن کلمه بیدارباش
                        elif awaiting_command:
                            self.command_received.emit("امیر " + text)
                            awaiting_command = False

        except Exception as error:
            self.error_occurred.emit(str(error))

    def stop(self):
        self.running = False
