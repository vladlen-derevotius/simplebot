from aiogram import Bot, Dispatcher
import asyncio
from router import router
from db.models import async_main
from config import BOT_TOKEN 
import logging 



logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - [%(levelname)s] - %(name)s - (%(filename)s).%(funcName)s(%(lineno)d) - %(message)s"
)
logger = logging.getLogger(__name__)


async def main():
    await async_main()
    bot = Bot(token=BOT_TOKEN) 
    dp = Dispatcher()
    dp.include_router(router)
    logger.info("Бот запускается...") 
    await dp.start_polling(bot)
    
    
if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("бот остановлен")
        
        