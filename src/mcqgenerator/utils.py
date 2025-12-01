import os
import PyPDF2
import json
import traceback
from src.mcqgenerator.logger import logging

def read_file(file):
    if file.name.endswith('.pdf'):
        try:
            reader = PyPDF2.PdfReader(file)
            text = ""
            for page in reader.pages:
                text += page.extract_text()
            return text
        except Exception as e:
            logging.error(f"Error reading PDF file: {e}")
            return None
    elif file.name.endswith('.txt'):
        try:
            with open(file, 'r') as f:
                text = f.read().decode('utf-8')
            return text
        except Exception as e:
            logging.error(f"Error reading text file: {e}")
            return None
    else:
        logging.error("Unsupported file format")
        return None

def get_table_data(quiz_str):
    try:
    # convert the quiz from a str to dict.
        quiz_str = quiz_str.replace("'", '"')
        quiz_dict = json.loads(quiz_str)
        print(quiz_dict)
        quiz_table_data  = []

        # iterate over the qiuz dictionary and extract the data
        for key, value in quiz_dict.items():
            print("Adding item")
            mcq = value['mcq']
            option = " || ".join(
                [
                    f"{option} -> {option_value}" for option, option_value in value['options'].items()
                ]
            )
            correct = value['correct']
            quiz_table_data.append({"MCQ": mcq, "Choices": option, "Correct": correct})

        return quiz_table_data
    except Exception as e:
        logging.error(f"Error getting table data: {e}")
        return None
