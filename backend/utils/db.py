from pymongo import MongoClient
from utils.config import MONGO_URI

client = MongoClient(MONGO_URI)
db = client['livestream_db']
overlay_collection = db['overlays']
stream_settings_collection = db['stream_settings']
