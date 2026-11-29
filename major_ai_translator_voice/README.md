# AI Translator and Voice Reader (Major Project)

Translate text between common languages, generate speech from the translation with gTTS, play it in the browser, and download the MP3. Languages include those in the notes (English, Hindi, Kannada, Tamil, Telugu, Malayalam, and Marathi).

## Run on Windows

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

Requires internet access for translation and speech generation. The translation provider is an unofficial Google Translate client; availability may change. Avoid sensitive text and review important translations.

## Libraries

Streamlit, googletrans, gTTS. Browser playback replaces desktop-only `playsound`, so the app works in Streamlit and can also provide an MP3 download.
