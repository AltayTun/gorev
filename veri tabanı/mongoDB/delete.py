import pymongo

cluster=pymongo.MongoClient("mongodb://localhost:27017/")
collection=cluster["database"]["musteri"]


collection.delete_one({"name":"emre"})

#collection.delete_many({})

#collection.drop()