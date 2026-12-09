---
name: web-scraping-com-agentes
description: >-
  Use antes de qualquer extração de dados da web (scraping, API escondida,
  sessão/login, anti-bot, proxy, CAPTCHA, pipeline de coleta): método do caminho
  mais barato, reconhecimento do alvo, request vs browser, bloqueios e relatório
  de entrega.
---
# Web scraping com agentes

Método completo de extração de dados da web, adaptado do artigo "Web scraping com agentes" de Gabriel Greco (@greco_dev, X, dez/2026). Vale para toda tarefa de coleta: site novo, API escondida, sessão, anti-bot, pipeline e entrega.

## Travas desta conta (valem por cima do texto abaixo)
- Qualquer gasto pago (proxy residencial/ISP/móvel, serviço de CAPTCHA como 2Captcha/CapSolver/Anti-Captcha, browser na nuvem) só depois de mostrar ao usuário o custo estimado em R$ (cotação do dia) e ele aprovar.
- CAPTCHA, 2FA ou verificação em login, cadastro ou compra de conta do próprio usuário: não resolver por serviço pago nem automatizar; parar e pedir que ele faça.
- Credenciais só no keyring/vault, nunca no código, no git ou no chat. Dado pessoal de terceiros fica fora do git.
- Antes de experimento que gasta muitas requisições (seção 4.5), dizer quantas vai gastar.

Agente: as instruções abaixo valem para toda tarefa de extração de dados da web. "Você" é você, o agente. "O usuário" é a pessoa que pediu a coleta. São seis partes: método, extração por HTTP, browser e sessão, bloqueios, pipeline, e limites e entrega. O código marcado como "rodado" foi executado antes da publicação; o que é esqueleto está marcado como esqueleto.
 
## Parte 1. Método
### 1.1 A regra que guia tudo
Use o caminho mais barato que entrega o dado certo.
Cada técnica mais pesada custa mais tempo, mais máquina, mais dinheiro e mais risco de bloqueio. Suba um degrau só depois de provar que o de baixo falhou. Provar significa rodar e ver a resposta; achar que não vai funcionar não vale como prova.
### 1.2 O contrato de coleta
Pergunte ao usuário, antes de escrever qualquer linha: quais campos, por nome; qual a abrangência; quantos registros são esperados (sem esse número não há como medir cobertura); se precisa de login; se é uma vez ou recorrente; formato e destino; e quais são os limites (orçamento, dado pessoal). Se ele já colou um cURL, use.
### 1.3 A escada da extração

| Degrau | Quando usar | Ferramenta | Custo | Risco de bloqueio |
|---|---|---|---|---|
| 1. API oficial ou download | A fonte já oferece o dado | requests, download direto | Quase zero | Nenhum |
| 2. API escondida ou JSON embutido | A página busca ou carrega um JSON | requests, httpx | Baixo | Baixo |
| 3. Impressão TLS de browser | 403 no Python, funciona no navegador | curl_cffi | Baixo | Baixo a médio |
| 4. Browser entrega a sessão | Cookie ou token só nasce num browser real | Playwright uma vez, depois HTTP | Médio | Médio |
| 5. Headless escutando a rede | A URL da API é montada pelo JavaScript | Playwright com `page.on("response")` | Alto | Médio a alto |
| 6. Automação completa | O dado só carrega depois de cliques | Playwright | Muito alto | Alto |
| 7. Proxies e unblockers | O site bloqueia ativamente | Proxy, unblocker gerenciado | Paga por uso | Gerenciado |

### 1.4 Reconhecimento do alvo
Gaste até cinco minutos procurando o dado pronto, nesta ordem:
robots.txt e sitemap.xml. O sitemap às vezes já é o inventário completo, e as linhas Disallow muitas vezes entregam caminhos de API.
Convenções de API, com Accept: application/json: /api, /api/v1, /openapi.json, /graphql, /wp-json/wp/v2/, /products.json.
O HTML que o servidor mandou, sem rodar JavaScript. Procure __NEXT_DATA__, self.__next_f.push (Next.js mais novo), __INITIAL_STATE__, __NUXT__ e application/ld+json. É comum a página inteira já estar num JSON embutido, às vezes como uma string JSON dentro de outro JSON, que pede dois parses. Procure também chaves e índices de busca de terceiros em atributos data-* ou em scripts (Algolia e similares): a busca costuma ficar em outro host, fora da proteção do site, e responde em JSON.
Arquivo estático e exportação. Links para .csv, .xlsx, .json, /exports/csv, /download. Muito site "interativo" baixa um arquivo só e desenha tudo no cliente.
Se nada disso entregar e você não tiver um browser, peça um cURL ao usuário, ancorado num valor que você viu na página:

