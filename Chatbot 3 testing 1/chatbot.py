import pandas as pd
from preprocess import preprocess

data = pd.read_csv("dataset.csv")

def chatbot_response(user_input):
    processed_input = preprocess(user_input)

    best_match = None
    highest_score = 0

    for index, row in data.iterrows():
        question = preprocess(row['question'])

        score = len(set(processed_input.split()) & set(question.split()))

        if score > highest_score:
            highest_score = score
            best_match = row['answer']

    if best_match:
        return best_match
    else:
        return "Sorry, I don't understand."