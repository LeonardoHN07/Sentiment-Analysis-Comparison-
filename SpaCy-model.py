import spacy
import random
import tkinter as tk    
from TrainingData import TRAIN_DATA
from spacy.training.example import Example


nlp = spacy.blank("en")

textcat = nlp.add_pipe("textcat")

textcat.add_label("POSITIVE")
textcat.add_label("NEGATIVE")

nlp.initialize()

n_iter = 30
for i in range(n_iter):
    random.shuffle(TRAIN_DATA)
    losses = {}
    for text, annotations in TRAIN_DATA:
        doc = nlp.make_doc(text)
        example = Example.from_dict(doc, annotations)
        nlp.update([example], losses=losses)
    print(f"Iteration {i+1}, Losses: {losses}")

output_dir = "./sentiment_spacy_model"
nlp.to_disk(output_dir)
print(f"Model saved to {output_dir}")

import tkinter as tk

def predict_sentiment():
    text = entry.get()
    doc = nlp(text)
    cats = doc.cats
    # Determine sentiment based on which category has higher score
    if cats.get("POSITIVE", 0) > cats.get("NEGATIVE", 0):
        result = f"Positive ({cats['POSITIVE']:.2f})"
    else:
        result = f"Negative ({cats['NEGATIVE']:.2f})"
    label_result.config(text=result)

# Set up the GUI window
root = tk.Tk()
root.title("Sentiment Analysis")

# Input box
entry = tk.Entry(root, width=50)
entry.pack(pady=10)

# Button to trigger prediction
button = tk.Button(root, text="Analyze Sentiment", command=predict_sentiment)
button.pack(pady=5)

# Label to show the result
label_result = tk.Label(root, text="Enter text and click Analyze")
label_result.pack(pady=10)

root.mainloop()



