from .LLMEnums import LLMEnums
from .providers import OpenAIProvider, CoHereProvider, SovereignProvider, GeminiProvider, OpenCodeProvider


class LLMProviderFactory:
    def __init__(self, config):
        self.config = config

    def create(self, provider: str):
        provider_name = (provider or "").upper()
        common_kwargs = {
            "default_input_max_characters": self.config.INPUT_DEFAULT_MAX_CHARACTERS,
            "default_generation_max_output_tokens": self.config.INPUT_DEFAULT_MAX_TOKENS,
            "default_generation_temperature": self.config.INPUT_DEFAULT_TEMPERATURE,
        }

        if provider_name == LLMEnums.OPENAI.value:
            return OpenAIProvider(
                api_key=self.config.OPENAI_API_KEY,
                api_url=self.config.OPENAI_API_BASE_URL or None,
                **common_kwargs,
            )
        if provider_name == LLMEnums.COHERE.value:
            return CoHereProvider(
                api_key=self.config.COHERE_API_KEY,
                **common_kwargs,
            )
        if provider_name == LLMEnums.SOVEREIGN.value:
            return SovereignProvider(
                api_key=self.config.SOVEREIGN_API_KEY,
                api_url=self.config.SOVEREIGN_API_URL,
                **common_kwargs,
            )
        if provider_name == LLMEnums.GEMINI.value:
            return GeminiProvider(
                api_key=self.config.GEMINI_API_KEY,
                api_url=self.config.GEMINI_API_URL,
                **common_kwargs,
            )
        if provider_name == LLMEnums.OPENCODE.value:
            return OpenCodeProvider(
                api_key=self.config.OPENCODE_API_KEY,
                api_url=self.config.OPENCODE_API_URL,
                **common_kwargs,
            )

        return None
