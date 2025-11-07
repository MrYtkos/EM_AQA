# Effective Mobile UI Tests (Playwright + Pytest + Allure)

Проект для автоматизации UI тестов главной страницы `effective-mobile.ru` с использованием Python 3.10, Playwright, Pytest, Page Object и Allure. Включен Docker для локального/удалённого запуска.

## Требования
- Python 3.10
- Allure CLI (для просмотра отчётов) — см. установку на сайте Allure
- Docker

## Установка и запуск локально
1. Создайте и активируйте venv:
   ```bash
   python -m venv .venv
   .venv\\Scripts\\activate  # Windows
   # source .venv/bin/activate  # Linux/Mac
   ```
2. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   python -m playwright install chromium
   ```
3. Запустите тесты:
   ```bash
   pytest -q --alluredir=allure-results
   ```
4. Посмотрите отчёт Allure:
   ```bash
   allure serve allure-results
   ```

## Запуск в Docker
```bash
docker build -t effective-mobile-tests .
```

### Запуск тестов в Docker

**Windows PowerShell:**
```powershell
docker run --rm -v "${PWD}/allure-results:/app/allure-results" effective-mobile-tests
```

**Windows CMD:**
```cmd
docker run --rm -v "%cd%/allure-results:/app/allure-results" effective-mobile-tests
```

**Linux/Mac:**
```bash
docker run --rm -v $(pwd)/allure-results:/app/allure-results effective-mobile-tests
```

### Просмотр отчёта Allure без локальной установки
Можно поднять готовый контейнер с Allure и подключить папку `allure-results`:

**Windows PowerShell:**
```powershell
docker run --rm -p 5050:5050 `
  -v "${PWD}/allure-results:/app/allure-results" `
  -v "${PWD}/allure-report:/app/default-reports" `
  frankescobar/allure-docker-service
```

**Windows CMD:**
```cmd
docker run --rm -p 5050:5050 -v "%cd%/allure-results:/app/allure-results" -v "%cd%/allure-report:/app/default-reports" frankescobar/allure-docker-service
```

**Linux/Mac:**
```bash
docker run --rm -p 5050:5050 \
  -v $(pwd)/allure-results:/app/allure-results \
  -v $(pwd)/allure-report:/app/default-reports \
  frankescobar/allure-docker-service
```

После запуска откройте UI по адресу `http://localhost:5050/allure-docker-service/projects/default/reports/latest/index.html` — там будут отчёты из смонтированной папки.

**Альтернатива: локальный просмотр отчёта (если установлен Allure CLI):**
```bash
allure serve allure-results
```

## Конфигурация
- Базовый URL можно переопределить:
  ```bash
  pytest -q --base-url=https://effective-mobile.ru --alluredir=allure-results
  ```
- Маркер навигации: `-m nav`

## О тестах
- Реализован паттерн Page Object.
- Тест `tests/test_home_nav.py` параметризован и проверяет переходы по клику на пункты навигации, валидируя, что URL содержит ожидаемый фрагмент.
- На падении автоматически прикладывается скриншот в Allure.



