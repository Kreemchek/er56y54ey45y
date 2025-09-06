#!/usr/bin/env python3
"""
Telegram бот для калькулятора юнит-экономики
Автор: @MaksimovWB
"""

import telebot
import json
import os
from datetime import datetime
from telebot.types import WebAppInfo, InlineKeyboardMarkup, InlineKeyboardButton
from dotenv import load_dotenv
load_dotenv()

# Конфигурация
TOKEN = os.getenv('BOT_TOKEN')
WEB_APP_URL = os.getenv('WEB_APP_URL')
ADMIN_CHAT_ID = os.getenv('ADMIN_CHAT_ID')
CHANNEL_ID = os.getenv('CHANNEL_ID')

# Создаем бота
bot = telebot.TeleBot(TOKEN)

# Функция для отправки уведомлений админу
def notify_admin(message_text):
    """Отправляет уведомление администратору"""
    if ADMIN_CHAT_ID:
        try:
            bot.send_message(ADMIN_CHAT_ID, message_text, parse_mode='Markdown')
        except Exception as e:
            print(f"Error sending admin notification: {e}")

# Функция для отправки в канал
def notify_channel(message_text):
    """Отправляет уведомление в канал"""
    if CHANNEL_ID:
        try:
            bot.send_message(CHANNEL_ID, message_text, parse_mode='Markdown')
        except Exception as e:
            print(f"Error sending channel notification: {e}")

# Функция для форматирования информации о пользователе
def format_user_info(user):
    """Форматирует информацию о пользователе"""
    username = f"@{user.username}" if user.username else "без username"
    first_name = user.first_name or ""
    last_name = user.last_name or ""
    full_name = f"{first_name} {last_name}".strip()
    
    return {
        'id': user.id,
        'username': username,
        'full_name': full_name,
        'display_name': full_name if full_name else username
    }

@bot.message_handler(commands=['start'])
def start_command(message):
    """Обработчик команды /start"""
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(
        "🧮 Открыть калькулятор",
        web_app=WebAppInfo(url=WEB_APP_URL)
    ))
    
    welcome_text = """
👋 *Добро пожаловать в калькулятор юнит-экономики!*

Этот инструмент поможет вам рассчитать прибыльность товаров на Wildberries.

📊 *Что вы можете рассчитать:*
• Маржинальность и рентабельность
• Прибыль при разных налоговых ставках (2%, 5%, 7%)
• Все расходы WB (логистика, комиссии, хранение)
• Эквайринг и налогообложение

🎯 *Как использовать:*
1. Нажмите кнопку "Открыть калькулятор"
2. Заполните данные о товаре
3. Получите детальный расчет
4. Поделитесь результатами

🤖 *Создано @MaksimovWB* - эксперт по маркетплейсам

Нажмите кнопку ниже, чтобы начать расчеты!
    """
    
    bot.send_message(
        message.chat.id,
        welcome_text,
        reply_markup=markup,
        parse_mode='Markdown'
    )
    
    # Уведомляем админа о новом пользователе
    user_info = format_user_info(message.from_user)
    admin_notification = f"""🆕 *Новый пользователь запустил калькулятор!*

👤 *Пользователь:* {user_info['display_name']}
🆔 *ID:* `{user_info['id']}`
📱 *Username:* {user_info['username']}
🕐 *Время:* {datetime.fromtimestamp(message.date).strftime('%d.%m.%Y %H:%M:%S')}

📊 *Калькулятор:* Юнит-экономика WB"""
    
    notify_admin(admin_notification)

