# Smart Support Ticket Classifier (Python + AI/NLP)

A lightweight command-line NLP classifier built with `scikit-learn` (`TfidfVectorizer` + `MultinomialNB`) that automatically routes customer support tickets into **Billing**, **Technical**, or **Account** categories. Includes automated `pytest` unit tests and structured test documentation.

## Features
- TF-IDF text vectorization with English stop-word removal
- Multinomial Naive Bayes classification pipeline
- Input validation for empty or whitespace-only tickets
- Automated unit testing with `pytest`

## How to Run
```bash
pip install scikit-learn
python classifier.py