# 🚀 Setup Instructions for New PC

This guide will help you set up and run the Twitter Sentiment Analysis project on a new computer.

## 📋 Prerequisites

Before starting, ensure you have:
- **Python 3.8 or higher** installed
  - Check: `python --version` or `python3 --version`
  - Download: [python.org](https://www.python.org/downloads/)
- **pip** (comes with Python)
  - Check: `pip --version`

---

## 🛠️ Installation Steps

### **⚡ Quick Setup (Recommended)**

The easiest way to set up the project is using the provided setup scripts:

#### **Windows:**
```bash
# Navigate to project directory
cd path/to/proj_sentimentAnalysis

# Run setup script
setup.bat
```

#### **macOS/Linux:**
```bash
# Navigate to project directory
cd path/to/proj_sentimentAnalysis

# Make script executable (first time only)
chmod +x setup.sh

# Run setup script
./setup.sh
```

The setup scripts will automatically:
1. Check if Python is installed
2. Create virtual environment
3. Install all dependencies
4. Download NLTK data

After setup completes, activate the virtual environment and run:
```bash
# Windows
venv\Scripts\activate
python app.py

# macOS/Linux
source venv/bin/activate
python app.py
```

---

### **📝 Manual Setup (Alternative Method)**

If you prefer to set up manually or the scripts don't work:

### **Step 1: Navigate to Project Directory**

```bash
cd path/to/proj_sentimentAnalysis
```

### **Step 2: Create Virtual Environment**

#### **Windows (PowerShell/CMD):**
```bash
python -m venv venv
venv\Scripts\activate
```

#### **macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Note:** You should see `(venv)` in your terminal prompt after activation.

### **Step 3: Install Dependencies**

```bash
pip install -r requirements.txt
```

This will install:
- Flask 3.0.0
- flask-cors 4.0.0
- nltk 3.8.1
- numpy, pandas, scikit-learn, scipy
- gunicorn (for production)

### **Step 4: Download NLTK Data**

```bash
python -c "import nltk; nltk.download('stopwords')"
```

### **Step 5: Verify Model Files**

Ensure these files exist in the project root:
- ✅ `sentiment_model.pkl`
- ✅ `tfidf_vectorizer.pkl`

If missing, you'll need to train the model using `twitter_sentiment_analysis.ipynb`.

---

## ▶️ Running the Application

### **Start the Server**

```bash
python app.py
```

**Expected output:**
```
Model and vectorizer loaded successfully!
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

### **Access the Application**

1. Open your web browser
2. Navigate to: **http://localhost:5000**
3. Start analyzing sentiment!

### **Stop the Server**

Press `Ctrl + C` in the terminal.

---

## 🔧 Quick Commands Reference

### **Using Setup Scripts (Easiest):**

**Windows:**
```bash
setup.bat
```

**macOS/Linux:**
```bash
chmod +x setup.sh
./setup.sh
```

### **Manual Setup - Windows:**
```bash
# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download NLTK data
python -c "import nltk; nltk.download('stopwords')"

# Run the application
python app.py
```

### **macOS/Linux:**
```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Download NLTK data
python -c "import nltk; nltk.download('stopwords')"

# Run the application
python app.py
```

---

## 🐛 Troubleshooting

### **Problem: Python Not Found**
- Use `python3` instead of `python`
- Ensure Python is added to your system PATH

### **Problem: Model Files Not Found**
- Check if `sentiment_model.pkl` and `tfidf_vectorizer.pkl` exist
- If missing, train the model using `twitter_sentiment_analysis.ipynb`

### **Problem: Port 5000 Already in Use**
- Change port in `app.py` line 138: `port=8000`
- Or find and stop the process using port 5000

### **Problem: Module Not Found**
- Ensure virtual environment is activated
- Reinstall: `pip install -r requirements.txt`

### **Problem: NLTK Stopwords Error**
```bash
python -c "import nltk; nltk.download('stopwords')"
```

---

## 📦 Production Deployment (Optional)

For production, use Gunicorn:

```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

---

## ✅ Verification Checklist

Before running, verify:
- [ ] Python 3.8+ installed
- [ ] Virtual environment created and activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] NLTK stopwords downloaded
- [ ] Model files present (`sentiment_model.pkl`, `tfidf_vectorizer.pkl`)
- [ ] Port 5000 available

---

## 📝 Project Structure

```
proj_sentimentAnalysis/
│
├── app.py                          # Flask application
├── sentiment_model.pkl             # Trained model
├── tfidf_vectorizer.pkl           # TF-IDF vectorizer
├── requirements.txt                # Python dependencies
├── setup.bat                       # Windows setup script
├── setup.sh                        # macOS/Linux setup script
├── templates/
│   └── index.html                  # Frontend interface
└── twitter_sentiment_analysis.ipynb # Model training notebook
```

---

**🎉 Once you see "Running on http://127.0.0.1:5000", you're all set!**

