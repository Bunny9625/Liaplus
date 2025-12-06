# Lia+ Chatbot

A simple chatbot that analyzes how people feel when they chat. Built it for a customer service use case with sentiment analysis.

## What it does

• Analyzes the sentiment of every message (positive, negative, or neutral)
• Keeps track of the whole conversation
• Shows a summary at the end with overall sentiment
• Detects if the conversation is getting better or worse over time
• Works in terminal or web browser

## How to run

### Terminal version

1. Install the packages:
   ```
   pip install -r requirements.txt
   ```

2. Run it:
   ```
   python main.py
   ```

3. Start chatting! Type `exit` when you're done to see the summary.

### Web version

1. Install packages (same as above)

2. Start the server:
   ```
   python app.py
   ```

3. Open your browser and go to:
   ```
   http://localhost:5000
   ```

4. The web interface has a dark theme and looks pretty nice. You can chat there and see sentiment badges on each message.

## Project files

```
chat_bot/
├── main.py              # terminal version
├── app.py               # web server
├── chatbot/
│   ├── sentiment.py    # analyzes text sentiment
│   ├── history.py      # stores conversation
│   └── logic.py        # generates bot responses
├── templates/
│   └── index.html      # web page
├── static/
│   ├── css/style.css   # styling
│   └── js/chatbot.js   # frontend code
└── requirements.txt    # packages needed
```

## How it works

**Sentiment Analysis:**
• Uses NLTK VADER to figure out if text is positive, negative, or neutral
• Scores range from -1 (very negative) to +1 (very positive)
• Anything above 0.05 is positive, below -0.05 is negative, rest is neutral

**Trend Detection:**
• Splits conversation into first half and second half
• Compares average sentiment between them
• If second half is 0.2+ higher = improving
• If second half is 0.2+ lower = declining
• Otherwise = stable

**Response Logic:**
• Bot picks responses based on sentiment
• Negative messages get apologetic responses
• Positive messages get thankful responses
• Neutral gets standard helpful responses

## Example

```
You: I'm having trouble with my order
Bot: I'm sorry to hear that. Let me help you resolve this issue. [Sentiment: Negative]

You: Actually it's fixed now, thanks!
Bot: Thank you for your positive feedback! We're glad to hear that. [Sentiment: Positive]

You: exit

Final Conversation Sentiment: Neutral
Average Sentiment Score: 0.123

Trend Analysis:
First Half Average: -0.456
Second Half Average: 0.702
Trend: Improving
```

## What you need

• Python 3.7 or higher
• nltk
• flask
• flask-cors

All listed in requirements.txt, just install with pip.

## Notes

• VADER data downloads automatically on first run (one time thing)
• Everything is stored in memory, nothing saved to disk
• Web version supports multiple users with session IDs
• Code is pretty simple and easy to follow

## Why I built this

This was for an interview assignment. They wanted:
• Modular code structure (not everything in one file)
• Sentiment analysis on every message
• Full conversation history
• Summary at the end
• Trend detection (bonus feature)

So I built it with separate files for sentiment, history, and logic. Added a web interface because it looks better than just terminal output.
