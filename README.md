# Mini-project: Phonebook CLI (Python)

Учебный мини‑проект для отработки:
- работы в IDE (структура проекта, запуск без ошибок);
- Git (история коммитов, ветки, merge);
- GitHub (репозиторий, Pull Request);
- GitHub Projects (задачи, поля, представления).

## Что это

Консольная утилита “Телефонная книга” с хранением данных в JSON‑файле:
- добавить контакт;
- показать список;
- поиск по имени/телефону/email;
- обновить контакт;
- удалить контакт;
- экспорт в CSV;
- показать статистику.

Данные по умолчанию хранятся в файле `.phonebook.json` рядом с проектом.

## Требования

- Python 3.10+ (подойдёт и новее).
- Git (для истории, веток, PR).

Если у вас Python/Git ещё не установлены, см. `SETUP.md`.

## Запуск

В PowerShell из корня проекта:

```powershell
python -m src.phonebook --help
python -m src.phonebook add "Иван Иванов" "+7 999 123-45-67" --email "ivan@example.com"
python -m src.phonebook list
python -m src.phonebook find "999"
python -m src.phonebook update 1 --phone "+7 999 000-00-00"
python -m src.phonebook export .\\contacts.csv
python -m src.phonebook stats
```

Можно указать путь к файлу базы:

```powershell
python -m src.phonebook --db .\data\phonebook.json list
```

## Тесты

```powershell
python -m unittest -v
```

## GitHub Projects (шаблон)

Проект должен содержать минимум 6 задач, у каждой:
- **название**
- **краткое описание**
- **исполнитель**
- **статус**

Дополнительные поля, которые нужно создать:
- **Priority**
- **Start Date**
- **End Date**
- **Original Estimate**

Представления (views), которые нужно создать:
- **Table**
- **Board**
- **Roadmap**

## Как выполнить требования задания

Пошаговые команды и чек‑лист (6+ коммитов, 2+ ветки, PR, публикация, Projects) лежат в `GIT_STEPS.md`.

## Форматирование, линтеры и pre-commit

По продолжению задания нужно подключить форматирование/линт и pre-commit. Инструкции и файлы конфигурации лежат в `TOOLS.md`.

