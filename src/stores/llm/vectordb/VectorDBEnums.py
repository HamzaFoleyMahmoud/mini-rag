from enum import Enum

class VectorDBEnums(Enum):
    QDRANT = "qdrant"

class DistanceMethodEnums(Enum):
    COSINE = "cosine"
    EUCLIDEAN = "euclidean"
    DOT = "dot"