from pymongo import MongoClient

def get_collection():
    # Kết nối MongoDB cục bộ
    connect_string = "mongodb://127.0.0.1:27017"
    client = MongoClient(connect_string)

    # Chọn database và collection
    db = client["T2409M_demo"]
    collection = db["sanphamb2"]

    return collection
