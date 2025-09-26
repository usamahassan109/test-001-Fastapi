'''
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi

# Replace <db_password> with your actual MongoDB Atlas password (URL encoded if needed)
uri = "mongodb+srv://usamahassan311_db_user:<db_password>@cluster0.jhhjdft.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

# Create a new client and connect to the server
client = MongoClient(uri, server_api=ServerApi('1'))

# Database and collection
db = client.todo_db
collection = db["todo_data"]

'''

from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi

uri = "mongodb+srv://usamahassan311_db_user:sORJeo98Eu4buhXX@cluster0.jhhjdft.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

# Create a new client and connect to the server
client = MongoClient(   uri,
    server_api=ServerApi('1'),
    tls=True,
    tlsAllowInvalidCertificates=True)

db = client.todo_db  # create DataBase
collection = db["todo_data"]

