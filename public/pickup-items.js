// Данные для страницы /pickup (чек-лист забора посуды и декора).
// Поля предмета: id (уникальный, латиницей, потом не менять: к нему привязаны отметки),
//   ru: название, en: короткое английское название, photo: путь к фото (или массив фото),
//   note: необязательная пометка (например, «уточнить в магазине»).
window.PICKUP_DATA = {
  // МАРШРУТ: порядок остановок = порядок в этом списке. Чтобы поменять порядок, переставьте строки.
  //   point: "p1": остановка-точка со списком предметов (берётся из points ниже)
  //   остановка без point: просто остановка маршрута; check: необязательная галочка { id, ru, en }
  route: [
    { point: "p1", time: "",
      schedule: ["Погрузка примерно 45 мин", "Выехать заранее, чтобы успеть заехать в дом Андрея и забрать Леру в 13:00"] },
    { point: "p2", time: "",
      schedule: ["Забрать посуду для еды", "Точный список добавим скоро, когда Андрей пришлёт скриншот", "Выехать так, чтобы быть у Леры в 13:00"] },
    { id: "lera", title: "Забрать Леру, организатор", en: "Pick up Lera, organizer", time: "13:00",
      address: "Matahari villa, Jl. Tanah Lot, Pandak Gede, Kediri, Tabanan, Bali 82121",
      map: "https://maps.app.goo.gl/sLAM8nA8kjeHj33k8",
      contact: { phone: "+7 953 484 2433", tel: "+79534842433", wa: "https://wa.me/79534842433" },
      schedule: ["13:00: забрать Леру", "Дальше ехать на виллу в Бедугул"],
      check: { id: "stop-lera", ru: "Лера в машине", en: "Lera is in the car" } },
    { id: "villa", title: "Привезти всё на виллу: Golden Goose Villas, Bedugul", en: "Bring everything to the villa (party venue)", time: "≈14:30",
      address: "Golden Goose Villas, Bedugul, Bali",
      map: "https://maps.app.goo.gl/xaA622LGYhZ1H6Ho9",
      schedule: ["Дорога от Matahari villa: примерно 1 ч 15 мин до 1 ч 30 мин", "Прибытие на виллу примерно в 14:25-14:40", "Разгрузить всё"],
      check: { id: "stop-villa", ru: "Всё выгружено", en: "Everything unloaded" } }
  ],

  // ТАЙМИНГ 19 ДЕКАБРЯ: блок вверху страницы. Время в пути указано примерно.
  timeline: {
    title: "Тайминг 19 декабря",
    en: "Schedule for December 19, drive times are approximate",
    stops: [
      { time: "1", title: "HOME BRASS (медная посуда)", rows: [
        "Первая остановка",
        "Погрузка: примерно 45 мин",
        "Выехать заранее, чтобы успеть заехать в дом Андрея и забрать Леру в 13:00"] },
      { time: "2", title: "Дом Андрея (посуда для еды)", rows: [
        "Вторая остановка, после HOME BRASS",
        "Забрать посуду для еды",
        "Точный список добавим скоро, когда Андрей пришлёт скриншот",
        "Выехать так, чтобы быть у Леры в 13:00"] },
      { time: "13:00", title: "Забрать Леру: Matahari villa, Kediri", rows: [
        "13:00: Лера в машине",
        "Дальше ехать на виллу в Бедугул"] },
      { time: "≈14:30", title: "Golden Goose Villas, Bedugul: привезти всё на виллу", rows: [
        "Дорога от Matahari villa: примерно 1 ч 15 мин до 1 ч 30 мин",
        "Прибытие на виллу: примерно в 14:25-14:40",
        "Разгрузить всё"] }
    ],
    note: "Всё время указано примерно. Главное: забрать Леру в 13:00."
  },

  // ТОЧКИ СО СПИСКАМИ ПРЕДМЕТОВ.
  // Чтобы добавить предметы для Точки 2: допишите объекты в массив items у точки с id "p2" (Bali Rent All).
  points: [
    {
      id: "p1",
      title: "Точка 1: HOME BRASS (медная посуда)",
      address: "Jl. Gn. Tangkuban Perahu No.72, Kerobokan, Kuta Utara, Badung, Bali 80118",
      map: "https://maps.app.goo.gl/FbxNVZBS7LRR5fNL9",
      contact: { hours: "Открыто ежедневно 09:00-18:00 · Open daily 09:00-18:00", phone: "+62 811-3851-214", tel: "+628113851214", local: "0811-3851-214", wa: "https://wa.me/628113851214" },
      items: [
        { id: "p1-01", ru: "Большое оловянное блюдо-поднос", en: "Large pewter charger plate", photo: "/pickup-img/01.jpg" },
        { id: "p1-02", ru: "Небольшая деталь-подсвечник на блюде", en: "Small candle-holder piece on the plate", photo: "/pickup-img/01.jpg",
          note: "Лежит на большом блюде. Уточнить в магазине, входит ли в аренду." },
        { id: "p1-03", ru: "Медная кованая плоская тарелка", en: "Hammered copper shallow plate", photo: "/pickup-img/02.jpg" },
        { id: "p1-04", ru: "Латунный дуршлаг с двумя ручками", en: "Brass colander with two handles", photo: "/pickup-img/03.jpg",
          note: "На фото несколько предметов: уточнить в магазине." },
        { id: "p1-05", ru: "Латунная чаша на трёх ножках", en: "Brass bowl on three legs", photo: "/pickup-img/03.jpg",
          note: "На фото несколько предметов: уточнить в магазине." },
        { id: "p1-06", ru: "Латунный канделябр на 5 свечей", en: "5-arm brass candelabra", photo: "/pickup-img/04.jpg" },
        { id: "p1-07", ru: "Круглая латунная шкатулка с крышкой и ручкой", en: "Round perforated brass box with lid and handle", photo: "/pickup-img/05.jpg" },
        { id: "p1-08", ru: "Подсвечник с красным стеклянным шаром", en: "Candlestick with red glass bead", photo: ["/pickup-img/06.jpg", "/pickup-img/11.jpg"],
          note: "На втором фото: полка с тем же подсвечником. Другие предметы на этой полке, скорее всего, витринные светильники магазина; если не уверены, уточнить." },
        { id: "p1-09", ru: "Фигурный канделябр на 3 свечи, на ножках", en: "Ornate 3-arm candelabra on feet", photo: "/pickup-img/07.jpg" },
        { id: "p1-10", ru: "Высокие тонкие латунные подсвечники", en: "Tall slim brass candle holders", photo: "/pickup-img/08.jpg",
          note: "На фото два одинаковых подсвечника: количество уточнить в магазине." },
        { id: "p1-11", ru: "Круглый золотой поднос с двумя ручками", en: "Round gold tray with two handles", photo: "/pickup-img/09.jpg" },
        { id: "p1-12", ru: "Овальный латунный поднос с узорным краем и ручками", en: "Ornate oval brass tray with handles", photo: "/pickup-img/10.jpg",
          note: "На фото несколько предметов: уточнить в магазине." },
        { id: "p1-13", ru: "Большой круглый золотой поднос под овальным подносом", en: "Large round gold tray underneath", photo: "/pickup-img/10.jpg",
          note: "Неясно, входит ли в аренду. Уточнить в магазине." },
        { id: "p1-14", ru: "Кованые медные кувшины", en: "Hammered copper pitchers", photo: "/pickup-img/12.jpg",
          note: "На фото несколько предметов (слева виден второй кувшин): уточнить в магазине." },
        { id: "p1-15", ru: "Латунный кофейник-далла с крышкой", en: "Brass dallah coffee pot with lid", photo: "/pickup-img/13.jpg",
          note: "На фото несколько предметов: уточнить в магазине." },
        { id: "p1-16", ru: "Латунные бокалы на ножке", en: "Brass goblets", photo: "/pickup-img/13.jpg",
          note: "На фото несколько предметов: уточнить в магазине." },
        { id: "p1-17", ru: "Круглый латунный поднос с перфорацией", en: "Round perforated brass tray", photo: "/pickup-img/13.jpg",
          note: "На фото несколько предметов: уточнить в магазине." },
        { id: "p1-18", ru: "Маленькие латунные мисочки", en: "Small brass bowls", photo: "/pickup-img/13.jpg",
          note: "Слева внизу на фото. Уточнить в магазине, входят ли в аренду." },
        { id: "p1-19", ru: "Кованые латунные миски", en: "Hammered brass bowls", photo: "/pickup-img/15.jpg",
          note: "На фото несколько мисок: уточнить в магазине, какие и сколько." },
        { id: "p1-20", ru: "Латунные кофейники", en: "Brass coffee pots", photo: "/pickup-img/16.jpg",
          note: "На фото несколько предметов: уточнить в магазине." },
        { id: "p1-21", ru: "Медный бокал на ножке", en: "Copper stemmed (martini) glass", photo: "/pickup-img/16.jpg",
          note: "На фото несколько предметов: уточнить в магазине." },
        { id: "p1-22", ru: "Оловянная чаша с ручкой", en: "Pewter bowl with handle", photo: "/pickup-img/17.jpg" },
        { id: "p1-23", ru: "Медный чайник с крышкой", en: "Copper teapot with lid", photo: "/pickup-img/18.jpg",
          note: "На фото несколько предметов: уточнить в магазине." },
        { id: "p1-24", ru: "Медная кружка", en: "Copper mug", photo: "/pickup-img/18.jpg",
          note: "На фото несколько предметов: уточнить в магазине." },
        { id: "p1-25", ru: "Фигурный латунный канделябр на 7 свечей", en: "Ornate 7-arm brass candelabra", photo: "/pickup-img/19.jpg" }
      ]
    },
    {
      id: "p2",
      title: "Точка 2: дом Андрея (посуда для еды)",
      placeholder: "Точный список добавим скоро, когда Андрей пришлёт скриншот.<br><span style=\"font-size:17px\">The exact list will be added soon</span>",
      items: [
        // Добавьте сюда предметы Точки 2, например:
        // { id: "p2-01", ru: "Название", en: "English name", photo: "/pickup-img/xx.jpg" },
      ]
    }
  ]
};
