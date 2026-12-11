import logging
import os
from typing import Optional
from openai import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    AuthenticationError,
    BadRequestError,
    InternalServerError,
    NotFoundError,
    OpenAI,
    OpenAIError,
    PermissionDeniedError,
    RateLimitError,
)
from ..LLMInterface import LLMInterface
from ..LLMEnums import GeminiEnums


class GeminiProvider(LLMInterface):
    """LLM provider for Google AI Studio Gemini via the OpenAI-compatible endpoint."""

    DEFAULT_API_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

    def __init__(
        self,
        api_key: Optional[str] = None,
        api_url: Optional[str] = None,
        default_input_max_characters: int = 1000,
        default_generation_max_output_tokens: int = 1000,
        default_generation_temperature: float = 0.1,
    ):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY", "")
        self.api_url = api_url or os.getenv("GEMINI_API_URL") or self.DEFAULT_API_URL
        self.default_input_max_characters = default_input_max_characters
        self.default_generation_max_output_tokens = default_generation_max_output_tokens
        self.default_generation_temperature = default_generation_temperature

        self.generation_model_id = None
        self.embedding_model_id = None
        self.embedding_size = None
        self.enums = GeminiEnums
        self.logger = logging.getLogger(__name__)

        if not self.api_key:
            self.logger.error("GEMINI_API_KEY is missing or empty.")
            self.client = None
        else:
            if (
                self.api_key.startswith("AQ.")
                and "generativelanguage.googleapis.com" in self.api_url
            ):
                self.logger.error(
                    "GEMINI_API_KEY appears to be a Vertex AI Express key (prefix 'AQ.'), "
                    "which is incompatible with Google AI Studio (generativelanguage.googleapis.com). "
                    "Use a Google AI Studio key (prefix 'AIza...') from https://aistudio.google.com/apikey."
                )
            self.client = OpenAI(
                api_key=self.api_key,
                base_url=self.api_url,
            )

    def set_generation_model(self, model_id: str):
        self.generation_model_id = model_id

    def set_embedding_model(self, model_id: str, embedding_size: int):
        self.embedding_model_id = model_id
        self.embedding_size = embedding_size

    def process_text(self, text: str) -> str:
        return text[: self.default_input_max_characters].strip()

    def _handle_openai_error(self, error: Exception, action: str) -> None:
        details = getattr(error, "body", None)
        if details is None and getattr(error, "response", None) is not None:
            details = getattr(error.response, "text", None)

        if isinstance(error, BadRequestError):
            self.logger.error(f"Gemini API 400 Bad Request during {action}: {details or error}")
        elif isinstance(error, AuthenticationError):
            self.logger.error(
                f"Gemini API 401 Unauthorized during {action}: invalid or missing API key. {details or ''}".strip()
            )
        elif isinstance(error, PermissionDeniedError):
            self.logger.error(f"Gemini API 403 Forbidden during {action}: {details or error}")
        elif isinstance(error, NotFoundError):
            self.logger.error(
                f"Gemini API 404 Not Found during {action} (check model '{self.generation_model_id}', "
                f"base_url '{self.api_url}', and that GEMINI_API_KEY is a Google AI Studio 'AIza...' key): "
                f"{details or error}"
            )
        elif isinstance(error, RateLimitError):
            self.logger.error(f"Gemini API 429 Rate Limit exceeded during {action}: {details or error}")
        elif isinstance(error, InternalServerError):
            self.logger.error(f"Gemini API 500 Internal Server Error during {action}: {details or error}")
        elif isinstance(error, APITimeoutError):
            self.logger.error(f"Gemini API timeout during {action}: {error}")
        elif isinstance(error, APIConnectionError):
            self.logger.error(f"Gemini API connection error during {action}: {error}")
        elif isinstance(error, APIStatusError):
            self.logger.error(
                f"Gemini API status error ({error.status_code}) during {action}: {details or error}"
            )
        else:
            self.logger.error(f"Unexpected Gemini API error during {action}: {error}")

    def generate_text(
        self,
        prompt: str,
        chat_history: Optional[list] = None,
        max_output_tokens: Optional[int] = None,
        temperature: Optional[float] = None,
    ):
        if not self.client:
            self.logger.error("Gemini client was not set.")
            return None

        if not self.generation_model_id:
            self.logger.error("Generation model ID was not set.")
            return None

        max_output_tokens = (
            max_output_tokens
            if max_output_tokens is not None
            else self.default_generation_max_output_tokens
        )
        temperature = (
            temperature
            if temperature is not None
            else self.default_generation_temperature
        )

        messages = list(chat_history) if chat_history else []
        messages.append(
            self.construct_prompt(prompt=prompt, role=GeminiEnums.USER.value)
        )

        try:
            response = self.client.chat.completions.create(
                model=self.generation_model_id,
                messages=messages,
                max_tokens=max_output_tokens,
                temperature=temperature,
            )
        except OpenAIError as exc:
            self._handle_openai_error(exc, action="text generation")
            return None

        if (
            not response
            or not response.choices
            or len(response.choices) == 0
            or not response.choices[0].message
        ):
            self.logger.error("Error while generating text with Gemini API.")
            return None

        return response.choices[0].message.content

    def embed_text(self, text: str, document_type: Optional[str] = None):
        if not self.client:
            self.logger.error("Gemini client was not set.")
            return None

        if not self.embedding_model_id:
            self.logger.error("Embedding model ID was not set.")
            return None

        try:
            response = self.client.embeddings.create(
                model=self.embedding_model_id,
                input=text,
            )
        except OpenAIError as exc:
            self._handle_openai_error(exc, action="embedding")
            return None

        if (
            not response
            or not response.data
            or len(response.data) == 0
            or not response.data[0].embedding
        ):
            self.logger.error("Error while embedding text with Gemini API.")
            return None

        return response.data[0].embedding

    def construct_prompt(self, prompt: str, role: str) -> dict:
        return {
            "role": role,
            "content": self.process_text(prompt),
        }
