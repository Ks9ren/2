import os
import asyncio
from collections import defaultdict
from typing import Dict, List, Any

from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)
from aiogram.utils.keyboard import InlineKeyboardBuilder

from data import MENU_ITEMS, CATEGORIES, EXPECTED_COUNTS, BRANCHES, CONTACTS, WEEKLY_NEWS


load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError("Не найден BOT_TOKEN. Создай .env и вставь BOT_TOKEN=твой_токен_от_BotFather")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Простая память для демо. Для реального запуска лучше заменить на SQLite/PostgreSQL.
USER_CARTS: Dict[int, List[Dict[str, Any]]] = defaultdict(list)
LOYALTY: Dict[int, int] = defaultdict(int)


def main_menu_kb() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="☕ Заказать заранее", callback_data="order:start")
    kb.button(text="📋 Меню", callback_data="menu:categories")
    kb.button(text="🎁 Моя карта гостя", callback_data="loyalty")
    kb.button(text="⭐ Отзывы", callback_data="reviews:branches")
    kb.button(text="📍 Филиалы", callback_data="branches")
    kb.button(text="🔥 Новинки недели", callback_data="news")
    kb.adjust(2)
    return kb.as_markup()


def categories_kb(prefix: str = "menu") -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    for key, label in CATEGORIES.items():
        count = sum(1 for item in MENU_ITEMS if item["category"] == key)
        kb.button(text=f"{label} · {count}", callback_data=f"{prefix}:cat:{key}")
    kb.button(text="⬅️ Главное меню", callback_data="home")
    kb.adjust(2)
    return kb.as_markup()


def items_kb(category: str, prefix: str = "menu") -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    for item in MENU_ITEMS:
        if item["category"] == category:
            kb.button(text=f"{item['title']} · {item['price']} ₽", callback_data=f"{prefix}:item:{item['id']}")
    kb.button(text="⬅️ Категории", callback_data=f"{prefix}:categories")
    kb.button(text="🏠 Главное меню", callback_data="home")
    kb.adjust(1)
    return kb.as_markup()


def item_by_id(item_id: str) -> Dict[str, Any] | None:
    return next((item for item in MENU_ITEMS if item["id"] == item_id), None)


def item_details_text(item: Dict[str, Any]) -> str:
    parts = [
        f"<b>{item['title']}</b>",
        f"{item.get('desc', 'Описание уточняется.')}",
        f"",
        f"Цена: <b>{item['price']} ₽</b>",
    ]

    if item.get("category") == "coffee":
        volumes = ", ".join(v["label"] for v in item.get("volumes", [])) or item.get("volume", "уточнить")
        milk = ", ".join(item.get("milk_options", []))
        sugar = ", ".join(item.get("sugar_options", []))
        parts += [
            f"Объём: {volumes}",
            f"Молоко: {milk}",
            f"Сахар: {sugar}",
        ]

    return "\n".join(parts)


def item_actions_kb(item: Dict[str, Any], prefix: str = "menu") -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="➕ Добавить в корзину", callback_data=f"cart:add:{item['id']}")
    kb.button(text="⬅️ Назад к категории", callback_data=f"{prefix}:cat:{item['category']}")
    kb.button(text="🛒 Корзина", callback_data="cart:show")
    kb.adjust(1)
    return kb.as_markup()


def branches_kb(prefix: str = "branch") -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    for branch in BRANCHES:
        kb.button(text=branch["title"], callback_data=f"{prefix}:{branch['id']}")
    kb.button(text="⬅️ Главное меню", callback_data="home")
    kb.adjust(1)
    return kb.as_markup()


def branch_links_kb(branch: Dict[str, str]) -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="Открыть в Яндекс.Картах", url=branch["yandex"])
    kb.button(text="Открыть в 2ГИС", url=branch["gis"])
    kb.button(text="⬅️ Все филиалы", callback_data="branches")
    kb.adjust(1)
    return kb.as_markup()


def cart_text(user_id: int) -> str:
    cart = USER_CARTS[user_id]
    if not cart:
        return "Корзина пока пустая."

    total = sum(int(item["price"]) for item in cart)
    lines = ["<b>Твоя корзина:</b>", ""]
    for i, item in enumerate(cart, 1):
        lines.append(f"{i}. {item['title']} — {item['price']} ₽")
    lines += ["", f"Итого: <b>{total} ₽</b>"]
    return "\n".join(lines)


