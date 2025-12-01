import os
import json
import traceback
import pandas as pd
from dotenv import load_dotenv
from src.mcqgenerator.utils import read_file, get_table_data
import streamlit as st

from langchain.callbacks import get_openai_callback
from src.mcqgenerator.MCQGenerator import generate_evaluate_chain
from src.mcqgenerator.logger import logging

# loading json file
with open("Response.json", "r") as f:
    response_json = json.load(f)

st.title("MCQ Creator Application with Langchain")

# create a form using st.form
with st.form("user_inputs"):
    # file upload
    upload_file = st.file_uploader("Upload a file", type=["pdf", "txt"])

    # input fields
    mcq_count = st.number_input("No. of MCQs", min_value = 3, max_value = 50)

    #subject
    subject = st.text_input("Subject", max_chars=20)

    # quiz tone
    quiz_tone = st.selectbox("Quiz Tone", ["easy", "medium", "hard"])

    # submit button
    submit_button = st.form_submit_button("Generate MCQs")

    if submit_button and upload_file and mcq_count and subject and quiz_tone:
        with st.spinner("Generating MCQs..."):
            try:
                text = read_file(upload_file)
                # count tokens and the cost of API call
                with get_openai_callback() as cb:
                    response = generate_evaluate_chain.invoke({
                        "text": text,
                        "number": mcq_count,
                        "subject": subject,
                        "tone": quiz_tone,
                        "response_json": response_json
                    })
                    # st.write(response)

            except Exception as e:
                traceback.print_exception(type(e), e, e.__traceback__)
                st.error("Something went wrong")

            else:
                st.write(f"Total Tokens: {cb.total_tokens}")
                st.write(f"Prompt Tokens: {cb.prompt_tokens}")
                st.write(f"Completion Tokens: {cb.completion_tokens}")
                st.write(f"Total Cost: {cb.total_cost}")

                if isinstance(response, dict):
                    # Extract the quiz and review from the response
                    quiz = response.get("quiz", None)
                    if quiz is not None:
                        table_data = get_table_data(quiz)
                        if table_data is not None:
                            df = pd.DataFrame(table_data)
                            df.index = df.index + 1
                            st.table(df)
                            # display the review in a text box as well
                            review = response.get("review", None)
                            if review is not None:
                                st.text_area("Review", value=review, height=200)
                        else:
                            st.error("Table data is None")

                else:
                    st.write(response)
