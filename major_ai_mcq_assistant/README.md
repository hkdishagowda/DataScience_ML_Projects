# AI MCQ Study Assistant (Major Project)

Paste study notes and generate multiple-choice cloze questions. The app uses NLTK tokenization and term frequency to choose key terms, makes distractors from other terms in the notes, grades answers, and can read questions aloud with gTTS.

## Run on Windows

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

Question extraction and grading run locally. gTTS needs an internet connection and sends the question text to its service. Generated questions are extractive and should be checked for meaning and correctness.

## Libraries

Python, Streamlit, NLTK, gTTS. The app uses NLTK's `wordpunct_tokenize`, which does not need a separate corpus download.
