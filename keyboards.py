from pyrogram.types import KeyboardButton, ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup
from pyrogram import emoji

btn_info = KeyboardButton(f'{emoji.INFORMATION} Info')
btn_time = KeyboardButton(f'{emoji.TIMER_CLOCK} Hora')
btn_games = KeyboardButton(f'{emoji.VIDEO_GAME} Juego')
btn_profile = KeyboardButton(f'{emoji.PERSON} Perfil')

btn_rps = KeyboardButton(f'{emoji.PLAY_BUTTON} piedra papel tijeras')
btn_quest = KeyboardButton(f'{emoji.CITYSCAPE_AT_DUSK} Misión')
btn_back = KeyboardButton(f'{emoji.BACK_ARROW} Atrás')

btn_rock = KeyboardButton(f'{emoji.ROCK} Piedra')
btn_scissors = KeyboardButton(f'{emoji.SCISSORS} Tijera')
btn_paper = KeyboardButton(f'{emoji.NOTEBOOK} Papel')
btn_image = KeyboardButton(f'{emoji.FRAMED_PICTURE} Generar imagen')

kb_main = ReplyKeyboardMarkup(
    keyboard=[
        [btn_info, btn_time],
        [btn_games, btn_profile, btn_image]
    ],
    resize_keyboard=True
)

kb_games = ReplyKeyboardMarkup(
    keyboard=[
        [btn_rps],
        [btn_quest, btn_back]
    ],
    resize_keyboard=True
)

kb_rps = ReplyKeyboardMarkup(
    keyboard=[
        [btn_rock, btn_paper, btn_scissors],
        [btn_back]
    ],
    resize_keyboard=True
)

InlineKeyboardButton('Empezar una misión',
                     callback_data='start_quest')

Inline_kb_start_quest = InlineKeyboardMarkup([
    [InlineKeyboardButton('Empezar una misión',
                          callback_data='start_quest')]
])

inline_kb_survival_start = InlineKeyboardMarkup([
    [InlineKeyboardButton("Seguir huellas", callback_data='follow_tracks')],
    [InlineKeyboardButton("Ir hacias el buitre", callback_data='chase_vulture')]
])

inline_kb_caravan = InlineKeyboardMarkup([
    [InlineKeyboardButton("Robar un camello", callback_data='steal_camel')],
    [InlineKeyboardButton("Ofrecer protección", callback_data='guard_caravan')]
])

inline_kb_oasis = InlineKeyboardMarkup([
    [InlineKeyboardButton("Luchar contra la hiena", callback_data='fight_hyena')],
    [InlineKeyboardButton("Distraerla", callback_data='distract_hyena')]
])


