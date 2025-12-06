from chatbot.sentiment import SentimentAnalyzer
from chatbot.history import ConversationHistory
from chatbot.logic import ResponseLogic


def main():
    # main chat loop for CLI interface
    print("=" * 60)
    print("Welcome to the Customer Service Chatbot!")
    print("Type 'exit' to end the conversation and see the summary.")
    print("=" * 60)
    print()
    
    # Initialize components
    sentiment_analyzer = SentimentAnalyzer()
    history = ConversationHistory()
    response_logic = ResponseLogic()
    
    # Main chat loop
    while True:
        try:
            # Get user input
            user_input = input("You: ").strip()
            
            # Handle empty input
            if not user_input:
                print("Bot: I didn't catch that. Could you please say something?")
                continue
            
            # Check for exit command
            if user_input.lower() == 'exit':
                print("\n" + "=" * 60)
                print("Ending conversation. Generating summary...")
                print("=" * 60)
                print_final_summary(history, sentiment_analyzer, response_logic)
                break
            
            # Analyze sentiment for current message (Tier 2 - Real-time Analysis)
            sentiment = sentiment_analyzer.analyze(user_input)
            
            # Generate bot response
            bot_response = response_logic.generate_response(user_input, sentiment)
            
            # Display response with sentiment label (Tier 2)
            print(f"Bot: {bot_response} [Sentiment: {sentiment['label']}]")
            
            # Store in history
            history.add_message(user_input, bot_response, sentiment)
            
            print()  # Empty line for readability
        
        except KeyboardInterrupt:
            print("\n\nInterrupted by user. Generating summary...")
            print_final_summary(history, sentiment_analyzer, response_logic)
            break
        except Exception as e:
            print(f"Bot: I encountered an error: {str(e)}. Please try again.")
            print()


def print_final_summary(history: ConversationHistory, 
                       sentiment_analyzer: SentimentAnalyzer,
                       response_logic: ResponseLogic):
    # print the final summary with sentiment and trends
    if history.is_empty():
        print("\nNo conversation history to analyze.")
        return
    
    # Get all user inputs
    all_inputs = history.get_all_user_inputs()
    
    # Calculate average sentiment for entire conversation (Tier 1)
    average_compound = sentiment_analyzer.get_average_sentiment(all_inputs)
    final_label = response_logic.get_final_sentiment_label(average_compound)
    
    print(f"\n📊 Final Conversation Sentiment: {final_label}")
    print(f"   Average Sentiment Score: {average_compound:.3f}")
    
    # Trend Detection (Tier 2)
    first_half_inputs = history.get_first_half_inputs()
    second_half_inputs = history.get_second_half_inputs()
    
    if len(first_half_inputs) > 0 and len(second_half_inputs) > 0:
        first_half_avg = sentiment_analyzer.get_average_sentiment(first_half_inputs)
        second_half_avg = sentiment_analyzer.get_average_sentiment(second_half_inputs)
        trend = response_logic.detect_trend(first_half_avg, second_half_avg)
        
        print(f"\n📈 Trend Analysis:")
        print(f"   First Half Average: {first_half_avg:.3f}")
        print(f"   Second Half Average: {second_half_avg:.3f}")
        print(f"   Trend: {trend}")
    
    # Conversation statistics
    print(f"\n📝 Conversation Statistics:")
    print(f"   Total Messages: {history.get_message_count()}")
    print()
    print("Thank you for using our chatbot! Goodbye!")


if __name__ == "__main__":
    main()

