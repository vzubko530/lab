# Лабораторная работа № 4: автоматизация доставки проекта

Простое Python-приложение с тестами и конфигурацией CircleCI по курсу «Разработка и анализ требований».

Репозиторий: https://github.com/vzubko530/lab

## Что реализовано

- `app.py`: функция сложения `add(a, b)` и запуск примера из консоли.
- `test_app.py`: 8 тестовых случаев, включая отрицательные, нулевые, большие и дробные числа.
- `.circleci/config.yml`: установка зависимостей и запуск pytest; ошибка теста приводит к ошибке job и workflow.
- Дополнительное задание: job `lint` с `black --check`, параллельный запуск `test` и `lint`, кэш pip по контрольной сумме зависимостей.
- JUnit XML передаётся в CircleCI через `store_test_results` и сохраняется как артефакт.

## Локальный запуск

Рекомендуется Python 3.11 или 3.12. CircleCI использует Python 3.11, как в методичке. В методичке закреплён pytest 7.4.4; для Python 3.14 этот набор зависимостей не предназначен.

PowerShell (при установленном Python 3.11):

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
.\.venv\Scripts\python.exe -m pytest -v --junitxml=test-results/pytest.xml
.\.venv\Scripts\python.exe -m black --check .
```

Активация окружения не нужна. Если установлена версия 3.12, замените `py -3.11` на `py -3.12`.

Linux/macOS:

```bash
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py
.venv/bin/python -m pytest -v --junitxml=test-results/pytest.xml
.venv/bin/python -m black --check .
```

Исправление форматирования: `python -m black .` (используйте Python из `.venv`).

## Публикация на GitHub

В корень репозитория должны попасть `app.py`, `test_app.py`, `requirements.txt`, `pyproject.toml` и папка `.circleci`. Папку `.venv` загружать не нужно.

Локальный Git-репозиторий и `origin` уже настроены. Перед первым коммитом укажите имя и email автора только для этого проекта (подставьте свои значения; можно использовать GitHub noreply-email из настроек аккаунта):

```powershell
git config user.name "Ваше имя"
git config user.email "Ваш email из GitHub"
git add .
git commit -m "Add Python app, tests and CircleCI workflow"
git push -u origin main
```

Если локальный коммит уже создан:

```powershell
git push -u origin main
```

Если GitHub отклоняет push из-за существующих коммитов, сначала проверьте историю (`git fetch origin`, `git log --all --oneline --graph`). Не используйте принудительную отправку для обхода этой ошибки.

## Подключение CircleCI

1. Войдите в CircleCI и подключите GitHub-аккаунт `vzubko530`.
2. При настройке GitHub App предоставьте доступ к репозиторию `lab`.
3. Создайте/настройте проект из этого репозитория. Названия экранов зависят от способа подключения: `Set Up a Project`, `Projects` или `Set Up Project`.
4. Выберите существующую конфигурацию из репозитория: ветка `main`, путь `.circleci/config.yml`. Генерировать замену не нужно.
5. Если мастер просит настроить pipeline и trigger, выберите этот репозиторий источником кода/конфигурации и включите запуск при push.
6. Запустите pipeline или отправьте новый коммит. Дождитесь окончания обоих jobs: `test` и `lint`.
7. В `test` проверьте шаги `Install dependencies`, `Run tests`, результаты тестов и артефакт `test-results/pytest.xml`. В `lint` проверьте `Check formatting`.

Токены и переменные окружения для этого приложения не нужны. Успешный workflow означает, что прошли оба job. На первом запуске кэша может не быть; после сохранения он будет доступен следующим запускам. Два параллельных job могут одновременно попытаться сохранить один ключ: кэш неизменяемый, достаточно сохранения одним job.

Официальные инструкции:
- [Создание проекта](https://circleci.com/docs/guides/getting-started/create-project/)
- [Справочник конфигурации](https://circleci.com/docs/reference/configuration-reference/)
- [Загрузка результатов тестов](https://circleci.com/docs/guides/test/collect-test-data/)

## Что сохранить для сдачи

- Ссылку на публичный репозиторий и конкретный успешный pipeline.
- Скриншот workflow с jobs `test` и `lint`.
- Скриншоты вывода pytest, Black и восстановления кэша при повторном запуске.
- Заполненную фактическими данными заготовку отчёта: `docs/REPORT.md`.

Облачный запуск подтверждается только результатом в CircleCI. Локальная проверка не заменяет этот шаг лабораторной.
