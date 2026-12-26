import pymongo
from pymongo import MongoClient

cluster=MongoClient("mongodb://localhost:27017/")
db=cluster["database"]
collection=db["musteri"]

# collection.find_one()

# for i in collection.find():
#     print(i)

for i in collection.find({},{"_id":0,"name":1}):
    print(i)