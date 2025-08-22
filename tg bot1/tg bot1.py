from pyrogram import Client,filters
import config
from datetime import datetime
import keyboard
import random
import json
import base64
from fUSION_BRAIN import generate

bot = Client(
    api_id=config.API_ID,
    api_hash=config.API_HASH,
    bot_token=config.BOT_TOKEN,
    name = 'my_name')

def button_filter(button):
   async def func(_, __, msg):
       return msg.text == button.text
   return filters.create(func, "ButtonFilter", button=button)

@bot.on_message(filters.command('image'))
async def image(bot, message):
    if len(message.text.split()) > 1:
        query = message.text.replace('/image', '')
        await message.reply_text(f"Генерирую изображение по запросу '{query}', подождите немного...")

        images = await generate(query)
        if images:
            image_data = base64.b64decode(images[0])
            with open(f'images/image.jpg', 'wb') as file:
                file.write(image_data)
            await bot.send_photo(message.chat.id, f'images/image.jpg',
                                 reply_to_message_id=message.id)
        else:
            await message.reply_text('Возникла ошибка, Попробуйте еще раз',
                                     reply_to_message_id=message.id)
    else:
        await message.reply_text('Введите запрос')

@bot.on_message(filters.command('time') | button_filter(keyboard.btn_time))
async def time(bot, message):
    await bot.send_message(message.chat.id,datetime.now())

@bot.on_message(filters.command('back') | button_filter(keyboard.btn_back))
async def back(bot, message):
    await message.reply('возврат', reply_markup=keyboard.kb_main)

@bot.on_message(filters.command('games') | button_filter(keyboard.btn_game))
async def games(bot, message):
    await message.reply('Выбери игру', reply_markup=keyboard.kb_games)

@bot.on_message(filters.command('game') | button_filter(keyboard.btn_rps))
async def game(bot, message):
    with open('user.json', 'r')as file:
        users = json.load(file)
    if users[str(message.from_user.id)] >= 10:
        await message.reply('Твой ход', reply_markup=keyboard.kb_rps)
    else:
        await message.reply(f'У тебя не достаточно средств на счету{users[str(message.from_user.id)]}'
                            f'Минимальноя сумма - 10')

@bot.on_message(filters.command('start'))
async def start(bot, message):
    await bot.send_sticker(message.chat.id,'CAACAgQAAxkBAAENvExnpin36v62dbRMGEW9thjRQUBTagACZRwAApQ0kFDBLOK_rHBfBTYE',
    reply_markup = keyboard.kb_main)

    with open('user.json', 'r')as file:
        users = json.load(file)
    if str(message.from_user.id) not in users.keys():
        users[message.from_user.id] = 100
        with open('user.json', 'w')as file:
            json.dump(users, file)

@bot.on_message(button_filter(keyboard.btn_rock)|
                button_filter(keyboard.btn_papier)|
                button_filter(keyboard.btn_scissors))
async def choise_rps(bot, message):
    with open('user.json', 'r') as file:
        user = json.load(file)

    rock = keyboard.btn_rock.text
    papier = keyboard.btn_papier.text
    scissors = keyboard.btn_scissors.text
    user = message.text
    pc = random.choice([rock, papier, scissors])

    if user == pc:
        await message.reply('Ничья')
    elif (user == rock and pc == scissors) or (user == scissors and pc == papier) or (user == papier and pc == rock):
        await message.reply(f'Ты выиграл. Бот выбрал {pc}',
                        reply_markup=keyboard.kb_games)
        user[str(message.from_user.id)] += 10
    else:
        await message.reply(f'Ты проиграл.Бот выбрал {pc}',
                            reply_markup = keyboard.kb_games)
        user[str(message.from_user.id)] -= 10
    with open('user.json', 'w') as file:
        json.dump(user, file)

@bot.on_message(filters.command('info') | button_filter(keyboard.btn_info))
async def info(bot, message):
    await bot.send_message(message.chat.id,'/start,/info,/time')

