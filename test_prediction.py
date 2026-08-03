import sys
import os
sys.path.append(os.path.dirname(__file__))

from app import predict_message

def test_samples():
    samples = [
        "WINNER!! You have won a £1,000 cash prize claim code! Call 09061701461 right now to claim!",
        "URGENT: Your bank account access is locked due to suspicious activity. Verify credentials immediately at http://secure-banking-fake.com",
        "Hi Dhruthi, could you please review the updated project proposal document when you get a chance?",
        "Hey! Are we still meeting for lunch at 1:30 PM today?"
    ]
    
    print("=== Testing SpamDetect AI Prediction Engine ===")
    for idx, text in enumerate(samples, 1):
        res = predict_message(text)
        print(f"\nSample #{idx}: \"{text[:50]}...\"")
        print(f"Prediction: {res['result']} (Confidence: {res['confidence']}%)")
        print(f"Probabilities -> SPAM: {res['prob_spam']}% | HAM: {res['prob_ham']}%")
        print(f"Model Used : {res['model_used']}")
        if res['flagged_words']:
            print(f"Indicators : {res['flagged_words']}")

if __name__ == '__main__':
    test_samples()
