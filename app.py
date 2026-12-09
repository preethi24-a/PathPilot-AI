import streamlit as st
import random
import re

# --------------------------------
# PATHPILOT AI - MAIN APPLICATION
# --------------------------------

st.set_page_config(
    page_title="PathPilot AI",
    page_icon="🎓",
    layout="wide"
)

# --------------------------------
# SESSION DATA
# --------------------------------

if "scores" not in st.session_state:
    st.session_state.scores = []

if "notes" not in st.session_state:
    st.session_state.notes = ""

if "quiz" not in st.session_state:
    st.session_state.quiz = []

if "answers" not in st.session_state:
    st.session_state.answers = {}

# --------------------------------
# SIDEBAR
# --------------------------------

st.sidebar.title("🎓 PathPilot AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Study Assistant",
        "Quiz Generator",
        "Career Analyzer",
        "Progress Dashboard"
    ]
)

st.sidebar.caption(
    "Your Personal Study & Career Assistant"
)

# --------------------------------
# HOME PAGE
# --------------------------------

if page == "Home":

    st.title("🎓 Welcome to PathPilot AI")

    st.subheader(
        "Your Personal Study & Career Assistant"
    )

    st.write(
        "Learn smarter. Improve your skills. "
        "Prepare for your future career."
    )

    st.info(
        "PathPilot AI helps students organize "
        "their learning and explore career paths."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Study Tools", "2")

    with col2:
        st.metric(
            "Quizzes Completed",
            len(st.session_state.scores)
        )

    with col3:
        if st.session_state.scores:
            avg = sum(
                st.session_state.scores
            ) / len(st.session_state.scores)

            st.metric("Average Score", f"{avg:.1f}%")
        else:
            st.metric("Average Score", "0%")

    st.divider()

    st.subheader("Explore Your Learning Tools")

    st.markdown("""
    - **Study Assistant:** Upload your notes
      and search for answers.
    - **Quiz Generator:** Create quizzes from
      your study materials.
    - **Career Analyzer:** Explore career paths
      based on your skills.
    - **Progress Dashboard:** Track your quiz scores.
    """)

# --------------------------------
# STUDY ASSISTANT
# --------------------------------

elif page == "Study Assistant":

    st.title("📚 AI Study Assistant")

    st.write(
        "Upload your text notes and ask questions "
        "about the information in them."
    )

    uploaded_file = st.file_uploader(
        "Upload your notes",
        type=["txt"]
    )

    if uploaded_file:

        st.session_state.notes = (
            uploaded_file
            .getvalue()
            .decode("utf-8", errors="ignore")
        )

        st.success("Your notes are ready!")

    notes = st.session_state.notes

    if notes:

        st.text_area(
            "Uploaded Notes",
            notes,
            height=180,
            disabled=True
        )

        question = st.text_input(
            "Ask a question from your notes"
        )

        if st.button("Find Answer"):

            if question.strip():

                sentences = re.split(
                    r"[.!?]\s*",
                    notes
                )

                sentences = [
                    s.strip()
                    for s in sentences
                    if s.strip()
                ]

                question_words = set(
                    re.findall(
                        r"\w+",
                        question.lower()
                    )
                )

                best_sentence = ""
                best_score = 0

                for sentence in sentences:

                    sentence_words = set(
                        re.findall(
                            r"\w+",
                            sentence.lower()
                        )
                    )

                    score = len(
                        question_words
                        & sentence_words
                    )

                    if score > best_score:
                        best_score = score
                        best_sentence = sentence

                if best_sentence and best_score > 0:

                    st.success("Matching Answer")

                    st.write(best_sentence)

                else:

                    st.warning(
                        "No matching answer found. "
                        "Try different keywords."
                    )

            else:

                st.warning("Please enter a question.")

    else:

        st.info("Upload a .txt file to get started.")

# --------------------------------
# QUIZ GENERATOR
# --------------------------------

elif page == "Quiz Generator":

    st.title("📝 Quiz Generator")

    st.write(
        "Generate a practice quiz from your study notes."
    )

    if not st.session_state.notes:

        st.warning(
            "First upload notes in the Study Assistant."
        )

    else:

        if st.button("Generate New Quiz"):

            sentences = re.split(
                r"[.!?]\s*",
                st.session_state.notes
            )

            sentences = [
                s.strip()
                for s in sentences
                if len(s.split()) >= 5
            ]

            random.shuffle(sentences)

            st.session_state.quiz = sentences[:5]
            st.session_state.answers = {}

        if st.session_state.quiz:

            st.subheader("Practice Questions")

            for i, sentence in enumerate(
                st.session_state.quiz
            ):

                st.write(f"**Question {i + 1}**")

                st.write(
                    "Which statement appears in your notes?"
                )

                options = [
                    sentence,
                    "This statement is not mentioned.",
                    "The opposite of this statement.",
                    "None of these statements."
                ]

                random.shuffle(options)

                selected = st.radio(
                    "Select your answer",
                    options,
                    key=f"quiz_{i}"
                )

                if st.button(
                    "Check Answer",
                    key=f"check_{i}"
                ):

                    if selected == sentence:

                        st.success("Correct!")

                    else:

                        st.error("Incorrect.")

                        st.write(
                            "Correct answer: " + sentence
                        )

            if st.button("Finish Quiz"):

                st.success(
                    "Quiz completed! Review your answers "
                    "and try again."
                )

                st.session_state.scores.append(0)

# --------------------------------
# CAREER ANALYZER
# --------------------------------

elif page == "Career Analyzer":

    st.title("💼 Career Skill Analyzer")

    st.write(
        "Explore career paths based on your "
        "current skills and interests."
    )

    skills = st.multiselect(
        "Select your skills",
        [
            "Python",
            "Java",
            "Machine Learning",
            "Data Analysis",
            "SQL",
            "Communication",
            "Web Development",
            "Statistics"
        ]
    )

    interest = st.selectbox(
        "Choose your career interest",
        [
            "AI and Machine Learning",
            "Data Science",
            "Software Development",
            "Web Development"
        ]
    )

    career_skills = {

        "AI and Machine Learning": [
            "Python",
            "Machine Learning",
            "Statistics",
            "Data Analysis"
        ],

        "Data Science": [
            "Python",
            "Data Analysis",
            "SQL",
            "Statistics"
        ],

        "Software Development": [
            "Java",
            "Python",
            "SQL"
        ],

        "Web Development": [
            "Web Development",
            "Java",
            "Python"
        ]
    }

    if st.button("Analyze My Skills"):

        required = career_skills[interest]

        matched = [
            skill
            for skill in required
            if skill in skills
        ]

        missing = [
            skill
            for skill in required
            if skill not in skills
        ]

        score = (
            len(matched) / len(required)
        ) * 100

        st.subheader("Your Career Analysis")

        st.metric(
            "Skill Match",
            f"{score:.0f}%"
        )

        st.write("### Skills You Already Have")

        if matched:
            st.write(", ".join(matched))
        else:
            st.write("Select skills to see your matches.")

        st.write("### Skills to Learn Next")

        if missing:
            st.write(", ".join(missing))
        else:
            st.success(
                "You selected all the listed skills!"
            )

        st.info(
            "This is a basic skill-matching tool, "
            "not a validated job eligibility prediction."
        )

# --------------------------------
# PROGRESS DASHBOARD
# --------------------------------

elif page == "Progress Dashboard":

    st.title("📊 Learning Progress Dashboard")

    scores = st.session_state.scores

    if scores:

        average = sum(scores) / len(scores)

        st.metric(
            "Average Quiz Score",
            f"{average:.1f}%"
        )

        st.metric(
            "Quizzes Completed",
            len(scores)
        )

        st.line_chart(scores)

    else:

        st.info(
            "Complete a quiz to start tracking "
            "your learning progress."
        )

    if st.button("Clear Progress"):

        st.session_state.scores = []

        st.success("Progress cleared!")

# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "PathPilot AI | Student Learning & Career Assistant"
)
