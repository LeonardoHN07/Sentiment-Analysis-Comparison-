# Sentiment Analysis Comparison

A Python project comparing two approaches to sentiment analysis: using Hugging Face transformers and training a custom spaCy model.

## Overview

This project demonstrates:
- **HF Model**: Pre-trained sentiment analysis using Hugging Face transformers library
- **spaCy Model**: Custom sentiment classifier trained with spaCy
- **GUI Interface**: Tkinter-based interface for testing sentiment predictions

## Files

- `HF-model.py` - Hugging Face sentiment analysis with Tkinter GUI
- `SpaCy-model.py` - Custom spaCy model training script
- `TrainingData.py` - Training dataset with labeled sentiment examples

## Requirements

```
transformers
torch
spacy
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/sentiment-analysis-comparison.git
cd sentiment-analysis-comparison
```

2. Create a virtual environment:
```bash
python -m venv .venv
.venv\Scripts\activate  # On Windows
source .venv/bin/activate  # On macOS/Linux
```

3. Install dependencies:
```bash
pip install transformers torch spacy
```

## Usage

### Train the spaCy Model

```bash
python SpaCy-model.py
```

This will train the model and save it to `sentiment_spacy_model/` directory.

### Run the Hugging Face GUI

```bash
python HF-model.py
```

## Project Structure

```
sentiment-analysis-comparison/
├── HF-model.py              # Hugging Face implementation
├── SpaCy-model.py           # spaCy model training
├── TrainingData.py          # Training data
├── sentiment_spacy_model/   # Trained spaCy model
└── README.md
```

## License

MIT License - feel free to use this project for learning purposes
