# Quick Setup Guide - MindCare Depression Detection App

## For Windows Users

### Step 1: Navigate to the Project Folder
Open Command Prompt (CMD) or PowerShell and navigate to:
```
cd "path\to\depression_detection"
```

### Step 2: Run the Quick Start Script
Simply double-click **`run.bat`** in the depression_detection folder.

**OR** run this in Command Prompt:
```
run.bat
```

The script will:
- ✓ Install all required packages
- ✓ Start the Flask server
- ✓ Display the URL to access the app

### Step 3: Open in Browser
Once you see:
```
Running on http://127.0.0.1:5000
```

Open your browser and go to: **http://localhost:5000**

---

## For Mac/Linux Users

### Step 1: Navigate to Project Folder
```bash
cd path/to/depression_detection
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

Or with pip3:
```bash
pip3 install -r requirements.txt
```

### Step 3: Run the Application
```bash
python flask_app.py
```

Or:
```bash
python3 flask_app.py
```

### Step 4: Open in Browser
Go to: **http://localhost:5000**

---

## Verify Everything is Working

After opening the web app:

1. ✓ See the MindCare homepage with navigation
2. ✓ Find the "Depression Detection Analysis" section
3. ✓ Try typing sample text and clicking "Analyze"
4. ✓ See the results with risk gauge

---

## Required Files Check

Make sure these files exist in the depression_detection folder:

- ✓ `flask_app.py` - Main application
- ✓ `model.pkl` - ML model (from training)
- ✓ `tfidf.pkl` - Text vectorizer (from training)
- ✓ `depression_dataset_large.csv` - Training data
- ✓ `templates/index.html` - Web interface
- ✓ `static/style.css` - Styling
- ✓ `static/script.js` - Interactivity
- ✓ `requirements.txt` - Python dependencies

---

## If You Encounter Issues

### Issue: "Python is not installed"
**Solution**: Install Python from https://www.python.org/
- Make sure to check "Add Python to PATH" during installation

### Issue: "Module not found" error
**Solution**: Reinstall dependencies
```bash
pip install --upgrade -r requirements.txt
```

### Issue: Port 5000 is already in use
**Solution**: Edit flask_app.py and change:
```python
if __name__ == '__main__':
    app.run(debug=True, port=8000)  # Changed from 5000 to 8000
```

Then open: http://localhost:8000

### Issue: Model/TF-IDF files not found
**Solution**: Make sure `model.pkl` and `tfidf.pkl` are in the same folder as `flask_app.py`

### Issue: CSV file not found
**Solution**: Ensure `depression_dataset_large.csv` is in the same folder

---

## Features Overview

### 1. **Text Analysis**
- Input your thoughts/feelings
- AI analyzes the text using a trained ML model
- Get instant depression risk assessment

### 2. **Interactive Results**
- Visual gauge showing risk percentage
- Color-coded warnings (green = low risk, red = high risk)
- Personalized advice based on analysis

### 3. **Mental Health Resources**
- Links to crisis helplines
- Information about support groups
- Professional help directory
- Self-care articles

### 4. **Statistics Dashboard**
- Training data statistics
- Model accuracy metrics
- Dataset composition

---

## Understanding the Analysis

**What the model does:**
1. Takes your text input
2. Converts it to numerical features (TF-IDF)
3. Uses a trained Logistic Regression model
4. Predicts if it shows depression indicators
5. Provides confidence score (0-100%)

**Interpretation:**
- **0-30%**: Low depression risk - maintain self-care
- **30-70%**: Moderate risk - consider professional support
- **70-100%**: High risk - strongly recommend consulting mental health professional

---

## Privacy & Security

- ✓ All analysis happens on your local machine
- ✓ No data is stored or sent to external servers
- ✓ Text is processed and immediately discarded
- ✓ Completely private and confidential

---

## Important Disclaimer

⚠️ **This tool is for awareness and education ONLY**

- NOT a substitute for professional diagnosis
- NOT a replacement for therapy or counseling
- Should NOT be used for self-diagnosis
- Always consult licensed mental health professionals

### Crisis Resources:
- **US Suicide Prevention Lifeline**: 1-800-273-8255
- **Crisis Text Line**: Text HOME to 741741
- **International**: https://www.iasp.info/resources/Crisis_Centres/

---

## Next Steps

1. ✓ Run the application
2. ✓ Explore the interface
3. ✓ Try the analysis tool
4. ✓ Read the about section to understand how it works
5. ✓ Share feedback and suggestions

---

## Support

For issues or questions:
1. Check this guide's troubleshooting section
2. Review the README.md file
3. Check Flask error messages in console

Enjoy using MindCare! 💙
