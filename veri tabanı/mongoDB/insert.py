import pymongo
from pymongo import MongoClient

cluster=MongoClient("mongodb://localhost:27017/")

db = cluster["database"]
collection=db["musteri"]

data={
    "name":"emre",
    "age":18,
    
}

data2={
    "name":"çağatay",
    "age":19
    },{
    "name":"Altun",
    "age":20
    },{
    "name":"ali",
    "age":21
    }

data3={
    "_id":1,
    "name":"gamze",
    "age":22
}

collection.insert_one(data3)
