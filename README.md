# Assistente Virtual em Python

Este projeto é uma **assistente virtual** desenvolvida em Python, capaz de:

- Reconhecer comandos de voz em **Português (BR)**
- Executar ações simples como abrir sites (YouTube, Facebook, Wikipédia)
- Responder com voz usando **TTS (Text-to-Speech)**

O objetivo é demonstrar o uso de **Processamento de Linguagem Natural** e automação básica no computador.

---

## 📌 Funcionalidades

- Gravação de áudio até você parar de falar (detecção de silêncio)
- Conversão de voz em texto com **SpeechRecognition**
- Execução de comandos simples (abrir sites)
- Resposta em voz usando **gTTS**
- Comando “sair” encerra a assistente

---

## 🛠️ Pré-requisitos

- Python 3.10+
- Windows (testado)
- Microfone funcionando

---

## 📦 Instalação

1. **Clone o repositório:**

```bash
git clone <URL_DO_SEU_REPOSITORIO>
cd <PASTA_DO_PROJETO>
```

2. **Crie e ative um ambiente virtual (recomendado Anaconda):**

```bash
conda create -n assistente python=3.10 -y
conda activate assistente
```

3. **Instale as dependências:**

```bash
pip install speechrecognition gTTS sounddevice scipy
```

---

## 🚀 Como usar

1. Execute o arquivo principal:

```bash
python assistente.py
```

2. A assistente vai falar:

```
Olá! Eu sou sua assistente virtual.
```

3. Fale um comando, por exemplo:

- “abrir YouTube”
- “abrir Facebook”
- “abrir Wikipédia”

4. Para encerrar, fale:

- “sair”

---

## ⚡ Observações

- A gravação funciona até você parar de falar, sem limite fixo de tempo.
- Ajuste o microfone ou o ambiente se houver muito ruído.
- O player de áudio padrão do Windows é usado para reproduzir respostas de voz.

---

## 📚 Tecnologias utilizadas

- [Python](https://www.python.org/)
- [SpeechRecognition](https://pypi.org/project/SpeechRecognition/)
- [gTTS](https://pypi.org/project/gTTS/)
- [sounddevice](https://pypi.org/project/sounddevice/)
- [scipy](https://pypi.org/project/scipy/)
- [webbrowser](https://docs.python.org/3/library/webbrowser.html)

---

## 👨‍💻 Autor

- Tiago Tavares



