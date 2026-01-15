# 📦 How to Add This Project to GitHub

This guide will walk you through adding your Twitter Sentiment Analysis project to GitHub.

---

## 🚀 Step-by-Step Instructions

### **Step 1: Create a GitHub Account (if you don't have one)**

1. Go to [github.com](https://github.com)
2. Sign up for a free account
3. Verify your email address

---

### **Step 2: Create a New Repository on GitHub**

1. Log in to GitHub
2. Click the **"+"** icon in the top right corner
3. Select **"New repository"**
4. Fill in the details:
   - **Repository name**: `proj_sentimentAnalysis` (or any name you prefer)
   - **Description**: "Twitter Sentiment Analysis Web Application using Machine Learning"
   - **Visibility**: Choose **Public** or **Private**
   - **DO NOT** check "Initialize this repository with a README" (we already have files)
   - **DO NOT** add .gitignore or license (we already have .gitignore)
5. Click **"Create repository"**

---

### **Step 3: Initialize Git in Your Project**

Open your terminal/command prompt in the project directory and run:

#### **Windows (PowerShell/CMD):**
```bash
cd C:\Users\hp\OneDrive\Documents\proj_sentimentAnalysis
```

#### **macOS/Linux:**
```bash
cd path/to/proj_sentimentAnalysis
```

Then run:
```bash
git init
```

---

### **Step 4: Add All Files to Git**

```bash
git add .
```

This will add all files (respecting the `.gitignore` file, so `venv/` and other unwanted files won't be added).

---

### **Step 5: Create Your First Commit**

```bash
git commit -m "Initial commit: Twitter Sentiment Analysis project"
```

---

### **Step 6: Connect to GitHub Repository**

After creating the repository on GitHub, you'll see a page with setup instructions. Copy the repository URL (it will look like):
- `https://github.com/yourusername/proj_sentimentAnalysis.git` (HTTPS)
- or `git@github.com:yourusername/proj_sentimentAnalysis.git` (SSH)

Then run:
```bash
git remote add origin https://github.com/yourusername/proj_sentimentAnalysis.git
```

**Replace `yourusername` with your actual GitHub username!**

---

### **Step 7: Push to GitHub**

```bash
git branch -M main
git push -u origin main
```

You'll be prompted for your GitHub username and password (or personal access token).

---

## 🔐 Authentication (Important!)

GitHub no longer accepts passwords for HTTPS. You need a **Personal Access Token**:

### **Create a Personal Access Token:**

1. Go to GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Click **"Generate new token (classic)"**
3. Give it a name (e.g., "Sentiment Analysis Project")
4. Select scopes: Check **"repo"** (full control of private repositories)
5. Click **"Generate token"**
6. **Copy the token immediately** (you won't see it again!)

When pushing, use:
- **Username**: Your GitHub username
- **Password**: Paste your personal access token

---

## 📋 Complete Command Sequence

Here's the complete sequence of commands to run:

```bash
# 1. Navigate to project directory
cd C:\Users\hp\OneDrive\Documents\proj_sentimentAnalysis

# 2. Initialize git
git init

# 3. Add all files
git add .

# 4. Create first commit
git commit -m "Initial commit: Twitter Sentiment Analysis project"

# 5. Add remote repository (replace with your URL)
git remote add origin https://github.com/yourusername/proj_sentimentAnalysis.git

# 6. Rename branch to main (if needed)
git branch -M main

# 7. Push to GitHub
git push -u origin main
```

---

## ✅ Verify Upload

1. Go to your GitHub repository page
2. You should see all your project files:
   - `app.py`
   - `requirements.txt`
   - `sentiment_model.pkl`
   - `tfidf_vectorizer.pkl`
   - `templates/index.html`
   - `setup.bat` and `setup.sh`
   - `.gitignore`
   - Documentation files
   - etc.

---

## 🔄 Future Updates

After making changes to your project:

```bash
# 1. Check what changed
git status

# 2. Add changed files
git add .

# 3. Commit changes
git commit -m "Description of your changes"

# 4. Push to GitHub
git push
```

---

## 🐛 Troubleshooting

### **Problem: "remote origin already exists"**
```bash
git remote remove origin
git remote add origin https://github.com/yourusername/proj_sentimentAnalysis.git
```

### **Problem: "Authentication failed"**
- Make sure you're using a Personal Access Token, not your password
- Check that the token has "repo" scope enabled

### **Problem: "Large files" (model files)**
If GitHub complains about large files:
- The `.pkl` files might be large
- Consider using [Git LFS](https://git-lfs.github.com/) for large files:
  ```bash
  git lfs install
  git lfs track "*.pkl"
  git add .gitattributes
  git add *.pkl
  git commit -m "Add model files with Git LFS"
  ```

### **Problem: "Permission denied"**
- Make sure you have write access to the repository
- Check that you're using the correct repository URL

---

## 📝 What Gets Uploaded

Thanks to `.gitignore`, these files will **NOT** be uploaded:
- ❌ `venv/` (virtual environment)
- ❌ `__pycache__/` (Python cache)
- ❌ `*.pyc` (compiled Python files)
- ❌ IDE files (`.vscode/`, `.idea/`)
- ❌ OS files (`.DS_Store`, `Thumbs.db`)

These files **WILL** be uploaded:
- ✅ `app.py`
- ✅ `requirements.txt`
- ✅ `sentiment_model.pkl`
- ✅ `tfidf_vectorizer.pkl`
- ✅ `templates/index.html`
- ✅ `setup.bat` and `setup.sh`
- ✅ `.gitignore`
- ✅ All documentation files
- ✅ `twitter_sentiment_analysis.ipynb`

---

## 🎉 Success!

Once uploaded, your project will be available at:
`https://github.com/yourusername/proj_sentimentAnalysis`

You can share this link with others, and they can clone your repository!

---

## 📚 Additional Resources

- [GitHub Docs](https://docs.github.com/)
- [Git Basics](https://git-scm.com/book/en/v2/Getting-Started-Git-Basics)
- [Creating a Personal Access Token](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token)