```text
Na página aparece [valor exato]. Por favor:
1. Abra o DevTools (F12), aba Network, marque Preserve log.
2. Recarregue a página.
3. Use a busca da aba Network e cole [valor exato].
4. Na requisição que contém o valor: botão direito, Copy as cURL, e cole aqui.
```

Nunca peça "abre o DevTools e me manda um request". Sem um valor para procurar, o usuário não sabe qual requisição copiar. Com o cURL em mãos: reproduza literalmente em Python, remova headers um por um até sobrarem os obrigatórios, e descubra de onde vem cada valor dinâmico (token, cookie, ID de build). Se você não sabe renovar um valor, a coleta para de funcionar quando ele vencer.
### 1.5 Request ou browser: o teste que decide
Peça a página por HTTP e procure o valor esperado no texto da resposta.
Está lá: o dado vem no HTML. Use um parser.
Não está, mas há um JSON embutido num <script>: leia o JSON.
Não está em lugar nenhum: o JavaScript busca depois. Ache a chamada na aba Network.
O browser só entra depois de os três falharem, e mesmo assim só para descobrir a chamada ou obter a sessão. A coleta continua por HTTP.
 
## Parte 2. Extração por HTTP
### 2.1 A requisição
Uma sessão reutilizada, com timeout sempre e pausa aleatória entre pedidos desde o começo.
Headers coerentes entre si. Um User-Agent de Chrome com TLS de Python é a contradição mais fácil de detectar.
Referer e Origin quando a API exige. Muitas APIs internas devolvem 200 com lista vazia sem eles.
Olhe a URL final. Um redirect para /login ou para a home é uma falha disfarçada de sucesso.
Quando o mesmo pedido funciona no navegador e leva 403 no Python com headers idênticos, o bloqueio aconteceu antes do HTTP, no aperto de mão TLS. A correção é uma linha:

```python
from curl_cffi import requests

sessao = requests.Session(impersonate="chrome")
resp = sessao.get("https://alvo.example/api/produtos", timeout=30)
```

O curl_cffi envia o mesmo TLS e o mesmo HTTP/2 de um Chrome real, com a interface do requests.
### 2.2 Uma resposta 200 pode estar errada
Esse é o erro que mais custa caro em scraping, porque nada acusa. Página de login, de desafio e de manutenção voltam com status 200, e uma API pode voltar 200 com lista vazia. Por isso, valide pelo conteúdo: defina um marcador que só existe na resposta boa e confira em todas.
 
### 2.3 Coletor mínimo (rodado)
Para uma coleta única e simples, este script já aplica o essencial: impressão de browser, classificação pelo dado, backoff, bruto salvo antes do parse, .jsonl incremental, checkpoint e cobertura no fim. Foi rodado contra um sandbox público de testes.

