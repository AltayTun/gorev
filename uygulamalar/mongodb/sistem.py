import json
import pymongo

veri_tabani=pymongo.MongoClient("mongodb://localhost:27017/")
db=veri_tabani["database"]