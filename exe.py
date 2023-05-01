import openai
import argparse

# Set up the OpenAI API key
openai.api_key = "<YOUR_API_KEY>"

# Define a function to get the AI response
def get_response(prompt, model, temperature, max_tokens):
    response = openai.Completion.create(
        engine=model,
        prompt=prompt,
        temperature=temperature,
        max_tokens=max_tokens,
        n = 1,
        stop=None,
        frequency_penalty=0,
        presence_penalty=0
    )
    message = response.choices[0].text.strip()
    return message

# Define a function to handle the user input and get a response from the AI
def chat(model, temperature, max_tokens):
    while True:
        # Get input from the user
        prompt = input("You: ")
        # Check for exit command
        if prompt.lower() == "exit":
            break
        # Get a response from the AI
        response = get_response(prompt, model, temperature, max_tokens)
        # Print the response
        print("AI: " + response)

# Set up argument parser
parser = argparse.ArgumentParser(description='Chat with an AI using OpenAI API')
parser.add_argument('--model', type=str, default='text-davinci-002', help='Name of the OpenAI model to use')
parser.add_argument('--temperature', type=float, default=0.7, help='Controls the randomness of the AI\'s responses')
parser.add_argument('--max_tokens', type=int, default=150, help='Maximum number of tokens the AI should return in its response')

# Parse the arguments
args = parser.parse_args()

# Start the chat
chat(args.model, args.temperature, args.max_tokens)
