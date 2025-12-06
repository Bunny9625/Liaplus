from typing import Dict


class ResponseLogic:
    # the bot's brain - generates responses based on sentiment
    
    def __init__(self):
        # set up response templates for different sentiments
        self.positive_responses = [
            "Thank you for your positive feedback! We're glad to hear that.",
            "That's wonderful to hear! We appreciate your kind words.",
            "Thank you! We're happy we could help.",
            "Great! We're delighted that you're satisfied."
        ]
        
        self.negative_responses = [
            "I'm sorry to hear that. Let me help you resolve this issue.",
            "I apologize for the inconvenience. How can I assist you better?",
            "I understand your frustration. Let's work together to fix this.",
            "I'm sorry about that experience. What can I do to help?"
        ]
        
        self.neutral_responses = [
            "I understand. How can I assist you today?",
            "I'm here to help. What would you like to know?",
            "Let me know how I can help you with that.",
            "I see. What can I do for you?"
        ]
        
        self.default_responses = [
            "I'm here to help. Could you tell me more?",
            "How can I assist you today?",
            "What would you like to know?",
            "I'm listening. How can I help?"
        ]
    
    def generate_response(self, user_input: str, sentiment: Dict) -> str:
        # pick a response based on the sentiment
        if not user_input or not user_input.strip():
            return "I didn't catch that. Could you please repeat?"
        
        sentiment_label = sentiment.get('label', 'Neutral')
        
        if sentiment_label == 'Positive':
            return self._get_positive_response()
        elif sentiment_label == 'Negative':
            return self._get_negative_response()
        else:  # Neutral
            return self._get_neutral_response()
    
    def _get_positive_response(self) -> str:
        # pick a random positive response
        import random
        return random.choice(self.positive_responses)
    
    def _get_negative_response(self) -> str:
        # pick a random negative response
        import random
        return random.choice(self.negative_responses)
    
    def _get_neutral_response(self) -> str:
        # pick a random neutral response
        import random
        return random.choice(self.neutral_responses)
    
    def get_final_sentiment_label(self, average_compound: float) -> str:
        # figure out the overall sentiment label from average score
        if average_compound >= 0.05:
            return 'Positive'
        elif average_compound <= -0.05:
            return 'Negative'
        else:
            return 'Neutral'
    
    def detect_trend(self, first_half_avg: float, second_half_avg: float) -> str:
        # compare first half vs second half to see if sentiment is improving or declining
        difference = second_half_avg - first_half_avg
        
        if difference >= 0.2:
            return 'Improving'
        elif difference <= -0.2:
            return 'Declining'
        else:
            return 'Stable'

