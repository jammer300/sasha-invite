# Finalized 100-card bilingual deck for the web game cards (/cards).
# Single source of truth: the print builder reads DECK directly.
#
# Each card is a dict:
#   theme:  "sasha" | "cinema" | "art" | "travel" | "tech" | "spicy" | "riddle"
#   type:   "question" | "riddle"
#   ru, en: card text (RU and EN)
#   answer_ru, answer_en: riddle answer (None for questions)
#
# 100 cards = 90 questions + 10 riddles, 7 blocks. Curated from real published decks and lists.
# No yes/no questions, no tasks, no mysticism, no em dashes or en dashes.

THEMES = {
 "sasha":  ("Про Сашу", "About Sasha"),
 "cinema": ("Кино и музыка", "Cinema & Music"),
 "art":    ("Арт, дизайн и архитектура", "Art, Design & Architecture"),
 "travel": ("Путешествия и отели", "Travel & Hotels"),
 "tech":   ("Технологии и AI", "Tech & AI"),
 "spicy":  ("С перчинкой", "Spicy"),
 "riddle": ("Загадки", "Riddles"),
}
TYPES = {
 "question": ("Вопрос", "Question"),
 "riddle":   ("Загадка", "Riddle"),
}

def Q(theme, ru, en): return dict(theme=theme, type="question", ru=ru, en=en, answer_ru=None, answer_en=None)
def R(theme, ru, en, aru, aen): return dict(theme=theme, type="riddle", ru=ru, en=en, answer_ru=aru, answer_en=aen)

