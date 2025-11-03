import os
import cohere

co = cohere.Client(os.environ["COHERE_API_KEY"])

COLORS = ["White", "Red", "Yellow", "Purple", "Green", "Blue", "Pink", "Orange", "Black"]

def get_color_from_question(question):
    """
    Query Cohere Chat API to get a single color.
    Returns 'White' on error or invalid response.
    """
    # The system prompt should be passed as the 'preamble' argument.
    # The user's question is passed as the 'message' argument.
    preamble = f"You are a helpful assistant. Answer ONLY with one color from the list: {COLORS}."
    
    try:
        response = co.chat(
            model="command-xlarge-nightly",  # Use a valid chat model you have access to
            preamble=preamble,              # Use 'preamble' for system instructions
            message=question,               # Use 'message' for the user's question
            max_tokens=10,                  # A small number since we only need one word
            temperature=0
        )
        
        # Accessing the response content
        color = response.text.strip()
        
        if color not in COLORS:
            print(f"Invalid color received: '{color}', using fallback 'White'")
            return "White"
            
        return color

    except Exception as e:
        print("Error querying Cohere model:", e)
        return "White"

# Example usage (you can remove this)
if __name__ == "__main__":
    test_question = "What color is a banana?"
    predicted_color = get_color_from_question(test_question)
    print(f"Question: '{test_question}' -> Predicted Color: '{predicted_color}'")
