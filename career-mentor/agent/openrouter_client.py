"""
Lightweight OpenRouter HTTP client (no openai dependency)
"""
import requests
from typing import List, Dict, Any
import config

class _ChatChoice:
    def __init__(self, content: str):
        self.message = type("msg", (object,), {"content": content})()

class _ChatResponse:
    def __init__(self, content: str):
        self.choices = [_ChatChoice(content)]

class OpenRouterClient:
    def __init__(self, api_key: str, base_url: str = "https://openrouter.ai/api/v1"):
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        }

    def create_chat_completion(
        self,
        model: str,
        messages: List[Dict[str, str]],
        max_tokens: int = 2048,
        temperature: float = 0.7,
    ) -> _ChatResponse:
        payload = {
            "model": model,
            "messages": messages,
            "max_tokens": max_tokens,
            "temperature": temperature,
        }
        try:
            resp = requests.post(
                f"{self.base_url}/chat/completions",
                json=payload,
                headers=self.headers,
                timeout=30,
            )
            resp.raise_for_status()
            data = resp.json()
            content = data.get("choices", [{}])[0].get("message", {}).get("content", "")
            return _ChatResponse(content)
        except Exception as e:
            print(f"OpenRouter request failed: {e}")
            return _ChatResponse("Error: Unable to get response from OpenRouter API.")

def get_client() -> OpenRouterClient:
    if not config.OPENROUTER_API_KEY:
        raise ValueError("OPENROUTER_API_KEY is missing")
    return OpenRouterClient(
        api_key=config.OPENROUTER_API_KEY,
        base_url=config.OPENROUTER_BASE_URL,
    )
