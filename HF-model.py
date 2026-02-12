from transformers import pipeline
import tkinter as tk
import torch

# Load the pretrained sentiment analysis pipeline
classifier = pipeline("sentiment-analysis")

def predict_sentiment():
    text = entry.get()
    if not text.strip():
        label_result.config(text="Please enter some text.")
        return

    result = classifier(text)[0]
    label = result['label']
    score = result['score']

    label_result.config(text=f"{label} ({score:.2f})")

# Setup Tkinter window
root = tk.Tk()
root.title("Hugging Face Sentiment Analysis")

# Input field
entry = tk.Entry(root, width=50)
entry.pack(pady=10)

# Analyze button
button = tk.Button(root, text="Analyze Sentiment", command=predict_sentiment)
button.pack(pady=5)

# Result label
label_result = tk.Label(root, text="Enter text and click Analyze")
label_result.pack(pady=10)

root.mainloop()
