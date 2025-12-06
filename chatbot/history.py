from typing import List, Dict, Optional


class ConversationHistory:
    # stores all the conversation messages and sentiment data
    
    def __init__(self):
        self.messages: List[Dict] = []
    
    def add_message(self, user_input: str, bot_response: str, sentiment: Optional[Dict] = None):
        # save a user message and bot response with sentiment info
        message_entry = {
            'user_input': user_input,
            'bot_response': bot_response,
            'sentiment': sentiment
        }
        self.messages.append(message_entry)
    
    def get_all_user_inputs(self) -> List[str]:
        # get all user messages
        return [msg['user_input'] for msg in self.messages]
    
    def get_all_bot_responses(self) -> List[str]:
        # get all bot responses
        return [msg['bot_response'] for msg in self.messages]
    
    def get_all_sentiments(self) -> List[Dict]:
        # get all sentiment data
        return [msg['sentiment'] for msg in self.messages]
    
    def get_message_count(self) -> int:
        # count total messages
        return len(self.messages)
    
    def get_first_half_inputs(self) -> List[str]:
        # get messages from first half of conversation
        total = len(self.messages)
        if total == 0:
            return []
        midpoint = total // 2
        return [msg['user_input'] for msg in self.messages[:midpoint]]
    
    def get_second_half_inputs(self) -> List[str]:
        # get messages from second half of conversation
        total = len(self.messages)
        if total == 0:
            return []
        midpoint = total // 2
        return [msg['user_input'] for msg in self.messages[midpoint:]]
    
    def clear(self):
        # clear all messages
        self.messages = []
    
    def is_empty(self) -> bool:
        # check if we have any messages
        return len(self.messages) == 0

