import csv

greetings = [
    # Hello / Hii
    ["hello", "Hello there! I'm AlphaBot. How can I help you with your CodeAlpha Internship today?"],
    ["hii", "Hi! I'm AlphaBot, your CodeAlpha Assistant. What can I help you with?"],
    ["hey", "Hey! How can I assist you with your internship?"],
    ["good morning", "Good morning! How can I help you today?"],
    ["good afternoon", "Good afternoon! What can I help you with?"],
    ["good evening", "Good evening! Do you have any questions about the internship?"],
    
    # Thank you / Thanks
    ["thank you", "You're very welcome! Let me know if you have any other questions."],
    ["thanks", "No problem at all! Feel free to ask if you need anything else."],
    ["thanks a lot", "You're welcome! Happy to help."],
    ["thank u", "You're welcome! Let me know if you need further assistance."],
    
    # Okay / Understood
    ["okay", "Great! Feel free to ask if you need anything else."],
    ["ok", "Awesome! Let me know if you have more questions."],
    ["got it", "Perfect! I'm here if you need more help."],
    ["understood", "Great! Let me know if there's anything else you need."],
    
    # Goodbye
    ["bye", "Goodbye! Happy coding with CodeAlpha!"],
    ["goodbye", "See you! Best of luck with your tasks!"],
    ["see you", "Bye! Don't hesitate to reach out if you need more help."],
    
    # Identity
    ["who are you", "I am AlphaBot, your CodeAlpha AI Assistant. I'm here to help you with any questions about the internship!"],
    ["what are you", "I'm a virtual assistant created to help CodeAlpha interns with their queries. Ask me about tasks, eligibility, or submissions!"]
]

filepath = "faq_data.csv"

with open(filepath, "a", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    for row in greetings:
        writer.writerow(row)

print("Added basic greetings to the FAQ dataset.")
