import streamlit as st
import json
import os
from dotenv import load_dotenv

load_dotenv()


from groq import Groq

client = Groq()

@st.cache_data
def fetch_questions(text_content,quiz_level):
    RESPONSE_JSON = {
    "mcqs": [
    {
    "mcq": "Multiple choice question 1",
    "options": {
        "a": "choice here1",
        "b": "choice here2",
        "c": "choice here3",
        "d": "choice here4"
    },
    "correct": "correct choice option"
    },
    {
    "mcq": "Multiple choice question 2",
    "options": {
        "a": "choice here1",
        "b": "choice here2",
        "c": "choice here3",
        "d": "choice here4"
    },
    "correct": "correct choice option"
    },
    {
    "mcq": "Multiple choice question 3",
    "options": {
        "a": "choice here1",
        "b": "choice here2",
        "c": "choice here3",
        "d": "choice here4"
    },
    "correct": "correct choice option"
    }
    ]
    }

    PROMPT_TEMPLATE = """
    Text: {text_content}

    You are an expert in generating MCQ type quiz on the basis of provided content.
    Make sure the questions are not repeated and check all the questions to be conforming to the text as well.
    Make sure to format your response like RESPONSE_JSON below and use it as a guide.
    Ensure to make an array of 3 MCQs referring the following response JSON.
    Here is the RESPONSE_JSON:

    {RESPONSE_JSON}
    """

    response_json = json.dumps(RESPONSE_JSON, indent=4)

    formatted_template = PROMPT_TEMPLATE.format(
    text_content=text_content,
    quiz_level=quiz_level,
    RESPONSE_JSON=response_json
    )

    response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
    {
    "role": "user",
    "content": formatted_template
    }
    ],
    temperature=0.3,
    max_tokens=2048,
    top_p=1,
    frequency_penalty=0,
    presence_penalty=0
    )


    extracted_response = response.choices[0].message.content

    print(extracted_response)

    return json.loads(extracted_response).get("mcqs", [])

        

def main():

    st.title("Quiz Generator App")

    text_content=st.text_area("Paste the text content here: ")

    quiz_level=st.selectbox(" Select quiz level: ",["Easy","Medium","Hard"])

    quiz_level_lower =quiz_level.lower()

    session_state=st.session_state

    if 'quiz_generated' not in session_state:
        session_state.quiz_generated =False

    
    if not session_state.quiz_generated:
        session_state.quiz_generated =st.button("Generate Quiz")

    if session_state.quiz_generated:
        questions=fetch_questions(text_content=text_content,quiz_level=quiz_level_lower)

        selected_options = []
        correct_answer = []
        for question in questions:
            options = list(question["options"].values())
            selected_option=st.radio(question["mcq"],options,index=None)
            selected_options.append(selected_option)
            correct_answer.append(question["options"][question["correct"]])


        if st.button("Submit"):
            marks = 0

            st.header("Quiz Result:")

            for i, question in enumerate(questions):
                selected_option = selected_options[i]
                correct_option = correct_answer[i]

                st.subheader(f"{question['mcq']}")
                st.write(f"You selected: {selected_option}")
                st.write(f"Correct answer: {correct_option}")

                if selected_option == correct_option:
                    marks += 1

            st.subheader(f"You scored {marks} out of {len(questions)}")


if __name__ == "__main__":
    main()

    