```python
"""Coletor de referência: HTTP primeiro, bronze antes do parse, retomável."""
import hashlib
import json
import random
import time
from datetime import datetime, timezone
from pathlib import Path

from curl_cffi import requests

SAIDA = Path("dados")
BRONZE = SAIDA / "bronze"
REGISTROS = SAIDA / "registros.jsonl"
CHECKPOINT = SAIDA / "checkpoint.json"
BRONZE.mkdir(parents=True, exist_ok=True)

SINAIS_DE_DESAFIO = ("just a moment", "checking your browser", "captcha", "access denied")

class Bloqueado(Exception):
    """Resposta que não adianta repetir: pare, salve o estado e avise o humano."""

def classificar(resp, deve_conter: str) -> str:
    """O status sozinho não decide nada. Quem decide é o dado esperado estar lá."""
    if resp.status_code == 200 and deve_conter in resp.text:
        return "ok"
    if resp.status_code == 429:
        return "rate_limit"
    if resp.status_code >= 500 and resp.status_code != 503:
        return "erro_servidor"
    inicio = resp.text[:5000].lower()
    if any(sinal in inicio for sinal in SINAIS_DE_DESAFIO):
        return "desafio_anti_bot"
    if resp.status_code in (401, 403, 503):
        return "bloqueio"
    if resp.status_code == 200:
        return "200_sem_dado"
    return f"http_{resp.status_code}"

def espera(resp, tentativa: int) -> float:
    try:
        base = float(resp.headers.get("Retry-After", ""))
    except ValueError:
        base = 5 * 3**tentativa  # 5s, 15s, 45s
    return base + random.uniform(0, 2)

def salvar_bronze(url: str, resp) -> None:
    """A resposta como veio, antes de qualquer parse."""
    sha = hashlib.sha256(resp.content).hexdigest()
    (BRONZE / f"{sha[:16]}.body").write_bytes(resp.content)
    meta = {"url": url, "status": resp.status_code, "sha256": sha,
            "coletado_em": datetime.now(timezone.utc).isoformat()}
    with open(BRONZE / "_indice.jsonl", "a") as f:
        f.write(json.dumps(meta) + "\n")

def buscar(sessao, url: str, deve_conter: str, tentativas: int = 4, **kw):
    for n in range(tentativas):
        try:
            resp = sessao.get(url, timeout=30, **kw)
        except requests.RequestsError as erro:  # timeout, conexão caiu
            print(f"  rede: {erro}; tentando de novo")
            time.sleep(5 * 3**n)
            continue
        veredito = classificar(resp, deve_conter)
        print(f"GET {resp.url} -> {resp.status_code} {veredito} ({len(resp.content)} bytes)")
        if veredito == "ok":
            salvar_bronze(url, resp)
            return resp
        if veredito in ("rate_limit", "erro_servidor"):
            time.sleep(espera(resp, n))
            continue
        raise Bloqueado(f"{veredito} em {url}")
    raise Bloqueado(f"desisti depois de {tentativas} tentativas em {url}")

def main():
    sessao = requests.Session(impersonate="chrome")
    pagina = json.loads(CHECKPOINT.read_text())["proxima"] if CHECKPOINT.exists() else 1
    while pagina:
        resp = buscar(sessao, "https://quotes.toscrape.com/api/quotes",
                      deve_conter='"quotes"', params={"page": pagina})
        dados = resp.json()
        with open(REGISTROS, "a") as f:
            for item in dados["quotes"]:
                f.write(json.dumps(item, ensure_ascii=False) + "\n")
        pagina = pagina + 1 if dados["has_next"] else None
        CHECKPOINT.write_text(json.dumps({"proxima": pagina}))
        time.sleep(random.uniform(0.5, 1.5))

    linhas = [json.loads(l) for l in REGISTROS.read_text().splitlines()]
    unicos = {(l["author"]["name"], l["text"]) for l in linhas}
    print(f"cobertura: {len(linhas)} registros, {len(unicos)} únicos")

if __name__ == "__main__":
    main()
```

### 2.4 Parsing
Prefira, nesta ordem: a API em JSON, o JSON embutido na página, dados estruturados (ld+json), e só então seletores no HTML. Quando sobrar o HTML:
Um seletor para o contêiner repetido, e campos relativos a ele.
Seletor estável. Classe gerada (css-1x2y3z) muda a cada deploy. Prefira data-*, id ou a posição em relação a um rótulo de texto.
Campo ausente é None, e você registra quantos registros vieram sem cada campo.
Salve um exemplo como fixture e teste o parser contra ele.
### 2.5 Paginação e cobertura
Meça cobertura em toda coleta. Trazer 980 registros só é um bom resultado se você sabe que o total era 1.000.
Descubra o total antes: total, count na resposta, ou o "1.234 resultados" na página. Se a fonte mostrar totais diferentes entre si, registre todos e diga qual usou.
Não confie em "me dá tudo" (limit=999999). O servidor corta em silêncio no máximo dele.
Deduplique por um ID estável, e ordene por ID quando a API permitir: lista que muda durante a paginação repete e pula itens.
O teto invisível. Muitas buscas param de devolver resultados depois de 10 mil, mesmo com o total informando milhões, e sem erro. Saídas: exportação em massa; fatiar a busca por um filtro de baixa cardinalidade (ano, categoria, região) e somar as fatias; ou aceitar a amostra e dizer ao usuário qual é o limite.
Ao final de toda coleta, compare esperado, coletado, únicos e falhas. Se não bate, a coleta não terminou, e você diz isso ao usuário com o número.
 
## Parte 3. Browser e sessão
### 3.1 Quando abrir
Só nestes casos: o cookie ou token nasce de JavaScript; a URL da API é imprevisível; o dado só aparece depois de interação que você não consegue reproduzir por HTTP.
### 3.2 Escutar a rede (rodado)
Não leia o DOM. Capture o JSON que chega pela rede.

```python
from playwright.sync_api import sync_playwright

capturadas = []

def ao_responder(resp):
    if "/api/quotes" in resp.url and resp.ok:
        capturadas.append({"url": resp.url, "dados": resp.json()})

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.on("response", ao_responder)
    page.goto("https://quotes.toscrape.com/scroll", wait_until="networkidle")
    for _ in range(3):
        page.mouse.wheel(0, 20_000)
        page.wait_for_timeout(1_500)
    browser.close()

for c in capturadas:
    print(c["url"], len(c["dados"]["quotes"]), "citações")
```

