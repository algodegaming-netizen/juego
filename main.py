# sistema interactivo de evaluación oral con procesamiento de audio en tiempo real

import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random
import time

sample_rate = 44100
duration = 5
max_errors = 3
score = 0
errors = 0

words_by_level = {
    "easy": ["martillo", "lugar", "mano", "dedo", "pollo", "cocina", "árbol"],
    "medium": ["vecindad", "telefono", "palmera", "mediano"],
    "hard": ["cacatúa", "alfombra", "tela", "estuche", "fibra de carbono", "difícil"],
    "imposible": ["visionario", "alto colesterol", "el dia de hoy", "buenas tardes", "aislante sonoro", "imposible", "oh no cringe"]
}

print("Welcome to Type Answer")
level = input("Choose a difficulty level (easy, medium, hard, imposible): ").lower()
if level == "imposible":
    max_errors -= 1

while level not in words_by_level:
    print("Invalid level. Please choose 'easy', 'medium', 'hard'or imposible.")
    level = input("Choose a difficulty level (easy, medium, hard imposible): ").lower()

word_list = words_by_level[level]
random.shuffle(word_list)

print(f"Verás una palabra en español, tradúcela al inglés y dilo en voz alta. Tienes {max_errors} intentos.")
time.sleep(3)

recognizer = sr.Recognizer()
translator = Translator()

for word in word_list:
    if errors >= max_errors:
        print("Juego terminado. Has cometido demasiados errores.")
        break

    print(f"🔹 Palabra en español: {word}")
    time.sleep(2)

    print("🎤 Grabando tu respuesta...")
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype='int16')
    sd.wait()
    wav.write("user_input.wav", sample_rate, recording)

    try:
        with sr.AudioFile("user_input.wav") as source:
            audio = recognizer.record(source)

        recognised = recognizer.recognize_google(audio, language="en-US").lower()
        print(f"Has dicho: {recognised}")

        translation = translator.translate(word, src='es', dest='en').text.lower()
        print("🔸 Traducción:", translation)

        if recognised == translation:
            score += 1
            print("✔️ Correcto!")
        else:
            errors += 1
            print("❌ Incorrecto.")

    except Exception:
        errors += 1
        print("No reconocimos el audio.")

print(f"\nPuntaje final: {score}")
max_errors += 1