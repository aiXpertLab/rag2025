from pymongo import MongoClient
from typing import List, Dict, Any

_client = None

# Updated to use MongoDB Atlas URI
MONGO_URI = "mongodb+srv://aiaccfin:fgXMg0LHwgLSpzAR@aiacccluster.gvoyp.mongodb.net/meitou?retryWrites=true&w=majority&appName=aiaccCluster"

def get_mongo_client(uri: str = MONGO_URI, db_name: str = "meitou"):
    global _client
    if _client is None:
        _client = MongoClient(uri)[db_name]
    return _client

def fetch_all_articles(collection_name: str = "articles") -> List[Dict[str, Any]]:
    db = get_mongo_client()
    return list(db[collection_name].find())

def fetch_articles_by_ids(ids: List[str], collection_name: str = "articles") -> List[Dict[str, Any]]:
    db = get_mongo_client()
    return list(db[collection_name].find({"_id": {"$in": ids}})) 