def cart_kb() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="✅ Оформить предзаказ", callback_data="order:checkout")
    kb.button(text="🧹 Очистить корзину", callback_data="cart:clear")
    kb.button(text="📋 Вернуться в меню", callback_data="menu:categories")
    kb.button(text="🏠 Главное меню", callback_data="home")
    kb.adjust(1)
    return kb.as_markup()


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "<b>Щегол</b> ☕\n\n"
        "Меню, предзаказ, карта гостя, отзывы и филиалы в одном месте.",
        reply_markup=main_menu_kb(),
        parse_mode="HTML",
    )


@dp.callback_query(F.data == "home")
async def home(callback: CallbackQuery):
    await callback.message.edit_text(
        "<b>Щегол</b> ☕\n\nВыбери, что хочешь сделать:",
        reply_markup=main_menu_kb(),
        parse_mode="HTML",
    )
    await callback.answer()


@dp.callback_query(F.data == "menu:categories")
async def menu_categories(callback: CallbackQuery):
    await callback.message.edit_text(
        "<b>Меню кофейни «Щегол»</b>\n\n"
        "Структура из сайта: 11 кофе, 13 десертов, 3 еды, 6 сезонных, 5 холодных, 5 не кофе.",
        reply_markup=categories_kb("menu"),
        parse_mode="HTML",
    )
    await callback.answer()


@dp.callback_query(F.data.startswith("menu:cat:"))
async def menu_category(callback: CallbackQuery):
    category = callback.data.split(":")[-1]
    label = CATEGORIES.get(category, "Категория")
    await callback.message.edit_text(
        f"<b>{label}</b>\n\nВыбери позицию:",
        reply_markup=items_kb(category, "menu"),
        parse_mode="HTML",
    )
    await callback.answer()


@dp.callback_query(F.data.startswith("menu:item:"))
async def menu_item(callback: CallbackQuery):
    item_id = callback.data.split(":")[-1]
    item = item_by_id(item_id)
    if not item:
        await callback.answer("Позиция не найдена", show_alert=True)
        return

    await callback.message.edit_text(
        item_details_text(item),
        reply_markup=item_actions_kb(item, "menu"),
        parse_mode="HTML",
    )
    await callback.answer()


@dp.callback_query(F.data == "order:start")
async def order_start(callback: CallbackQuery):
    await callback.message.edit_text(
        "<b>Предзаказ</b>\n\nВыбери категорию, затем позицию и добавь её в корзину.",
        reply_markup=categories_kb("order"),
        parse_mode="HTML",
    )
    await callback.answer()


@dp.callback_query(F.data.startswith("order:cat:"))
async def order_category(callback: CallbackQuery):
    category = callback.data.split(":")[-1]
    label = CATEGORIES.get(category, "Категория")
    await callback.message.edit_text(
        f"<b>{label}</b>\n\nЧто добавить в заказ?",
        reply_markup=items_kb(category, "order"),
        parse_mode="HTML",
    )
    await callback.answer()


@dp.callback_query(F.data.startswith("order:item:"))
async def order_item(callback: CallbackQuery):
    item_id = callback.data.split(":")[-1]
    item = item_by_id(item_id)
    if not item:
        await callback.answer("Позиция не найдена", show_alert=True)
        return

    await callback.message.edit_text(
        item_details_text(item),
        reply_markup=item_actions_kb(item, "order"),
        parse_mode="HTML",
    )
    await callback.answer()


@dp.callback_query(F.data.startswith("cart:add:"))
async def add_to_cart(callback: CallbackQuery):
    item_id = callback.data.split(":")[-1]
    item = item_by_id(item_id)
    if not item:
        await callback.answer("Позиция не найдена", show_alert=True)
        return

    USER_CARTS[callback.from_user.id].append(item)
    await callback.answer(f"Добавлено: {item['title']}")
    await callback.message.edit_text(
        cart_text(callback.from_user.id),
        reply_markup=cart_kb(),
        parse_mode="HTML",
    )


@dp.callback_query(F.data == "cart:show")
async def show_cart(callback: CallbackQuery):
    await callback.message.edit_text(
        cart_text(callback.from_user.id),
        reply_markup=cart_kb(),
        parse_mode="HTML",
    )
    await callback.answer()


@dp.callback_query(F.data == "cart:clear")
async def clear_cart(callback: CallbackQuery):
    USER_CARTS[callback.from_user.id].clear()
    await callback.message.edit_text("Корзина очищена.", reply_markup=main_menu_kb())
    await callback.answer()


