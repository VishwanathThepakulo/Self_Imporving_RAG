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
        self.client = AsyncMongoClient(settings.MONGODB_URI)
        self.db = self.client[settings.DATABASE_NAME]
        self.collection = self.client[settings.DATABASE_TABLE]
    
    
    async def check_mongodb_connection(self):
        try:
            await self.client.admin.command('ping')
            logger.info("MongoDB connected successfully")
        except PyMongoError:
            logger.exception("MongoDB connection failed")
            raise
            
    async def connection_closing(self):
        await self.client.close()
        logger.info("MongoDB connnection closed")
        
# database_connection = DataBaseConnection()
# asyncio.run(database_connection.check_mongodb_connection())


if __name__ == "__main__":
    async def main():
        db = DataBaseConnection()
        try:
            await db.check_mongodb_connection()
        finally:
            await db.connection_closing()

    asyncio.run(main())























