"""Multilingual translator and text-to-speech app based on the class notes."""
import streamlit as st
from googletrans import Translator, LANGUAGES
from gtts import gTTS
from io import BytesIO

LANG_OPTIONS = {
    "English": "en", "Hindi": "hi", "Kannada": "kn", "Tamil": "ta",
    "Telugu": "te", "Malayalam": "ml", "Marathi": "mr", "Bengali": "bn",
    "Gujarati": "gu", "French": "fr", "Spanish": "es", "German": "de",
    "Arabic": "ar", "Japanese": "ja", "Chinese": "zh-cn",
}

st.set_page_config(page_title="AI Translator & Voice", page_icon="🌐", layout="centered")
st.title("🌐 AI Translator & Voice Reader")
st.caption("Major project • translate text and listen to speech, following the googletrans and gTTS examples in your notes.")
st.warning("Translation and voice generation need an internet connection. Avoid entering private or sensitive text.")
left, right = st.columns(2)
with left:
    source = st.selectbox("Translate from", list(LANG_OPTIONS), index=0)
with right:
    target = st.selectbox("Translate to", list(LANG_OPTIONS), index=1)
text = st.text_area("Enter text", height=160, placeholder="Type or paste a sentence here…")

if st.button("Translate", type="primary", disabled=not text.strip()):
    try:
        with st.spinner("Translating…"):
            translator = Translator()
            result = translator.translate(text.strip(), src=LANG_OPTIONS[source], dest=LANG_OPTIONS[target])
        st.session_state["translation"] = result.text
        st.session_state["translation_lang"] = LANG_OPTIONS[target]
        st.session_state["translation_name"] = target
        st.session_state["detected_language"] = LANGUAGES.get(result.src, result.src)
    except Exception as error:
        st.error(f"Translation service could not complete the request. Check your connection and try again. ({type(error).__name__})")

if "translation" in st.session_state:
    st.subheader("Translation")
    st.write(st.session_state["translation"])
    st.caption(f"Source language reported by translator: {st.session_state['detected_language']}")
    if st.button("🔊 Generate speech"):
        try:
            with st.spinner("Creating audio…"):
                audio = BytesIO()
                gTTS(text=st.session_state["translation"], lang=st.session_state["translation_lang"], slow=False).write_to_fp(audio)
            st.session_state["speech_audio"] = audio.getvalue()
        except Exception as error:
            st.error(f"Speech generation failed. Check the selected language and internet connection. ({type(error).__name__})")
    if st.session_state.get("speech_audio"):
        st.audio(st.session_state["speech_audio"], format="audio/mp3")
        st.download_button("Download speech (MP3)", st.session_state["speech_audio"], "translation.mp3", "audio/mpeg")

with st.expander("How it works"):
    st.markdown("1. Select a source and destination language.\n2. `googletrans` sends the text for translation.\n3. `gTTS` creates an MP3 from the translated text.\n4. Streamlit plays the MP3 in the browser and lets you download it.")
    st.caption("This educational demo uses an unofficial Google Translate client; service availability and translations can vary. Review important translations with a fluent speaker.")
