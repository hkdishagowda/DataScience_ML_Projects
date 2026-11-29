# Data Science Projects

Four Python projects built from the shared notebook images. Open each project folder's README for setup instructions.

## Quick start on Windows

1. Install stable Python 3.13 and the Python Launcher.
2. Open PowerShell in this folder (the downloaded/cloned `DataScience_ML_Projects` folder).
3. Start any project with the launcher below. The first run creates a project-local `.venv` and installs that project's dependencies; later launches reuse it.

```powershell
powershell -ExecutionPolicy Bypass -File .\run_project.ps1 -Project minor_student_performance
powershell -ExecutionPolicy Bypass -File .\run_project.ps1 -Project minor_iris_classification
powershell -ExecutionPolicy Bypass -File .\run_project.ps1 -Project major_ai_translator_voice
powershell -ExecutionPolicy Bypass -File .\run_project.ps1 -Project major_ai_mcq_assistant
```

Run one command at a time. Streamlit prints a local URL and usually opens it in your browser. Keep the PowerShell window open; press **Ctrl+C** there to stop the app. Translator and gTTS features need internet access. The MCQ generator works locally; its optional audio feature needs internet.

## Minor projects

- [Student Performance Prediction](minor_student_performance/README.md) — Linear Regression for score estimation; five classifiers for pass-risk prediction.
- [Iris Species Classification](minor_iris_classification/README.md) — compares five classification algorithms on the Iris dataset.
- [Six algorithms and formulas](MINOR_PROJECTS_README.md) — overview and formulas from the notes.

## Major projects

- [AI Translator and Voice Reader](major_ai_translator_voice/README.md) — translate text, listen with gTTS, download the MP3.
- [AI MCQ Study Assistant](major_ai_mcq_assistant/README.md) — generate extractive MCQs from pasted study notes, grade answers, optionally read them aloud.

All four apps use Streamlit. Use stable Python 3.13. The projects were syntax checked with Python 3.13 and the required packages installed in a separate workspace environment. Python 3.15 prereleases may not work with all scientific-library wheels yet.