Com URL, headers e corpo em mãos, volte ao HTTP e repita sem browser. Em site com anti-bot, o modo headless costuma ser bloqueado mesmo quando o curl_cffi passa; nesse caso use o browser com janela, como na seção 3.3.
### 3.3 Browser entrega a sessão, HTTP faz a coleta (esqueleto)
O browser passa pelo desafio ou login uma vez, você captura cookies e User-Agent, e a coleta em massa segue por HTTP.

```python
import tempfile
from playwright.sync_api import sync_playwright
from curl_cffi import requests

DESAFIO = "just a moment|um momento|verif|access denied|acesso negado"

def obter_sessao(url_entrada: str, marcador: str | None = None) -> dict:
    """marcador: seletor CSS de algo que só existe na página real. Sem ele, vale o título sair do desafio."""
    with sync_playwright() as p:
        contexto = p.chromium.launch_persistent_context(
            tempfile.mkdtemp(),                 # perfil limpo a cada tentativa
            channel="chrome", headless=False,   # Chrome instalado, com janela
            ignore_default_args=["--enable-automation"],
            args=["--disable-blink-features=AutomationControlled"],
        )
        page = contexto.new_page()
        page.goto(url_entrada, wait_until="domcontentloaded", timeout=60_000)
        assert page.evaluate("navigator.webdriver") is not True, "o browser ainda se declara automatizado"
        if marcador:
            page.wait_for_selector(marcador, timeout=90_000)
        else:
            page.wait_for_function(f"!/{DESAFIO}/i.test(document.title)", timeout=90_000)
        estado = {
            "cookies": {c["name"]: c["value"] for c in contexto.cookies()},
            "user_agent": page.evaluate("navigator.userAgent"),
            "expira_em": min((c["expires"] for c in contexto.cookies() if c["expires"] > 0), default=None),
        }
        contexto.close()
    return estado

estado = obter_sessao("https://alvo.example/busca", "div.resultado")
sessao = requests.Session(impersonate="chrome")
sessao.cookies.update(estado["cookies"])
sessao.headers["User-Agent"] = estado["user_agent"]
```

As duas linhas que mais pesam são ignore_default_args e args. Um Chrome aberto pelo Playwright se declara automatizado (navigator.webdriver vale true), e é isso que o desafio da Cloudflare detecta: com o sinal ligado a página fica presa em "Just a moment..." ou mostra a caixa "Verify you are human"; sem ele, o desafio costuma passar sozinho em poucos segundos. A caixa interativa, portanto, é sintoma de automação detectada. Antes de pedir um clique ao usuário, confira navigator.webdriver, tire um screenshot (a caixa fica num iframe e não aparece no texto da página) e tente de novo com perfil limpo. Só peça o clique humano se o desafio persistir com o sinal desligado, e enquanto ele não responde siga pelos outros caminhos da seção 4.7.
Se a espera estourar, a sessão não serve: trate como bloqueio e vá para a seção 4.7 em vez de coletar com ela.
O que mata esse padrão:
Impressão TLS diferente. O cookie foi emitido para um Chrome. Use curl_cffi com perfil da mesma família do browser que obteve o cookie.
IP diferente. A maioria dos sites amarra a sessão ao IP. Browser e HTTP saem pelo mesmo IP.
Validade. Leia o expires dos cookies e renove antes.
### 3.4 Login e expiração
Login e dois fatores são do usuário: abra o browser com janela, deixe-o entrar e capture o estado. Guarde o artefato da sessão, nunca a senha, e segredos só em variável de ambiente.
Detecte a expiração no meio da coleta: status 401; 403 com conteúdo de login; URL final contendo login; HTML onde devia vir JSON. Ao detectar, renove uma vez e repita a requisição. Se falhar de novo, o problema não é expiração: volte ao diagnóstico da seção 4.1.

| O que você vê | Causa provável | O que fazer |
|---|---|---|
| HTML onde devia ter JSON | Sessão expirou e houve redirect para o login | Renovar a sessão |
| JSON válido com lista vazia | Falta `Referer`, `Origin` ou um cookie de uma página anterior; ou um filtro padrão diferente | Comparar com o request do browser e achar o que falta |
| "Just a moment", "Checking your browser" | Desafio anti-bot | Parte 4 |
| Corpo idêntico em três respostas seguidas para URLs diferentes | Resposta em cache ou bloqueio silencioso | Parar e diagnosticar |
| Dado certo, mas preço ou idioma de outro país | Conteúdo por geolocalização | Proxy do país certo (seção 4.6) |

