import os
import sys
from unittest.mock import MagicMock, patch
import pytest

# Add src to path so we can import anime_chatbot
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import anime_chatbot
from anime_chatbot import create_client, generate_response, CHARACTER_PROMPTS

@pytest.fixture
def mock_env_vars(monkeypatch):
    """Clear environment variables for API keys."""
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)

def test_character_prompts_not_empty():
    assert len(CHARACTER_PROMPTS) > 0
    assert "Naruto" in CHARACTER_PROMPTS

def test_create_client_offline(mock_env_vars):
    client = create_client()
    assert client is None

def test_create_client_groq(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "fake_key")
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)

    with patch("anime_chatbot.Groq") as MockGroq:
        client = create_client()
        assert MockGroq.called
        assert client is not None

def test_create_client_openai(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "fake_key")
    monkeypatch.delenv("GROQ_API_KEY", raising=False)

    with patch("anime_chatbot.Groq", None):
        with patch("anime_chatbot.OpenAI") as MockOpenAI:
            client = create_client()
            assert MockOpenAI.called
            assert client is not None

def test_generate_response_offline():
    messages = [{"role": "user", "content": "hello"}]
    response = generate_response(None, messages)
    assert response == "olleh"  # Reversed "hello"

def test_generate_response_groq():
    # Define a dummy class to satisfy isinstance check
    class DummyGroq:
        pass

    with patch("anime_chatbot.Groq", DummyGroq):
        client = DummyGroq()
        # Mock the chat.completions.create chain
        client.chat = MagicMock()

        mock_completion = MagicMock()
        mock_completion.choices[0].message.content = "I am Groot"
        client.chat.completions.create.return_value = mock_completion

        messages = [{"role": "user", "content": "hello"}]
        response = generate_response(client, messages)
        assert response == "I am Groot"

def test_generate_response_openai():
    class DummyOpenAI:
        pass

    with patch("anime_chatbot.OpenAI", DummyOpenAI):
        client = DummyOpenAI()
        client.chat = MagicMock()

        mock_completion = MagicMock()
        mock_completion.choices[0].message.content = "ChatGPT Response"
        client.chat.completions.create.return_value = mock_completion

        messages = [{"role": "user", "content": "hello"}]
        response = generate_response(client, messages)
        assert response == "ChatGPT Response"
