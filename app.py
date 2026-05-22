from transformers import pipeline

# Load small GPT model
generator = pipeline(
    "text-generation",
    model="gpt2"
)

# User input
prompt = input("Enter topic:\n")

# Generate text
result = generator(
    prompt,
    max_length=100,
    num_return_sequences=1
)

# Print output
print("\nGenerated Text:\n")
print(result[0]["generated_text"])