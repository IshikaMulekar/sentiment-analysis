from SocialDictionary import SocialDictionary

def main():
    # Initialize the SocialDictionary
    sd = SocialDictionary()

    # Input text containing emojis
    text = input("Enter text with emojis: ")

    # Analyze the text
    result = sd.text_analyze(text)

    # Extract sentiment and modified text
    sentiment_score = result['sentiment']
    modified_text = result['text']
    emoji_info = result['emoji_info']

    # Display the results
    print(f"\nOriginal Text: {text}")
    print(f"Modified Text: {modified_text}")
    print(f"Sentiment Score: {sentiment_score}")
    print("Emoji Information:")
    for info in emoji_info:
        print(f"  - Emoji: {info['emoji']}, Description: {info['description']}, Sentiment: {info['sentiment']}, Emotion: {info['emotion']}")

if __name__ == "__main__":
    main()