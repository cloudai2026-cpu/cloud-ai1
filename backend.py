from transformers import pipeline

# Load a free AI model
ai_model = pipeline(
    "text-generation",
    model="distilgpt2",
    max_length=200
)

def analyze_text(text):
    if not text.strip():
        return "Please enter a question."

    response = ai_model(text, max_length=100, num_return_sequences=1)
    answer = response[0]["generated_text"]

    return answer


