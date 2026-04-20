from openai import OpenAI
from dotenv import load_dotenv
import os
import json
from datetime import datetime

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
HISTORY_DIR = "history"

def save_history(history):
    os.makedirs(HISTORY_DIR, exist_ok=True)
    filename = f"{HISTORY_DIR}/chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(filename, "w") as f:
        json.dump(history, f, indent=2)
    print(f"\nConversation saved to {filename}")

def load_history():
    if not os.path.exists(HISTORY_DIR):
        print("No saved conversations found.")
        return None
    files = sorted(os.listdir(HISTORY_DIR))
    if not files:
        print("No saved conversations found.")
        return None
    print("\nSaved conversations:")
    for i, f in enumerate(files):
        print(f"  [{i}] {f}")
    choice = input("Enter number to load (or press Enter to skip): ").strip()
    if choice.isdigit() and int(choice) < len(files):
        with open(f"{HISTORY_DIR}/{files[int(choice)]}") as f:
            return json.load(f)
    return None

def chat():
    print("=== Chatbot ===")
    print("Commands: 'exit' to quit, 'save' to save chat, 'load' to load a past chat, 'clear' to reset\n")

    system_prompt = input("System prompt (press Enter for default): ").strip()
    if not system_prompt:
        system_prompt = "You are a helpful assistant."

    history = [{"role": "system", "content": system_prompt}]

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            continue
        elif user_input.lower() == "exit":
            break
        elif user_input.lower() == "save":
            save_history(history)
            continue
        elif user_input.lower() == "load":
            loaded = load_history()
            if loaded:
                history = loaded
                print("History loaded.\n")
            continue
        elif user_input.lower() == "clear":
            history = [{"role": "system", "content": system_prompt}]
            print("Conversation cleared.\n")
            continue

        history.append({"role": "user", "content": user_input})

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=history
        )

        reply = response.choices[0].message.content
        history.append({"role": "assistant", "content": reply})
        print(f"Bot: {reply}\n")

if __name__ == "__main__":
    chat()
