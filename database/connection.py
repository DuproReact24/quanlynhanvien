"""
Module kết nối MongoDB
"""
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from config import MONGODB_CONFIG


class DatabaseConnection:
    """Quản lý kết nối MongoDB"""
    
    _instance = None
    _client = None
    _db = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def connect(self):
        """Kết nối đến MongoDB"""
        try:
            self._client = MongoClient(
                host=MONGODB_CONFIG["host"],
                port=MONGODB_CONFIG["port"],
                serverSelectionTimeoutMS=5000
            )
            # Kiểm tra kết nối
            self._client.admin.command('ping')
            self._db = self._client[MONGODB_CONFIG["database"]]
            print("✓ Kết nối MongoDB thành công!")
            return True
        except ConnectionFailure as e:
            print(f"✗ Lỗi kết nối MongoDB: {e}")
            return False
    
    def get_database(self):
        """Lấy database"""
        if self._db is None:
            self.connect()
        return self._db
    
    def get_collection(self, collection_name=None):
        """Lấy collection"""
        db = self.get_database()
        if db is not None:
            name = collection_name or MONGODB_CONFIG["collection"]
            return db[name]
        return None
    
    def close(self):
        """Đóng kết nối"""
        if self._client:
            self._client.close()
            print("✓ Đã đóng kết nối MongoDB")



db_connection = DatabaseConnection()
