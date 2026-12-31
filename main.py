
# AI Medical Chatbot

# def chatbot_response(question):

#     question = question.lower()

#     if "diabetes" in question:
#         return "Diabetes is a condition involving high blood glucose levels."

#     elif "hypertension" in question:
#         return "Hypertension means high blood pressure."

#     elif "heart" in question:
#         return "The heart pumps blood throughout the body."

#     else:
#         return "Sorry, I don't have information about this topic yet."
from chatbot import chatbot_response

# Starting chatbot
print("================================")
print("       AI MEDICAL CHATBOT")
print("================================")

print("Type 'exit' to stop the chatbot.")

# Continuous conversation
while True:

    user_question = input("\nYou: ")

    if user_question.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    response = chatbot_response(user_question)

    print("Chatbot:", response)
