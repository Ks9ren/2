# Автоматически собрано из последней зипки сайта «Щегол».
# Структура меню строго такая:
# 11 кофе, 13 десертов, 3 еды, 6 сезонных, 5 холодных, 5 не кофе.

CATEGORIES = {
    "coffee": "☕ Кофе",
    "dessert": "🍰 Десерты",
    "food": "🥪 Еда",
    "seasonal": "🔥 Сезонное",
    "cold": "🧊 Холодные",
    "noncoffee": "🍵 Не кофе"
}

EXPECTED_COUNTS = {
    "coffee": 11,
    "dessert": 13,
    "food": 3,
    "seasonal": 6,
    "cold": 5,
    "noncoffee": 5
}

MENU_ITEMS = [
    {
        "category": "coffee",
        "label": "Кофе",
        "kind": "coffee",
        "title": "Эспрессо",
        "price": "200",
        "image": "assets/yandex/krasno-menu/krasno-menu-60c367c931.jpg",
        "desc": "Классический эспрессо на зерне кофейни.",
        "id": "coffee_1",
        "volume": "30 мл",
        "volumes": [
            {
                "label": "30 мл",
                "price": 200
            }
        ],
        "milk_options": [
            "обычное",
            "безлактозное",
            "кокосовое",
            "миндальное",
            "овсяное"
        ],
        "sugar_options": [
            "без сахара",
            "обычно",
            "послаще"
        ]
    },
    {
        "category": "coffee",
        "label": "Кофе",
        "kind": "coffee",
        "title": "Американо",
        "price": "230",
        "image": "assets/yandex/krasno-menu/krasno-menu-5630372326.jpg",
        "desc": "Эспрессо и горячая вода, чистый кофейный вкус без молока.",
        "id": "coffee_2",
        "volume": "200 мл",
        "volumes": [
            {
                "label": "200 мл",
                "price": 230
            }
        ],
        "milk_options": [
            "обычное",
            "безлактозное",
            "кокосовое",
            "миндальное",
            "овсяное"
        ],
        "sugar_options": [
            "без сахара",
            "обычно",
            "послаще"
        ]
    },
    {
        "category": "coffee",
        "label": "Кофе",
        "kind": "coffee",
        "title": "Фильтр 0.2",
        "price": "230",
        "image": "assets/yandex/krasno-menu/krasno-menu-a401a4eea8.jpg",
        "desc": "Фильтр-кофе объёмом 200 мл.",
        "id": "coffee_3",
        "volume": "200 мл",
        "volumes": [
            {
                "label": "200 мл",
                "price": 230
            }
        ],
        "milk_options": [
            "обычное",
            "безлактозное",
            "кокосовое",
            "миндальное",
            "овсяное"
        ],
        "sugar_options": [
            "без сахара",
            "обычно",
            "послаще"
        ]
    },
    {
        "category": "coffee",
        "label": "Кофе",
        "kind": "coffee",
        "title": "Фильтр 0.3",
        "price": "260",
        "image": "assets/yandex/krasno-menu/krasno-menu-0c609f3f5d.jpg",
        "desc": "Фильтр-кофе объёмом 300 мл.",
        "id": "coffee_4",
        "volume": "300 мл",
        "volumes": [
            {
                "label": "300 мл",
                "price": 260
            }
        ],
        "milk_options": [
            "обычное",
            "безлактозное",
            "кокосовое",
            "миндальное",
            "овсяное"
        ],
        "sugar_options": [
            "без сахара",
            "обычно",
            "послаще"
        ]
    },
    {
        "category": "coffee",
        "label": "Кофе",
        "kind": "coffee",
        "title": "v-60",
        "price": "350",
        "image": "assets/yandex/krasno-menu/krasno-menu-67e0f14cbe.jpg",
        "desc": "Альтернативный способ заваривания для тех, кто выбирает вкус зерна.",
        "id": "coffee_5",
        "volume": "уточнить",
        "volumes": [
            {
                "label": "стандарт",
                "price": 350
            }
        ],
        "milk_options": [
            "обычное",
            "безлактозное",
            "кокосовое",
            "миндальное",
            "овсяное"
        ],
        "sugar_options": [
            "без сахара",
            "обычно",
            "послаще"
        ]
    },
    {
        "category": "coffee",
        "label": "Кофе",
        "kind": "coffee",
        "title": "Флэт Уайт",
        "price": "300",
        "image": "assets/yandex/krasno-menu/krasno-menu-a392eed4ec.jpg",
        "desc": "Более насыщенный молочный кофе на базе эспрессо.",
        "id": "coffee_6",
        "volume": "уточнить",
        "volumes": [
            {
                "label": "стандарт",
                "price": 300
            }
        ],
        "milk_options": [
            "обычное",
            "безлактозное",
            "кокосовое",
            "миндальное",
            "овсяное"
        ],
        "sugar_options": [
            "без сахара",
            "обычно",
            "послаще"
        ]
    },
    {
        "category": "coffee",
        "label": "Кофе",
        "kind": "coffee",
        "title": "Капучино 0.2",
        "price": "280",
        "image": "assets/yandex/krasno-menu/krasno-menu-1b8dd00b0e.jpg",
        "desc": "Капучино 200 мл: эспрессо и молоко.",
        "id": "coffee_7",
        "volume": "200 мл",
        "volumes": [
            {
                "label": "200 мл",
                "price": 280
            }
        ],
        "milk_options": [
            "обычное",
            "безлактозное",
            "кокосовое",
            "миндальное",
            "овсяное"
        ],
        "sugar_options": [
            "без сахара",
            "обычно",
            "послаще"
        ]
    },
    {
        "category": "coffee",
        "label": "Кофе",
        "kind": "coffee",
        "title": "Капучино 0.3",
        "price": "330",
        "image": "assets/yandex/krasno-menu/krasno-menu-4bc4051428.jpg",
        "desc": "Капучино 300 мл: эспрессо и молоко.",
        "id": "coffee_8",
        "volume": "300 мл",
        "volumes": [
            {
                "label": "300 мл",
                "price": 330
            }
        ],
        "milk_options": [
            "обычное",
            "безлактозное",
            "кокосовое",
            "миндальное",
            "овсяное"
        ],
        "sugar_options": [
            "без сахара",
            "обычно",
            "послаще"
        ]
    },
    {
        "category": "coffee",
        "label": "Кофе",
        "kind": "coffee",
        "title": "Латте",
        "price": "330",
        "image": "assets/yandex/krasno-menu/krasno-menu-ca6b4e7eba.jpg",
        "desc": "Мягкий молочный кофе.",
        "id": "coffee_9",
        "volume": "уточнить",
        "volumes": [
            {
                "label": "стандарт",
                "price": 330
            }
        ],
        "milk_options": [
            "обычное",
            "безлактозное",
            "кокосовое",
            "миндальное",
            "овсяное"
        ],
        "sugar_options": [
            "без сахара",
            "обычно",
            "послаще"
        ]
    },
    {
        "category": "coffee",
        "label": "Кофе",
        "kind": "coffee",
        "title": "Раф",
        "price": "370",
        "image": "assets/yandex/krasno-menu/krasno-menu-f97acfe2a1.jpg",
        "desc": "Сливочный кофейный напиток.",
        "id": "coffee_10",
        "volume": "уточнить",
        "volumes": [
            {
                "label": "стандарт",
                "price": 370
            }
        ],
        "milk_options": [
            "обычное",
            "безлактозное",
            "кокосовое",
            "миндальное",
            "овсяное"
        ],
        "sugar_options": [
            "без сахара",
            "обычно",
            "послаще"
        ]
    },
    {
        "category": "coffee",
        "label": "Кофе",
        "kind": "coffee",
        "title": "Любимый напиток Щегла",
        "price": "420",
        "image": "assets/yandex/krasno-menu/krasno-menu-9ea28ea6d6.jpg",
        "desc": "Фирменный напиток кофейни.",
        "id": "coffee_11",
        "volume": "уточнить",
        "volumes": [
            {
                "label": "стандарт",
                "price": 420
            }
        ],
        "milk_options": [
            "обычное",
            "безлактозное",
            "кокосовое",
            "миндальное",
            "овсяное"
        ],
        "sugar_options": [
            "без сахара",
            "обычно",
            "послаще"
        ]
    },
    {
        "category": "dessert",
        "label": "Десерты",
        "kind": "food",
        "title": "Брауни",
        "price": "290",
        "image": "assets/yandex/nevsky-menu/nevsky-menu-0c35a5a8c6.jpg",
        "desc": "Десерты из меню кофейни «Щегол».",
        "id": "dessert_1",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "dessert",
        "label": "Десерты",
        "kind": "food",
        "title": "Блонди",
        "price": "220",
        "image": "assets/yandex/nevsky-menu/nevsky-menu-dc2d2be1bf.jpg",
        "desc": "Десерты из меню кофейни «Щегол».",
        "id": "dessert_2",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "dessert",
        "label": "Десерты",
        "kind": "food",
        "title": "Трюффель",
        "price": "180",
        "image": "assets/yandex/nevsky-menu/nevsky-menu-cca34722d8.jpg",
        "desc": "Десерты из меню кофейни «Щегол».",
        "id": "dessert_3",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "dessert",
        "label": "Десерты",
        "kind": "food",
        "title": "Баноффи",
        "price": "370",
        "image": "assets/yandex/nevsky-gallery/nevsky-gallery-bbea8f8f25.jpg",
        "desc": "Десерты из меню кофейни «Щегол».",
        "id": "dessert_4",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "dessert",
        "label": "Десерты",
        "kind": "food",
        "title": "Лимонный тарт",
        "price": "350",
        "image": "assets/yandex/nevsky-menu/nevsky-menu-0d91a88330.jpg",
        "desc": "Десерты из меню кофейни «Щегол».",
        "id": "dessert_5",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "dessert",
        "label": "Десерты",
        "kind": "food",
        "title": "Вишневый пирог",
        "price": "340",
        "image": "assets/yandex/nevsky-menu/nevsky-menu-e8665c1187.jpg",
        "desc": "Десерты из меню кофейни «Щегол».",
        "id": "dessert_6",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "dessert",
        "label": "Десерты",
        "kind": "food",
        "title": "Печенье с темным шоколадом и солью",
        "price": "160",
        "image": "assets/yandex/nevsky-menu/nevsky-menu-be840514ad.jpg",
        "desc": "Десерты из меню кофейни «Щегол».",
        "id": "dessert_7",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "dessert",
        "label": "Десерты",
        "kind": "food",
        "title": "Печенье с белым шоколадом и клюквой",
        "price": "160",
        "image": "assets/yandex/krasno-menu/krasno-menu-aed2c80548.jpg",
        "desc": "Десерты из меню кофейни «Щегол».",
        "id": "dessert_8",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "dessert",
        "label": "Десерты",
        "kind": "food",
        "title": "Канеле",
        "price": "190",
        "image": "assets/yandex/nevsky-menu/nevsky-menu-4ca70c41fe.jpg",
        "desc": "Десерты из меню кофейни «Щегол».",
        "id": "dessert_9",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "dessert",
        "label": "Десерты",
        "kind": "food",
        "title": "Круассан",
        "price": "130",
        "image": "assets/yandex/nevsky-menu/nevsky-menu-0c4ca4e833.jpg",
        "desc": "Десерты из меню кофейни «Щегол».",
        "id": "dessert_10",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "dessert",
        "label": "Десерты",
        "kind": "food",
        "title": "Лимонный кекс",
        "price": "190",
        "image": "assets/yandex/krasno-menu/krasno-menu-ec2a3fa299.jpg",
        "desc": "Десерты из меню кофейни «Щегол».",
        "id": "dessert_11",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "dessert",
        "label": "Десерты",
        "kind": "food",
        "title": "Банановый хлеб",
        "price": "190",
        "image": "assets/yandex/nevsky-menu/nevsky-menu-a4162dfbdd.jpg",
        "desc": "Десерты из меню кофейни «Щегол».",
        "id": "dessert_12",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "dessert",
        "label": "Десерты",
        "kind": "food",
        "title": "Баскский чизкейк с черникой",
        "price": "400",
        "image": "assets/yandex/nevsky-menu/nevsky-menu-9d8ac29234.jpg",
        "desc": "Десерты из меню кофейни «Щегол».",
        "id": "dessert_13",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "food",
        "label": "Еда",
        "kind": "food",
        "title": "Сырники",
        "price": "420",
        "image": "assets/yandex/nevsky-gallery/nevsky-gallery-074d428384.jpg",
        "desc": "Сырники из меню кофейни. На Красноармейской в меню указаны сырники с манго и сметаной.",
        "id": "food_1",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "food",
        "label": "Еда",
        "kind": "food",
        "title": "Сэндвич с курицей",
        "price": "350",
        "image": "assets/yandex/nevsky-reviews/nevsky-reviews-1f69736783.jpg",
        "desc": "Сэндвич с курицей из меню кофейни.",
        "id": "food_2",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "food",
        "label": "Еда",
        "kind": "food",
        "title": "Сэндвич с тунцом",
        "price": "350",
        "image": "assets/yandex/nevsky-menu/nevsky-menu-ddb01e6c41.jpg",
        "desc": "Сэндвич с тунцом из меню кофейни.",
        "id": "food_3",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "noncoffee",
        "label": "Не кофе",
        "kind": "coffee",
        "title": "Какао",
        "price": "350",
        "image": "assets/yandex/krasno-menu/krasno-menu-bc50ca158a.jpg",
        "desc": "Не кофе из меню кофейни «Щегол».",
        "id": "noncoffee_1",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "noncoffee",
        "label": "Не кофе",
        "kind": "coffee",
        "title": "Таро",
        "price": "350",
        "image": "assets/yandex/krasno-menu/krasno-menu-9a8496c2fa.jpg",
        "desc": "Не кофе из меню кофейни «Щегол».",
        "id": "noncoffee_2",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "noncoffee",
        "label": "Не кофе",
        "kind": "coffee",
        "title": "Апельсиновый фреш",
        "price": "380",
        "image": "assets/yandex/krasno-menu/krasno-menu-48cff5ed8d.jpg",
        "desc": "Не кофе из меню кофейни «Щегол».",
        "id": "noncoffee_3",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "noncoffee",
        "label": "Не кофе",
        "kind": "coffee",
        "title": "Маття",
        "price": "370",
        "image": "assets/yandex/krasno-menu/krasno-menu-e2a7ce952e.jpg",
        "desc": "Не кофе из меню кофейни «Щегол».",
        "id": "noncoffee_4",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "noncoffee",
        "label": "Не кофе",
        "kind": "coffee",
        "title": "Чай",
        "price": "300",
        "image": "assets/yandex/krasno-menu/krasno-menu-3f2eb9f223.jpg",
        "desc": "Не кофе из меню кофейни «Щегол».",
        "id": "noncoffee_5",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "cold",
        "label": "Холодные",
        "kind": "coffee",
        "title": "Айс-латте",
        "price": "350",
        "image": "assets/yandex/krasno-menu/krasno-menu-614327a368.jpg",
        "desc": "Холодные из меню кофейни «Щегол».",
        "id": "cold_1",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "cold",
        "label": "Холодные",
        "kind": "coffee",
        "title": "Айс маття",
        "price": "370",
        "image": "assets/yandex/krasno-menu/krasno-menu-a1f724c4d2.jpg",
        "desc": "Холодные из меню кофейни «Щегол».",
        "id": "cold_2",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "cold",
        "label": "Холодные",
        "kind": "coffee",
        "title": "Эспрессо-тоник",
        "price": "370",
        "image": "assets/yandex/krasno-menu/krasno-menu-f0243e5034.jpg",
        "desc": "Холодные из меню кофейни «Щегол».",
        "id": "cold_3",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "cold",
        "label": "Холодные",
        "kind": "coffee",
        "title": "Клюквенный эспрессо-тоник",
        "price": "390",
        "image": "assets/yandex/krasno-menu/krasno-menu-73a0fa1459.jpg",
        "desc": "Холодные из меню кофейни «Щегол».",
        "id": "cold_4",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "cold",
        "label": "Холодные",
        "kind": "coffee",
        "title": "Бамбл",
        "price": "420",
        "image": "assets/yandex/krasno-menu/krasno-menu-fe20a15540.jpg",
        "desc": "Холодные из меню кофейни «Щегол».",
        "id": "cold_5",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "seasonal",
        "label": "Сезонные",
        "kind": "coffee",
        "title": "Клубничный айс-латте",
        "price": "390",
        "image": "assets/yandex/nevsky-menu/nevsky-menu-b1af752d5c.jpg",
        "desc": "Сезонные из меню кофейни «Щегол».",
        "id": "seasonal_1",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "seasonal",
        "label": "Сезонные",
        "kind": "coffee",
        "title": "Жасминовая айс-матча",
        "price": "420",
        "image": "assets/yandex/krasno-menu/krasno-menu-6da9d141a2.jpg",
        "desc": "Сезонные из меню кофейни «Щегол».",
        "id": "seasonal_2",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "seasonal",
        "label": "Сезонные",
        "kind": "coffee",
        "title": "Гранатовый бамбл",
        "price": "420",
        "image": "assets/yandex/nevsky-menu/nevsky-menu-c50768d326.jpg",
        "desc": "Сезонные из меню кофейни «Щегол».",
        "id": "seasonal_3",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "seasonal",
        "label": "Сезонные",
        "kind": "coffee",
        "title": "Холодный чай груша-жасмин",
        "price": "420",
        "image": "assets/yandex/nevsky-menu/nevsky-menu-b3a096c9e4.jpg",
        "desc": "Сезонные из меню кофейни «Щегол».",
        "id": "seasonal_4",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "seasonal",
        "label": "Сезонные",
        "kind": "coffee",
        "title": "Лимонад таро-клюква",
        "price": "390",
        "image": "assets/yandex/nevsky-menu/nevsky-menu-7294b1b87f.jpg",
        "desc": "Сезонные из меню кофейни «Щегол».",
        "id": "seasonal_5",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    },
    {
        "category": "seasonal",
        "label": "Сезонные",
        "kind": "coffee",
        "title": "Лимонад клубника - ревень",
        "price": "420",
        "image": "assets/yandex/nevsky-menu/nevsky-menu-f8afce8f54.jpg",
        "desc": "Сезонные из меню кофейни «Щегол».",
        "id": "seasonal_6",
        "volume": null,
        "volumes": [],
        "milk_options": [],
        "sugar_options": []
    }
]

