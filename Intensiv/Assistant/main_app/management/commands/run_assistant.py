# импортируем из джанго указатель на то, что это джанго команда, а не обычный класс
from django.core.management.base import BaseCommand
from main_app.models import VoiceCommands
import speech_recognition
from utils.voice_engine import speak_thread
class Command(BaseCommand):
    def handle(self, *args, **options):
        print("Асистент запущено")
        recognizer = speech_recognition.Recognizer()
        microphone = speech_recognition.Microphone()
        with microphone as source:
            # включаем шумоподавление 
            recognizer.adjust_for_ambient_noise(source, duration=1)
            print("Слухаю")
            while True:
                try:
                    audio = recognizer.listen(source, timeout=None, phrase_time_limit=5)
                    text = recognizer.recognize_google(audio,language="uk-UA").lower()
                    print(f"Ви сказали: {text}")
                    self.play_commands(text)
                except speech_recognition.UnknownValueError:
                    continue
                except Exception as error:
                    print(error)

    def play_commands(self, text: str):
        text = text.lower().strip()
        # получение всех команд из базы данных
        command_list = VoiceCommands.objects.all()
        for command in command_list:
            if command.keyword.lower() in text:
                speak_thread(command.answer)
                return 
    