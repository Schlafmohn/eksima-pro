# Tender Scraper

Простое CLI-приложение на Python для загрузки тендеров с сайта [b2b-center.ru](https://www.b2b-center.ru/market/), извлечения ключевой информации и сохранения ее в CSV-файл.

## 📌 Возможности

- Сбор первых N тендеров с сайта
- Извлечение ключевых данных:
  - Номер тендера
  - Ссылка
  - Покупатель
  - (При необходимости: товары, дата окончания и др.)
- Сохранение данных в CSV
- Простой CLI-интерфейс

## ⚙️ Установка зависимостей

```bash
pip install -r requirements.txt
```

Также необходимо:

- Python 3.8 или новее
- Google Chrome или Chromium
- ChromeDriver (той же версии, что и браузер)

## 🚀 Использование

```bash
python main.py --max 10 --output tenders.csv
```

### Аргументы CLI

- `--max` — Maximum number of tenders to fetch (default: 100)
- `--output` — Path to the output CSV file (default: `tenders.csv`)

Пример:

```bash
python main.py --max 50 --output data/b2b_tenders.csv
```

## 📄 Структура проекта

```
.
├── main.py          # CLI-интерфейс и логика парсинга
├── requirements.txt # Зависимости
└── README.md
```

## ✅ Что можно улучшить

- Поддержка других источников (например, rostender.info)
- Поддержка SQLite
- Логгирование и обработка ошибок
- Docker-сборка