@bot.message_handler(commands=['help'])
def help_command(message):
    """Обработчик команды /help"""
    help_text = """
🆘 *Помощь по использованию калькулятора*

📋 *Параметры для расчета:*
• **Продано единиц** - количество проданного товара
• **Логистика ВБ** - стоимость доставки (руб.)
• **Фулфилмент** - стоимость обработки заказа (руб.)
• **Комиссия ВБ** - процент комиссии маркетплейса (%)
• **Стоимость хранения ВБ** - плата за хранение (руб.)
• **Реклама** - расходы на продвижение (руб.)
• **Закупочная цена товара** - себестоимость (руб.)
• **Цена продажи** - розничная цена на WB (руб.)
• **Процент выкупа** - доля выкупленных товаров (%)

📈 *Результаты расчета:*
• Маржинальность - отношение прибыли к выручке
• Рентабельность - отношение прибыли к себестоимости
• Прибыль при разных налоговых ставках

💡 *Советы:*
• Используйте реальные данные для точных расчетов
• Учитывайте сезонность при расчете процента выкупа
• Регулярно пересчитывайте при изменении комиссий WB

🤖 *Поддержка:* @MaksimovWB
    """
    
    bot.send_message(
        message.chat.id,
        help_text,
        parse_mode='Markdown'
    )

@bot.message_handler(commands=['stats'])
def stats_command(message):
    """Обработчик команды /stats - только для админа"""
    if ADMIN_CHAT_ID and str(message.from_user.id) == str(ADMIN_CHAT_ID):
        stats_text = f"""📊 *Статистика калькулятора юнит-экономики*

🤖 *Бот:* Активен и работает
🌐 *Web App:* {WEB_APP_URL}
🕐 *Время:* {datetime.fromtimestamp(message.date).strftime('%d.%m.%Y %H:%M:%S')}

📈 *Функции:*
✅ Расчет юнит-экономики
✅ Экспорт данных
✅ Платная приемка
✅ Уведомления админу

👨‍💻 *Создано:* [@MaksimovWB](https://t.me/MaksimovWB)"""

        bot.send_message(
            message.chat.id,
            stats_text,
            parse_mode='Markdown'
        )
    else:
        bot.send_message(
            message.chat.id,
            "❌ Эта команда доступна только администратору."
        )

@bot.message_handler(commands=['about'])
def about_command(message):
    """Обработчик команды /about"""
    about_text = """
ℹ️ *О калькуляторе юнит-экономики*

🎯 *Назначение:*
Этот калькулятор создан для точного расчета прибыльности товаров на маркетплейсе Wildberries с учетом всех расходов и налогов.

👨‍💻 *Автор:*
[@MaksimovWB](https://t.me/MaksimovWB) - эксперт по работе с маркетплейсами

🔧 *Технологии:*
• HTML5, CSS3, JavaScript
• Telegram Web Apps API
• Адаптивный дизайн

📊 *Особенности:*
• Расчет для разных налоговых ставок
• Учет всех расходов WB
• Экспорт результатов
• Современный интерфейс

🚀 *Версия:* 1.0.0

📞 *Связь:* [@MaksimovWB](https://t.me/MaksimovWB)
    """
    
    bot.send_message(
        message.chat.id,
        about_text,
        parse_mode='Markdown'
    )

