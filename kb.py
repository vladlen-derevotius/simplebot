from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton


months = {
    1:'январь',
    2:'февраль',
    3:'март',
    4:'апрель',
    5:'май',
    6:'июнь',
    7:'июнь',
    8:'август',
    9:'сентябрь',
    10:'октябрь',
    11:'ноябрь',
    12:'декабрь',
}

section = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="добавить заработок", callback_data="add"),
         InlineKeyboardButton(text="показать заработок", callback_data="show")],
    ]
)
exit = InlineKeyboardMarkup(
    inline_keyboard = [
        [InlineKeyboardButton(text='выйти', callback_data="exit")]
    ]
)

def getYearsButton(years: list):
    yearsButton =[
        [InlineKeyboardButton(text=f'{year}', callback_data=f"year:{year}")]
        for year in years
    ]
    yearsButton.append([InlineKeyboardButton(text="Отменить", callback_data="exit")])
    return InlineKeyboardMarkup(inline_keyboard=yearsButton)

def getMonths():
    monthButton = []
    row = []
    for num, name in months.items():
        row.append(InlineKeyboardButton(text=name, callback_data=f"month:{num}"))
        if len(row) == 3:
            monthButton.append(row)
            row = []
            
    if row:
        monthButton.append(row)
        
    
    monthButton.append([InlineKeyboardButton(text="Отменить", callback_data="exit")])
    
    return InlineKeyboardMarkup(inline_keyboard=monthButton)

start_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Начать")]
    ],
    resize_keyboard=True, 
    is_persistent=True    
)
