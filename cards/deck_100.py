# Finalized 100-card bilingual deck for the web game cards (/cards).
# Single source of truth: the print builder can read DECK directly.
#
# Each card is a dict:
#   theme:  "sasha" | "culture" | "tech" | "mystic" | "spicy"
#   type:   "question" | "riddle" | "task"
#   ru, en: card text (RU and EN)
#   answer_ru, answer_en: riddle answer (None for questions and tasks)
#
# Rules: exactly 100 cards, no yes/no questions, no em dashes or en dashes.

THEMES = {
 "sasha":   ("Про Сашу", "About Sasha"),
 "culture": ("Культура и путешествия", "Culture & Travel"),
 "tech":    ("Технологии и AI", "Tech & AI"),
 "mystic":  ("Мистика", "Mysticism"),
 "spicy":   ("С перчинкой", "Spicy"),
}
TYPES = {
 "question": ("Вопрос", "Question"),
 "riddle":   ("Загадка", "Riddle"),
 "task":     ("Задание", "Task"),
}

def Q(theme, ru, en): return dict(theme=theme, type="question", ru=ru, en=en, answer_ru=None, answer_en=None)
def T(theme, ru, en): return dict(theme=theme, type="task", ru=ru, en=en, answer_ru=None, answer_en=None)
def R(theme, ru, en, aru, aen): return dict(theme=theme, type="riddle", ru=ru, en=en, answer_ru=aru, answer_en=aen)

