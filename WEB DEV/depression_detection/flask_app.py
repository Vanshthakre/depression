from flask import Flask, render_template, request, jsonify
import pickle
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import os

app = Flask(__name__)

# Load resources
def load_resources():
    try:
        model = pickle.load(open(os.path.join(os.path.dirname(__file__), "model.pkl"), "rb"))
        tfidf = pickle.load(open(os.path.join(os.path.dirname(__file__), "tfidf.pkl"), "rb"))
        df = pd.read_csv(os.path.join(os.path.dirname(__file__), "depression_dataset_large.csv"))
        return model, tfidf, df
    except Exception as e:
        print(f"Error loading resources: {e}")
        return None, None, None

model, tfidf, df = load_resources()

def get_probability(model, vec):
    if hasattr(model, "predict_proba"):
        try:
            probs = model.predict_proba(vec)
            if hasattr(model, "classes_"):
                classes = list(model.classes_)
                if 1 in classes:
                    pos_idx = classes.index(1)
                else:
                    pos_idx = 1 if probs.shape[1] > 1 else 0
            else:
                pos_idx = 1 if probs.shape[1] > 1 else 0
            return probs[0, pos_idx]
        except Exception as e:
            print(f"Error in predict_proba: {e}")
            return None
    return None

def get_advice(text):
    vec = tfidf.transform([text])
    similarities = cosine_similarity(vec, tfidf.transform(df['text'].head(100)))
    top_idx = similarities[0].argmax()
    
    if 'advice' in df.columns:
        advice = df.iloc[top_idx]['advice']
    else:
        advice = "Please consider speaking with a mental health professional for personalized support."
    
    return advice


# Fallback simple keyword-based analyzer when ML model fails to load
def fallback_analyze(text):
    text_l = text.lower()
    # keyword weights (rough indicators)
    keywords = {
        'suicide': 2.0, 'kill myself': 2.0, 'end my life': 2.0,
        'hopeless': 1.2, 'worthless': 1.0, 'useless': 1.0,
        'depress': 1.2, 'sad': 0.6, 'unhappy': 0.6, 'down': 0.4,
        'tired': 0.3, 'fatigue': 0.5, 'sleep': 0.2, 'insomnia': 0.6,
        'anxious': 0.5, 'anxiety': 0.6, 'panic': 0.8, 'alone': 0.6,
        'cry': 0.8, 'crying': 0.8, 'no interest': 1.0, 'no energy': 0.8
    }

    score = 0.0
    for k, w in keywords.items():
        if k in text_l:
            score += w

    # Normalize score to probability-like 0-1 range
    prob = min(0.99, score / 3.0)
    prediction = 1 if prob >= 0.4 else 0

    # Simple advice mapping
    if 'suicide' in text_l or 'kill myself' in text_l or 'end my life' in text_l:
        advice = "If you're thinking about harming yourself, please contact emergency services or a crisis hotline immediately."
    elif prob >= 0.7:
        advice = "This text shows strong signs of depression. Please seek professional help and contact someone you trust."
    elif prob >= 0.4:
        advice = "There are signs of distress. Consider speaking with a mental health professional and using self-care strategies."
    else:
        advice = "No major indicators detected; continue self-care and reach out if things worsen."

    return int(prediction), float(prob), advice

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/detect', methods=['POST'])
def detect():
    try:
        data = request.json
        text = data.get('text', '').strip()

        if not text:
            return jsonify({'error': 'Please enter some text'}), 400

        # If model couldn't be loaded, use fallback analyzer
        if model is None or tfidf is None or df is None:
            pred, prob, advice = fallback_analyze(text)
            return jsonify({
                'success': True,
                'prediction': int(pred),
                'probability': float(prob),
                'advice': advice,
                'message': 'Analysis complete (fallback)'
            })

        # Vectorize
        vec = tfidf.transform([text])

        # Predict
        prediction = model.predict(vec)[0]
        probability = get_probability(model, vec)

        # Get advice
        advice = get_advice(text)

        return jsonify({
            'success': True,
            'prediction': int(prediction),
            'probability': float(probability) if probability is not None else 0.5,
            'advice': str(advice) if advice else "Please consider speaking with a mental health professional.",
            'message': 'Analysis complete'
        })
    except Exception as e:
        print(f"Error in detect: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/stats', methods=['GET'])
def stats():
    try:
        total_samples = len(df)
        depressed_count = (df['label'] == 1).sum()
        non_depressed_count = (df['label'] == 0).sum()
        
        return jsonify({
            'total_samples': int(total_samples),
            'depressed': int(depressed_count),
            'non_depressed': int(non_depressed_count),
            'depressed_percent': float((depressed_count / total_samples * 100) if total_samples > 0 else 0)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
