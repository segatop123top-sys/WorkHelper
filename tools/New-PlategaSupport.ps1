#requires -Version 5.1
# One-time, local merchant setup. This script never runs inside the game or on a player's device.
param([switch]$SelfTest)
$ErrorActionPreference = 'Stop'
$VerbosePreference = 'SilentlyContinue'
$DebugPreference = 'SilentlyContinue'

function New-SupportRequest {
    # No orderId, expiry, fixed paymentMethod, minAmount or maxAmount.
    # Platega applies the limits of the selected method to each new payment.
    [ordered]@{
        usageMode = 0
        paymentMode = 0
        currency = 'RUB'
        name = 'FEP mods'
        description = 'Добровольная поддержка разработки WorkHelper и FEP Mobile. Все функции бесплатны.'
    }
}

function Get-SupportAddress($Response) {
    $uri = $null
    if ($Response.active -isnot [bool] -or !$Response.active -or
        $null -eq $Response.usageMode -or $Response.usageMode -ne 0 -or
        $null -eq $Response.paymentMode -or $Response.paymentMode -ne 0 -or
        $Response.currency -ne 'RUB' -or
        ($Response.minAmount -and $Response.maxAmount -and [decimal]$Response.minAmount -ge [decimal]$Response.maxAmount) -or
        ![Uri]::TryCreate([string]$Response.url,[UriKind]::Absolute,[ref]$uri) -or
        $uri.Scheme -ne 'https' -or !$uri.Host -or $uri.UserInfo -or
        $Response.url -match '[\s\\<>"\x00-\x1f]') {
        throw 'Не удалось подтвердить активную многоразовую форму со свободной суммой.'
    }
    return [string]$Response.url
}

if ($SelfTest) {
    $body = New-SupportRequest
    if ($body.usageMode -ne 0 -or $body.paymentMode -ne 0 -or $body.currency -ne 'RUB' -or $body.Count -ne 5) {throw 'Invalid request'}
    $sample = @{active=$true;usageMode=0;paymentMode=0;currency='RUB';url='https://test.invalid/l/public'}
    if ((Get-SupportAddress $sample) -ne $sample.url) {throw 'Invalid result'}
    foreach ($override in @(@{active=$false},@{usageMode=1},@{paymentMode=1},@{minAmount='100';maxAmount='100.00'},@{url='http://test.invalid/'},@{url='https://x@y.invalid/l/t'},@{url=''})) {
        $case=$sample.Clone()
        foreach ($k in $override.Keys) {$case[$k]=$override[$k]}
        $rejected=$false
        try { $null=Get-SupportAddress $case } catch { $rejected=$true }
        if (!$rejected) {throw 'Unsafe response accepted'}
    }
    Write-Output 'PASS Platega variable amount, reusable form and negative cases (offline)'
    exit 0
}

Write-Host 'FEP mods  /  Настройка для владельца магазина Platega'
Write-Host 'Будет создана одна многоразовая ссылка в рублях. Каждый выбирает сумму на форме Platega.'
Write-Host 'Запрос не проводит оплату и не меняет настройки магазина. Ссылка не публикуется автоматически.'
Write-Host 'Скрипт отправит Merchant ID и API-ключ только на https://api.payplatform.cc/v2/payment-links'
Write-Host 'Не присылай ключ другим людям. Игрокам нужен только публичный адрес формы.'
if ((Read-Host 'Для создания ссылки введи ДА') -cne 'ДА') { return }
$id=(Read-Host 'Merchant ID').Trim()
$guid=[Guid]::Empty
if (![Guid]::TryParseExact($id,'D',[ref]$guid) -or $guid -eq [Guid]::Empty) {throw 'Проверь Merchant ID в кабинете.'}
Add-Type -AssemblyName System.Net.Http
$handler=New-Object System.Net.Http.HttpClientHandler
$handler.AllowAutoRedirect=$false
$handler.UseCookies=$false
$client=New-Object System.Net.Http.HttpClient -ArgumentList $handler
$client.Timeout=[TimeSpan]::FromSeconds(25)
$secret=Read-Host 'API-ключ Platega (X-Secret), ввод скрыт' -AsSecureString
$ptr=[IntPtr]::Zero
$msg=$null
$res=$null
try {
    if (!$secret.Length) {throw 'Нет ключа'}
    $ptr=[Runtime.InteropServices.Marshal]::SecureStringToBSTR($secret)
    $value=[Runtime.InteropServices.Marshal]::PtrToStringBSTR($ptr)
    if ($value -match '[\s\x00-\x1f]') {throw 'Проверь ключ'}
    $msg=[System.Net.Http.HttpRequestMessage]::new([System.Net.Http.HttpMethod]::Post,'https://api.payplatform.cc/v2/payment-links')
    $msg.Headers.Add('X-MerchantId',$guid.ToString('D'))
    $msg.Headers.Add('X-Secret',$value)
    # Repeating this same operation on a timeout should not create multiple links.
    $msg.Headers.Add('Idempotency-Key',('fep-mods-support-rub-v1-'+$guid.ToString('N')))
    $body=New-SupportRequest
    $msg.Content=[System.Net.Http.StringContent]::new(($body | ConvertTo-Json -Compress),[Text.Encoding]::UTF8,'application/json')
    $res=$client.SendAsync($msg).GetAwaiter().GetResult()
    if ([int]$res.StatusCode -notin @(200,201)) {
        $errorText=$res.Content.ReadAsStringAsync().GetAwaiter().GetResult()
        if ($errorText -match 'LINK_UNAVAILABLE') {Write-Host 'Попроси менеджера Platega включить платёжные ссылки и многоразовый режим.'}
        elseif ([int]$res.StatusCode -in @(401,403)) {Write-Host 'Проверь данные магазина и доступ к платёжным ссылкам.'}
        else {Write-Host ('Platega не создала ссылку. HTTP '+[int]$res.StatusCode)}
        return
    }
    $response=$res.Content.ReadAsStringAsync().GetAwaiter().GetResult() | ConvertFrom-Json
    $url=Get-SupportAddress $response
    if ($url.Contains($value)) {throw 'Неверный ответ'}
    Write-Host 'Проверь получателя и поле суммы в браузере. Для подключения пришли только эту публичную ссылку.'
    Write-Output $url
} catch {
    Write-Host 'Получить подтверждённую ссылку не удалось. Проверь доступ к Platega, ключ и режим многоразовых ссылок. Не публикуй данные кабинета.'
} finally {
    if ($ptr -ne [IntPtr]::Zero) {[Runtime.InteropServices.Marshal]::ZeroFreeBSTR($ptr)}
    if ($null -ne $secret) {$secret.Dispose()}
    if ($null -ne $res) {$res.Dispose()}
    if ($null -ne $msg) {$msg.Dispose()}
    $client.Dispose()
    $value=$null
    $response=$null
    $errorText=$null
}
