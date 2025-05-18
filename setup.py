from setuptools import setup, find_packages

setup(
    name= "mcqgenerator",
    version= "0.0.1",
    author= "Adil Aijaz",
    author_email= "adilaijaz10@gmail.com",
    packages= find_packages(),
    install_requires= [
        "openai",
        "langchain",
        "pandas",
        "streamlit",
        "python-dotenv",
        "pyPDF2"
    ],
    description= "A package to generate multiple choice questions from text",
)