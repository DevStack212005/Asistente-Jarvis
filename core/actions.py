import os
from core.speak import speak

def run(action):

    try:
        a = action.lower()

        # 🌐 Chrome
        if "chrome" in a or "navegador" in a:
            speak("Enseguida, señor")
            os.system('start "" chrome')
            return "Abriendo Chrome"

        # 📄 Word
        if "word" in a or "documento" in a:
            speak("Enseguida, señor")
            os.system('start "" winword')
            return "Abriendo Word"

        # 📊 PowerPoint
        if "powerpoint" in a:
            speak("Enseguida, señor")
            os.system('start "" powerpnt')
            return "Abriendo PowerPoint"

        # 📝 Bloc de notas
        if "notepad" in a or "bloc" in a:
            speak("Enseguida, señor")
            os.system('notepad')
            return "Abriendo Bloc de notas"

        # 🔴 apagar PC
        if "shutdown" in a or "apagar" in a:
            speak("Enseguida, señor. Apagando el sistema")
            os.system("shutdown /s /t 5")
            return "Apagando PC"

        return "Acción no reconocida"

    except Exception as e:
        print("ERROR ACTIONS:", e)
        speak("Hubo un problema al ejecutar la acción")
        return "Error"