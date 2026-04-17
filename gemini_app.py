import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

def main():
    #inizialize the client
    client = genai.Client(api_key=api_key)
    model_id = "gemini-3-flash-preview"

    #configure system instructions
    sys_instruct = "You are a helpful, concise coding assistant. If you don't know an answer, say so."

    #STRAT A CHAT SESION
    chat = client.chats.create(
        model = model_id,
        config=types.GenerateContentConfig(
            system_instruction= sys_instruct,
            temperature=0.7,
        )
    )

    print("--- Gemini Chat Initialized (Type 'exit' to quit) ---")

    while True:
        user_input = input("You:")

        if user_input.lower() in ["exit", "quit","bye"]:
            print("Gemini: Goodbye!")
            break

        try:
            response = chat.send_message(user_input)
            print(f"\nGemini: {response.text}\n")
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":    main()