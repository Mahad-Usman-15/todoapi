import pymongo 
from pymongo.errors import ConnectionFailure
from dotenv import load_dotenv
import os
load_dotenv()
CONNECTION_STRING = os.getenv("MONGO_URI")

try:
    client = pymongo.MongoClient(CONNECTION_STRING)
    client.admin.command("ping")
    print("Connection successful!")

    db = client.todo
    collection = db.get_collection("todos")

except ConnectionFailure as e:
    print(f"Connection failed: {e}")

# finally:
#     if 'client' in locals() and client:
#         client.close()

