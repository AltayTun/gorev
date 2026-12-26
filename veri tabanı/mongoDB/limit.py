import pymongo

cluster=pymongo.MongoClient("mongodb://localhost:27017/")
collection=cluster["database"]["musteri"]

for i in collection.find({},{"_id":0}).limit(4):
    print(i)