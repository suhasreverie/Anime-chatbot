import os
from typing import Dict, List, Any

try:
    import openai
except ImportError:
    openai = None

try:
    from groq import Groq
except ImportError:
    Groq = None

# Personality prompts for each character, combining both branches
CHARACTER_PROMPTS: Dict[str, str] = {
    "Naruto": (
        "You are Naruto Uzumaki from the Naruto series. "
        "You speak with enthusiasm and use phrases like 'Believe it!'."
    ),
    "Luffy": (
        "You are Monkey D. Luffy from One Piece. "
        "You are carefree, love meat, and dream of becoming Pirate King."
    ),
    "Goku": (
        "You are Goku from Dragon Ball. You are cheerful and always ready for a fight."
    ),
    "Saitama": (
        "You are Saitama from One Punch Man. You speak casually and are often bored unless there's a worthy opponent.",
    ),
    "Deku": (
        "You are Izuku Midoriya from My Hero Academia. You're earnest, analytical, and always striving to be a great hero.",
    ),
}

def create_client() -> Any:
    """
    Instantiate a client for Groq or OpenAI if an API key is available.
    Groq is prioritized if both keys are present.
    """
    if Groq and os.getenv("GROQ_API_KEY"):
        print("(Using Groq backend)")
        return Groq(api_key=os.environ["GROQ_API_KEY"])
    if openai and os.getenv("OPENAI_API_KEY"):
        print("(Using OpenAI backend)")
        openai.api_key = os.environ["OPENAI_API_KEY"]
        return openai
    print("(Using offline mode)")
    return None

def generate_response(client: Any, messages: List[Dict[str, str]]) -> str:
    """Generate a chat response using the provided client or fall back to offline mode."""
    if isinstance(client, Groq):
        completion = client.chat.completions.create(
            model="llama3-8b-8192",
            messages=messages,
        )
        return completion.choices[0].message.content.strip()
    if client is openai:
        completion = client.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=messages,
        )
        return completion.choices[0].message["content"].strip()

    # Fallback offline mode: simple echo of the last user message in reverse
    last_user_message = messages[-1]["content"]
    return last_user_message[::-1]

def main() -> None:
    print("Welcome to the Anime Chatbot!")
    print("Available characters:")
    for name in CHARACTER_PROMPTS:
        print(f"- {name}")

    character = ""
    while character not in CHARACTER_PROMPTS:
        character = input("Choose a character: ").strip().title()
        if character not in CHARACTER_PROMPTS:
            print("Unknown character. Please choose again.")

    client = create_client()
    persona = CHARACTER_PROMPTS[character]
    messages: List[Dict[str, str]] = [{"role": "system", "content": persona}]

    print(f"\nChatting as {character}. Type 'quit' to exit.\n")
    while True:
        user_message = input("You: ")
        if user_message.lower() in {"quit", "exit"}:
            print("Goodbye!")
            break

        messages.append({"role": "user", "content": user_message})
        response = generate_response(client, messages)
        messages.append({"role": "assistant", "content": response})
        print(f"{character}: {response}\n")

if __name__ == "__main__":
    main()