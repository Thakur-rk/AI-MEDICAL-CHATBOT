
# Chatbot response function

def chatbot_response(question):

    question = question.lower()

    if "diabetes" in question:
        return "Diabetes is a condition involving high blood glucose levels."

    elif "hypertension" in question:
        return "Hypertension means high blood pressure."

    elif "heart" in question:
        return "The heart pumps blood throughout the body."

    else:
        return "Sorry, I don't have information about this topic yet."
