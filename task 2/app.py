import os
import re
import pandas as pd
import numpy as np
from flask import Flask, request, jsonify, render_template, session
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Load Dataset
try:
    df = pd.read_csv('faq_data.csv')
    faq_questions = df['question'].tolist()
    faq_answers = df['answer'].tolist()
except FileNotFoundError:
    print("Warning: faq_data.csv not found. Chatbot won't have data.")
    faq_questions = []
    faq_answers = []

# Custom Stopwords
custom_stopwords = {
    'the', 'is', 'are', 'was', 'were', 'what', 'how', 'why', 'do', 'does', 'did',
    'can', 'could', 'would', 'should', 'may', 'might', 'i', 'me', 'my', 'you',
    'your', 'our', 'a', 'an', 'in', 'on', 'at', 'to', 'for', 'of', 'with'
}

def clean_text(text):
    """Lowercases, removes punctuation and special characters, normalizes spaces."""
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r'[^\w\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def preprocess_text(text):
    """Cleans text and removes custom stopwords."""
    cleaned = clean_text(text)
    words = cleaned.split()
    words = [w for w in words if w not in custom_stopwords]
    return ' '.join(words)

# Preprocess all FAQ questions
processed_faqs = [preprocess_text(q) for q in faq_questions]

# Vectorization
vectorizer = TfidfVectorizer(ngram_range=(1, 2))
if processed_faqs:
    tfidf_matrix = vectorizer.fit_transform(processed_faqs)
else:
    tfidf_matrix = None

# Threshold for matching
SIMILARITY_THRESHOLD = 0.3

# Follow-up keywords
follow_up_keywords = ['how', 'means', 'why', 'more', 'details', 'continue', 'then', 'what next', 'explain']

@app.route('/')
def index():
    """Loads chatbot UI."""
    # Clear session on load to start fresh
    session.clear()
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    """Handles user queries and returns the best matching FAQ or follow-up response."""
    data = request.get_json()
    user_question = data.get('question', '').strip()
    
    if not user_question:
        return jsonify({'answer': 'Please ask a valid question.', 'score': 0})
        
    cleaned_user_q = clean_text(user_question)
    
    # Check for follow-up
    is_follow_up = any(kw in cleaned_user_q for kw in follow_up_keywords)
    last_answer = session.get('last_answer')
    
    # If it's a very short follow-up query and we have previous context
    if is_follow_up and last_answer and len(cleaned_user_q.split()) <= 3:
        follow_up_response = f"Regarding your previous question, here is some more context: {last_answer}"
        return jsonify({
            'answer': follow_up_response,
            'matched_question': 'Follow-up Context',
            'score': 1.0
        })

    # Standard TF-IDF Matching
    processed_user_q = preprocess_text(user_question)
    
    # Fallback if no words left after preprocessing
    if not processed_user_q:
        processed_user_q = cleaned_user_q

    if not processed_faqs or tfidf_matrix is None:
        return jsonify({'answer': 'My knowledge base is currently empty.', 'score': 0})

    user_vector = vectorizer.transform([processed_user_q])
    similarities = cosine_similarity(user_vector, tfidf_matrix).flatten()
    
    best_idx = np.argmax(similarities)
    best_score = similarities[best_idx]
    
    if best_score >= SIMILARITY_THRESHOLD:
        best_answer = faq_answers[best_idx]
        best_question = faq_questions[best_idx]
        
        # Save to session memory
        session['last_question'] = user_question
        session['last_answer'] = best_answer
        
        return jsonify({
            'answer': best_answer,
            'matched_question': best_question,
            'score': round(float(best_score), 2)
        })
    else:
        return jsonify({
            'answer': "I'm sorry, I don't have information on that yet. Could you rephrase your question or ask about the CodeAlpha Internship?",
            'matched_question': None,
            'score': round(float(best_score), 2)
        })

if __name__ == '__main__':
    app.run(debug=True)