DECK = [
 # ======================= ПРО САШУ / ABOUT SASHA (16) =======================
 Q("sasha", "Расскажи, как вы с Сашей познакомились.", "Tell us how you and Sasha met."),
 Q("sasha", "Какое одно слово лучше всего описывает Сашу?", "Which single word best describes Sasha?"),
 Q("sasha", "Какой момент с Сашей ты вспоминаешь с улыбкой?", "Which moment with Sasha do you remember with a smile?"),
 Q("sasha", "Чему тебя научила Саша, даже если она об этом не знает?", "What have you learned from Sasha, even if she doesn’t know it?"),
 Q("sasha", "Какой подарок, не вещь, а жест, ты бы сделал Саше?", "What gift, not a thing but a gesture, would you give Sasha?"),
 Q("sasha", "Если бы Саша была временем года, то каким и почему?", "If Sasha were a season, which one would she be, and why?"),
 Q("sasha", "Что ты хочешь сказать Саше сегодня, пока горят свечи?", "What would you like to say to Sasha tonight, while the candles are lit?"),
 Q("sasha", "Какое качество Саши ты хотел бы перенять?", "Which of Sasha’s qualities would you like to have yourself?"),
 Q("sasha", "Какая история про Сашу лучше всего показывает, какая она на самом деле?", "Which story about Sasha best shows what she is really like?"),
 Q("sasha", "Если бы про Сашу снимали фильм, какой жанр это был бы и кто сыграл бы её?", "If a film were made about Sasha, what genre would it be, and who would play her?"),
 Q("sasha", "Какое приключение ты бы с радостью устроил для Саши в следующем году?", "Which adventure would you love to plan for Sasha next year?"),
 Q("sasha", "Чему Саша радуется так искренне, что рядом невозможно не улыбнуться?", "What makes Sasha so genuinely happy that everyone around her smiles too?"),
 T("sasha", "Пожелай Саше то, что не принято желать вслух.", "Wish Sasha something people don’t usually say out loud."),
 T("sasha", "Придумай тост для Саши ровно из пяти слов.", "Come up with a toast for Sasha in exactly five words."),
 T("sasha", "Изобрази Сашу одним жестом или позой. Пусть стол угадает, что ты показал.", "Show Sasha with one gesture or pose. Let the table guess what you meant."),
 T("sasha", "Назови три вещи, которые Саша взяла бы с собой на необитаемый остров, и объясни почему.", "Name three things Sasha would take to a desert island, and explain why."),

 # ======================= КУЛЬТУРА И ПУТЕШЕСТВИЯ / CULTURE & TRAVEL (30) =======================
 Q("culture", "Какой момент этого года ты бы прожил ещё раз?", "Which moment of this year would you live through again?"),
 Q("culture", "Если бы этот год был книгой, как называлась бы его глава?", "If this year were a book, what would its chapter be called?"),
 Q("culture", "Какое место в мире ты хотел бы однажды показать друзьям?", "Which place in the world would you one day love to show your friends?"),
 Q("culture", "Куда ты мысленно возвращаешься, когда хочется тишины?", "Where do you go in your mind when you long for quiet?"),
 Q("culture", "Какой фильм ты готов пересматривать бесконечно, и что тебя в нём держит?", "Which film could you rewatch forever, and what keeps you coming back?"),
 Q("culture", "Какая песня мгновенно переносит тебя в определённый момент жизни?", "Which song instantly takes you back to a particular moment in your life?"),
 Q("culture", "Какое здание или город поразили тебя так, что ты остановился и просто смотрел?", "Which building or city amazed you so much that you stopped and just stared?"),
 Q("culture", "Какое путешествие пошло совсем не по плану, но стало любимой историей?", "Which trip went completely off plan but became your favourite story?"),
 Q("culture", "Какое произведение искусства ты бы повесил у себя дома, если бы мог выбрать любое?", "Which work of art would you hang in your home if you could choose any?"),
 Q("culture", "Какой герой фильма или книги похож на тебя больше, чем хотелось бы признать?", "Which film or book character is more like you than you would like to admit?"),
 Q("culture", "Чему тебя научила жизнь на Бали или в другой стране, чего не научил бы дом?", "What has living in Bali or another country taught you that home never would?"),
 Q("culture", "Какой концерт или спектакль ты до сих пор вспоминаешь с мурашками?", "Which concert or performance do you still remember with goosebumps?"),
 Q("culture", "Какая деталь интерьера или предмет дизайна вызывает у тебя настоящее восхищение?", "Which interior detail or design object fills you with real admiration?"),
 Q("culture", "Какую еду из путешествия ты до сих пор ищешь и не можешь найти дома?", "Which dish from your travels do you still look for and never find at home?"),
 Q("culture", "Если бы ты мог поужинать с любым художником, режиссёром или музыкантом, кого бы ты выбрал?", "If you could have dinner with any artist, director or musician, who would you choose?"),
 Q("culture", "Какой музей, галерея или храм оставил у тебя самое сильное впечатление?", "Which museum, gallery or temple left the strongest impression on you?"),
 Q("culture", "Какой запах или звук для тебя означает «я в путешествии»?", "Which smell or sound means “I’m travelling” to you?"),
 Q("culture", "Какую маленькую традицию ты привёз из поездки и сохранил дома?", "Which small tradition did you bring home from a trip and keep?"),
 Q("culture", "Если бы завтра был свободный день без планов, как бы ты его провёл?", "If tomorrow were a free day with no plans, how would you spend it?"),
 Q("culture", "Какая книга, фильм или картина изменили твой взгляд на что-то важное?", "Which book, film or painting changed the way you see something important?"),
 Q("culture", "Какое место на Бали ты советуешь всем, кто приезжает впервые?", "Which place in Bali do you recommend to everyone who comes for the first time?"),
 T("culture", "Опиши этот вечер как фильм: назови жанр, режиссёра и главную песню саундтрека.", "Describe tonight as a film: name the genre, the director and the main soundtrack song."),
 T("culture", "Изобрази жестами одно блюдо из сегодняшнего меню. Пусть стол угадает.", "Mime one dish from tonight’s menu. Let the table guess which."),
 T("culture", "Придумай название для картины, которая называлась бы «Этот вечер».", "Come up with a title for a painting called “Tonight”."),
 T("culture", "Спой или напой три секунды песни, которая подходит к этому вечеру. Пусть стол угадает.", "Sing or hum three seconds of a song that suits tonight. Let the table guess it."),
 T("culture", "Расскажи историю из путешествия, где одна деталь выдумана. Пусть гости угадают, какая.", "Tell a travel story in which one detail is made up. Let the guests guess which one."),
 R("culture", "Меня зажигают, чтобы вечер стал теплее и красивее, а я от этого понемногу таю.", "They light me to make the evening warmer and lovelier, and I slowly melt because of it.", "Свеча", "A candle"),
 R("culture", "У меня есть ножка, но я не хожу. Меня поднимают, когда говорят красивые слова.", "I have a stem, but I cannot walk. I’m raised whenever beautiful words are spoken.", "Бокал", "A glass"),
 R("culture", "Меня режут на куски, и все только рады. А ещё на мне часто горят свечи.", "I’m cut into pieces, and everyone is delighted. Candles often burn on top of me, too.", "Торт", "A cake"),
 R("culture", "Я бываю белым, красным и игристым, но никогда не бываю трезвым.", "I can be white, red or sparkling, but I’m never sober.", "Вино", "Wine"),

 # ======================= ТЕХНОЛОГИИ И AI / TECH & AI (18) =======================
 Q("tech", "Что из того, что ты делаешь каждый день в телефоне, ты бы с радостью перестал делать?", "What do you do on your phone every day that you would happily stop doing?"),
 Q("tech", "Какую задачу ты с радостью отдал бы искусственному интеллекту, а какую оставил бы себе?", "Which task would you gladly hand to AI, and which would you keep for yourself?"),
 Q("tech", "Какой самый смешной или странный ответ ты получал от нейросети?", "What is the funniest or strangest answer you have ever got from an AI?"),
 Q("tech", "Какую профессию будущего ты бы выбрал для себя, если бы начинал всё сначала?", "Which job of the future would you choose if you were starting all over again?"),
 Q("tech", "Если бы у тебя был робот-помощник на один день, что бы ты поручил ему первым делом?", "If you had a robot helper for one day, what would you ask it to do first?"),
 Q("tech", "Какое изобретение последних лет изменило твою жизнь сильнее всего?", "Which invention of recent years has changed your life the most?"),
 Q("tech", "Как, по-твоему, будет выглядеть обычный ужин с друзьями через двадцать лет?", "What do you think an ordinary dinner with friends will look like in twenty years?"),
 Q("tech", "Какое изобретение будущего ты ждёшь больше всего, а какого немного боишься?", "Which invention of the future are you most looking forward to, and which one scares you a little?"),
 Q("tech", "Какую вещь из прошлого, например плёночный фотоаппарат или письма, ты бы вернул в свою жизнь?", "Which thing from the past, like a film camera or handwritten letters, would you bring back into your life?"),
 Q("tech", "Если бы нейросеть нарисовала твой портрет по твоим сообщениям, каким бы он получился?", "If an AI painted your portrait based on your messages, what would it look like?"),
 Q("tech", "Что ты знаешь о себе такого, чего нет ни в одном твоём профиле?", "What do you know about yourself that is not in any of your profiles?"),
 Q("tech", "Какой гаджет ты купил на эмоциях, а потом почти им не пользовался?", "Which gadget did you buy on impulse and then hardly ever use?"),
 T("tech", "Расскажи тост так, будто ты робот, который впервые попал на день рождения.", "Give a toast as if you were a robot attending a birthday party for the first time."),
 T("tech", "Опиши соседа слева тремя словами, как будто ты нейросеть, которая составляет его профиль.", "Describe your neighbour on the left in three words, as if you were an AI writing their profile."),
 T("tech", "Придумай название для приложения, которое помогало бы устраивать идеальные вечеринки.", "Invent a name for an app that helps people throw perfect parties."),
 R("tech", "Я знаю ответы почти на всё, но сам никогда не пробовал ни торта, ни вина.", "I know the answer to almost everything, yet I have never tasted cake or wine.", "Искусственный интеллект", "Artificial intelligence"),
 R("tech", "Я храню тысячу фотографий, бужу тебя по утрам и всегда знаю, где ты находишься.", "I keep a thousand photos, wake you up in the morning and always know where you are.", "Смартфон", "A smartphone"),
 R("tech", "Чем больше ты меня листаешь, тем быстрее проходит вечер. Я живу в ленте и люблю лайки.", "The more you scroll me, the faster the evening flies. I live in the feed and love likes.", "Социальная сеть", "A social network"),

 # ======================= МИСТИКА / MYSTICISM (18) =======================
 Q("mystic", "Какое совпадение в твоей жизни до сих пор трудно назвать случайностью?", "Which coincidence in your life is still hard to call chance?"),
 Q("mystic", "Какой сон ты помнишь до сих пор, будто он что-то предсказал?", "Which dream do you still remember, as if it had foretold something?"),
 Q("mystic", "Расскажи о случае, когда ты подумал о человеке, и он почти сразу написал или позвонил.", "Tell us about a time you thought of someone and they texted or called almost right away."),
 Q("mystic", "Какой знак ты однажды не заметил, а вспомнил только потом?", "Which sign did you once miss and only remember later?"),
 Q("mystic", "В какой момент интуиция подсказала тебе верное решение вопреки логике?", "When did your intuition lead you to the right decision against all logic?"),
 Q("mystic", "Какое место показалось тебе особенным, будто оно хранит свою тайну?", "Which place felt special to you, as if it were keeping a secret of its own?"),
 Q("mystic", "Какой ритуал, даже самый маленький, помогает тебе начать важное дело?", "Which ritual, even the smallest one, helps you begin something important?"),
 Q("mystic", "Какую примету ты соблюдаешь, даже если сам над ней смеёшься?", "Which superstition do you follow, even if you laugh at it yourself?"),
 Q("mystic", "Какое необъяснимое событие ты до сих пор не можешь забыть?", "Which unexplained event can you still not forget?"),
 Q("mystic", "Расскажи о желании, которое сбылось самым неожиданным образом.", "Tell us about a wish that came true in the most unexpected way."),
 Q("mystic", "Какая странная или волшебная история случилась с тобой на Бали?", "Which strange or magical story happened to you in Bali?"),
 Q("mystic", "Какой предмет хранит для тебя больше смысла, чем можно объяснить?", "Which object holds more meaning for you than you can explain?"),
 T("mystic", "Предскажи соседу справа что-нибудь хорошее на следующий год.", "Predict something good for your neighbour on the right for the next year."),
 T("mystic", "Прочитай по ладони соседа слева его «судьбу» на ближайший месяц.", "Read your neighbour’s palm and tell their “fortune” for the next month."),
 T("mystic", "Задумай желание, а стол пусть попробует угадать его по трём твоим подсказкам.", "Make a wish, and let the table try to guess it from three clues you give."),
 R("mystic", "Меня видят все, но помнят немногие. Я прихожу ночью и ухожу с рассветом.", "Everyone sees me, but few remember me. I come at night and leave at dawn.", "Сон", "A dream"),
 R("mystic", "Я живу на небе, исполняю желания и исчезаю за секунду.", "I live in the sky, grant wishes and disappear in a second.", "Падающая звезда", "A shooting star"),
 R("mystic", "Меня часто принимают за случайность, но потом говорят: «Это был знак».", "People often mistake me for chance, but later they say: “It was a sign.”", "Совпадение", "A coincidence"),

 # ======================= С ПЕРЧИНКОЙ / SPICY (18) =======================
 Q("spicy", "Какой комплимент ты запомнил надолго, и почему именно его?", "Which compliment have you remembered for a long time, and why that one?"),
 Q("spicy", "Какая мелочь в человеке может мгновенно тебя очаровать?", "Which little thing about a person can charm you in an instant?"),
 Q("spicy", "Расскажи историю своего самого необычного первого свидания.", "Tell the story of your most unusual first date."),
 Q("spicy", "Какая песня для тебя звучит как флирт или признание?", "Which song sounds like flirting or a confession to you?"),
 Q("spicy", "Какая сцена из фильма для тебя самая романтичная или самая дерзкая?", "Which film scene is the most romantic or the most daring one for you?"),
 Q("spicy", "По каким признакам ты понимаешь, что между двумя людьми пробежала искра?", "What tells you that a spark has flown between two people?"),
 Q("spicy", "Какой самый смелый поступок ты совершал ради человека, который тебе нравился?", "What is the boldest thing you have done for someone you liked?"),
 Q("spicy", "Какое место кажется тебе самым романтичным для ужина вдвоём?", "Which place feels like the most romantic spot for dinner for two?"),
 Q("spicy", "Какая привычка в отношениях кажется тебе особенно милой, а какая смешной?", "Which habit in a relationship do you find especially sweet, and which one funny?"),
 Q("spicy", "Какой совет о любви и отношениях ты дал бы себе в двадцать лет?", "What advice about love and relationships would you give your twenty-year-old self?"),
 Q("spicy", "Как выглядит идеальное свидание, которое ты бы устроил для любимого человека?", "What does the perfect date look like that you would plan for the person you love?"),
 Q("spicy", "Какой жест внимания говорит тебе о чувствах больше, чем слова?", "Which caring gesture tells you more about someone’s feelings than words?"),
 T("spicy", "Сделай комплимент соседу слева так, будто пишешь открытку.", "Pay your neighbour on the left a compliment, as if you were writing them a postcard."),
 T("spicy", "Посмотри соседу справа в глаза и скажи тост, не отводя взгляда.", "Look your neighbour on the right in the eye and give a toast without looking away."),
 T("spicy", "Прошепчи соседу слева самый изысканный комплимент, а стол пусть угадает, что ты сказал.", "Whisper the most elegant compliment to your neighbour on the left, and let the table guess what you said."),
 R("spicy", "Я появляюсь между двумя людьми внезапно, меня видно по взглядам, но трудно объяснить словами.", "I appear between two people suddenly. You can see me in their eyes, but I am hard to explain in words.", "Искра", "A spark"),
 R("spicy", "Меня дарят, держат в руках и передают шёпотом. Я могу быть сладким, долгим или украденным.", "I am given, held and passed on in a whisper. I can be sweet, long or stolen.", "Поцелуй", "A kiss"),
 R("spicy", "Меня пишут при свечах, прячут под подушку и хранят годами. Внутри меня живут чувства.", "I am written by candlelight, hidden under a pillow and kept for years. Feelings live inside me.", "Любовное письмо", "A love letter"),
]

# tuple view for builders that expect (theme, type, ru, en, answer_ru, answer_en)
CARDS = [(c["theme"], c["type"], c["ru"], c["en"], c["answer_ru"], c["answer_en"]) for c in DECK]

if __name__ == "__main__":
    from collections import Counter
    print(len(DECK), Counter(c["type"] for c in DECK), Counter(c["theme"] for c in DECK))
    print(Counter((c["theme"], c["type"]) for c in DECK))
