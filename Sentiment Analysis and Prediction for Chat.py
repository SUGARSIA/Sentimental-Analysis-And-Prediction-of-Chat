# Simple Sentiment Analysis for Chat
# This program uses a basic keyword-based approach
# Designed to run easily in online Python compilers

def analyze_sentiment(chat_message):
    """
    Analyzes the sentiment of a chat message based on predefined keywords.
    Returns 'Positive', 'Negative', or 'Neutral'.
    """
    message_lower = chat_message.lower() # Convert to lowercase for case-insensitive matching

    # Define simple positive and negative keywords
    positive_keywords = ["great", "good", "happy", "love", "awesome", "👍", "😊", "😀", "excellent", "nice", "well", "amazing"]
    negative_keywords = ["bad", "terrible", "hate", "frustrated", "sad", "😡", "😠", "👎", "worst", "unhappy", "problem", "broken"]

    positive_score = 0
    negative_score = 0

    # Check for positive keywords
    for keyword in positive_keywords:
        if keyword in message_lower:
            positive_score += 1

    # Check for negative keywords
    for keyword in negative_keywords:
        if keyword in message_lower:
            negative_score += 1

    # Determine overall sentiment
    if positive_score > negative_score:
        return "Positive"
    elif negative_score > positive_score:
        return "Negative"
    else:
        # If scores are equal, or no keywords found, default to Neutral
        return "Neutral"

# --- Main part of the program ---
if __name__ == "__main__":
    print("--- Simple Chat Sentiment Analyzer ---")
    print("Type 'exit' to quit.")

    while True:
        user_input = input("\nEnter chat message: ")

        if user_input.lower() == 'exit':
            print("Exiting sentiment analyzer. Goodbye!")
            break

        sentiment = analyze_sentiment(user_input)
        print(f"Sentiment: {sentiment}")

    print("\n--- Example Test Cases ---")
    test_messages = [
        "This is a great day!",
        "I am so frustrated with this service.",
        "Hello there, how are you?",
        "The food was amazing and excellent! 😊",
        "Ugh, this is terrible, I hate it 😠",
        "It's okay, not bad.",
        "Everything is good 👍"
    ]

    for msg in test_messages:
        s = analyze_sentiment(msg)
        print(f"Message: '{msg}' -> Sentiment: {s}")