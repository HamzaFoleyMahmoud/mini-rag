from ..VectorDBInterface import VectorDBInterface
from ..VectorDBEnums import VectorDBEnums
from qdrant_client import QdrantClient,models
import logging
import uuid
from models.db_schemes import RetrieveDocument


class QdrantDBProvider(VectorDBInterface):
    def __init__(self,db_path:str ,distance_method:str):
        self.db_path = db_path
        self.client = None
        self.distance_method = None

        if distance_method == "cosine":
            self.distance_method = models.Distance.COSINE
        elif distance_method == "euclidean":
            self.distance_method = models.Distance.EUCLIDEAN
        elif distance_method == "dot":      
            self.distance_method = models.Distance.DOT

        self.logger = logging.getLogger(__name__)
        
        
        

    def connect(self):
        self.client = QdrantClient(path=self.db_path)

    def disconnect(self):
        if self.client:
            self.client.close()
            self.client = None

    def is_collection_existed(self, collection_name: str) -> bool:
        return self.client.collection_exists(collection_name=collection_name)

    
    def list_all_collections(self) -> list:
        return self.client.get_collections()

    def get_collection_info(self, collection_name: str) -> dict:
        return self.client.get_collection(collection_name=collection_name)

    def delete_collection(self, collection_name: str):
        if self.is_collection_existed(collection_name):
            self.client.delete_collection(collection_name=collection_name)

    def create_collection(self, collection_name: str, embedding_size: int, do_reset: bool = False):
        if self.is_collection_existed(collection_name):
            if do_reset:
                self.delete_collection(collection_name)
            else:
                self.logger.warning(f"Collection '{collection_name}' already exists. Skipping creation.")
                return

        if not self.is_collection_existed(collection_name):
            self.client.create_collection(
                collection_name=collection_name,
                vectors_config=models.VectorParams(size=embedding_size, distance=self.distance_method)
            )

            return True
        
        return False

    def insert_one(self, collection_name: str, text: str, vector: list, metadata: dict = None, record_id: str = None):
        if not self.is_collection_existed(collection_name):
            self.logger.error(f"Collection '{collection_name}' does not exist. Cannot insert data.")
            return False
        try:
            _ = self.client.upsert(
                collection_name=collection_name,
                points=[
                    models.PointStruct(
                        id=record_id if record_id is not None else str(uuid.uuid4()),
                        vector=vector,
                        payload={"text": text, **(metadata or {})}
                    )
                ]
            )
        except Exception as e:
            self.logger.error(f"Error while inserting record: {e}")
            return False
        

        return True

    def insert_many(
                    self, collection_name: str,
                    texts: list, vectors: list,
                    metadatas: list = None, 
                    record_ids: list = None,
                    batch_size: int = 50
        ):
        if metadatas is None:
            metadatas = [{}] * len(texts)

        if record_ids is None:
            record_ids = [None] * len(texts)

        for i in range(0, len(texts), batch_size):
            batch_end = i + batch_size

            batch_texts = texts[i:batch_end]
            batch_metadata = metadatas[i:batch_end]
            batch_vectors = vectors[i:batch_end]
            batch_record_ids = record_ids[i:batch_end]

            batch_records = [
                models.PointStruct(
                    id=batch_record_ids[x] if batch_record_ids[x] is not None else str(uuid.uuid4()),
                    vector=batch_vectors[x],
                    payload={
                        "text": batch_texts[x],
                        "metadata": batch_metadata[x],
                    },
                )
                for x in range(len(batch_texts))
            ]
            try:
                _ = self.client.upsert(
                    collection_name=collection_name,
                    points=batch_records,
                )
            except Exception as e:
                self.logger.error(f"Error while inserting batch: {e}")
                return False


        return True

    def search_by_vector(self, collection_name, vector, limit=5):
        response = self.client.query_points(
            collection_name=collection_name,
            query=vector,
            limit=limit,
        )
        results = response.points if response else []

        if not results or len(results) == 0:
            return None

        return [
            RetrieveDocument(
                score=result.score,
                text=result.payload["text"],
            )
            for result in results
        ]




        


        