DECK = [
 # ===== sasha =====
 Q("sasha", "Как и где вы с Сашей познакомились?", "How did you meet Sasha?"),  # 01
 Q("sasha", "Каким было твоё первое впечатление о Саше?", "What was your first impression of Sasha?"),  # 02
 Q("sasha", "Какое воспоминание о Саше смешит тебя сильнее всего?", "Which memory of Sasha makes you laugh the hardest?"),  # 03
 Q("sasha", "Чему Саша научила тебя, сама того не заметив?", "What has Sasha taught you without meaning to?"),  # 04
 Q("sasha", "Чем Саша удивила тебя, когда вы узнали друг друга ближе?", "What surprised you about Sasha once you got to know her?"),  # 05
 Q("sasha", "Какая маленькая привычка Саши тебе особенно нравится?", "What small habit of Sasha do you love?"),  # 06
 Q("sasha", "Какой талант Саши заслуживает больше внимания?", "Which talent of Sasha deserves more attention?"),  # 07
 Q("sasha", "Какое заблуждение о Саше бывает у людей?", "What is a common misconception people have about Sasha?"),  # 08
 Q("sasha", "Кто из людей больше всех верил в Сашу?", "Who is the person who believed in Sasha the most?"),  # 09
 Q("sasha", "Что ты хочешь пожелать Саше сегодня?", "What would you like to wish Sasha today?"),  # 10
 # ===== cinema =====
 Q("cinema", "Какой лучший фильм в твоей жизни?", "What is the best movie of your life?"),  # 11
 Q("cinema", "Какой режиссёр, по-твоему, никогда не промахивается?", "Which director never misses?"),  # 12
 Q("cinema", "Какой фильм все любят, а ты так и не понял?", "Which film did everyone else love, but you just didn't get?"),  # 13
 Q("cinema", "Какой фильм ты считаешь самым переоценённым?", "What is the most overrated film, in your opinion?"),  # 14
 Q("cinema", "Какой фильм ты хотел бы увидеть заново, как в первый раз?", "Which film do you wish you could experience again for the first time?"),  # 15
 Q("cinema", "Какой фильм ты можешь цитировать наизусть?", "What is a film you can quote by heart?"),  # 16
 Q("cinema", "Какой фильм ты смотрел больше пяти раз?", "Which film have you watched more than five times?"),  # 17
 Q("cinema", "В каком фильме, по-твоему, лучший саундтрек?", "Which film has the best soundtrack?"),  # 18
 Q("cinema", "Какой фильм разочаровал тебя сильнее всего?", "Which movie disappointed you the most?"),  # 19
 Q("cinema", "Какой лучший концерт был в твоей жизни?", "What is the best concert you have ever attended?"),  # 20
 Q("cinema", "Какого артиста ты мечтаешь увидеть вживую?", "Which artist have you always wanted to see live?"),  # 21
 Q("cinema", "Какой альбом ты можешь слушать без пропусков?", "Which album could you listen to without skipping a song?"),  # 22
 Q("cinema", "Какое десятилетие, по-твоему, дало лучшую музыку?", "Which decade had the best music?"),  # 23
 Q("cinema", "Какого артиста или группу ты считаешь недооценёнными?", "Which artist do you think is vastly underrated?"),  # 24
 Q("cinema", "Какая популярная песня тебе не нравится?", "Which popular song do you dislike?"),  # 25
 Q("cinema", "Какая песня сильнее всего возвращает тебя в прошлое?", "Which song brings back the strongest memories for you?"),  # 26
 Q("cinema", "Какая твоя любимая песня для караоке?", "What is your go-to karaoke song?"),  # 27
 Q("cinema", "Какой твой любимый фильм или сериал, который ты всегда пересматриваешь?", "What is your ultimate comfort movie or show that you always return to?"),  # 28
 # ===== art =====
 Q("art", "Какой художник тебе нравится больше всего?", "Who is your favorite painter?"),  # 29
 Q("art", "Какого современного архитектора ты особенно ценишь?", "Which modern architect do you particularly admire?"),  # 30
 Q("art", "Какое здание в мире тебе нравится больше всего?", "What is your favorite building?"),  # 31
 Q("art", "Какая твоя любимая работа искусства и почему?", "What is your favorite work of art, and why?"),  # 32
 Q("art", "Каких художников ты лично считаешь переоценёнными?", "Which artists do you think are overrated?"),  # 33
 Q("art", "Какие художники, по-твоему, заслуживают большего признания?", "Which artists deserve far more recognition?"),  # 34
 Q("art", "Какую работу искусства ты купил бы, будь у тебя миллионы?", "If you had millions, what artwork would you love to buy?"),  # 35
 Q("art", "Частью какого бренда или компании, прошлых или нынешних, ты хотел бы быть?", "If you could be part of any brand or company, past or present, which one?"),  # 36
 Q("art", "Какой музей или галерея запомнились тебе сильнее всего?", "Which museum or gallery visit do you remember most?"),  # 37
 Q("art", "Какое современное искусство ты любишь, а какое кажется тебе пустым?", "Which modern art do you love, and which seems empty to you?"),  # 38
 Q("art", "Какое самое красивое здание в твоём городе?", "What is the most beautiful building in your city?"),  # 39
 Q("art", "Какое самое уродливое здание ты видел?", "What is the ugliest building you have ever seen?"),  # 40
 Q("art", "Какой стиль зданий тебе нравится больше всего?", "What style of buildings do you like most?"),  # 41
 Q("art", "Как выглядит дом твоей мечты изнутри?", "What does your dream house look like?"),  # 42
 Q("art", "В каком знаменитом здании мира ты хотел бы пожить?", "If you could live in any famous building in the world, which one?"),  # 43
 Q("art", "Что делает интерьер ресторана по-настоящему хорошим?", "What makes a good interior for a restaurant?"),  # 44
 Q("art", "Какой самый интересный вход в здание ты видел?", "What is the most interesting building entrance you have ever seen?"),  # 45
 Q("art", "Какое здание из твоих путешествий запомнилось тебе больше всего?", "Which famous building from your travels impressed you most?"),  # 46
 Q("art", "Если оформить свою комнату как угодно, как бы она выглядела?", "If you could decorate your room any way you wanted, what would it look like?"),  # 47
 Q("art", "Какой материал в зданиях тебе нравится больше: дерево, камень или кирпич?", "Which building material do you prefer: wood, stone or brick?"),  # 48
 # ===== travel =====
 Q("travel", "Какой самый классный отель, в котором ты останавливался?", "What is the nicest hotel you have stayed at?"),  # 49
 Q("travel", "Какое самое запоминающееся место, где ты жил в поездке?", "What is the most memorable place you have ever stayed on a trip?"),  # 50
 Q("travel", "Какой самый необычный отель или Airbnb тебе попадался?", "What is the quirkiest hotel or Airbnb you have stayed at?"),  # 51
 Q("travel", "Где ты видел вид из окна, который никогда не забудешь?", "Where did you stay with a view you will never forget?"),  # 52
 Q("travel", "Какой лучший завтрак в отеле ты пробовал?", "What is the best breakfast you have ever had at a hotel?"),  # 53
 Q("travel", "Какое жильё в поездке выглядело совсем не как на фото?", "Which place you stayed in looked nothing like the pictures?"),  # 54
 Q("travel", "Что ты всегда ищешь, когда выбираешь жильё в поездке?", "What is one thing you always look for when booking a place to stay?"),  # 55
 Q("travel", "Какую самую странную вещь ты видел в номере отеля?", "What is the strangest thing you have ever seen in a hotel room?"),  # 56
 Q("travel", "Что делает отель похожим на дом, а не просто на место для сна?", "What makes a hotel feel like home instead of just a place to sleep?"),  # 57
 Q("travel", "О какой поездке ты до сих пор иногда мечтаешь?", "What is a vacation you still daydream about sometimes?"),  # 58
 Q("travel", "Какое самое красивое место ты видел вживую?", "What is the most beautiful place you have ever seen in real life?"),  # 59
 Q("travel", "Какое место ты не ожидал полюбить, но полюбил?", "Which place did you not expect to love, but did?"),  # 60
 Q("travel", "Какое место оказалось совсем не таким, как ты представлял?", "Which place turned out very different from what you imagined?"),  # 61
 Q("travel", "Куда ты мечтаешь попасть, но ещё не добрался?", "What is your ultimate dream destination you have not reached yet?"),  # 62
 Q("travel", "Ради какой еды ты полетел бы через весь мир?", "Which food destination would you fly across the world for?"),  # 63
 Q("travel", "Какая самая смешная история случилась с тобой в аэропорту или в самолёте?", "What is your funniest airport or flight story?"),  # 64
 Q("travel", "Какой самый необычный транспорт ты использовал в поездке?", "What is the wildest mode of transportation you have used on vacation?"),  # 65
 Q("travel", "Какая лучшая поездка была в твоей жизни и почему?", "What is the best trip you have ever taken, and why?"),  # 66
 Q("travel", "Какое место на Бали ты советуешь друзьям?", "Which place in Bali do you recommend to friends?"),  # 67
 Q("travel", "В какую эпоху ты вернулся бы, если бы мог выбрать одну?", "If you could go back to one era, which one would you pick?"),  # 68
 # ===== tech =====
 Q("tech", "Что самое удивительное ты недавно видел в том, что делает AI?", "What is the most surprising thing you have seen AI do recently?"),  # 69
 Q("tech", "Какую повседневную задачу ты хотел бы полностью отдать AI?", "Which everyday task do you wish AI could fully automate for you?"),  # 70
 Q("tech", "О какой теме сейчас молчат, а историки потом будут её изучать?", "What topic is nobody talking about now that historians will study later?"),  # 71
 Q("tech", "Какой твой любимый фантастический фильм или книга про AI?", "What is your favorite sci-fi movie or book about AI?"),  # 72
 Q("tech", "Какую черту человека AI никогда не сможет повторить?", "Which part of being human will AI never be able to replicate?"),  # 73
 Q("tech", "Какую самую спорную идею ты считаешь верной?", "What is the most controversial idea you believe is true?"),  # 74
 Q("tech", "Какую самую бесполезную технику ты когда-либо покупал?", "What is the worst technology you have ever bought?"),  # 75
 Q("tech", "Какое твоё любимое устройство из тех, что у тебя есть?", "What is your favorite piece of technology that you own?"),  # 76
 Q("tech", "Какое приложение ты удалил, потому что оно тебе не понравилось?", "Which app did you delete because you did not like it?"),  # 77
 Q("tech", "Какой самый ценный урок ты вынес за последний год?", "What is the most valuable lesson you learned in the last year?"),  # 78
 # ===== spicy =====
 Q("spicy", "Какой у тебя любимый способ флиртовать?", "What is your favorite way to flirt?"),  # 79
 Q("spicy", "Какой самый романтичный поступок кто-то сделал ради тебя?", "What is the most romantic thing someone has ever done for you?"),  # 80
 Q("spicy", "Какой флиртующий комплимент ты до сих пор помнишь?", "Which flirty compliment have you never forgotten?"),  # 81
 Q("spicy", "Какая самая смешная история случилась с тобой на свидании?", "What is the funniest thing that has happened to you on a date?"),  # 82
 Q("spicy", "В каком самом неожиданном месте ты кого-то целовал?", "What is the most adventurous place you have ever kissed someone?"),  # 83
 Q("spicy", "Как выглядит твоё идеальное свидание в деталях?", "What is your idea of a perfect date?"),  # 84
 Q("spicy", "Какую самую дурацкую фразу для знакомства ты слышал?", "What is the cheesiest pickup line you have ever heard?"),  # 85
 Q("spicy", "Какая у тебя самая эгоистичная мечта?", "What is your selfish dream?"),  # 86
 Q("spicy", "Что лучше всего сохраняет искру в отношениях?", "What is your favorite way to keep the spark alive in a relationship?"),  # 87
 Q("spicy", "Что бы ты сделал, если бы совсем ничего не боялся?", "What would you do if you were not afraid at all?"),  # 88
 Q("spicy", "Если бы города были людьми, какой был бы твоим любовником?", "If cities were people, which one would be your lover?"),  # 89
 Q("spicy", "Какая песня у тебя главная в плейлисте для поцелуев?", "What is the top song on your makeout playlist?"),  # 90
 # ===== riddle =====
 R("riddle", "Я высокий в молодости и низкий в старости. Кто я?", "I am tall when I am young and short when I am old. What am I?", "Свеча", "A candle"),  # 91
 R("riddle", "У меня много клавиш, но я не открою ни одного замка. Кто я?", "I have many keys but cannot open a single lock. What am I?", "Пианино", "A piano"),  # 92
 R("riddle", "Города без домов, леса без деревьев, вода без рыб. Кто я?", "I have cities but no houses, forests but no trees, and water but no fish. What am I?", "Карта", "A map"),  # 93
 R("riddle", "Я такой хрупкий, что если назвать меня по имени, я сломаюсь. Кто я?", "I am so fragile that saying my name breaks me. What am I?", "Тишина", "Silence"),  # 94
 R("riddle", "Чем больше мной делятся, тем меньше меня становится. Кто я?", "The more I am shared, the less I become. What am I?", "Секрет", "A secret"),  # 95
 R("riddle", "Я объезжаю весь мир, оставаясь на одном месте. Кто я?", "I can travel around the world while staying in the same spot. What am I?", "Марка", "A stamp"),  # 96
 R("riddle", "Во мне много слов, но я никогда не говорю. Кто я?", "I have words but never speak. What am I?", "Книга", "A book"),  # 97
 R("riddle", "У меня есть стрелки, но я не умею хлопать. Кто я?", "I have hands but cannot clap. What am I?", "Часы", "A clock"),  # 98
 R("riddle", "Что можно нарушить, даже не прикасаясь?", "What can you break without touching it?", "Обещание", "A promise"),  # 99
 R("riddle", "Я говорю без рта и слышу без ушей. Кто я?", "I speak without a mouth and hear without ears. What am I?", "Эхо", "An echo"),  # 100
]

assert len(DECK) == 100
