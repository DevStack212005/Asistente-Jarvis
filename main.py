import json
from vosk import Model, KaldiRecognizer

from core.listener import start_stream, q
from core.wakeword import detect
from core.speak import speak
from core.actions import run
from ai.brain import think
from memory.memory import add, get
from config import MODEL_PATH

# 🎧 cargar modelo
model = Model(MODEL_PATH)
rec = KaldiRecognizer(model, 16000)

def main():

    speak("Jarvis iniciado y en línea")

    stream = start_stream()
    active = False

    while True:

        try:
            data = q.get()

            if rec.AcceptWaveform(data):
                result = json.loads(rec.Result())
                text = result.get("text", "")

                if not text:
                    continue

                print("🎧:", text)

                # 🧠 WAKE WORD
                if not active:
                    if detect(text):
                        speak("Sí, dime")
                        active = True
                    continue

                # 🧠 MEMORIA
                add(text)

                # 🤖 IA
                response = think(text, get())
                print("IA:", response)

                # ⚙️ ACCIONES
                if "[ACTION]" in response:
                    action = response.replace("[ACTION]", "").strip()
                    result = run(action)
                    speak(result)
                else:
                    speak(response)

                active = False

        except Exception as e:
            print("ERROR MAIN:", e)
            speak("Hubo un error, pero sigo funcionando")

if __name__ == "__main__":
    main()