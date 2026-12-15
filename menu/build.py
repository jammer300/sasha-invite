import re, sys
src = open('menu.src.html', encoding='utf8').read()

def section(title, items):
    lis = '\n'.join(f'              <li>{i}</li>' for i in items)
    return f'          <div class="sec">\n            <h2>{title}</h2>\n            <ul>\n{lis}\n            </ul>\n          </div>\n'

RU = dict(
  lang='ru',
  kicker='Меню вечера · 19 декабря 2026',
  sub_ru='<div class="nameru">Сашин день рождения</div>',
  place='суббота · Golden Goose Villas, Бедугул, Бали',
  left=[('Закуски', ['Гаспачо по-андалузски с оливкой каламата','Кростини с хумусом из белой фасоли и анчоусной сальсой','Огуречные лодочки с риетом из белой рыбы','Свекольный хумус','Бабагануш, копчённый по методу дхунгар','Артишоки','Свечи из сливочного масла с нори','Ремесленный хлеб на закваске']),
        ('Рыба и морепродукты', ['Гравлакс из сёмги в свёкле','Тунец татаки','Тигровые креветки на гриле'])],
  right=[('Мясо', ['Ростбиф из австралийского рибая','Баранина су-вид с мятным соусом','Шаркутери: ассорти мясных деликатесов и сыров']),
         ('Гарниры', ['Морковное пюре с жжёным маслом','Пюре из брокколи','Спаржа су-вид с лимонным маслом и пармезаном','Салат с киноа и кейлом']),
         ('На улице', ['Уличный ларёк с хот-догами'])],
  wish='Ешьте медленно, пейте красиво, любите громко —<br>сегодня можно всё.',
  sign='С любовью, Саша', wishcls='',
)
EN = dict(
  lang='en',
  kicker='Dinner Menu · 19 December 2026',
  sub_ru='',
  place='Saturday · Golden Goose Villas, Bedugul, Bali',
  left=[('Starters', ['Andalusian gazpacho with Kalamata olive','Crostini with white bean hummus and anchovy salsa','Cucumber boats with white fish rillettes','Beetroot hummus','Baba ganoush smoked the dhungar way','Artichokes','Nori butter candles','Artisan sourdough bread']),
        ('Fish &amp; Seafood', ['Beet-cured salmon gravlax','Tuna tataki','Grilled tiger prawns'])],
  right=[('Meat', ['Australian ribeye roast beef','Sous-vide lamb with mint sauce','Charcuterie: cured meats &amp; cheese selection']),
         ('Sides', ['Carrot purée with brown butter','Broccoli purée','Sous-vide asparagus with lemon butter &amp; parmesan','Quinoa &amp; kale salad']),
         ('Outside', ['Street hot dog stand'])],
  wish='Eat slowly, drink beautifully, love loudly —<br>tonight anything goes.',
  sign='With love, Sasha', wishcls=' en',
)

def build(v, fp):
    s = src.replace('{{FP}}', fp)
    s = s.replace('<html lang="ru">', f'<html lang="{v["lang"]}">')
    # header
    a = s.index('      <div class="kicker">'); b = s.index('      <div class="sub">')
    head = (f'      <div class="kicker">{v["kicker"]}</div>\n'
            f'      <div class="title">Sasha Shemet’s Birthday</div>\n'
            + (f'      {v["sub_ru"]}\n' if v['sub_ru'] else ''))
    s = s[:a] + head + s[b:]
    s = re.sub(r'<div class="place">.*?</div>', f'<div class="place">{v["place"]}</div>', s, count=1)
    # menu
    a = s.index('      <div class="menu">'); b = s.index('<div class="art">')
    menu = '      <div class="menu">\n        <div class="col">\n' + ''.join(section(t,i) for t,i in v['left']) + '        </div>\n        <div class="col">\n' + ''.join(section(t,i) for t,i in v['right']) + '        </div>\n      </div>\n\n      '
    s = s[:a] + menu + s[b:]
    a = s.index('<div class="wish">'); b = s.index('</div>', s.index('<small>', a)) + 6
    s = s[:a] + f'<div class="wish{v["wishcls"]}">{v["wish"]}\n        <small>{v["sign"]}</small>\n      </div>' + s[b:]
    return s

if __name__ == '__main__':
    mode = sys.argv[1]  # local | web
    fp = 'webfonts/' if mode == 'local' else '/menu-assets/'
    for name, v in (('ru', RU), ('en', EN)):
        out = build(v, fp)
        path = f'card-{name}.local.html' if mode == 'local' else f'card-{name}.web.html'
        open(path, 'w', encoding='utf8').write(out)
        print(path)
