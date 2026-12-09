# ЛР №2 — Об’єктно-реляційне відображення, індексація та тригери PostgreSQL
Варіант 7: GIN, BRIN; BEFORE INSERT, DELETE. Крикуненко Марина, КВ-41.
Самостійна демонстраційна схема lr2, не змінює таблиці public. Контракт попередньої Model не перевірено.
## Запуск (PowerShell)
Створіть окрему тестову БД PostgreSQL у pgAdmin. У терміналі в папці LR2:
```powershell
python -m pip install -r requirements.txt
$env:DATABASE_URL='postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/personnel_db'
python benchmark.py
python demo.py
```
Замініть пароль і назву БД на локальні. Не публікуйте пароль. benchmark.py створює схему lr2, генерує 100000 записів, вимірює п’ять запитів тричі до/після, записує results.json та перевіряє тригер. Повторний запуск видаляє лише два індекси цієї лабораторної. SQL-файли можна виконати в pgAdmin окремо.
Звіт: report.pdf. Посилання на Google Docs потрібно додати після завантаження звіту у власний Google Drive.