## Parte 4. Bloqueios e anti-bot
### 4.1 Diagnostique antes de agir
O mesmo status tem causas diferentes, e a correção de uma piora a outra. Olhe status, headers, cookies e os primeiros 5 KB do corpo.

| Sintoma | Causa | Correção |
|---|---|---|
| 429 com `Retry-After` | Limite de taxa | Desacelerar (seção 4.7). Não troque de IP |
| 403 com HTML de desafio | Anti-bot, quase sempre começando na camada TLS | curl_cffi, depois seção 4.2 |
| 403 que some ao trocar de rede | Bloqueio por IP ou por reputação da faixa | Proxy (seção 4.6) |
| 403 com "login" ou redirect para login | Sessão expirada | Seção 3.4 |
| 200 com CAPTCHA | Score de risco alto para a sua combinação de fingerprint, IP e ritmo | Experimento de variantes (seção 4.5) |
| 200 com dado vazio ou errado | Bloqueio silencioso | Seção 2.2 |
| 200 no começo, bloqueio depois de N requisições | Limite por IP ou por sessão, ou cookie de anti-bot que venceu | Medir N; renovar sessão; reduzir ritmo |

Teste que separa TLS de IP em dois minutos:
requests leva 403 e curl_cffi passa: era impressão TLS, e está resolvido.
Os dois levam 403 da sua rede, e curl_cffi passa por outra rede: é IP.
curl_cffi leva 403 em qualquer rede, e o browser passa: o site exige um cookie gerado por JavaScript.
Até o browser automatizado é bloqueado, e o browser normal do usuário passa: detecção de automação ou de comportamento.
curl_cffi se sai pior que o requests puro: alguns sensores pontuam a impressão de browser sem os client hints que um Chrome real manda como mais suspeita que um GET honesto de Python. Teste também o requests cru; a escada nem sempre sobe numa direção só.
Um 429 ou um 202 já na primeira requisição costuma ser o próprio veredito do sensor, não limite de taxa. Classifique pelo corpo (marcador de desafio) antes de aplicar backoff: esperar e repetir um bloqueio disfarçado de 429 é tempo jogado fora.
A regra da coerência. Tudo que você apresenta tem de contar a mesma história: User-Agent, client hints e impressão TLS da mesma família e versão; idioma e fuso compatíveis com o país do IP; a mesma identidade do começo ao fim da sessão. A exceção é o caso 5 acima: quando a identidade "coerente demais" pontua pior, o GET simples é o que passa.
### 4.2 Identifique o fornecedor
Descubra quem está na frente do site pelos cookies que a primeira resposta define. São sinais típicos; confirme no alvo. Cookie de fornecedor na resposta não significa bloqueio: se o dado veio, siga em frente e só volte aqui quando a resposta deixar de trazer o marcador.

| Fornecedor | Cookies | Outros sinais |
|---|---|---|
| Cloudflare | `__cf_bm`, `cf_clearance` | `cf-ray`, `cf-mitigated: challenge`, "Just a moment..." |
| Akamai Bot Manager | `_abck`, `bm_sz`, `ak_bmsc` | "Access Denied" com "Reference #18." |
| DataDome | `datadome` | `x-datadome`, `captcha-delivery.com` |
| HUMAN (PerimeterX) | `_px3`, `_pxvid` | Desafio "Press & Hold" |
| Kasada | (token em header) | `x-kpsdk-ct`, 429 na primeira requisição |
| Imperva | `incap_ses_*`, `reese84` | "Incapsula incident ID" |
| AWS WAF | `aws-waf-token` | `x-amzn-waf-action` |