BRANCHES = [
    {
        "id": "krasno",
        "title": "6-я Красноармейская",
        "address": "6-я Красноармейская ул., 1, Санкт-Петербург",
        "yandex": "https://yandex.ru/maps/org/shchegol/66748634725/",
        "gis": "https://2gis.ru/spb/branches/70000001032493385/firm/70000001092837189/",
    },
    {
        "id": "nevsky",
        "title": "Невский проспект",
        "address": "Невский просп., 46, Санкт-Петербург, 2 этаж",
        "yandex": "https://yandex.ru/maps/org/shchegol/149799678053/",
        "gis": "https://2gis.ru/spb/firm/70000001063218096",
    },
    {
        "id": "radish",
        "title": "Радищева",
        "address": "ул. Радищева, 38, Санкт-Петербург",
        "yandex": "https://yandex.ru/maps/",
        "gis": "https://2gis.ru/spb/branches/70000001032493385/firm/70000001032493386/",
    },
]

CONTACTS = {
    "phone": "+7 911 741-22-48",
    "instagram": "https://www.instagram.com/schegolcoffee/",
    "telegram": "https://t.me/schegolcoffee",
    "vk": "https://vk.com/public165968266",
}

WEEKLY_NEWS = [
    "Клубничный айс-латте",
    "Жасминовая айс-матча",
    "Лимонад клубника - ревень",
]