@bot.message_handler(func=lambda message: True)
def handle_web_app_data(message):
    """Обработчик данных от Web App"""
    if message.web_app_data:
        try:
            data = json.loads(message.web_app_data.data)
            data_type = data.get('type')
            
            if data_type == 'unit_economics_results':
                # Получаем результаты расчета для быстрого обмена
                results = data.get('data', {})
                message_text = data.get('message', 'Результаты расчета')
                
                # Отправляем результаты пользователю
                bot.send_message(
                    message.chat.id,
                    message_text,
                    parse_mode='Markdown'
                )
                
                # Логируем использование и уведомляем админа
                user_info = format_user_info(message.from_user)
                print(f"Calculation shared by {user_info['display_name']}")
                
                # Уведомление админа о расчете
                admin_notification = f"""📊 *Пользователь поделился расчетом!*

👤 *Пользователь:* {user_info['display_name']}
🆔 *ID:* `{user_info['id']}`
🕐 *Время:* {datetime.fromtimestamp(message.date).strftime('%d.%m.%Y %H:%M:%S')}
🧮 *Действие:* Поделился результатами расчета"""
                
                notify_admin(admin_notification)
                
            elif data_type == 'export_results':
                # Обработка полного экспорта данных
                results = data.get('data', {})
                export_message = data.get('message', 'Экспорт данных')
                
                # Отправляем полный экспорт
                bot.send_message(
                    message.chat.id,
                    export_message,
                    parse_mode='Markdown'
                )
                
                # Дополнительно отправляем JSON файл для удобства
                try:
                    json_data = json.dumps(results, ensure_ascii=False, indent=2)
                    json_file = json_data.encode('utf-8')
                    
                    # Создаем имя файла с датой
                    filename = f"unit_economics_export_{results.get('timestamp', '').replace(':', '-').replace(' ', '_').replace(',', '')}.json"
                    
                    bot.send_document(
                        message.chat.id,
                        json_file,
                        visible_file_name=filename,
                        caption="📎 Данные расчета в формате JSON для дальнейшего анализа"
                    )
                    
                except Exception as file_error:
                    print(f"Error sending JSON file: {file_error}")
                    bot.send_message(
                        message.chat.id,
                        "📊 Экспорт завершен! (JSON файл недоступен)"
                    )
                
                # Логируем экспорт и уведомляем админа
                user_info = format_user_info(message.from_user)
                print(f"Data exported by {user_info['display_name']}")
                
                # Уведомление админа об экспорте
                admin_notification = f"""📤 *Пользователь экспортировал данные!*

👤 *Пользователь:* {user_info['display_name']}
🆔 *ID:* `{user_info['id']}`datetime.fromtimestamp(message.date).strftime('%d.%m.%Y %H:%M:%S')
🕐 *Время:* {datetime.fromtimestamp(message.date).strftime('%d.%m.%Y %H:%M:%S')}
📊 *Действие:* Полный экспорт расчета
💾 *Данные:* JSON файл отправлен"""
                
                notify_admin(admin_notification)
                
        except json.JSONDecodeError:
            bot.send_message(
                message.chat.id,
                "❌ Ошибка обработки данных. Попробуйте еще раз."
            )
        except Exception as e:
            print(f"Error handling web app data: {e}")
            bot.send_message(
                message.chat.id,
                "❌ Произошла ошибка. Обратитесь к @MaksimovWB"
            )
    else:
        # Обычные сообщения
        bot.send_message(
            message.chat.id,
            "🤖 Используйте команды:\n"
            "/start - Запустить калькулятор\n"
            "/help - Помощь\n"
            "/about - О боте"
        )

def main():
    """Основная функция"""
    print("🤖 Запуск бота калькулятора юнит-экономики...")
    print(f"🌐 Web App URL: {WEB_APP_URL}")
    print(f"👨‍💻 Admin ID: {ADMIN_CHAT_ID if ADMIN_CHAT_ID else 'Не настроен'}")
    print(f"📢 Channel ID: {CHANNEL_ID if CHANNEL_ID else 'Не настроен'}")
    
    # Уведомляем админа о запуске бота
    if ADMIN_CHAT_ID:
        startup_message = """🚀 *Бот калькулятора запущен!*

✅ Бот успешно запущен и готов к работе
📊 Калькулятор юнит-экономики WB
🕐 Время запуска: """ + f"{datetime.now().strftime('%d.%m.%Y %H:%M:%S')}"
        
        notify_admin(startup_message)
    
    try:
        print("✅ Бот запущен и ожидает сообщений...")
        bot.polling(none_stop=True)
    except Exception as e:
        error_msg = f"❌ Ошибка запуска бота: {e}"
        print(error_msg)
        
        # Уведомляем админа об ошибке
        if ADMIN_CHAT_ID:
            notify_admin(f"🚨 *Ошибка бота!*\n\n`{e}`")

if __name__ == '__main__':
    main()
