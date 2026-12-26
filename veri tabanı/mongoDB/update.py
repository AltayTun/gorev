import pymongo

cluster=pymongo.MongoClient("mongodb://localhost:27017/")
collection=cluster["database"]["musteri"]

a={"name":"ali"}
b={"$set":{"age":30,"name":"Kaan"}}
collection.update_one(a,b)

print(list(collection.find({"name": "Kaan"})))