Para todos vale a mesma ordem: (1) procurar uma fonte do mesmo dado que não passe pela proteção (API oficial, feed, sitemap, outro subdomínio); (2) HTTP com impressão de browser e headers coerentes; (3) sessão obtida num browser real e reutilizada por HTTP; (4) browser real fazendo a coleta; (5) unblocker gerenciado, com aprovação do usuário.
### 4.3 Cloudflare
Erro 1020: regra de firewall do site, por país, ASN ou caminho. Trocar de IP ou país resolve; técnica de fingerprint não.
Erro 1015: limite de taxa. Desacelere.
Erro 1010: a assinatura do seu cliente foi recusada. É fingerprint.
Caminho: curl_cffi com perfil recente de Chrome resolve a maior parte dos sites que só têm score por fingerprint. Se vier desafio, verifique se a API está em outro host ou rota com configuração mais leve. Se não, passe o desafio uma vez num browser real (o Chrome instalado na máquina, como no esqueleto da seção 3.3) e reaproveite o cf_clearance por HTTP. Se nem assim o cookie aparecer, o desafio está detectando a automação. Siga para a lista da seção 4.7.
O cf_clearance é amarrado ao IP e ao User-Agent que passaram o desafio. Trocar qualquer um dos dois invalida.
### 4.4 Akamai e os outros sensores
"Access Denied" na primeira requisição quase sempre vem da camada de rede (TLS, HTTP/2, ordem dos headers ou IP). O sensor raramente é a causa nesse ponto.
curl_cffi com perfil recente, HTTP/2 e headers na ordem do browser. Corrija isso antes de pensar em sensor.
Aqueça a sessão: visite a home e a listagem antes da API, na mesma sessão, para receber bm_sz, ak_bmsc e _abck. Muitas rotas passam só com esses cookies.
Se a rota exige _abck validado: obtenha num browser real (a página carrega, o sensor roda, o cookie muda) e reutilize por HTTP.
O que derruba a sessão: reusar o cookie com impressão TLS diferente da do browser que o gerou, trocar de IP no meio, e volume alto numa sessão só. Não tente gerar sensor_data na mão: dá mais manutenção que rodar o browser.
Os outros fornecedores da tabela 4.2 seguem a mesma lógica, mas cada um lê um sinal diferente e cede num ponto diferente. O que vem abaixo saiu de teste em site real, de um IP de datacenter sem proxy; é ponto de partida, não regra fixa, porque o mesmo fornecedor é calibrado site a site e muda com o tempo.
DataDome (cookie datadome, x-datadome, interstício captcha-delivery.com). Pontua forte por impressão TLS. Num varejista protegido, impersonate="firefox" passou do mesmo IP em que chrome e safari levaram 403 — qual perfil vence é empírico, então teste os três. E a busca da própria página, um índice de terceiros com chave pública no HTML, respondia fora do DataDome com o catálogo inteiro. Sem browser, sem proxy.
HUMAN (PerimeterX) (cookies _px3, _pxvid, desafio "Press & Hold"). Aqui a escada inverteu: o requests puro recebeu 200 com a listagem, enquanto curl_cffi levou 429 (o próprio bloqueio, não taxa) nos três perfis. É o caso 5 da seção 4.1 na prática. A caixa "Press & Hold" é sintoma de score alto; corrija a identidade e o ritmo antes de cogitá-la, e nunca automatize o segura-e-arrasta.
Imperva (Incapsula) (cookies incap_ses_*, visid_incap_*, headers x-cdn: Imperva, x-iinfo). Confirmar o fornecedor não quer dizer que ele bloqueia: no alvo testado os cookies apareciam, mas todo o conteúdo público vinha 200 no requests puro. Modo monitoramento, exatamente a ressalva da seção 4.2.
AWS WAF (cookie aws-waf-token, header x-amzn-waf-action). Cuidado para não confundir com CloudFront (x-amz-cf-id, via: CloudFront), que é CDN e não desafia: o sinal de WAF só aparece onde o challenge está ligado. Onde estava, respondeu 202 com action: challenge ao requests e aos três perfis de curl_cffi — desafio JavaScript silencioso, que só um browser real resolve e que troca de IP nenhuma corrige. O dado veio pela porta alternativa: uma API em outro host, fora do WAF.
Em nenhum dos quatro o proxy residencial era necessário: os bloqueios eram de fingerprint ou de JavaScript, não de reputação de IP. Proxy corrige IP (seção 4.6); gastar banda residencial num bloqueio de fingerprint é pagar pela conta errada. E em todos a saída mais barata foi a mesma: a porta alternativa da seção 4.7 — busca de terceiros, API em outro host, sitemap — quase sempre existe e quase nunca está atrás do sensor.
### 4.5 CAPTCHA
CAPTCHA aparece quando o seu score de risco está alto, e esse score depende da combinação que você apresenta (impressão TLS, headers, IP, sessão, ritmo). Trocar a combinação costuma derrubar a taxa de "toda requisição" para "quase nunca". Por isso a ordem é medir, variar e só depois pagar para resolver.

| Dimensão | Variantes a testar |
|---|---|
| Perfil de impressão | `chrome`, `safari`, `firefox`, versões diferentes, perfil móvel (`safari_ios`, `chrome_android`) |
| Tipo de IP | Sem proxy, datacenter, residencial, ISP, móvel |
| Conjunto de headers | Só o do `impersonate`; o conjunto exato copiado do browser; com e sem `Referer`; `Accept-Language` compatível com o país do IP |
| Aquecimento da sessão | Direto na URL alvo; passando antes pela home e pela listagem |
| Ritmo | 1 requisição a cada 5 s, 2 s, 1 s, 0,5 s |

