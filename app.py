from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import pickle
import re
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer
import nltk

# Download required NLTK data
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

app = Flask(__name__)
CORS(app)

# Load the trained model and vectorizer
try:
    with open('sentiment_model.pkl', 'rb') as f:
        model = pickle.load(f)
    with open('tfidf_vectorizer.pkl', 'rb') as f:
        vectorizer = pickle.load(f)
    print("Model and vectorizer loaded successfully!")
except FileNotFoundError:
    print("Error: Model files not found. Please ensure sentiment_model.pkl and tfidf_vectorizer.pkl are in the same directory.")
    model = None
    vectorizer = None

# Initialize Porter Stemmer
port_stem = PorterStemmer()

def stemming(content):
    """
    Preprocess and stem the input text.
    """
    stemmed_content = re.sub('[^a-zA-Z]', ' ', content)
    stemmed_content = stemmed_content.lower()
    stemmed_content = stemmed_content.split()
    stemmed_content = [port_stem.stem(word) for word in stemmed_content 
                      if word not in stopwords.words('english')]
    stemmed_content = ' '.join(stemmed_content)
    return stemmed_content

def get_word_frequencies(text, stemmed_text):
    """
    Get word frequencies from the processed text for visualization.
    """
    from collections import Counter
    
    # Get stemmed words
    words = stemmed_text.split()
    word_freq = Counter(words)
    
    # Get top 15 words
    top_words = dict(word_freq.most_common(15))
    
    return top_words

def predict_sentiment(text):
    """
    Predicts the sentiment of a given text string.
    Returns sentiment label, confidence score, and word frequencies.
    """
    if not model or not vectorizer:
        return None, None, None, "Model not loaded"
    
    if not text or text.strip() == "":
        return None, None, None, "Please enter some text"
    
    # Preprocess the text
    stemmed_content = stemming(text)
    
    if not stemmed_content:
        return None, None, None, "No valid words found after preprocessing"
    
    # Vectorize the processed text
    text_vector = vectorizer.transform([stemmed_content])
    
    # Predict using the loaded model
    prediction = model.predict(text_vector)
    
    # Get probability scores
    probabilities = model.predict_proba(text_vector)[0]
    confidence = max(probabilities) * 100
    
    sentiment = 'Positive' if prediction[0] == 1 else 'Negative'
    
    # Get word frequencies for visualization
    word_freq = get_word_frequencies(text, stemmed_content)
    
    return sentiment, confidence, word_freq, None

@app.route('/')
def home():
    """Render the home page"""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """API endpoint for sentiment prediction"""
    try:
        data = request.get_json()
        tweet_text = data.get('tweet', '')
        
        sentiment, confidence, word_freq, error = predict_sentiment(tweet_text)
        
        if error:
            return jsonify({
                'success': False,
                'error': error
            }), 400
        
        return jsonify({
            'success': True,
            'sentiment': sentiment,
            'confidence': round(confidence, 2),
            'original_text': tweet_text,
            'processed_text': stemming(tweet_text),
            'word_frequencies': word_freq
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None and vectorizer is not None
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
