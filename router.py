import logging
from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.filters.state import StateFilter
import kb
from states import Add, Get
import db.requests as db

logger = logging.getLogger(__name__)
router = Router()



@router.message(CommandStart())
@router.message(F.text == "Начать")
async def cmd_start(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        text=f'hi, {message.from_user.first_name}! это бот твоих заработков. что ты хочешь сделать?', 
        reply_markup=kb.section
    )
    
    
@router.callback_query(F.data == "exit")
async def back(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.message.edit_text(text="что ты хочешь сделать?", reply_markup=kb.section)
    await callback.answer()
    
    
@router.callback_query(StateFilter(None), F.data == "add")
async def add_start(callback: CallbackQuery, state: FSMContext):
    await state.set_state(Add.sum)
    await callback.message.answer("Введите сумму", reply_markup=kb.exit)
    await callback.answer()
    
    
@router.message(Add.sum)
async def add_sum(message: Message, state: FSMContext):
    try:
        sum_of_revenues = float(message.text)
        await state.update_data(sum=sum_of_revenues)
        await state.set_state(Add.description)
        await message.answer("Введите описание", reply_markup=kb.exit)
    except ValueError:
        await message.answer("не понятный запрос")
        
        
@router.message(Add.description)
async def add_description(message: Message, state: FSMContext):
    await state.update_data(description=message.text)
    data = await state.get_data()
    await db.add(user_id=message.from_user.id, data=data)
    await message.answer(f"""Заработок успешно добавлен
Сумма: {data['sum']}
Описание: {data['description']}""",reply_markup=kb.section)
    await state.clear()
    
@router.callback_query(StateFilter(None), F.data == "show")
async def show(callback: CallbackQuery, state: FSMContext):
    years = await db.getYears(callback.from_user.id)
    if not years:
        await callback.message.answer("Нет ни одного внесения")
    else:
        await state.set_state(Get.year)
        await callback.message.answer("выбери год", reply_markup=kb.getYearsButton(years=years))
    await callback.answer()
    
    
@router.callback_query(Get.year, F.data.startswith("year:"))
async def year(callback: CallbackQuery, state: FSMContext):
    year_str = callback.data.split(":")[1]
    try:
        year_int = int(year_str)
        await state.update_data(year=year_int)
        await state.set_state(Get.month)
        await callback.message.answer("выберите месяц", reply_markup=kb.getMonths())
    except Exception as e: 
        logger.error(f"ОШИБКА В ГОДУ! Данные: '{year_str}'. Ошибка: {e}", exc_info=True)
        await callback.message.answer(f"ошибка с годом: {e}")
    
    await callback.answer()
    
@router.callback_query(Get.month, F.data.startswith("month:"))
async def month(callback: CallbackQuery, state: FSMContext):
    month = callback.data.split(":")[1]
    try:
        month = int(month)
        if 1 <= month <= 12:
            await state.update_data(month=month)
            data = await state.get_data()
            revenues = await db.getall(user_id=callback.from_user.id, data=data)
            await callback.message.answer(text=revenues, reply_markup=kb.exit)
    except ValueError:
        await callback.message.answer(text="непонятный запрос связанный с месяцем", reply_markup=kb.exit)
    await callback.answer()
    
    
    
@router.message()
async def unknown_message(message: Message, state: FSMContext):
    current_state = await state.get_state()
    
    logger.info(f"Пользователь {message.from_user.id} написал неизвестный текст: '{message.text}'. Состояние: {current_state}")
    
    await message.answer(
        text="Неизвестная команда.",
        reply_markup=kb.section 
    )