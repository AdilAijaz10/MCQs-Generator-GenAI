
from langchain_community.llms.openai import OpenAI
from langchain_community.chat_models import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain.chains import SequentialChain
from langchain.callbacks import get_openai_callback
import os
import json
import pandas as pd
import traceback
from dotenv import load_dotenv
import PyPDF2

load_dotenv()
key = os.getenv("OPENAI_API_KEY")
print(key)

llm = ChatOpenAI(
    openai_api_key=key,
    # model="chat-gpt-turbo-0125",
    temperature=0.7,
)
with open("response.json", "r") as f:
    response_json = json.load(f)
    print(response_json)

template = """
Text: {text}
You are an expert MCQ maker. Given the above text, it is your job to \
create a quiz of {number} multiple choice questions for {subject} students in {tone}. \
Make sure the questions are not repeated and check all the questions to be conforming. \
Make sure to format your response like RESPONSE JSON below and use it as a guide. \
Ensure to make {number} MCQs.

RESPONSE JSON:
{response_json}
"""

quiz_generattion_prompt=PromptTemplate(
    input_variables=["text", "number", "subject", "tone", "response_json"],
    template=template,
)
quiz_chain= LLMChain(llm=llm, prompt=quiz_generattion_prompt, output_key="quiz", verbose=True)

template2 = """
You are an expert English grammarian and writer. Given a Multiple Choice Quiz for {subject}:
You need to evaluate the complexity of the questions and give a complete analysis of it
if the quiz is at par with the cognitive and analytical abilities of the students.
Please update any quiz questions which need to be changed and adjust the tone accordingly.

Quiz_MCQs:
{quiz}

Check from an expert Engliosh Writer of the above quiz"""

evaluation_prompt=PromptTemplate(
    input_variables=["subject", "quiz"],
    template=template2,
)

review_chain= LLMChain(llm=llm, prompt=evaluation_prompt,output_key="review", verbose=True) 

generate_evalute_chain=SequentialChain(
    chains=[quiz_chain, review_chain],
    input_variables=["text", "number", "subject", "tone", "response_json"],
    output_variables=["quiz", "review"],
    verbose=True
    )