import os
import time
import webbrowser
import speech_recognition as sr
from gtts import gTTS

# --- Função para falar ---
def texto_para_audio(texto):
    tts = gTTS(text=texto, lang="pt")
    tts.save("saida.mp3")
    os.startfile("saida.mp3")  # abre no player padrão do Windows
    time.sleep(3)               # espera o áudio tocar
    os.remove("saida.mp3")      # remove arquivo após tocar

# --- Função para ouvir e transcrever ---
def ouvir():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎙️ Pode falar agora...")
        r.adjust_for_ambient_noise(source, duration=2)  # ajusta ruído
        audio = r.listen(source, timeout=None, phrase_time_limit=None)
    try:
        comando = r.recognize_google(audio, language="pt-BR")
        print("Você disse:", comando)
        return comando.lower()
    except sr.UnknownValueError:
        return "Não entendi"
    except sr.RequestError:
        return "Erro no serviço de reconhecimento"


# --- Função para executar comandos ---
def executar_comando(comando):
    if "youtube" in comando:
        webbrowser.open("https://youtube.com")
        return "Abrindo YouTube"
    elif "facebook" in comando:
        webbrowser.open("https://facebook.com")
        return "Abrindo Facebook"
    elif "wikipedia" in comando or "wikipédia" in comando:
        webbrowser.open("https://pt.wikipedia.org")
        return "Abrindo Wikipédia"
    elif "sair" in comando:
        return "Saindo do programa."
    else:
        return "Comando não reconhecido."

# --- Programa principal ---
if __name__ == "__main__":
    texto_para_audio("Olá! Eu sou sua assistente virtual.")
    while True:
        comando = ouvir()
        resposta = executar_comando(comando)
        texto_para_audio(resposta)
        if "sair" in comando:
            break
