from enum import Enum

class LLMEnums(Enum):
    OPENAI = "OPENAI"
    COHERE = "COHERE"
    SOVEREIGN = "SOVEREIGN"
    GEMINI = "GEMINI"

class OpenAIEnums(Enum):
    SYSTEM ="system"
    USER ="user"
    ASSISTANT ="assistant"

class SovereignEnums(Enum):
    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"

class GeminiEnums(Enum):
    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"

class CoHereEnums(Enum):
    SYSTEM ="SYSTEM"
    USER ="USER"
    ASSISTANT ="CHATBOT"

    Documnet = "search-document"
    Query = "search-query"

class DocumentTypeEnums(Enum):
   DOCUMENT = "document"
   QUERY = "query"