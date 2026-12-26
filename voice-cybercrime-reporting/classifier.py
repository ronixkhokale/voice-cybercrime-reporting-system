"""Small synthetic-data baseline; not a validated cybercrime classifier."""
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

EXAMPLES = {
    'phishing': ['fake bank email asked for password', 'received suspicious login link by email', 'fake website requested my credentials', 'fraudulent message asked me to verify account'],
    'financial_fraud': ['money transferred without my permission', 'unauthorized payment from bank account', 'online investment scam stole money', 'fraudulent card transaction charged money'],
    'account_takeover': ['someone hacked my social media account', 'attacker changed my account password', 'unknown person logged into my account', 'lost access after hacker took over profile'],
    'online_harassment': ['someone sent threatening messages online', 'repeated abusive messages on social media', 'online stalker keeps threatening me', 'person is harassing me with abusive texts'],
}

def train():
    pairs = [(text, label) for label, texts in EXAMPLES.items() for text in texts]
    model = make_pipeline(TfidfVectorizer(ngram_range=(1, 2)), LogisticRegression(max_iter=1000, random_state=42))
    return model.fit([p[0] for p in pairs], [p[1] for p in pairs])

def classify(text, model, threshold=0.45):
    probabilities = model.predict_proba([text])[0]
    idx = probabilities.argmax()
    score = float(probabilities[idx])
    return (str(model.classes_[idx]) if score >= threshold else 'needs_review', score)
