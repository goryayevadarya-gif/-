import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random
import time

sample_rate = 44100
duration = 6
max_errors = 3
score = 0
errors = 0

words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"],
    "very hard": ["полковник", "озорной", "хор", "квитанция"]}

print("🎶 Добро пожаловать в нашу игру <<Произноси верно>>!")
print("Выбери уровень сложности: easy / medium / hard / very hard")
level = input(">>> ").strip().lower()

while level not in words_by_level:
    print("❌ Уровень сложности не найден, попробуйте снова")
    level = input(">>> ").strip().lower()

word_list = words_by_level[level]
random.shuffle(word_list)

print(f"\n🆗 уровень сложности: {level.capitalize()}")
print("🕙 Инструкция. Ты увидешь слова на русском, ты должен произнести их на английском!")
time.sleep(6)

recognizer = sr.Recognizer()
translator = Translator()

for word in word_list:
    print(f"\n🙌 Слово: {word}")

    print("Говори...")
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")  
    sd.wait()

    wav.write("output.wav", sample_rate, recording)
    print("Запись завершена, теперь распознаём...")

    try:
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)

        recognizer = recognizer.recognize_google(audio, language="en-US").lower()
        print("⭕ Ты сказал:", recognizer)

        translation = translator.translate(word, scr="ru", dest="en").text.lower()
        print("Перевод:", translation)

        if recognizer == translation:
            score += 1
            print("🟢 Правильно! +1 балл")
        else:
            errors >= 1
            print("\n💔 Игра окончена. Ты произнес 3 раза неверно!")
            break

    except sr.UnknownValueError:
        errors += 1
        print(f"😭 Не удалось распознать речи, ошибок: {errors}/{max_errors}")
        if errors >= 1:
            print("\n💔 Игра окончена. Ты произнес 3 раза неверно!")
            break
    except sr.RequestError as e:
        print(f"🙌 Ошибка сервиса: {e}")
        break

print(f"\n❤️‍🔥 Конец игры! Твой счёт: {score}")