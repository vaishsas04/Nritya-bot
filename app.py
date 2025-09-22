"""
Nritya Bot – Back End (Flask)
Provides detailed information on Indian classical dance forms from a local database.
"""

from flask import Flask, request, jsonify, render_template
import logging
import random
import sqlite3
from datetime import datetime

# Configure logging for better error tracking
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

app = Flask(__name__)

# List of supported dance forms (must match names in the database)
SUPPORTED_DANCE_FORMS = [
    "bharatanatyam", "kathak", "kathakali",
    "odissi", "manipuri", "mohiniyattam",
    "sattriya", "kuchipudi"
]

# Map keywords to database columns
CATEGORY_KEYWORDS = {
    "general_info": ["general information", "about", "what is"],
    "origin": ["origin", "came from", "started in", "originated in"],
    "history": ["history", "historical background"],
    "costumes": ["costumes", "dress", "what they wear"],
    "features": ["features", "characteristics", "key features"]
}

# Define a set of rules for general questions and greetings
rules = {
    "greetings": {
        "keywords": ["hello", "hi", "hey", "namaste", "namaskar", "good morning", "good evening"],
        "responses": ["Hello!", "Hi there!", "Namaste!"]
    },
    "self_introduction": {
        "keywords": ["who are you", "what are you", "what can you do", "what's your name"],
        "responses": ["I am Nritya Bot, a chatbot that can give you a quick summary of Indian classical dance forms. Just ask me about Bharatanatyam, Kathak, or others!"]
    },
    "supported_dances_inquiry": {
        "keywords": ["what can you help with", "what dances do you know", "supported dance forms"],
        "responses": ["I can provide information on these 8 dance forms: Bharatanatyam, Kathak, Kathakali, Odissi, Manipuri, Mohiniyattam, Sattriya, and Kuchipudi."]
    },
    "time_inquiry": {
        "keywords": ["what time is it", "current time", "time now"],
        "responses": [f"The current time is {datetime.now().strftime('%H:%M:%S')}.", "It is currently " + datetime.now().strftime('%I:%M %p') + "."]
    },
    "date_inquiry": {
        "keywords": ["what is the date", "today's date"],
        "responses": [f"Today's date is {datetime.now().strftime('%B %d, %Y')}.", "The date is " + datetime.now().strftime('%A, %B %d, %Y') + "."]
    },
    "farewells": {
        "keywords": ["bye", "goodbye", "see you later"],
        "responses": ["Goodbye!", "Bye! Have a great day!"]
    },
    "how_are_you": {
        "keywords": ["how are you", "how are you doing"],
        "responses": ["I am doing well, thank you for asking!", "I'm a bot, so I don't have feelings, but I'm ready to help!"]
    },
    "gratitude": {
        "keywords": ["thank you", "thanks"],
        "responses": ["You're welcome!", "My pleasure! Is there anything else I can assist you with?"]
    },
    "knowledge_inquiry": {
        "keywords": ["what do you know", "what do you have knowledge about"],
        "responses": ["I specialize in Indian classical dance forms. You can ask me about Bharatanatyam, Kathak, and more!"]
    }
}

def get_dance_info(dance_name, category):
    """
    Connects to the database and retrieves the description for a given dance name and category.
    """
    conn = None
    try:
        conn = sqlite3.connect('dances.db')
        cursor = conn.cursor()
        query = f"SELECT {category} FROM dances WHERE name=?"
        cursor.execute(query, (dance_name,))
        result = cursor.fetchone()
        if result:
            return result[0] # The information is the first element of the tuple
        return None
    except sqlite3.Error as e:
        logging.error(f"Database error: {e}")
        return None
    finally:
        if conn:
            conn.close()

def handle_general_inquiries(message):
    """Checks the user's message against the predefined rules."""
    for intent, data in rules.items():
        if any(keyword in message for keyword in data["keywords"]):
            return random.choice(data["responses"])
    return None

@app.route("/")
def welcome_page():
    """Render the welcome page to get the user's name."""
    return render_template("welcome.html")

@app.route("/chat")
def chat_page():
    """Render the main chat page, receiving the name from the query string."""
    user_name = request.args.get('name', 'Guest')
    return render_template("index.html", user_name=user_name)

@app.route("/ask", methods=["POST"])
def answer_question():
    """Handle questions sent from the front end."""
    data = request.json
    user_message = data.get("message", "").lower()
    user_name = data.get("user_name", "Guest")
    
    # First, check for general inquiries
    general_reply = handle_general_inquiries(user_message)
    if general_reply:
        # Personalize the greeting if the user asks for it
        if any(keyword in user_message for keyword in rules['greetings']['keywords']):
            return jsonify({"reply": f"{general_reply} {user_name}! How can I help you today?"})
        return jsonify({"reply": general_reply})

    # If not a general inquiry, find which dance form is mentioned
    detected_dance = None
    for dance_name in SUPPORTED_DANCE_FORMS:
        if dance_name in user_message:
            detected_dance = dance_name
            break

    if not detected_dance:
        return jsonify({"reply": "🙏 Sorry I'm unable to assist with that."})

    # Find the category of information requested
    requested_category = "general_info" # Default to general info
    for category, keywords in CATEGORY_KEYWORDS.items():
        if any(keyword in user_message for keyword in keywords):
            requested_category = category
            break
            
    # Retrieve information from the database
    dance_info = get_dance_info(detected_dance, requested_category)
    
    if dance_info:
        return jsonify({"reply": dance_info})
    else:
        return jsonify({"reply": f"I couldn't find information about the {requested_category.replace('_', ' ')} for {detected_dance}. Please try a different category."})

if __name__ == "__main__":
    app.run(debug=True)