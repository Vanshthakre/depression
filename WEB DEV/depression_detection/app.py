# app.py
import streamlit as st
import pickle
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import os
import traceback

# Replace direct loads with cached safe loader
@st.cache_resource
def load_resources():
	# load model and tfidf
	try:
		model = pickle.load(open("model.pkl", "rb"))
		tfidf = pickle.load(open("tfidf.pkl", "rb"))
	except Exception as e:
		return None, None, None, f"Failed to load model/tfidf: {e}"
	# load dataframe
	try:
		df = pd.read_csv("depression_dataset_large.csv")
	except Exception as e:
		return model, tfidf, None, f"Failed to load dataset: {e}"
	return model, tfidf, df, None

model, tfidf, df, load_err = load_resources()
if load_err:
	st.error(load_err)
	st.stop()

# Validate dataset columns
required_cols = {"text", "label", "advice"}
if not required_cols.issubset(set(df.columns)):
	st.error(f"Dataset missing required columns: {required_cols - set(df.columns)}")
	st.stop()

# Robust probability extraction
def get_probability(model, vec):
	# try predict_proba
	if hasattr(model, "predict_proba"):
		try:
			probs = model.predict_proba(vec)
			# determine positive class index if classes_ present
			if hasattr(model, "classes_"):
				classes = list(model.classes_)
				# prefer class label 1, else assume second column
				if 1 in classes:
					pos_idx = classes.index(1)
				else:
					pos_idx = 1 if probs.shape[1] > 1 else 0
			else:
				pos_idx = 1 if probs.shape[1] > 1 else 0
			return float(probs[0][pos_idx])
		except Exception:
			pass
	# try decision_function -> sigmoid
	if hasattr(model, "decision_function"):
		try:
			score = model.decision_function(vec)[0]
			prob = 1.0 / (1.0 + np.exp(-score))
			return float(prob)
		except Exception:
			pass
	# fallback to predict (0/1)
	try:
		pred = model.predict(vec)[0]
		return float(pred)
	except Exception:
		return 0.0

st.title("🧠 Depression Detection with Advice")

# Text Cleaning Function
def clean_text(t):
    t = t.lower().strip()
    return t

text = st.text_area("Enter your feelings:")

# add threshold control
threshold = st.sidebar.slider("Detection threshold", 0.0, 1.0, 0.40, 0.01)

if st.button("Predict"):
    if text.strip() == "":
        st.warning("Please enter some text.")
    else:
        cleaned = clean_text(text)
        vec_input = tfidf.transform([cleaned])
        with st.spinner("Analyzing..."):
            prob = get_probability(model, vec_input)

        # show probability for transparency
        st.write(f"Predicted depression probability: {prob:.3f}")

        if prob >= threshold:
            st.error("⚠️ Depression signs detected")
            df_depressed = df[df['label'] == 1].reset_index(drop=True)
            if df_depressed.empty:
                st.warning("No depressed examples in dataset to provide advice.")
            else:
                similarities = cosine_similarity(
                    vec_input,
                    tfidf.transform(df_depressed['text'])
                ).flatten()
                best_idx = int(np.argmax(similarities))
                st.info("Advice:\n" + str(df_depressed.loc[best_idx, "advice"]))
        else:
            st.success("😊 No depression signs detected")
            df_non_depressed = df[df['label'] == 0].reset_index(drop=True)
            if df_non_depressed.empty:
                st.warning("No non-depressed examples in dataset to provide advice.")
            else:
                similarities = cosine_similarity(
                    vec_input,
                    tfidf.transform(df_non_depressed['text'])
                ).flatten()
                best_idx = int(np.argmax(similarities))
                st.info("Advice:\n" + str(df_non_depressed.loc[best_idx, "advice"]))