@bot.on_message(filters.command('quest') | button_filter(keyboard.btn_quest))
async def kvest(bot, message):
    await message.reply_text('Хотите ли вы отправится в увлекательное путишествие полно приключения и загадок?',
                             reply_markup=keyboard.inline_kb_start_quest)


@bot.on_callback_query()
async def handel_query(bot, quary):
    await quary.message.delete()
    if quary.data == 'start_quest':
        await bot.answer_callback_query(quary.id,
            text='Добро пожаловать в квест '
                 'под названием поиск сокровищь',show_alert= True)
        await quary.message.reply_text('Какую из двух дверей ты выберешь?',
                    reply_markup= keyboard.inline_kb_chose_door)

    elif quary.data == 'left_door':
        await quary.message.reply_text('Ты входиш в комноту и видишь'
                                       ' дракона твои действия?',
                            reply_markup=keyboard.inline_kb_left_door)

    elif quary.data == 'right_door':
        await quary.message.reply_text('Ты входишь в комнату и видишь'
                                       ' кучу сокровишь что ты выберешь?',
                            reply_markup=keyboard.inline_kb_right_door)

    elif quary.data == 'dragon':
        await bot.answer_callback_query(quary.id,
                            text='дракон оказался слишком силен ты погибаешь',
                            show_alert= True)
    elif quary.data == 'run':
        await bot.answer_callback_query(quary.id,
                            text='дракон оказался быстрее и он сьедает тебя',
                            show_alert= True)
    elif quary.data == 'gold_crown':
        await bot.answer_callback_query(quary.id,
                             text='Ты берешь корону и выходишь из комнаты'
                             ' Поздравляю! ты победил',
                            show_alert= True)
    elif quary.data == 'silver_sword':
        await bot.answer_callback_query(quary.id,
                             text='Ты берешь серебряный мечь и выходишь из комнаты'
                             ' к сожелению этот мечь нечего не стоит',
                            show_alert= True)

    elif quary.data == 'old_book':
        await quary.message.reply_text('Ты берешь книгу и выходиш их комнаты'
                                       ' Но это оказывается магическая книга и'
                                       ' когда ты открываеш ее она засасывает тебя '
                                       ' и ты попадаешь в другой мир и видишь'
                                       ' огромный мухомор в котором есть дверь',
                                        reply_markup=keyboard.inline_kb_old_book)

    elif quary.data == 'exit':
        await quary.message.reply_text('Ты зашол в чей-то дом и видишь старика',
                            reply_markup=keyboard.inline_kb_wizzard)

    elif quary.data == 'punch':
        await bot.answer_callback_query(quary.id,
                            text='Ты попытался ударить старика но он магией откинул'
                                 ' тебя в стену и ты умер',
                            show_alert= True)
    elif quary.data == 'help':
        await bot.answer_callback_query(quary.id,
                            text='К счастью старик окозался вежливым и решился тебе помочь'
                                 ' а в подарок дал местную валюту и отправил тебя обратно на землю'
                                 ' Ты победил!',
                            show_alert= True)

    elif quary.data == 'walk_araund':
        await quary.message.reply_text('Ты прошол мимо но наткнулся на шайку скелетонов',
                            reply_markup=keyboard.inline_kb_skeleton)

    elif quary.data == 'run_from_sk':
        await bot.answer_callback_query(quary.id,
                            text='Ты попытался убежать но одним метким'
                                 ' выстрелом из лука тебе попали в голову'
                                 ' ты умер',
                            show_alert= True)
    elif quary.data == 'fight':
        await bot.answer_callback_query(quary.id,
                            text='Ты все же собрался с духом и решил убить их'
                                 ' тебе повезло потому что рядом валялся мечь'
                                 ' но скелетонов окозалось больше чем ты думал'
                                 ' и они задавили тебя количеством'
                                 ' ты умер',
                            show_alert= True)

    elif quary.data == 'gold_sword':
        await quary.message.reply_text('Молодец ты сумел очень сильно ранить дракона'
                                       ' но он начил убегать',
                            reply_markup=keyboard.inline_kb_dragon)

    elif quary.data == 'run_to_dr':
        await quary.message.reply_text('Он хоть и был быстрым но он так-же был ранен'
                                       ' Поэтому ты сумел его догнать он вдруг вы прибегаете в'
                                       ' тупик и из дыр в стене вылезают еще 2 таких же дракона',
                                       reply_markup=keyboard.inline_kb_cave)

    elif quary.data == 'run_from_dr':
        await bot.answer_callback_query(quary.id,'Ты пытаешься убежать но они тебя догоняют и'
                                       ' сьедают ты умер',
                            show_alert= True)

    elif quary.data == 'fight_dragons':
        await bot.answer_callback_query(quary.id,
                            text='Ты пытаешься убить драконов и у тебя даже получается убить'
                                 ' одного но тебя все ровно убивают',
                            show_alert= True)

    elif quary.data == 'Hide':
        await quary.message.reply_text('Тебе повезло то что у драконов плохое зрение'
                                       ' Ты все таки сумел спрятатся от них но когда ты'
                                       ' пошол искать выход ты не смог найти не чего кроме '
                                       ' одного страного прохода ну у тебя не остается выбора'
                                       ' и ты идешь туда и видишь еше два прохода',
                                        reply_markup=keyboard.inline_kb_hiding)

    elif quary.data == 'right':
        await quary.message.reply_text('Ты заходишь в комноту но за тобой'
                                       ' закрывается дверь и ты видишь огромную яму'
                                       ' у тебя есть выбор',
                            reply_markup=keyboard.inline_kb_right)

    elif quary.data == 'jump':
        await bot.answer_callback_query(quary.id,
                            text='Ты недопрыгнул и умер',
                            show_alert= True)

    elif quary.data == 'seek':
        await bot.answer_callback_query(quary.id,
                            text='Ты все обыскал но так нечего и не нашол'
                                 ' ты умер',
                            show_alert= True)

    elif quary.data == 'left':
        await quary.message.reply_text('Ты идешь на лево и видишь свет в конце тунеля'
                                       ' но перед этим тунелем спит 3 огромных дракона',
                            reply_markup=keyboard.inline_kb_left)

    elif quary.data == 'Obojti':
        await bot.answer_callback_query(quary.id,
                            text='Ты пытаешься их обойти но они просыпаются'
                                 ' и замечают тебя ты умер',
                            show_alert= True)

    elif quary.data == 'Drop_stone':
        await bot.answer_callback_query(quary.id,
                            text='Ты кидаешь камень и пока они отвлекаются на него'
                                 ' ты пробегаешь к выходу ты выжил',
                            show_alert= True)

    elif quary.data == 'run_out_of_dr':
        await quary.message.reply_text('Пока дракон ранен ты убегаешь'
                                       ' но понимаешь что вход через который'
                                       ' ты вошол завален но ты замечаешь другой проход',
                            reply_markup=keyboard.inline_kb_go_next)

    elif quary.data == 'roskop':
        await bot.answer_callback_query(quary.id,
                                        text='пока ты раскапывал вход ты не заметил как'
                                       ' взади подошол дракон ты умер',
                                        show_alert=True)

    elif quary.data == 'go':
        await bot.answer_callback_query(quary.id,
                            text='Ты пошол в этот проход но вдруг'
                                 ' за тобой захлопнулся вход ты'
                                 ' пытался выбраться но ты умер',
                            show_alert=True)



@bot.on_message()
async def echo(bot, message,):
    text = message.text.lower()
    if text == 'пока':
        await message.reply('Пока')
    elif text == 'привет':
        await message.reply('Привет')
    else:
        await message.reply(f'Ты написал: {message.text}')


bot.run()