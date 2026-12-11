from typing import Any, Optional
from pydantic import BaseModel, model_validator


class Processrequest(BaseModel):
    file_id: Optional[str] = None
    chunk_size: Optional[int] = 100
    overlap_size: Optional[int] = 20
    do_reset: Optional[int] = 0

    @model_validator(mode="before")
    @classmethod
    def normalize_fields(cls, data: Any) -> Any:
        if isinstance(data, dict):
            data = dict(data)
            if "do_reset" not in data and "doreset" in data:
                data["do_reset"] = data["doreset"]
            if data.get("file_id") == "":
                data["file_id"] = None
        return data
