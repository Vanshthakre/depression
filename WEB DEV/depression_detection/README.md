# Depression Detection - MindCare Web Application

A beautiful and intelligent web application that uses machine learning to analyze text and detect potential depression indicators, providing supportive guidance.

## Features

✨ **Modern UI Design**
- Attractive gradient-based interface
- Responsive design (works on desktop, tablet, mobile)
- Smooth animations and transitions
- Interactive gauge chart for risk visualization

🧠 **AI-Powered Analysis**
- Machine learning model trained on depression datasets
- TF-IDF text vectorization
- Real-time text analysis
- Probability-based risk assessment

💡 **Smart Recommendations**
- Personalized advice based on input
- Curated mental health resources
- Support network links
- Professional help directory

📊 **Analytics Dashboard**
- Training data statistics
- Model accuracy metrics
- Risk level visualization

## Project Structure

```
depression_detection/
├── flask_app.py                 # Flask backend application
├── train_model.py              # Model training script
├── model.pkl                   # Trained ML model
├── tfidf.pkl                   # TF-IDF vectorizer
├── depression_dataset_200.csv  # Training dataset (200 samples)
├── depression_dataset_large.csv # Large training dataset
├── depression_data.csv         # Original dataset
├── requirements.txt            # Python dependencies
├── templates/
│   └── index.html             # Main web interface
└── static/
    ├── style.css              # Styling and layout
    └── script.js              # Interactive functionality
```

## Installation

### 1. Clone or Download
Make sure you have all files in your `depression_detection` folder.

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install Flask pandas numpy scikit-learn
```

### 3. Verify Model Files
Ensure these files exist in the depression_detection folder:
- `model.pkl` (trained model)
- `tfidf.pkl` (TF-IDF vectorizer)
- `depression_dataset_large.csv` (dataset)

## Running the Application

### Method 1: Run Flask App (Recommended)

```bash
python flask_app.py
```

The app will start at: **http://localhost:5000**

### Method 2: Run with Python Directly

```bash
cd depression_detection
python flask_app.py
```

Then open your browser and go to: **http://127.0.0.1:5000**

## How to Use

1. **Navigate to the website** - Open http://localhost:5000 in your browser
2. **Enter your thoughts** - Type or paste text describing how you're feeling
3. **Click Analyze** - The AI will analyze your text
4. **View Results** - See the risk assessment and recommendations
5. **Explore Resources** - Find mental health support options

## How It Works

### Analysis Process

1. **Text Input** → User enters text in the textarea
2. **TF-IDF Vectorization** → Text is converted to numerical features
3. **ML Prediction** → Logistic Regression model predicts depression likelihood
4. **Probability Calculation** → Confidence score is generated
5. **Advice Generation** → Similar samples from dataset provide tailored advice
6. **Result Display** → Visual gauge and recommendations shown

### Model Details

- **Algorithm**: Logistic Regression with TF-IDF
- **Features**: 8000 max features with bigrams
- **Training**: 200 depression and non-depression text samples
- **Accuracy**: ~94% on test data
- **Class Weight**: Balanced to handle imbalanced data

## API Endpoints

### POST /api/detect
Analyze text for depression indicators.

**Request:**
```json
{
  "text": "Your text here..."
}
```

**Response:**
```json
{
  "success": true,
  "prediction": 1,
  "probability": 0.75,
  "advice": "Recommended support message...",
  "message": "Analysis complete"
}
```

### GET /api/stats
Get dataset statistics.

**Response:**
```json
{
  "total_samples": 10000,
  "depressed": 5000,
  "non_depressed": 5000,
  "depressed_percent": 50.0
}
```

## Customization

### Change Model Path
Edit `flask_app.py`:
```python
model = pickle.load(open("path/to/model.pkl", "rb"))
tfidf = pickle.load(open("path/to/tfidf.pkl", "rb"))
df = pd.read_csv("path/to/dataset.csv")
```

### Modify UI Colors
Edit `static/style.css`:
```css
:root {
    --primary-color: #6366f1;
    --secondary-color: #8b5cf6;
    /* ... other colors ... */
}
```

### Train New Model
```bash
python train_model.py
```

This will create updated `model.pkl` and `tfidf.pkl` files.

## Important Disclaimer

⚠️ **This is an AI analysis tool and should NOT replace professional medical advice.**

- Results are for awareness purposes only
- Not a substitute for professional mental health diagnosis
- Always consult a licensed therapist or psychiatrist
- In crisis, please contact emergency services

## Mental Health Resources

- **National Suicide Prevention Lifeline**: 1-800-273-8255 (US)
- **Crisis Text Line**: Text HOME to 741741
- **International Association for Suicide Prevention**: https://www.iasp.info/resources/Crisis_Centres/

## Technologies Used

- **Backend**: Flask (Python web framework)
- **Frontend**: HTML5, CSS3, JavaScript
- **ML Library**: scikit-learn
- **Data Processing**: pandas, numpy
- **Vectorization**: TF-IDF

## Browser Support

- Chrome (recommended)
- Firefox
- Safari
- Edge
- Mobile browsers (iOS Safari, Chrome Mobile)

## Troubleshooting

### Port Already in Use
If port 5000 is busy:
```bash
python flask_app.py --port 8000
```

### Model Load Error
Ensure pickle files are in the same directory:
```bash
ls *.pkl
```

### Module Not Found
Install missing dependencies:
```bash
pip install -r requirements.txt
```

## Future Enhancements

- [ ] User accounts and history tracking
- [ ] Multi-language support
- [ ] Advanced sentiment analysis
- [ ] Integration with therapy platforms
- [ ] Real-time crisis detection
- [ ] Mobile app version
- [ ] API for third-party integration

## License

This project is for educational and awareness purposes.

## Contact & Support

For questions or feedback:
- Email: info@mindcare.com
- Website: [Your website]
- GitHub: [Your repo]

---

**Remember: Your mental health matters. Reach out for help when needed.** 💙
