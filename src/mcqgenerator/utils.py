import os
import PyPDF2
import json
import traceback

def read_file(file):
    if file.name.endswith(".pdf"):
        try:
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text()
            return text
        except Exception as e:
            raise Exception(f"Error reading PDF file: {e}")
    elif file.name.endswith(".txt"):
        return file.read().decode("utf-8")
    else:
        raise Exception("Unsupported file format. Please upload a .pdf or .txt file.")

def get_table_data(quiz_str):
    try:
        # If quiz_str is already a dictionary, convert it to string first
        if isinstance(quiz_str, dict):
            quiz_str = json.dumps(quiz_str)
            
        quiz_dict = json.loads(quiz_str)
        quiz_table_data = []
        
        # Handle both numbered and unnumbered quiz formats
        if isinstance(quiz_dict, dict):
            for key, value in quiz_dict.items():
                if isinstance(value, dict) and "mcq" in value and "options" in value and "correct_answer" in value:
                    mcq = value["mcq"]
                    options = " | ".join(
                        [
                            f"{option}: {option_value}"
                            for option, option_value in value["options"].items()
                        ]
                    )
                    correct = value["correct_answer"]
                    quiz_table_data.append({"MCQ": mcq, "Choices": options, "Correct": correct})
        
        return quiz_table_data if quiz_table_data else None
        
    except Exception as e:
        print(f"Error in get_table_data: {str(e)}")
        traceback.print_exc()
        return None