# Отчет по ДЗ 5

Я нарешал на 6

## 4. Готовый инструмент на localhost

- initialize: моя команда и ответ

$body = @{
    jsonrpc = "2.0"
    id = 1
    method = "initialize"
    params = @{
        protocolVersion = "2025-11-25"
        capabilities = @{}
        clientInfo = @{
            name = "my-client"
            version = "1.0"
        }
    }
} | ConvertTo-Json -Depth 10

Invoke-RestMethod -Uri "http://127.0.0.1:8000/mcp" -Method Post -ContentType "application/json" -Headers @{Accept = "application/json, text/event-stream"} -Body $body

- notifications/initialized: моя команда и HTTP-статус

$body = @{
    jsonrpc = "2.0"
    method = "notifications/initialized"
} | ConvertTo-Json -Compress

Invoke-WebRequest -UseBasicParsing -Uri "http://127.0.0.1:8000/mcp" -Method Post -ContentType "application/json" -Headers @{Accept = "application/json, text/event-stream"; "MCP-Protocol-Version" = "2025-11-25"} -Body $body

- tools/list: моя команда и ответ

$body = @{
    jsonrpc = "2.0"
    id = 2
    method = "tools/list"
    params = @{}
} | ConvertTo-Json -Compress

$result = Invoke-RestMethod -Uri "http://127.0.0.1:8000/mcp" -Method Post -ContentType "application/json" -Headers @{Accept = "application/json, text/event-stream"; "MCP-Protocol-Version" = "2025-11-25"} -Body $body
$result.result.tools | ConvertTo-Json -Depth 10

- tools/call: моя команда и ответ

$body = @{
    jsonrpc = "2.0"
    id = 3
    method = "tools/call"
    params = @{
        name = "ping"
        arguments = @{}
    }
} | ConvertTo-Json -Depth 10 -Compress

$result = Invoke-RestMethod -Uri "http://127.0.0.1:8000/mcp" -Method Post -ContentType "application/json" -Headers @{Accept = "application/json, text/event-stream"; "MCP-Protocol-Version" = "2025-11-25"} -Body $body
$result | ConvertTo-Json -Depth 10

На tools/call сервер вернул pong, isError был равен false.

- На что я посмотрел в inputSchema, чтобы выбрать аргументы:

В inputSchema инструмента ping не было обязательных аргументов, поэтому передал пустой объект {}.

## 6. Поиск аудитории на localhost

- Вывод тестов:

test_all_clubs (test_lookup.LookupTests.test_all_clubs) ... ok
test_lookup_is_case_sensitive (test_lookup.LookupTests.test_lookup_is_case_sensitive) ... ok
test_unknown_club (test_lookup.LookupTests.test_unknown_club) ... ok
test_ping (test_ping.PingTests.test_ping) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.001s

- Список инструментов после регистрации поиска:
ping и lookup_club_room

- Вызов для orbit:

$body = @{
    jsonrpc = "2.0"
    id = 3
    method = "tools/call"
    params = @{
        name = "lookup_club_room"
        arguments = @{
            club_id = "orbit"
        }
    }
} | ConvertTo-Json -Depth 10 -Compress

Результат: Б-204, isError: false.

Вызов для ORBIT:

$body = '{"jsonrpc":"2.0","id":10,"method":"tools/call","params":{"name":"lookup_club_room","arguments":{"club_id":"ORBIT"}}}'
$response = Invoke-WebRequest -UseBasicParsing `
    -Uri "http://127.0.0.1:8000/mcp" `
    -Method Post `
    -ContentType "application/json; charset=utf-8" `
    -Headers @{Accept = "application/json, text/event-stream"; "MCP-Protocol-Version" = "2025-11-25"} `
    -Body ([System.Text.Encoding]::UTF8.GetBytes($body))
[System.Text.Encoding]::UTF8.GetString($response.RawContentStream.ToArray())

Результат:

{"jsonrpc":"2.0","id":10,"result":{"content":[{"text":"Клуб не найден","type":"text"}],"isError":false,"structuredContent":{"result":"Клуб не найден"}}}



## 8. Контейнер на ВМ

- Мои команды сборки и запуска:
- Вывод одного сеанса на ВМ: `docker ps`, список инструментов и вызов поиска с результатом:

## 10. Вопрос ассистенту

- Название клиента и способ подключения к серверу на ВМ (без секретов):
- Запись диалога или скриншоты: вопрос, имя вызванного инструмента, аргументы, результат, итоговый ответ:
- 
