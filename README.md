# boyadzhi.ru

Главная страница находится в home.template, тексты услуг и SEO — в prepare.py. В assets лежат стили, фото и презентации. Каталог dist генерируется при сборке.

## Cloudflare Pages
Подключите репозиторий через Git integration. Ветка main, каталог проекта по умолчанию, Framework preset None, выходной каталог dist.

Команда сборки

    python3 -m pip install -r requirements.txt && python3 prepare.py https://boyadzhi.ru

## Локальный просмотр
В виртуальном окружении Python 3 выполните команду сборки, затем запустите

    python3 -m http.server 8000 --directory dist

Откройте http://localhost:8000. Изменения вносите в исходники. После подключения Pages пуш в main запускает публикацию.
