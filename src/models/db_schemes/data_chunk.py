from pydantic import BaseModel, ConfigDict, Field
from typing import Optional
from bson.objectid import ObjectId


class DataChunk(BaseModel):
    model_config = ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    id: Optional[ObjectId] = Field(default=None, alias="_id")
    chunk_text: str = Field(..., min_length=1)
    chunk_metadata: Optional[dict] = None
    chunk_order: int = Field(..., gt=0)
    chunk_project_id: ObjectId = Field(...)
    chunk_asset_id: Optional[ObjectId] = Field(default=None)


    @classmethod
    def get_indexes(cls):
        return [
            {
                "key": [("chunk_project_id", 1)],
                "name": "chunk_project_id_index_1",
                "unique": False
            },
        ]

class RetrieveDocument(BaseModel):
    text:str
    score:float