import pymongo

cluster=pymongo.MongoClient("mongodb://localhost:27017/")
collection=cluster["database"]["musteri"]

for i in collection.find({"$and":[{"name":"Mehmet"},{"age":20}]}):
    print(i)


for i in collection.find({"$or":[{"name":"Mehmet"},{"age":21}]}):
    print(i)