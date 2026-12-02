from .LLMEnums import LLMEnums
from .providers import OpenAIProvider, CoHereProvider, SovereignProvider

class LLMProviderFactory:
    def __init__(self,config:dict):
        self.config = config

    def create(self,provider:str):
        if provider == LLMEnums.OPENAI.value:
            return OpenAIProvider(api_key=self.config.OPENAI_API_KEY,
                                  api_url=self.config.OPENAI_API_URL,
                                  default_output_max_characters=self.config.OPENAI_DEFAULT_OUTPUT_MAX_CHARACTERS,
                                  default_generation_max_output_tokens=self.config.OPENAI_DEFAULT_GENERATION_MAX_OUTPUT_TOKENS,
                                  default_generation_temperature=self.config.OPENAI_DEFAULT_GENERATION_TEMPERATURE,)
        elif provider == LLMEnums.COHERE.value:
            return CoHereProvider(api_key=self.config.COHERE_API_KEY,
                                  api_url=self.config.COHERE_API_URL,
                                  default_output_max_characters=self.config.COHERE_DEFAULT_OUTPUT_MAX_CHARACTERS,
                                  default_generation_max_output_tokens=self.config.COHERE_DEFAULT_GENERATION_MAX_OUTPUT_TOKENS,
                                  default_generation_temperature=self.config.COHERE_DEFAULT_GENERATION_TEMPERATURE)
        elif provider == LLMEnums.SOVEREIGN.value:
            return SovereignProvider(api_key=self.config.SOVEREIGN_API_KEY,
                                     api_url=self.config.SOVEREIGN_API_URL,
                                     default_output_max_characters=self.config.SOVEREIGN_DEFAULT_OUTPUT_MAX_CHARACTERS,
                                     default_generation_max_output_tokens=self.config.SOVEREIGN_DEFAULT_GENERATION_MAX_OUTPUT_TOKENS,
                                     default_generation_temperature=self.config.SOVEREIGN_DEFAULT_GENERATION_TEMPERATURE)
        elif provider == LLMEnums.GEMINI.value:
            from .providers.GeminiProvider import GeminiProvider
            return GeminiProvider(
                api_key=self.config.GEMINI_API_KEY,
                api_url=self.config.GEMINI_API_URL,
                default_output_max_characters=self.config.GEMINI_DEFAULT_OUTPUT_MAX_CHARACTERS,
                default_generation_max_output_tokens=self.config.GEMINI_DEFAULT_GENERATION_MAX_OUTPUT_TOKENS,
                default_generation_temperature=self.config.GEMINI_DEFAULT_GENERATION_TEMPERATURE
            )
        

        return None
        