from bson.objectid import ObjectId
from .BaseDataModel import BaseDataModel
from .db_schemes import Asset
from .enums.DataBaseEnum import DataBaseEnum


class AssetModel(BaseDataModel):
    """Data access helper for the MongoDB assets collection."""

    def __init__(self, db_client: object):
        super().__init__(db_client=db_client)
        self.collection = self.db_client[DataBaseEnum.COLLECTION_ASSET_NAME.value]

    @classmethod
    async def create_instance(cls, db_client: object):
        instance = cls(db_client=db_client)
        await instance.init_collection()
        return instance

    async def init_collection(self):
        all_collections = await self.db_client.list_collection_names()
        if DataBaseEnum.COLLECTION_ASSET_NAME.value not in all_collections:
            self.collection = self.db_client[DataBaseEnum.COLLECTION_ASSET_NAME.value]
            indexes = Asset.get_indexes()
            for index in indexes:
                await self.collection.create_index(index["key"], name=index["name"], unique=index["unique"])

    async def create_asset(self, asset: Asset) -> Asset:
        """Insert a new asset record and populate its generated id."""
        payload = asset.dict(by_alias=True, exclude_none=True)
        result = await self.collection.insert_one(payload)
        asset.id = result.inserted_id
        return asset

    async def get_all_project_assets(self, asset_project_id: ObjectId, asset_type: str):
        """Return all assets of a given type belonging to a project."""
        records = await self.collection.find({
            "asset_project_id": asset_project_id,
            "asset_type": asset_type,
        }).to_list(length=None)

        return [Asset(**record) for record in records]

    async def get_asset_record(self, asset_project_id: ObjectId, asset_name: str):
        """Fetch a single asset by project ObjectId and asset name."""
        record = await self.collection.find_one({
            "asset_project_id": asset_project_id,
            "asset_name": asset_name,
        })

        if record is None:
            return None

        return Asset(**record)

    
