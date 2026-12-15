# (category, ru, en, answer_ru, answer_en)
CARDS = [
 # ---- Поговорим / Let's talk ----
 ("talk", "Какой момент этого года ты бы прожил ещё раз?", "Which moment of this year would you live through again?", None, None),
 ("talk", "Чему тебя научил человек, которого ты встретил случайно?", "What did someone you met by chance teach you?", None, None),
 ("talk", "Какой совет ты дал бы себе пять лет назад?", "What advice would you give yourself five years ago?", None, None),
 ("talk", "Что для тебя значит по-настоящему хороший вечер?", "What makes an evening truly good for you?", None, None),
 ("talk", "Какая мелочь в последнее время неожиданно тебя порадовала?", "What little thing has unexpectedly made you happy lately?", None, None),
 ("talk", "Если бы этот год был книгой, как называлась бы его глава?", "If this year were a book, what would its chapter be called?", None, None),
 ("talk", "Куда ты мысленно возвращаешься, когда хочется тишины?", "Where do you go in your mind when you long for quiet?", None, None),
 ("talk", "Какой комплимент ты запомнил надолго — и почему именно его?", "Which compliment have you remembered for a long time — and why that one?", None, None),
 ("talk", "Какую маленькую традицию ты хотел бы завести?", "What small tradition would you like to start?", None, None),
 ("talk", "О чём ты мечтал в детстве и что из этого сбылось?", "What did you dream of as a child, and what of it came true?", None, None),
 ("talk", "Что ты понял о дружбе позже, чем хотелось бы?", "What did you learn about friendship later than you would have liked?", None, None),
 ("talk", "Если бы завтра был свободный день без планов, как бы ты его провёл?", "If tomorrow were a free day with no plans, how would you spend it?", None, None),
 ("talk", "Какое место в мире ты хотел бы однажды показать друзьям?", "Which place in the world would you one day love to show your friends?", None, None),
 ("talk", "За что ты благодарен этому году?", "What are you grateful to this year for?", None, None),
 # ---- Про Сашу / About Sasha ----
 ("sasha", "Расскажи, как вы с Сашей познакомились.", "Tell us how you and Sasha met.", None, None),
 ("sasha", "Какое одно слово лучше всего описывает Сашу?", "Which single word best describes Sasha?", None, None),
 ("sasha", "Пожелай Саше то, что не принято желать вслух.", "Wish Sasha something people don’t usually say out loud.", None, None),
 ("sasha", "Какой момент с Сашей ты вспоминаешь с улыбкой?", "Which moment with Sasha do you remember with a smile?", None, None),
 ("sasha", "Чему тебя научила Саша — даже если она об этом не знает?", "What have you learned from Sasha — even if she doesn’t know it?", None, None),
 ("sasha", "Какой подарок — не вещь, а жест — ты бы сделал Саше?", "What gift — not a thing, but a gesture — would you give Sasha?", None, None),
 ("sasha", "Если бы Саша была временем года, то каким и почему?", "If Sasha were a season, which one would she be, and why?", None, None),
 ("sasha", "Что ты хочешь сказать Саше сегодня, пока горят свечи?", "What would you like to say to Sasha tonight, while the candles are lit?", None, None),
 ("sasha", "Какое качество Саши ты хотел бы перенять?", "Which of Sasha’s qualities would you like to have yourself?", None, None),
 ("sasha", "Придумай тост для Саши ровно из пяти слов.", "Come up with a toast for Sasha in exactly five words.", None, None),
 # ---- Загадка / Riddle ----
 ("riddle", "Меня зажигают, чтобы вечер стал теплее и красивее, а я от этого понемногу таю.", "They light me to make the evening warmer and lovelier, and I slowly melt because of it.", "Свеча", "A candle"),
 ("riddle", "У меня есть ножка, но я не хожу. Меня поднимают, когда говорят красивые слова.", "I have a stem, but I cannot walk. I’m raised whenever beautiful words are spoken.", "Бокал", "A glass"),
 ("riddle", "Меня режут на куски, и все только рады. А ещё на мне часто горят свечи.", "I’m cut into pieces, and everyone is delighted. Candles often burn on top of me, too.", "Торт", "A cake"),
 ("riddle", "Чем сильнее меня топят, тем жарче становится. А наутро после меня все счастливы и расслаблены.", "The more I’m heated, the hotter it gets. The morning after, everyone feels happy and relaxed.", "Баня", "The banya (steam bath)"),
 ("riddle", "Я невидим, но без меня за столом скучно. Меня начинают с вопроса и заканчивают смехом.", "I’m invisible, but without me the table is dull. I begin with a question and end in laughter.", "Разговор", "A conversation"),
 ("riddle", "Я бываю белым, красным и игристым, но никогда не бываю трезвым.", "I can be white, red or sparkling, but I’m never sober.", "Вино", "Wine"),
 # ---- Задание / Dare ----
 ("dare", "Произнеси тост без слова «счастье».", "Give a toast without using the word “happiness”.", None, None),
 ("dare", "Расскажи историю, где одна деталь — выдумка. Пусть гости угадают, какая.", "Tell a story in which one detail is made up. Let the guests guess which one.", None, None),
 ("dare", "Опиши этот вечер тремя словами, не используя слово «красиво».", "Describe this evening in three words without using the word “beautiful”.", None, None),
 ("dare", "Сделай комплимент соседу слева — так, будто пишешь открытку.", "Pay your neighbour on the left a compliment — as if you were writing them a postcard.", None, None),
 ("dare", "Скажи тост на английском — пусть даже совсем короткий.", "Give a toast in English — even a very short one will do.", None, None),
 ("dare", "Изобрази жестами одно блюдо из сегодняшнего меню. Пусть стол угадает.", "Mime one dish from tonight’s menu. Let the table guess which.", None, None),
]
CATS = {
 "talk":   ("Поговорим", "Let’s talk"),
 "sasha":  ("Про Сашу", "About Sasha"),
 "riddle": ("Загадка", "Riddle"),
 "dare":   ("Задание", "Challenge"),
}
