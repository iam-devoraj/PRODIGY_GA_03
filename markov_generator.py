import markovify

# Read training data
with open("data.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Create Markov Model
model = markovify.Text(text, state_size=2)

print("=" * 50)
print("Markov Chain Text Generator")
print("=" * 50)

while True:
    user_input = input("\nPress Enter to generate text or type 'exit': ")

    if user_input.lower() == "exit":
        print("\nGoodbye!")
        break

    generated_text = model.make_sentence()

    if generated_text:
        print("\nGenerated Text:")
        print(generated_text)
    else:
        print("\nCould not generate text. Try again.")