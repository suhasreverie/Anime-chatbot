# Anime Chatbot

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Tests](https://img.shields.io/badge/tests-passing-brightgreen.svg)]()

A professional-grade command-line chatbot that allows users to interact with popular anime characters using AI. The chatbot supports **Groq** (via Llama 3) and **OpenAI** (via GPT-3.5) backends, falling back to a simple offline mode if no API keys are provided.

## Features

-   **Multi-Backend Support**: Seamlessly switches between Groq and OpenAI based on available API keys.
-   **Offline Mode**: Works without an internet connection or API keys (simple echo/reverse logic) for testing.
-   **Character Personalities**: Pre-configured prompts for popular characters like Naruto, Luffy, Goku, Saitama, and Deku.
-   **Robust Error Handling**: Gracefully handles API failures by falling back to offline mode.
-   **Professional Structure**: Clean code organization, type hinting, and unit tests.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/yourusername/anime-chatbot.git
    cd anime-chatbot
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Configuration

To enable the AI capabilities, you need an API key from either Groq or OpenAI. Set them as environment variables:

-   **Linux/macOS:**
    ```bash
    export GROQ_API_KEY="your_groq_api_key"
    # OR
    export OPENAI_API_KEY="your_openai_api_key"
    ```

-   **Windows (PowerShell):**
    ```powershell
    $env:GROQ_API_KEY="your_groq_api_key"
    # OR
    $env:OPENAI_API_KEY="your_openai_api_key"
    ```

**Note:** If both keys are present, the application prioritizes **Groq** due to its speed.

## Usage

Run the chatbot:

```bash
python src/anime_chatbot.py
```

1.  Select a character from the displayed list.
2.  Start chatting!
3.  Type `quit` or `exit` to end the session.

### Example Interaction

```text
Welcome to the Anime Chatbot!
Available characters:
- Naruto
- Luffy
- Goku
- Saitama
- Deku

Choose a character: Naruto

(Using Groq backend)

Chatting as Naruto. Type 'quit' to exit.

You: Hello!
Naruto: Hey there! Believe it! What's going on today?
```

## Development

### Project Structure

```
.
├── src/
│   └── anime_chatbot.py    # Main application logic
├── tests/
│   └── test_chatbot.py     # Unit tests
├── requirements.txt        # Python dependencies
├── README.md               # Documentation
├── LICENSE                 # MIT License
└── .gitignore              # Git ignore rules
```

### Running Tests

This project uses `pytest` for unit testing. To run the tests:

```bash
pytest
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
