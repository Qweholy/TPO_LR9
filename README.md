# Лабораторная работа 9 — CI/CD с GitHub Actions

Репозиторий содержит автотесты из лабораторных работ 3, 5 и 6:
- `lab3_ui/` — UI-тесты логина (Selenium + pytest)
- `lab5_api/` — API-тесты (requests + pytest, reqres.in)
- `lab6_unit/` — unit-тесты класса Calculator (pytest)

Запуск тестов локально:
```bash
pip install -r requirements.txt
pytest -v
