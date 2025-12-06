from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from chatbot.sentiment import SentimentAnalyzer
from chatbot.history import ConversationHistory
from chatbot.logic import ResponseLogic
import uuid

app = Flask(__name__)
CORS(app)

# keep track of conversations for each user session
conversations = {}

# initialize the chatbot components once, reuse for all sessions
sentiment_analyzer = SentimentAnalyzer()
response_logic = ResponseLogic()


@app.route('/')
def index():
    # serve the main page
    return render_template('index.html')


@app.route('/api/chat', methods=['POST'])
def chat():
    # handle incoming chat messages
    try:
        data = request.json
        user_input = data.get('message', '').strip()
        session_id = data.get('session_id')
        
        # Validate session_id or create new one
        if not session_id or session_id not in conversations:
            session_id = str(uuid.uuid4())
            conversations[session_id] = ConversationHistory()
        
        history = conversations[session_id]
        
        # Handle empty input
        if not user_input:
            return jsonify({
                'response': "I didn't catch that. Could you please say something?",
                'sentiment': {'label': 'Neutral', 'compound': 0.0},
                'session_id': session_id
            })
        
        # Analyze sentiment
        sentiment = sentiment_analyzer.analyze(user_input)
        
        # Generate response
        bot_response = response_logic.generate_response(user_input, sentiment)
        
        # Store in history
        history.add_message(user_input, bot_response, sentiment)
        
        return jsonify({
            'response': bot_response,
            'sentiment': sentiment,
            'session_id': session_id
        })
    
    except Exception as e:
        return jsonify({
            'error': str(e),
            'response': "I encountered an error. Please try again."
        }), 500


@app.route('/api/summary', methods=['POST'])
def get_summary():
    # get the conversation summary with sentiment analysis
    try:
        data = request.json
        session_id = data.get('session_id')
        
        if not session_id or session_id not in conversations:
            return jsonify({
                'error': 'Invalid session ID'
            }), 400
        
        history = conversations[session_id]
        
        if history.is_empty():
            return jsonify({
                'error': 'No conversation history'
            }), 400
        
        # Get all user inputs
        all_inputs = history.get_all_user_inputs()
        
        # Calculate average sentiment
        average_compound = sentiment_analyzer.get_average_sentiment(all_inputs)
        final_label = response_logic.get_final_sentiment_label(average_compound)
        
        # Trend detection
        first_half_inputs = history.get_first_half_inputs()
        second_half_inputs = history.get_second_half_inputs()
        
        trend_data = None
        if len(first_half_inputs) > 0 and len(second_half_inputs) > 0:
            first_half_avg = sentiment_analyzer.get_average_sentiment(first_half_inputs)
            second_half_avg = sentiment_analyzer.get_average_sentiment(second_half_inputs)
            trend = response_logic.detect_trend(first_half_avg, second_half_avg)
            
            trend_data = {
                'trend': trend,
                'first_half_avg': first_half_avg,
                'second_half_avg': second_half_avg
            }
        
        return jsonify({
            'final_sentiment': final_label,
            'average_score': average_compound,
            'message_count': history.get_message_count(),
            'trend': trend_data
        })
    
    except Exception as e:
        return jsonify({
            'error': str(e)
        }), 500


@app.route('/api/clear', methods=['POST'])
def clear_conversation():
    # clear the conversation history for a session
    try:
        data = request.json
        session_id = data.get('session_id')
        
        if session_id and session_id in conversations:
            conversations[session_id].clear()
            return jsonify({'success': True})
        
        return jsonify({'success': False, 'error': 'Invalid session ID'}), 400
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

