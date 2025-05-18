import os
import json
import traceback
import pandas as pd
from dotenv import load_dotenv
from src.mcqgenerator.utils import read_file, get_table_data
import streamlit as st
from langchain.callbacks import get_openai_callback
from src.mcqgenerator.mcqgenerator import generate_evalute_chain
from src.mcqgenerator.logger import logging

with open("response.json", "r") as file:
    response_json = json.load(file)

st.title("MCQ Creator Application with LangChain")

with st.form("user input"):
    uploaded_file = st.file_uploader("upload pdf or text")
    mcq_count = st.number_input("no of mcqs", min_value=1, max_value=50)
    subject = st.text_input("Insert subject", max_chars=20)
    tone = st.text_input("Complexity level of the quiz", max_chars=20, placeholder="simple")
    button = st.form_submit_button("Create MCQs")

if button and uploaded_file is not None and mcq_count and subject and tone:
    with st.spinner("loading..."):
        try:
            text = read_file(uploaded_file)
            with get_openai_callback() as cb:
                response = generate_evalute_chain(
                    {
                    "text":text,
                    "number":mcq_count,
                    "subject":subject,
                    "tone":tone,
                    "response_json":json.dumps(response_json)
                    }
                )
        except Exception as e:
            traceback.print_exception(type(e), e, e.__traceback__)
            st.error(f"Error: {e}")
        else:
            print(f"Total Tokens Used: {cb.total_tokens}")
            print(f"Prompt Tokens: {cb.prompt_tokens}")
            print(f"Completion Tokens: {cb.completion_tokens}")
            print(f"Total Cost: ${cb.total_cost}")

            if isinstance(response, dict):
                quiz = response.get("quiz",None)
                if quiz is not None:
                    table_data = get_table_data(quiz)
                    if table_data is not None:
                        df = pd.DataFrame(table_data)
                        df.index = df.index + 1
                        st.dataframe(df)
                        st.text_area(label="review", value=response["review"])
                    else:
                        st.error("Error in the table data")
            else:
                st.write(response)
