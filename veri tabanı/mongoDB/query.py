import pymongo

cluster=pymongo.MongoClient("mongodb://localhost:27017/")

db=cluster["database"]
collection=db["musteri"]

sorgu={
    "age":20
}

for i in collection.find(sorgu,{"_id":0}):
    print(i)


#$gt (Büyüktür)
for i in collection.find({"age":{"$gt":20}},{"_id":0}):
    print(i)

#$gte (eşit büyüktür)
for i in collection.find({"age":{"$gte":20}},{"_id":0}):
    print(i)

#$lt (Küçüktür)
for i in collection.find({"age":{"$lt":20}},{"_id":0}):
    print(i)

#$lte (Küçük eşittir)
for i in collection.find({"age":{"$gt":20}},{"_id":0}):
    print(i)

#$lte (Küçük eşittir)
for i in collection.find({"age":{"$gt":20}},{"_id":0}):
    print(i)

#$ne (Olmayanlar)
for i in collection.find({"age":{"$ne":20}},{"_id":0}):
    print(i)

#$in (x ve y olan )
for i in collection.find({"age":{"$in":[30,21]}},{"_id":0}):
    print(i)


#$nin (x ve y olamayan )
for i in collection.find({"age":{"$nin":[30,21]}},{"_id":0}):
    print(i)

#regex
for i in collection.find({"name":{"$regex":".*"}},{"_id":0}):
    print(i)