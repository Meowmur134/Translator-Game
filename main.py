import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from deep_translator import GoogleTranslator
import random

points = 0
mistakes = 0

levels = {
    1: ["кот", "собака", "дом", "зеленый", "солнце"],
    2: ["загадочный", "удачливый", "освещать", "убеждать", "открывать"],
    3: ["меланхолия", "тайный", "обострять", "какофония", "вездесущий"]
}

print("Выберите уровень сложности: 1-Лёгкий; 2-Средний; 3-Сложный")
user_level = int(input())

def transcriber(user_level):

    global points, mistakes
    word = random.choice(levels[user_level])
    levels[user_level].remove(word)
    print(word)
    print("Переведите это слово на английский язык")
    print("Говорите...")
    duration = 5  # секунды записи
    sample_rate = 44100

    recording = sd.rec(
    int(duration * sample_rate), # длительность записи в сэмплах
    samplerate=sample_rate,      # частота дискретизации
    channels=1,                  # 1 — это моно
    dtype="int16")               # формат аудиоданных
    sd.wait()  # ждём завершения записи

    wav.write("output.wav", sample_rate, recording)
    print("Запись завершена, теперь распознаём...")
    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language="en-EN")
        text = text.lower()
        print("Вы сказали:", text)

        translation = GoogleTranslator(source = 'en', target = 'ru').translate(text)  # здесь 'en' — это английский
        translation = translation.lower()

        if translation == word:
            print("Молодец! Ты правильно перевел слово!")
            points += 1
            print("+ 1 балл")
        else:
            print("Вы неправильно перевели слово")
            mistakes += 1

    except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
        print("Не удалось распознать речь. Что-то пошло не так")
        
    except sr.RequestError as e:             # - если нет интернета или API недоступен
        print(f"Ошибка сервиса: {e}")

while mistakes < 3 and levels[user_level]:
    transcriber(user_level)
    if levels[user_level]:
        input("Нажмите Enter для следующего слова...")

if mistakes >= 3:
    print("💀Game Over! Вы совершили 3 ошибки💀")
else:
    print("🎇Вау! Вы настоящий знаток английского языка!🎇")

print("Количество баллов:", points)
print("Количество ошибок:", mistakes)