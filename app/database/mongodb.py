from pymongo import AsyncMongoClient
from pymongo.errors import ServerSelectionTimeoutError, PyMongoError
from app.config import settings
import asyncio

import logging

logging.basicConfig(
    level=logging.INFO,
    filename='app.log',
    filemode='a',
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


class DataBaseConnection():
    def __init__(self):
        self.db_api_key = settings.MONGODB_URI
        self.db_name = settings.DATABASE_NAME
        self.db_table = settings.DATABASE_TABLE
        
        self.client = AsyncMongoClient(
            self.db_api_key
            # ServerSelectionTimeoutError=2000
        )
        self.collection = self.client[self.db_name][self.db_table]
        
    async def check_mongodb_connection(self):
        try:
            await self.client.admin.command('ping')
            print("Success! connected to mongodb successfully")
        except ServerSelectionTimeoutError as e:
            print("Connection failed! couldn't connect to mongodb server")
            print(f"Error details : {e}")
        except PyMongoError as e:
            print(f"DB connection error as : {e}")
        except Exception as e:
            print(f"An unexpected error occured as {e}")
        
database_connection = DataBaseConnection()
asyncio.run(database_connection.check_mongodb_connection())


























