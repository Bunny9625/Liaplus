import nltk
from nltk.sentiment import SentimentIntensityAnalyzer


class SentimentAnalyzer:
    # handles sentiment analysis using VADER
    
    def __init__(self):
        # make sure we have the VADER data, download if needed
        self._ensure_vader_lexicon()
        self.analyzer = SentimentIntensityAnalyzer()
    
    def _ensure_vader_lexicon(self):
        # download VADER lexicon if it's missing
        try:
            nltk.data.find('sentiment/vader_lexicon.zip')
        except LookupError:
            print("Downloading VADER lexicon (this is a one-time setup)...")
            nltk.download('vader_lexicon', quiet=True)
    
    def analyze(self, text):
        # analyze text and return sentiment scores with a label
        if not text or not text.strip():
            return {
                'compound': 0.0,
                'neg': 0.0,
                'neu': 1.0,
                'pos': 0.0,
                'label': 'Neutral'
            }
        
        scores = self.analyzer.polarity_scores(text)
        label = self._get_label(scores['compound'])
        
        return {
            'compound': scores['compound'],
            'neg': scores['neg'],
            'neu': scores['neu'],
            'pos': scores['pos'],
            'label': label
        }
    
    def _get_label(self, compound_score):
        # convert the score to a simple label
        if compound_score >= 0.05:
            return 'Positive'
        elif compound_score <= -0.05:
            return 'Negative'
        else:
            return 'Neutral'
    
    def analyze_batch(self, texts):
        # analyze multiple texts at once
        return [self.analyze(text) for text in texts]
    
    def get_average_sentiment(self, texts):
        # get the average sentiment score across all texts
        if not texts:
            return 0.0
        
        sentiments = self.analyze_batch(texts)
        compound_scores = [s['compound'] for s in sentiments]
        return sum(compound_scores) / len(compound_scores)