@dp.callback_query(F.data == "order:checkout")
async def checkout(callback: CallbackQuery):
    if not USER_CARTS[callback.from_user.id]:
        await callback.answer("Корзина пустая", show_alert=True)
        return

    await callback.message.edit_text(
        cart_text(callback.from_user.id)
        + "\n\n<b>Следующий шаг:</b> выбрать филиал и время самовывоза.\n"
          "В демо-версии заказ не отправляется бариста автоматически.",
        reply_markup=branches_kb("pickup"),
        parse_mode="HTML",
    )
    await callback.answer()


@dp.callback_query(F.data.startswith("pickup:"))
async def pickup_branch(callback: CallbackQuery):
    branch_id = callback.data.split(":")[-1]
    branch = next((b for b in BRANCHES if b["id"] == branch_id), None)
    if not branch:
        await callback.answer("Филиал не найден", show_alert=True)
        return

    await callback.message.edit_text(
        cart_text(callback.from_user.id)
        + f"\n\nФилиал: <b>{branch['title']}</b>\n{branch['address']}\n\n"
          "Для реального запуска сюда добавляется отправка заказа администратору/бариста.",
        reply_markup=main_menu_kb(),
        parse_mode="HTML",
    )
    LOYALTY[callback.from_user.id] += len(USER_CARTS[callback.from_user.id])
    USER_CARTS[callback.from_user.id].clear()
    await callback.answer("Предзаказ оформлен в демо-режиме")


@dp.callback_query(F.data == "loyalty")
async def loyalty(callback: CallbackQuery):
    cups = LOYALTY[callback.from_user.id]
    await callback.message.edit_text(
        f"<b>Моя карта гостя</b>\n\n"
        f"Сейчас: ☕ {cups} / 7\n\n"
        f"После 7 напитков — кофе в подарок.",
        reply_markup=main_menu_kb(),
        parse_mode="HTML",
    )
    await callback.answer()


@dp.callback_query(F.data == "reviews:branches")
async def reviews(callback: CallbackQuery):
    await callback.message.edit_text(
        "<b>Отзывы гостей</b>\n\nВыбери филиал, чтобы открыть отзывы на Яндекс.Картах или в 2ГИС.",
        reply_markup=branches_kb("review"),
        parse_mode="HTML",
    )
    await callback.answer()


@dp.callback_query(F.data.startswith("review:"))
async def review_branch(callback: CallbackQuery):
    branch_id = callback.data.split(":")[-1]
    branch = next((b for b in BRANCHES if b["id"] == branch_id), None)
    if not branch:
        await callback.answer("Филиал не найден", show_alert=True)
        return

    await callback.message.edit_text(
        f"<b>{branch['title']}</b>\n{branch['address']}\n\n"
        "Открой отзывы на удобной площадке:",
        reply_markup=branch_links_kb(branch),
        parse_mode="HTML",
    )
    await callback.answer()


@dp.callback_query(F.data == "branches")
async def branches(callback: CallbackQuery):
    await callback.message.edit_text(
        "<b>Филиалы «Щегла»</b>\n\nВыбери адрес:",
        reply_markup=branches_kb("branch"),
        parse_mode="HTML",
    )
    await callback.answer()


@dp.callback_query(F.data.startswith("branch:"))
async def branch(callback: CallbackQuery):
    branch_id = callback.data.split(":")[-1]
    branch = next((b for b in BRANCHES if b["id"] == branch_id), None)
    if not branch:
        await callback.answer("Филиал не найден", show_alert=True)
        return

    await callback.message.edit_text(
        f"<b>{branch['title']}</b>\n{branch['address']}\n\nПостроить маршрут:",
        reply_markup=branch_links_kb(branch),
        parse_mode="HTML",
    )
    await callback.answer()


@dp.callback_query(F.data == "news")
async def news(callback: CallbackQuery):
    text = "<b>Новинки недели</b>\n\n" + "\n".join(f"• {item}" for item in WEEKLY_NEWS)
    await callback.message.edit_text(text, reply_markup=main_menu_kb(), parse_mode="HTML")
    await callback.answer()


@dp.message()
async def fallback(message: Message):
    await message.answer(
        "Я пока лучше работаю через кнопки ниже.",
        reply_markup=main_menu_kb(),
    )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
