from pyrogram import emoji
from pyrogram.types import KeyboardButton,InlineKeyboardButton,InlineKeyboardMarkup
from pyrogram.types import ReplyKeyboardMarkup


btn_info = KeyboardButton(f'{emoji.INFORMATION} Инфо')
btn_time = KeyboardButton(f'{emoji.CLOCKWISE_VERTICAL_ARROWS} Время')
btn_game = KeyboardButton(f'{emoji.VIDEO_GAME} Игры')
btn_profile = KeyboardButton(f'{emoji.PERSON} Профиль')
btn_rps = KeyboardButton(f'{emoji.PLAY_BUTTON} Камень,Ножницы,Бумага')
btn_quest = KeyboardButton(f'{emoji.CITYSCAPE_AT_DUSK} Квест')
btn_back = btn_profile = KeyboardButton(f'{emoji.BACK_ARROW} Назад')
btn_rock = KeyboardButton(f'{emoji.ROCK} Камень')
btn_papier = KeyboardButton(f'{emoji.PAPERCLIP} Бумага')
btn_scissors = KeyboardButton(f'{emoji.SCISSORS} Ножницы')
inline_kb_start_quest = InlineKeyboardMarkup([[InlineKeyboardButton('пройти квест', callback_data='start_quest')]
])
inline_kb_chose_door = InlineKeyboardMarkup([
    [InlineKeyboardButton('Левая дверь', callback_data='left_door'),InlineKeyboardButton('Правая дверь', callback_data='right_door')]
])
inline_kb_left_door = InlineKeyboardMarkup([
    [InlineKeyboardButton('Сражатся с драконом', callback_data='dragon')],
    [InlineKeyboardButton('Попытаться убежать', callback_data='run')],
    [InlineKeyboardButton('схватить лежащий на полу золотой мечь', callback_data='gold_sword')]
])

inline_kb_dragon = InlineKeyboardMarkup([
    [InlineKeyboardButton('Следовать за ним', callback_data='run_to_dr')],
    [InlineKeyboardButton('уйти пока он не пришол снова', callback_data='run_out_of_dr')]
])

inline_kb_cave = InlineKeyboardMarkup([
    [InlineKeyboardButton('Попытаешся убежать', callback_data='run_from_dr')],
    [InlineKeyboardButton('Спрачишся', callback_data='Hide')],
    [InlineKeyboardButton('Сразишся', callback_data='fight_dragons')]
])

inline_kb_hiding = InlineKeyboardMarkup([
    [InlineKeyboardButton('В право', callback_data='right')],
    [InlineKeyboardButton('В лево', callback_data='left')]
])

inline_kb_left = InlineKeyboardMarkup([
    [InlineKeyboardButton('Попытаешься их окуратно обойти', callback_data='Obojti')],
    [InlineKeyboardButton('Кинуть камень чтобы отвлечь их', callback_data='Drop_stone')]
])

inline_kb_right = InlineKeyboardMarkup([
    [InlineKeyboardButton('Прыгнуть', callback_data='jump')],
    [InlineKeyboardButton('Обыскать комнату получше', callback_data='seek')]
])
inline_kb_go_next = InlineKeyboardMarkup([
    [InlineKeyboardButton('Пойти туда',callback_data='go')],
    [InlineKeyboardButton('Попытаться роскопать вход',callback_data='roskop')]
])

inline_kb_right_door = InlineKeyboardMarkup([
    [InlineKeyboardButton('Золотая корона', callback_data='gold_crown')],
    [InlineKeyboardButton('Серебряный меч', callback_data='silver_sword')],
    [InlineKeyboardButton('Старая книга', callback_data='old_book')]
])

inline_kb_old_book = InlineKeyboardMarkup([
    [InlineKeyboardButton('зайти', callback_data='exit')],
    [InlineKeyboardButton('пройти мимо', callback_data='walk_araund')],
])

inline_kb_wizzard = InlineKeyboardMarkup([
    [InlineKeyboardButton('Попытатся ударить',callback_data='punch')],
    [InlineKeyboardButton('попросить помощи',callback_data='help')]
])

inline_kb_skeleton = InlineKeyboardMarkup([
    [InlineKeyboardButton('Бежать',callback_data='run_from_sk')],
    [InlineKeyboardButton('Сражатся',callback_data='fight')]
])


kb_rps = ReplyKeyboardMarkup(
        keyboard= [
                    [btn_rock,btn_scissors,btn_papier],
                    [btn_back]
        ],
    resize_keyboard= True
)

kb_games = ReplyKeyboardMarkup(
    keyboard=[
                [btn_rps],
                [btn_quest,btn_back]
    ],
    resize_keyboard= True
)

kb_main = ReplyKeyboardMarkup(
    keyboard= [
        [btn_info],[btn_profile],[btn_time],[btn_game]
    ],
    resize_keyboard= True

)
