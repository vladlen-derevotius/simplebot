from datetime import datetime
from calendar import monthrange
from db.models import async_session
from db.models import Revenue
from sqlalchemy import select, and_, func

async def add(user_id, data):
    async with async_session() as session:
        session.add(Revenue(
            user_id=user_id,
            sum=data['sum'],
            description=data['description'],
            date=datetime.now())
        )
        await session.commit()
    
    
async def getYears(user_id):
    async with async_session() as session:
        years = await session.scalars(
            select(func.strftime("%Y", Revenue.date).label("year"))
            .where(Revenue.user_id == user_id)
            .distinct()
            .order_by('year')
        )
        return years.all()
    
    
async def getall(user_id, data):
    year = data['year']
    month = data['month']
    start_date = datetime(year, month, 1)
    last_day = monthrange(year, month)[1]
    end_date = datetime(year, month, last_day, 23, 59, 59)
    
    async with async_session() as session:
        revenues = await session.scalars(
            select(Revenue).where(
                and_(
                    Revenue.user_id == user_id,
                    Revenue.date >= start_date,
                    Revenue.date <= end_date
                )
            )
        )
        return answerRevenues(revenues.all())
    
    
def answerRevenues(revenues):
    if not revenues:
        return " в этом месяце не было кэша"
    
    sum = 0 
    answer = []
    
    for rev in revenues:
        date = rev.date.strftime("%d.%m.%Y")
        answer.append(f'{date}\n{rev.sum}\n{rev.description}')
        sum += rev.sum
        
    answer.append("-----------")
    answer.append(f"Всего: {sum} руб.")
    return "\n\n".join(answer)