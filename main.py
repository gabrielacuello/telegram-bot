import base64
import random
import json
from pyrogram import Client, filters
from pyrogram.types import ForceReply
import datetime
import config, keyboards
from FusionBrain_AI import generate
import os

bot = Client(
    api_id=config.API_ID,
    api_hash=config.API_HASH,
    bot_token=config.BOT_TOKEN,
    name="my_bot"
)
def button_filter(button):
    async def func(_,__,msg):
        return msg.text == button.text
    return filters.create(func, "ButtonFilter", button=button)


@bot.on_message(filters.command("start"))
async def start(bot, message):
    await message.reply("¡Bienvenido!")

    with open("users.json", "r") as file:
        users = json.load(file)
    if str (message.from_user.id) not in users. keys():
        users [message.from_user.id] = 100
        with open ("users.json", "w") as file:
            json.dump(users, file)

@bot.on_message(filters.command("info") | button_filter(keyboards.btn_info))
async def info(bot,message):
    await message.reply("¡Hola! Aquí tienes una descripción de lo que puede hacer este bot y una lista de comandos.")

@bot.on_message(filters.command("time") | button_filter(keyboards.btn_time))
async def time(bot, message):
    now = datetime.datetime.now()
    await message.reply(f"¡Fecha y Hora actual: {datetime.datetime()}")

@bot.on_message(filters.command("games") | button_filter(keyboards.btn_games))
async def games(bot, message):
    await message.reply("Escoge un juego", reply_markup=keyboards.kb_games)

@bot.on_message(filters.command("atrás") | button_filter(keyboards.btn_back))
async def back(bot, message):
    await message.reply("Volver al menú principal", reply_markup=keyboards.kb_main)

@bot.on_message(filters.command("game") | button_filter(keyboards.btn_rps))
async def game(bot, message):
    with open ("users.json", "r") as file:
        users = json.load(file)
    if users [str(message.from_user.id)] >= 10:
        await message.reply("Tu entrada", reply_markup=keyboards.kb_rps)
    else:
        await message.reply(f"no alcanzan los fondos. en tu cuenta {users[str(message.from_user.id)]}. Cantidad minima para el juego- 10")

@bot.on_message(button_filter(keyboards.btn_rock) |
                button_filter(keyboards.btn_scissors) |
                button_filter(keyboards.btn_paper))
async def choice_rps(bot, message):
    with open ("users.json", "r") as file:
        users = json.load(file)

    rock = keyboards.btn_rock.text
    scissors = keyboards.btn_scissors.text
    paper = keyboards.btn_paper.text
    user = message.text
    pc = random.choice([rock, scissors, paper])

    if user == pc:
        await message.reply("Empate")
    elif (user == rock and pc == scissors) or (user == scissors and pc == paper) or (user == paper and pc == rock):
        await message.reply(f'Tu ganas. El bot eligió {pc}', reply_markup=keyboards.kb_games)
        users[str(message.from_user.id)] +=10
    else:
        await message.reply(f"Has perdido. El bot eligió {pc}", reply_markup=keyboards.kb_games)
        users [str(message.from_user.id)] -=10

    with open ("users.json", "w") as file:
        json.dump(users, file)

@bot.on_message(filters.command("quest") | button_filter(keyboards.btn_quest))
async def quest (bot, message):
    await message.reply_text("¿Te gustaría emprender un viaje lleno de aventura y misterio", reply_markup=keyboards.Inline_kb_start_quest)


@bot.on_callback_query()
async def handle_query(bot, query):
    await query.message.delete()
    if query.data == 'start_quest':
        await bot.answer_callback_query(
            query.id,
            text="¡Bienvenido a la misión 'Supervivencia en el Desierto'!"
                 "Tu objetivo es escapar de este lugar hostil... ¡Tus decisiones importan!",
            show_alert=True
        )
        await query.message.reply_text(
            "¡Te encuentras en un desierto mortal!"
            "El sol quema la arena y solo ves dos opciones:",
            reply_markup=keyboards.inline_kb_survival_start
        )

    elif query.data == 'follow_tracks':
        await query.message.reply_text(
            "Sigues las huellas..."
            "Descubres una caravana mercante en el horizonte. ¿Qué harás?",
            reply_markup=keyboards.inline_kb_caravan
        )

    elif query.data == 'chase_vulture':
        await query.message.reply_text(
            "Persigues al buitre..."
            "Te lleva a un oasis custodiado por una hiena hambrienta. ¿Cómo reaccionas?",
            reply_markup=keyboards.inline_kb_oasis
        )

    elif query.data == 'steal_camel':
        await bot.answer_callback_query(
            query.id,
            text="¡Robas el camello! Los mercantes te persiguen con cimitarras.",
            show_alert=True
        )
        await query.message.reply_text("FIN: Eres un proscrito fugitivo.")

    elif query.data == 'guard_caravan':
        await bot.answer_callback_query(
            query.id,
            text="Proteges la caravana. Los mercantes te recompensan con oro.",
            show_alert=True
        )
        await query.message.reply_text("FIN: Ganaste su confianza y riquezas.")

    elif query.data == 'fight_hyena':
        await bot.answer_callback_query(
            query.id,
            text="Luchas contra la hiena. Logras vencerla, pero quedas gravemente herido.",
            show_alert=True
        )
        await query.message.reply_text("FIN: Sobrevives, pero apenas puedes caminar.")

    elif query.data == 'distract_hyena':
        await bot.answer_callback_query(
            query.id,
            text="¡Distraes a la hiena con un truco ingenioso y escapas!",
            show_alert=True
        )
        await query.message.reply_text("FIN: Logras huir y encuentras ayuda.")

@bot.on_message(filters.command("image"))
async def image(bot, message):
    if len(message.text.split()) > 1:
        query = message.text.replace('/image', '')
        await message.reply_text(f"Genero una imagen a petición '{query}', espera un momento...")
        images = await generate(query)
        if images:
            if not os.path.exists('images'):
                os.makedirs('images')
            image_data = base64.b64decode(images[0])
            img_num = random.randint(1, 99)
            with open(f"images/image{img_num}.jpg", "wb") as file:
                file.write(image_data)
            await bot.send_photo(message.chat.id, f'images/image{img_num}.jpg', reply_to_message_id=message.id, reply_markup=keyboards.kb_main)
        else:
            await message.reply_text("Hubo un error, prueba otra vez", reply_to_message_id=message.id, reply_markup=keyboards.kb_main)
    else:
        await message.reply_text(f"Introduce una solicitud")

query_text = "Introduce una solicitud para generar una imagen"
@bot.on_message(button_filter(keyboards.btn_image))
async def image_command(bot, message):
    await message.reply(query_text, reply_markup= ForceReply(True))
@bot.on_message(filters.reply)
async def reply(bot, message):
    if message.reply_to_message.text == query_text:
        query = message.text
        await message.reply_text(f"Generando una imagen a petición **{query}**. Espera un minuto")
        images = await generate (query)
        if images:
            if not os.path.exists('images'):
                os.makedirs('images')
            images_data = base64.b64decode(images[0])
            img_num = random.randint(1, 99)
            with open (f"images/image{img_num}.jpg", "wb") as file:
                file.write(images_data)
            await bot.send_photo(message.chat.id, f'images/image{img_num}.jpg',
                                 reply_to_message_id=message.id,
                                 reply_markup=keyboards.kb_main)
        else:
            await message.reply_text("Surgió un error, prueba otra vez",
                                     reply_to_message_id=message.id,
                                     reply_markup=keyboards.kb_main)

bot.run()



