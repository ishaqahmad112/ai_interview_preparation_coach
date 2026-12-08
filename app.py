
import os

import streamlit as st
from google import genai


MODEL_NAME = "gemini-2.5-flash"


def get_saved_api_key():
    """Read an API key from Streamlit secrets or environment."""
    try:
        key = st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        key = ""

    return key or os.getenv("GEMINI_API_KEY", "")


def create_gemini_client(api_key):
    return genai.Client(api_key=api_key)


def generate_questions(client, career_field, difficulty):
    prompt = f"""
You are a friendly interview preparation coach.

Create exactly five useful interview questions for:
{career_field}

Difficulty: {difficulty}

Requirements:
- Number questions from 1 to 5.
- Keep questions clear and suitable for the difficulty.
- Include fundamental knowledge and practical thinking.
- Do not provide answers.
- Do not add an introduction or conclusion.
"""
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    return response.text.strip()


def evaluate_answer(client, career_field, difficulty, question, answer):
    prompt = f"""
You are a supportive job interview coach.

Career field: {career_field}
Difficulty: {difficulty}

Interview question:
{question}

Student's answer:
{answer}

Evaluate the answer in simple, constructive language.

Use these headings:
1. Overall assessment
2. What was good
3. What needs improvement
4. Missing points or concepts
5. Example of a stronger answer
6. One practical tip for the next interview

Be honest but encouraging. Do not claim professional
experience unless the student mentioned it.
"""
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    return response.text.strip()


st.set_page_config(
    page_title="AI Interview Preparation Coach",
    page_icon="🎯",
    layout="centered",
)

st.title("🎯 AI Interview Preparation Coach")

st.write(
    "Practice interview questions with Gemini and receive "
    "constructive feedback on your answers."
)

st.sidebar.header("Your interview settings")

career_field = st.sidebar.selectbox(
    "Choose your career field",
    [
        "Cybersecurity",
        "Python Developer",
        "Artificial Intelligence",
        "Web Development",
        "Networking",
        "General IT",
    ],
)

difficulty = st.sidebar.selectbox(
    "Choose difficulty",
    ["Beginner", "Intermediate"],
)

st.sidebar.caption(
    "Your API key is used to make requests to Gemini. "
    "Do not share it or publish it in your code."
)

saved_api_key = get_saved_api_key()

if saved_api_key:
    api_key = saved_api_key
    st.sidebar.success("Gemini API key loaded.")
else:
    api_key = st.sidebar.text_input(
        "Gemini API key",
        type="password",
        help="Paste your key here. The app does not save it.",
    )

st.divider()

if "questions_text" not in st.session_state:
    st.session_state.questions_text = ""

if "answer_feedback" not in st.session_state:
    st.session_state.answer_feedback = ""

if "current_question" not in st.session_state:
    st.session_state.current_question = ""


generate_clicked = st.button(
    "✨ Generate 5 interview questions",
    type="primary",
    use_container_width=True,
)

if generate_clicked:
    if not api_key.strip():
        st.warning("Please enter your Gemini API key in the sidebar.")
    else:
        try:
            with st.spinner("Gemini is preparing your questions..."):
                client = create_gemini_client(api_key.strip())

                questions = generate_questions(
                    client,
                    career_field,
                    difficulty,
                )

            st.session_state.questions_text = questions
            st.session_state.answer_feedback = ""
            st.session_state.current_question = ""

            st.success("Your interview questions are ready.")

        except Exception as error:
            st.error(
                "Could not generate questions. Check your API key "
                "and internet connection, then try again."
            )
            st.caption(f"Technical detail: {error}")


if st.session_state.questions_text:

    st.subheader("📝 Your interview questions")
    st.markdown(st.session_state.questions_text)

    st.divider()

    st.subheader("💬 Practice your answer")

    question_options = [
        line.strip()
        for line in st.session_state.questions_text.splitlines()
        if line.strip() and any(
            line.lstrip().startswith(f"{number}.")
            for number in range(1, 6)
        )
    ]

    if question_options:
        selected_question = st.selectbox(
            "Choose a question to answer",
            question_options,
        )
    else:
        selected_question = st.text_area(
            "Copy one interview question here",
            height=80,
        )

    answer = st.text_area(
        "Write your answer",
        height=180,
        placeholder="Type your answer in your own words...",
    )

    evaluate_clicked = st.button(
        "📊 Evaluate my answer",
        use_container_width=True,
    )

    if evaluate_clicked:

        if not api_key.strip():
            st.warning("Please enter your Gemini API key.")

        elif not selected_question.strip():
            st.warning("Please select or enter a question.")

        elif not answer.strip():
            st.warning("Please write your answer first.")

        else:
            try:
                with st.spinner("Gemini is reviewing your answer..."):
                    client = create_gemini_client(api_key.strip())

                    feedback = evaluate_answer(
                        client,
                        career_field,
                        difficulty,
                        selected_question,
                        answer,
                    )

                st.session_state.answer_feedback = feedback
                st.session_state.current_question = selected_question

            except Exception as error:
                st.error(
                    "Could not evaluate your answer. Check your API "
                    "key and internet connection, then try again."
                )
                st.caption(f"Technical detail: {error}")

    if st.session_state.answer_feedback:
        st.subheader("✅ Your feedback")
        st.markdown(st.session_state.answer_feedback)


st.divider()

st.caption(
    "Built with Python, Streamlit, and Google Gemini API. "
    "AI feedback is for learning and practice."
)
