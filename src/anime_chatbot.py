import os
import sys
from typing import Dict, List, Any, Union, Optional

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

try:
    from groq import Groq
except ImportError:
    Groq = None

# Personality prompts for each character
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

ClientType = Union[Any, None]

def create_client() -> ClientType:
    """
    Instantiate a client for Groq or OpenAI if an API key is available.
    Groq is prioritized if both keys are present.
    """
    groq_key = os.getenv("GROQ_API_KEY")
    openai_key = os.getenv("OPENAI_API_KEY")

    if Groq and groq_key:
        print("(Using Groq backend)")
        return Groq(api_key=groq_key)

    if OpenAI and openai_key:
        print("(Using OpenAI backend)")
        return OpenAI(api_key=openai_key)

    print("(Using offline mode)")
    return None

def generate_response(client: ClientType, messages: List[Dict[str, str]]) -> str:
    """
    Generate a chat response using the provided client or fall back to offline mode.

    Args:
        client: The API client (Groq or OpenAI) or None.
        messages: A list of message dictionaries with 'role' and 'content'.

    Returns:
        The text response from the character.
    """
    try:
        if Groq and isinstance(client, Groq):
            completion = client.chat.completions.create(
                model="llama3-8b-8192",
                messages=messages,
            )
            return completion.choices[0].message.content.strip()

        if OpenAI and isinstance(client, OpenAI):
            completion = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages,
            )
            return completion.choices[0].message.content.strip()

    except Exception as e:
        print(f"\n[Error generating response: {e}]\n")
        # Fallthrough to offline mode on error

    # Fallback offline mode: simple echo of the last user message in reverse
    last_user_message = messages[-1]["content"]
    return last_user_message[::-1]

def get_character_selection() -> str:
    """Prompt the user to select a valid character."""
    print("Available characters:")
    for name in CHARACTER_PROMPTS:
        print(f"- {name}")

    while True:
        try:
            character = input("Choose a character: ").strip().title()
        except (KeyboardInterrupt, EOFError):
            print("\nExiting...")
            sys.exit(0)

        if character in CHARACTER_PROMPTS:
            return character
        print("Unknown character. Please choose again.")

def main() -> None:
    print("Welcome to the Anime Chatbot!")

    character = get_character_selection()
    client = create_client()
    persona = CHARACTER_PROMPTS[character]
    messages: List[Dict[str, str]] = [{"role": "system", "content": persona}]

    print(f"\nChatting as {character}. Type 'quit' to exit.\n")
    while True:
        try:
            user_message = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break

        if user_message.lower() in {"quit", "exit"}:
            print("Goodbye!")
            break

        if not user_message:
            continue

        messages.append({"role": "user", "content": user_message})
        response = generate_response(client, messages)
        messages.append({"role": "assistant", "content": response})
        print(f"{character}: {response}\n")

if __name__ == "__main__":
    main()
