### Очистка и форматирование текста
#### Введение
Текст был очищен от лишней информации и отформатирован в соответствии с требованиями markdown.

#### Содержание
Три способа проверить использование:
1. **Панель управления**: Открыть [https://gngn.my/dashboard/](https://gngn.my/dashboard/), вставить ключ `sk-ant-api03-…`, нажать "View".
2. **GET /v1/key/info (raw)**: Использовать команду `curl` с ключом в заголовке `x-api-key`.
3. **Заголовки лимита запросов**: Проверить заголовки `x-ratelimit-remaining-tokens`, `x-ratelimit-remaining-requests` и `x-ratelimit-reset` в ответе.

#### Примеры
* Ответ на запрос `GET /v1/key/info`:
```json
{
  "key": "sk-ant-api03-…",
  "name": "my-project",
  "plan": "pro",
  "status": "active",
  "models": ["opus", "sonnet", "haiku"],
  "usage": {
    "tokens_used": 8234521,
    "tokens_limit": 150000000,
    "tokens_remaining": 141765479,
    "requests_used": 142,
    "requests_limit": 100000,
    "requests_remaining": 99858,
    "period_resets": "2026-05-17T03:58:06+00:00"
  },
  "rate_limits": {
    "rpm": 15
  },
  "lifetime": {
    "total_tokens_used": 8234521,
    "total_requests": 142
  }
}
```
* Пример ответа на превышение лимита запросов (429):
```json
{
  "type": "error",
  "error": {
    "type": "rate_limit_error",
    "message": "Monthly token limit reached: 150000000/150000000. Resets at 2026-05-17T03:58:06+00:00"
  }
}
```
#### Совет
Запросы с изображениями учитываются в рамках одного и того же месячного лимита токенов, что и текстовые запросы.