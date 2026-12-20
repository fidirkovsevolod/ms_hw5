\# Отчёт по ДЗ 5



Я нарешал на \*\*6\*\*.



\## 4. Готовый инструмент на localhost



\- `initialize`: отправил запрос и получил ответ с информацией о сервере и версии протокола.

\- `notifications/initialized`: отправил уведомление, получил HTTP-статус `202 Accepted`, тело ответа пустое.

\- `tools/list`: отправил запрос, получил список инструментов. В нём был `ping`.

\- `tools/call`: вызвал `ping`, получил `pong`.



Команда и ответ для `initialize`:



```powershell

$body = @{

&#x20;   jsonrpc = "2.0"

&#x20;   id = 1

&#x20;   method = "initialize"

&#x20;   params = @{

&#x20;       protocolVersion = "2025-11-25"

&#x20;       capabilities = @{}

&#x20;       clientInfo = @{

&#x20;           name = "my-client"

&#x20;           version = "1.0"

&#x20;       }

&#x20;   }

} | ConvertTo-Json -Depth 10



Invoke-RestMethod -Uri "http://127.0.0.1:8000/mcp" -Method Post -ContentType "application/json" -Headers @{Accept = "application/json, text/event-stream"} -Body $body

```



Команда и ответ для `notifications/initialized`:



```powershell

$body = @{

&#x20;   jsonrpc = "2.0"

&#x20;   method = "notifications/initialized"

} | ConvertTo-Json -Compress



Invoke-WebRequest -UseBasicParsing -Uri "http://127.0.0.1:8000/mcp" -Method Post -ContentType "application/json" -Headers @{Accept = "application/json, text/event-stream"; "MCP-Protocol-Version" = "2025-11-25"} -Body $body

```



Команда и ответ для `tools/list`:



```powershell

$body = @{

&#x20;   jsonrpc = "2.0"

&#x20;   id = 2

&#x20;   method = "tools/list"

&#x20;   params = @{}

} | ConvertTo-Json -Compress



$result = Invoke-RestMethod -Uri "http://127.0.0.1:8000/mcp" -Method Post -ContentType "application/json" -Headers @{Accept = "application/json, text/event-stream"; "MCP-Protocol-Version" = "2025-11-25"} -Body $body

$result.result.tools | ConvertTo-Json -Depth 10

```



Команда и ответ для `tools/call`:



```powershell

$body = @{

&#x20;   jsonrpc = "2.0"

&#x20;   id = 3

&#x20;   method = "tools/call"

&#x20;   params = @{

&#x20;       name = "ping"

&#x20;       arguments = @{}

&#x20;   }

} | ConvertTo-Json -Depth 10 -Compress



$result = Invoke-RestMethod -Uri "http://127.0.0.1:8000/mcp" -Method Post -ContentType "application/json" -Headers @{Accept = "application/json, text/event-stream"; "MCP-Protocol-Version" = "2025-11-25"} -Body $body

$result | ConvertTo-Json -Depth 10

```



На `tools/call` сервер вернул `pong`, `isError` был равен `false`.



В `inputSchema` инструмента `ping` не было обязательных аргументов, поэтому передал пустой объект `{}`.



\## 6. Поиск аудитории на localhost



В `tools.py` добавил функцию:



```python

def lookup\_club\_room(club\_id: str) -> str:

&#x20;   """Найти аудиторию клуба по точному идентификатору"""

&#x20;   for club in SCHEDULE:

&#x20;       if club\["club\_id"] == club\_id:

&#x20;           return club\["room"]



&#x20;   return "Клуб не найден"

```



В `server.py` добавил импорт:



```python

from tools import ping, lookup\_club\_room

```



И зарегистрировал инструмент:



```python

mcp.tool()(ping)

mcp.tool()(lookup\_club\_room)

```



Запустил тесты командой:



```powershell

.\\.venv\\Scripts\\python.exe -m unittest discover -s tests -v

```



Все 4 теста прошли успешно.



После регистрации в `tools/list` появились два инструмента: `ping` и `lookup\_club\_room`.



В `inputSchema` у `lookup\_club\_room` указан обязательный аргумент `club\_id` типа `string`.



Вызов для `orbit`:



```powershell

$body = @{

&#x20;   jsonrpc = "2.0"

&#x20;   id = 3

&#x20;   method = "tools/call"

&#x20;   params = @{

&#x20;       name = "lookup\_club\_room"

&#x20;       arguments = @{

&#x20;           club\_id = "orbit"

&#x20;       }

&#x20;   }

} | ConvertTo-Json -Depth 10 -Compress

```



Результат: `Б-204`, `isError: false`.



Вызов для `ORBIT`:



```powershell

$body = '{"jsonrpc":"2.0","id":10,"method":"tools/call","params":{"name":"lookup\_club\_room","arguments":{"club\_id":"ORBIT"}}}'

$response = Invoke-WebRequest -UseBasicParsing `

&#x20;   -Uri "http://127.0.0.1:8000/mcp" `

&#x20;   -Method Post `

&#x20;   -ContentType "application/json; charset=utf-8" `

&#x20;   -Headers @{Accept = "application/json, text/event-stream"; "MCP-Protocol-Version" = "2025-11-25"} `

&#x20;   -Body (\[System.Text.Encoding]::UTF8.GetBytes($body))

\[System.Text.Encoding]::UTF8.GetString($response.RawContentStream.ToArray())

```



Результат:



```json

{"jsonrpc":"2.0","id":10,"result":{"content":\[{"text":"Клуб не найден","type":"text"}],"isError":false,"structuredContent":{"result":"Клуб не найден"}}}

```



\## 8. Контейнер на ВМ



Не выполнял.



\## 10. Вопрос ассистенту



Не выполнял.