Linha de base. A combinação mais barata (HTTP, perfil Chrome, sem proxy), medida com pelo menos 40 requisições, classificando cada resposta pelo conteúdo.
Uma dimensão por vez. Troque uma, meça com a mesma amostra, e só adote com diferença fora do ruído: com 40 requisições, 5 CAPTCHAs contra 8 ainda é ruído.
Acumule as vencedoras e confirme a combinação final no ritmo real de coleta.
Diga ao usuário antes quantas requisições o experimento vai gastar. Se a taxa caiu para poucos por cento, descarte a sessão que recebeu o CAPTCHA e abra outra. Se continua alta, a saída é um serviço pago de resolução (2Captcha, CapSolver, Anti-Captcha): leve ao usuário o tipo de CAPTCHA, a taxa medida, o volume previsto e a conta. CAPTCHA que protege ação de conta (entrar, cadastrar, comprar) você não automatiza.
### 4.6 Proxies
Proxy é a correção para problema de IP: faixa bloqueada, limite por IP, geo-bloqueio. Não corrige fingerprint, sessão nem ritmo.

| Tipo | O que é | Risco de detecção | Custo | Use quando |
|---|---|---|---|---|
| Datacenter | IP de servidor | Alto: as faixas são conhecidas | Baixo, por GB ou por IP | Site sem proteção, download em massa |
| ISP (residencial estático) | IP residencial fixo | Baixo | Médio, por IP | Sessão longa que precisa de IP estável |
| Residencial rotativo | IP de conexão doméstica | Baixo | Alto, por GB | Site com proteção, geo-segmentação |
| Móvel | IP de operadora | Muito baixo | O mais alto | Último recurso de IP |

Rotativo ou sticky. Rotativo troca de IP a cada requisição: bom para requisições independentes e sem cookie. Sticky mantém o mesmo IP por minutos: obrigatório quando há cookie de sessão, token CSRF ou cookie de anti-bot amarrado ao IP.
Zyte, Bright Data, Oxylabs, Smartproxy, IPRoyal e Webshare vendem proxy, e os três primeiros também têm API de desbloqueio gerenciada, que é a saída para alvo hostil. Pergunte ao usuário qual ele já tem e peça a URL por variável de ambiente. A métrica de decisão é custo por registro válido: proxy barato com 40% de bloqueio sai mais caro que um serviço gerenciado com 99% de sucesso. Apresente a conta e nunca contrate nada sozinho.
### 4.7 Rate limit e o que fazer quando trava
429 é limite de taxa. Reduza o ritmo em vez de trocar de IP. Respeite o Retry-After; sem ele, backoff exponencial com jitter e um número fixo de tentativas.
Bloqueio é um diagnóstico, e a tarefa continua. Você só termina com o dado na mão ou depois de ter testado todos os caminhos abaixo. Guarde o checkpoint, mude uma variável por vez, anote o resultado de cada tentativa e siga para a próxima:
Outra porta para o mesmo dado. API do app mobile, subdomínio (api., m., www2.), feed, sitemap, busca de terceiros embutida na página, endpoint de exportação, versão antiga da rota (/v1 quando a /v2 está protegida). A proteção raramente cobre todas igualmente.
Outra identidade. Outro perfil de impersonate, headers copiados de uma requisição real do browser, sessão nova começando pela home, Chrome instalado no lugar do Chromium embutido, sem os sinais de automação (esqueleto da seção 3.3).
Outro ritmo. Menos requisições por minuto, intervalos irregulares, outro horário.
Outro ponto de entrada. Se a listagem bloqueia, tente a página de detalhe, a busca, a categoria, a paginação por outro parâmetro.
Outra fonte. O mesmo dado costuma existir em agregador, marketplace, portal de dados abertos ou site parceiro.
Repetir a mesma requisição esperando resposta diferente não conta como tentativa. Só leve o problema ao usuário quando o que falta depende dele (dinheiro para proxy ou unblocker, uma credencial, um clique humano), e chegue com a proposta pronta: o que foi testado, o que falta, quanto custa. Enquanto ele não responde, continue nos caminhos que não dependem dele.
 
## Parte 5. Pipeline
Quando a coleta passa a rodar todo dia, ela precisa de estrutura de pipeline para o dado continuar chegando certo.
### 5.1 Arquitetura medalhão

