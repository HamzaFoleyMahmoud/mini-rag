from enum import Enum

class LLMEnums(Enum):
    OPENAI = "OPENAI"
    COHERE = "COHERE"
    SOVEREIGN = "SOVEREIGN"
    GEMINI = "GEMINI"
    OPENCODE = "OPENCODE"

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

class OpenCodeEnums(Enum):
    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"

class CoHereEnums(Enum):
    SYSTEM ="SYSTEM"
    USER ="USER"
    ASSISTANT ="CHATBOT"

    Document = "search_document"
    Query = "search_query"

class DocumentTypeEnums(Enum):
   DOCUMENT = "document"
   QUERY = "query"