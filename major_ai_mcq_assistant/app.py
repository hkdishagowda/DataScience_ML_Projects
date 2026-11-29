"""Study-note MCQ maker using local keyword extraction and optional gTTS."""
from collections import Counter
from io import BytesIO
import random
import re
import nltk
import streamlit as st
from gtts import gTTS

DEFAULT_NOTES = """Linear Regression predicts a numeric value by fitting a line to training data.
Logistic Regression uses a sigmoid function to estimate the probability of a class.
A Decision Tree makes predictions by splitting data into branches using feature rules.
Random Forest combines predictions from many decision trees.
Naive Bayes uses Bayes theorem and assumes features are conditionally independent.
Support Vector Machine finds a boundary with the largest margin between classes.
"""
STOP = set("a an the is are was were be been being to of for from by with and or in on at as into uses using this that these those data based model models features feature class classes predicts prediction a the an".split())

def make_questions(text, amount, seed):
    # wordpunct_tokenize works locally and does not require downloading NLTK corpora.
    tokens = [w.lower() for w in nltk.tokenize.wordpunct_tokenize(text) if re.fullmatch(r"[A-Za-z][A-Za-z-]{3,}", w)]
    freq = Counter(w for w in tokens if w not in STOP)
    key_terms = [w for w, _ in freq.most_common()]
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text) if len(s.split()) >= 5]
    rng = random.Random(seed)
    seen, result = set(), []
    for sentence in sentences:
        words = [w.lower() for w in nltk.tokenize.wordpunct_tokenize(sentence) if re.fullmatch(r"[A-Za-z][A-Za-z-]{3,}", w)]
        candidates = sorted(set(w for w in words if w not in STOP), key=lambda w: (-freq[w], w))
        answer = next((w for w in candidates if w in key_terms), None)
        if not answer or answer in seen:
            continue
        distractors = [w for w in key_terms if w != answer and w not in words]
        if len(distractors) < 3:
            distractors = [w for w in key_terms if w != answer]
        if not distractors:
            continue
        wrong = rng.sample(distractors, min(3, len(distractors)))
        options = [answer, *wrong]
        rng.shuffle(options)
        cloze = re.sub(rf"\b{re.escape(answer)}\b", "________", sentence, count=1, flags=re.IGNORECASE)
        result.append({"question": cloze, "options": options, "answer": answer})
        seen.add(answer)
        if len(result) >= amount:
            break
    return result

st.set_page_config(page_title="AI MCQ Study Assistant", page_icon="🧠", layout="wide")
st.title("🧠 AI MCQ Study Assistant")
st.caption("Major project • create practice questions from pasted study notes, take a quiz, and optionally listen to each question.")
st.info("Question generation runs locally with NLTK tokenization and keyword extraction. It does not call a generative AI service; check generated questions against your textbook.")
with st.sidebar:
    st.header("Build a quiz")
    amount=st.slider("Number of questions",3,15,6)
    seed=st.number_input("Shuffle seed",0,100000,42)
    voice=st.checkbox("Enable question audio (gTTS)",value=False)
    speech_lang=st.selectbox("Voice language",["English","Hindi","Kannada","Tamil","Telugu","Malayalam"],index=0)
    speech_code={"English":"en","Hindi":"hi","Kannada":"kn","Tamil":"ta","Telugu":"te","Malayalam":"ml"}[speech_lang]
notes=st.text_area("Paste notes or concepts",value=DEFAULT_NOTES,height=240,help="For best results, use factual sentences that define one concept each.")
if st.button("Generate new quiz",type="primary"):
    quiz=make_questions(notes,amount,int(seed))
    st.session_state.quiz=quiz
    st.session_state.quiz_answers={}
    if len(quiz)<3:
        st.warning("I found too few clear terms to create a quiz. Paste at least three short, factual sentences with distinct key terms.")
    else:
        st.success(f"Created {len(quiz)} questions from your notes.")

quiz=st.session_state.get("quiz",[])
if quiz:
    st.subheader("Your quiz")
    answers=st.session_state.setdefault("quiz_answers",{})
    for i,item in enumerate(quiz):
        st.markdown(f"**{i+1}. {item['question']}**")
        if voice:
            try:
                speech=BytesIO()
                gTTS(text=item["question"].replace("________", "blank"),lang=speech_code,slow=False).write_to_fp(speech)
                st.audio(speech.getvalue(),format="audio/mp3")
            except Exception as error:
                st.caption(f"Audio unavailable ({type(error).__name__}); check your internet connection.")
        answers[str(i)]=st.radio(f"Choose an answer for question {i+1}",item["options"],key=f"answer_{i}",index=None,label_visibility="collapsed")
    if st.button("Check answers",type="primary"):
        score=sum(answers.get(str(i))==q["answer"] for i,q in enumerate(quiz))
        st.session_state.quiz_score=score
    if "quiz_score" in st.session_state:
        st.metric("Your score",f"{st.session_state.quiz_score} / {len(quiz)}")
        with st.expander("Review answers"):
            for i,q in enumerate(quiz):
                chosen=answers.get(str(i)) or "No answer"
                st.write(f"{i+1}. Correct answer: **{q['answer']}** · Your answer: {chosen}")

with st.expander("Project method"):
    st.markdown("1. Split the pasted text into sentences.\n2. Use NLTK word tokenization to count useful terms.\n3. Select a key term from each sentence and blank it out.\n4. Build multiple-choice distractors from other key terms.\n5. Grade selected answers and optionally create spoken prompts with gTTS.")
    st.caption("This is a transparent extractive quiz generator, not a substitute for teacher-reviewed questions or a general-purpose language model.")
