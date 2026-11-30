from aiogram import Bot, Dispatcher
import asyncio
from router import router
from db.models import async_main
from config import BOT_TOKEN 

async def main():
    await async_main()
    bot = Bot(token=BOT_TOKEN) 
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot)
    
    
if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("бот остановлен")
        
        