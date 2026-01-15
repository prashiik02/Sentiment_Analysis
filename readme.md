# Twitter Sentiment Analysis Web Application

A professional machine learning web application that analyzes the sentiment of tweets using Logistic Regression and TF-IDF vectorization.

## Features

- **Real-time Sentiment Analysis**: Instantly analyze tweet sentiment (Positive/Negative)
- **Confidence Score**: Get probability-based confidence scores for predictions
- **Text Preprocessing Visualization**: See how your text is processed before analysis
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **Example Tweets**: Quick-start with pre-loaded example tweets
- **Modern UI**: Beautiful gradient design with smooth animations

## Tech Stack

- **Backend**: Flask (Python)
- **Machine Learning**: Scikit-learn (Logistic Regression + TF-IDF)
- **NLP**: NLTK (Natural Language Toolkit)
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Model Accuracy**: 77.67% on test data

## Project Structure

```
sentiment-analysis/
│
├── app.py                          # Flask application
├── sentiment_model.pkl             # Trained logistic regression model
├── tfidf_vectorizer.pkl           # Fitted TF-IDF vectorizer
├── requirements.txt                # Python dependencies
├── README.md                       # Project documentation
│
├── templates/
│   └── index.html                  # Frontend interface
│
└── twitter_sentiment_analysis.ipynb # Model training notebook
```

## 🚀 Quick Start (New System Setup)

### Prerequisites

- **Python 3.8 or higher** - [Download here](https://www.python.org/downloads/)
- **pip** (comes with Python)
- **Model files** (`sentiment_model.pkl` and `tfidf_vectorizer.pkl`)

### Installation Steps

1. **Navigate to project directory:**
   ```bash
   cd path/to/proj_sentimentAnalysis
   ```

2. **Create virtual environment:**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Download NLTK data:**
   ```bash
   python -c "import nltk; nltk.download('stopwords')"
   ```

5. **Verify model files exist:**
   - Check for `sentiment_model.pkl` and `tfidf_vectorizer.pkl` in root directory
   - If missing, train the model using `twitter_sentiment_analysis.ipynb`

### Running the Application

```bash
python app.py
```

Then open your browser to: **http://localhost:5000**

> 📖 **For detailed setup instructions, troubleshooting, and production deployment, see [SETUP_GUIDE.md](SETUP_GUIDE.md)**

### Using the Web Interface

1. Open your browser and navigate to `http://localhost:5000`
2. Enter a tweet in the text area (up to 500 characters)
3. Click "Analyze Sentiment" or press Enter
4. View the results including:
   - Sentiment classification (Positive/Negative)
   - Confidence score
   - Original and processed text

### API Endpoint

You can also use the API programmatically:

```python
import requests

url = "http://localhost:5000/predict"
data = {"tweet": "I love this product!"}

response = requests.post(url, json=data)
result = response.json()

print(result)
# Output: {
#   "success": true,
#   "sentiment": "Positive",
#   "confidence": 85.67,
#   "original_text": "I love this product!",
#   "processed_text": "love product"
# }
```

## Model Details

### Training Data
- **Dataset**: Sentiment140 (1.6 million tweets)
- **Classes**: Binary (0 = Negative, 1 = Positive)
- **Train/Test Split**: 80/20

### Preprocessing Pipeline
1. Remove non-alphabetic characters
2. Convert to lowercase
3. Tokenization
4. Remove stopwords
5. Porter Stemming
6. TF-IDF vectorization

### Model Performance
- **Algorithm**: Logistic Regression
- **Test Accuracy**: 77.67%
- **Regularization**: C=1.0
- **Max Iterations**: 1000

## Deployment

### Using Gunicorn (Production)

```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Docker Deployment (Optional)

Create a `Dockerfile`:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN python -c "import nltk; nltk.download('stopwords')"

COPY . .

EXPOSE 5000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

Build and run:

```bash
docker build -t sentiment-analysis .
docker run -p 5000:5000 sentiment-analysis
```

## Future Enhancements

- [ ] Add support for multiple languages
- [ ] Implement sentiment intensity scoring (very positive, neutral, very negative)
- [ ] Add batch processing for multiple tweets
- [ ] Include sentiment trend visualization
- [ ] Add user authentication and history tracking
- [ ] Implement real-time Twitter API integration
- [ ] Deploy using cloud services (AWS, GCP, Azure)

## Troubleshooting

### Model Files Not Found
If you get an error about missing model files, make sure to:
1. Run the Jupyter notebook first to train and save the models
2. Ensure `sentiment_model.pkl` and `tfidf_vectorizer.pkl` are in the root directory

### NLTK Stopwords Error
If you encounter stopwords errors:
```python
import nltk
nltk.download('stopwords')
```

### Port Already in Use
If port 5000 is already occupied:
```bash
python app.py --port 8000
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License.

## Acknowledgments

- Dataset: Sentiment140 dataset
- Libraries: Flask, Scikit-learn, NLTK
- Inspiration: Twitter sentiment analysis research

## Contact

For questions or feedback, please open an issue in the repository.

---

**Made with ❤️ for NLP and Machine Learning enthusiasts**
