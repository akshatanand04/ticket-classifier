from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

TRAINING_DATA = [
    ("My payment failed and money was deducted", "Billing"),
    ("I was charged twice for my subscription", "Billing"),
    ("Need a refund for last month invoice", "Billing"),
    ("Credit card billing issue on my account", "Billing"),
    ("Where can I download my monthly bill", "Billing"),
    ("App keeps crashing when I open settings", "Technical"),
    ("Getting a 500 server error on the dashboard", "Technical"),
    ("The page loads very slowly and freezes", "Technical"),
    ("Button is not working after the latest update", "Technical"),
    ("Bug in mobile app notification system", "Technical"),
    ("I forgot my password and cannot log in", "Account"),
    ("How do I change my registered email address", "Account"),
    ("My account is locked after too many attempts", "Account"),
    ("Two-factor authentication code is not arriving", "Account"),
    ("Please help me delete my user profile", "Account"),
]


def train_model(data=TRAINING_DATA):
    """Trains a simple TF-IDF + Naive Bayes ticket classifier."""
    texts = [item[0] for item in data]
    labels = [item[1] for item in data]

    model = Pipeline([
        ("tfidf", TfidfVectorizer(stop_words="english")),
        ("clf", MultinomialNB()),
    ])
    model.fit(texts, labels)
    return model


def predict_ticket(model, text):
    """Predicts the category for a single support ticket string."""
    if not text or not text.strip():
        raise ValueError("Ticket text cannot be empty")
    return model.predict([text.strip()])[0]


def main():
    model = train_model()
    print("=== Smart Support Ticket Classifier (AI/NLP) ===")
    print("Type a customer complaint to classify it (or 'quit' to exit).\n")

    while True:
        ticket = input("Enter ticket text: ").strip()
        if ticket.lower() == "quit":
            print("Goodbye!")
            break
        try:
            category = predict_ticket(model, ticket)
            print(f"-> Predicted Category: {category}\n")
        except ValueError as e:
            print(f"Error: {e}\n")


if __name__ == "__main__":
    main()