import pymongo

cluster=pymongo.MongoClient("mongodb://localhost:27017/")
collection=cluster["database"]["musteri"]

for i in collection.find().sort("age",-1):
    print(i)