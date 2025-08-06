# base_crud.py
from .mongo_config import get_db

class BaseRepository:
    def __init__(self, collection_name: str):
        self.collection = get_db()[collection_name]

    def create(self, document: dict):
        return self.collection.insert_one(document)

    def read(self, query: dict = {}):
        return list(self.collection.find(query))

    def update(self, query: dict, updates: dict):
        return self.collection.update_many(query, {'$set': updates})

    def delete(self, query: dict):
        return self.collection.delete_many(query)