| Camada | Conteúdo | Esquema | Mutabilidade |
|---|---|---|---|
| **Bronze** | O que a fonte devolveu, como veio: JSON, HTML, linha de CSV, PDF. Mais os metadados de captura | Uma linha por registro da fonte, payload inteiro numa coluna | Só acrescenta. Nunca edita |
| **Silver** | O bronze normalizado: datas convertidas, tipos, texto limpo, duplicatas resolvidas, tabela de rejeitados | Esquema tipado, uma linha por registro lógico | Reconstruído a partir do bronze |
| **Gold** | Agregações, cruzamentos entre fontes, métricas, séries | O que o consumidor precisa | Reconstruído a partir do silver |

Bronze primeiro porque o site muda e parser tem bug: com o bruto guardado, você corrige e refaz o silver sem recoletar. O bronze guarda source, source_record_id, content_hash, fetched_at, run_id, source_url e o payload inteiro. O mesmo registro sem mudança é ignorado; registro alterado vira linha nova.
Nunca transforme em silêncio. Se o usuário pediu CSV, a primeira entrega é o bronze em CSV, com os nomes originais.
Silver valida. O que falha vai para uma tabela de rejeitados, com o erro e o payload. Assim o registro rejeitado fica fora do silver sem se perder.
### 5.2 Incremental e retomada
Idempotência. Rodar duas vezes seguidas não duplica nada. Carregue os IDs conhecidos no começo e pule o mais cedo possível.
Janela de revisão. Registros mudam depois de publicados. Recolete sempre os últimos N dias.
Checkpoint. Grave o dado antes do checkpoint. Em bloqueio, salve e troque de abordagem (seção 4.7) antes de retomar; em 429, espere e continue.
Concorrência só com aprovação do usuário, de 2 a 5 simultâneos por host, e uma sessão curl_cffi por thread.
### 5.3 Tratamento de erros

| Classe | Exemplos | Tratamento |
|---|---|---|
| Transitório | Timeout, conexão caída, 500, 502, 504, 429 | Repetir com backoff e jitter, número fixo de tentativas |
| Sessão | 401, redirect para login, HTML no lugar de JSON | Renovar a sessão **uma vez** e repetir |
| Bloqueio | 403, desafio, CAPTCHA, 200 sem dado em sequência | Não repetir. Salvar checkpoint, parar, diagnosticar, avisar |
| Dado | Campo ausente, tipo inesperado, JSON inválido | Bronze entra, silver rejeita. A coleta segue |
| Fatal | Credencial ausente, disco cheio, configuração errada | Falhar na hora, antes de gastar requisição |

Retry tem orçamento por requisição e por rodada. N respostas de bloqueio seguidas interrompem a rodada com aquela configuração, porque insistir do mesmo jeito só queima IP e sessão. Retome do checkpoint com outra abordagem. Não use except: pass em volta de um parse.
### 5.4 Observabilidade e orquestração
Ao fim de cada rodada, compare com a anterior e alerte uma pessoa quando: vieram zero registros; o volume caiu mais de 30%; um campo que vinha preenchido passou a vir nulo; a taxa de rejeição subiu. Escolha de um a três registros canário, que você sabe que existem: se o canário não vier, a rodada falha antes de gravar.
Para agendar, o pipeline precisa de um comando só, idempotência, código de saída honesto e trava contra execução sobreposta. Uma coleta numa máquina: cron. Várias, com dependências, retry e alerta: um orquestrador (Prefect, Airflow), com cada camada virando uma tarefa. Pergunte ao usuário onde isso vai rodar antes de criar qualquer infraestrutura.
### 5.5 Dado em fluxo
Cotações, placares e painéis ao vivo chegam por WebSocket ou Server-Sent Events, visíveis na aba Network. Antes de montar um consumidor, confirme que o usuário precisa do fluxo: se o atraso aceitável é de cinco minutos, um polling com If-None-Match ou ?updated_after= é mais simples e mais robusto. Se precisa: grave a mensagem bruta antes de qualquer parse, trate reconexão como o caso normal, retome de onde parou (Last-Event-ID ou número de sequência) e deduplique no silver.
 
## Parte 6. Limites e entrega
### 6.1 Antes de dizer "terminei"
Feche toda coleta respondendo ao usuário, sem ele pedir:
Cobertura: esperado, coletado, únicos, falhas.
Lacunas: que campo ou fatia faltou, e por quê.
Não validado: o que você reportou como funcionando sem testar de ponta a ponta.
Suposições: o que você tomou como certo.
Validade: o que quebra com o tempo (ID de build, sessão, layout).
Um "concluído com sucesso" precisa vir acompanhado desses itens.
