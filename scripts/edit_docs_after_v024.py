import pathlib

ROOT = pathlib.Path("/home/agentes/agentes/securo/alcione-38f338d3/repos/securo-finance/securo-docs/content/docs")

EN_FRONTEND_ROW = "| `FRONTEND_DIST_PATH` | none | Off by default. Point it at a built frontend (the `dist` folder from `npm run build`) and the backend serves the app itself on its own port, without the frontend container. Health checks should then use `/api/health` |\n"
PT_FRONTEND_ROW = "| `FRONTEND_DIST_PATH` | nenhum | Desligado por padrão. Aponte para um frontend já compilado (a pasta `dist` do `npm run build`) e o próprio backend serve o app na porta dele, sem o container do frontend. Os health checks passam a usar `/api/health` |\n"

EN_ROWS = (
    "| `WEB_CONCURRENCY` | `1` | API processes in `docker-compose.prod.yml`. One process handles one request's work at a time, so many people opening the dashboard together wait in line: 20 at once took 2.3 s at p95 with one process and 0.55 s with four. Each process keeps its own database pool, so the API can open up to `WEB_CONCURRENCY` × (`DB_POOL_SIZE` + `DB_MAX_OVERFLOW`) connections; keep that, plus Celery's, under the database's `max_connections` (100 by default). Each process also takes its own memory |\n"
    "| `DB_JIT` | `off` | PostgreSQL JIT compilation. The bundled database starts with it off, and the API also turns it off on its own connections, so a database created before this setting, or one outside Compose, gets the same. Set `on` to get the PostgreSQL default back on both |\n"
)
PT_ROWS = (
    "| `WEB_CONCURRENCY` | `1` | Processos da API no `docker-compose.prod.yml`. Um processo cuida do trabalho de uma requisição por vez, então muita gente abrindo o dashboard junto espera na fila: 20 de uma vez levaram 2,3 s no p95 com um processo e 0,55 s com quatro. Cada processo tem o seu próprio pool de conexões, então a API pode abrir até `WEB_CONCURRENCY` × (`DB_POOL_SIZE` + `DB_MAX_OVERFLOW`) conexões; mantenha isso, somado às do Celery, abaixo do `max_connections` do banco (100 por padrão). Cada processo também ocupa a sua própria memória |\n"
    "| `DB_JIT` | `off` | Compilação JIT do PostgreSQL. O banco embutido já sobe com ela desligada, e a API também a desliga nas próprias conexões, então um banco criado antes dessa configuração, ou fora do Compose, fica igual. Defina `on` para voltar ao padrão do PostgreSQL nos dois |\n"
)

EN_CHAT_OLD = "You can switch agents, start a new conversation, or browse recent ones from the panel header.\n"
EN_CHAT_NEW = (
    "You can switch agents, start a new conversation, or browse recent ones from the panel header.\n\n"
    "Click **Open as floating window** in the header to pop the chat out of the side panel into a window you drag by its header (or move with the arrow keys on its grip), and **Dock to the side** to put it back. The browser remembers the mode and where the window was. On phones the chat stays a panel.\n\n"
    "While the agent works, a status line says whether it is thinking or what it is doing (\"Checking your accounts…\", \"Looking through your transactions…\"). The tools a reply used fold into one **Tool calls** line that opens on click to show each call's arguments and result, also in conversations you reopen. Suggestions the agent proposes stay visible as cards.\n"
)
PT_CHAT_OLD = "Você pode trocar de agente, iniciar uma nova conversa ou navegar pelas recentes a partir do cabeçalho do painel.\n"
PT_CHAT_NEW = (
    "Você pode trocar de agente, iniciar uma nova conversa ou navegar pelas recentes a partir do cabeçalho do painel.\n\n"
    "Clique em **Abrir como janela flutuante** no cabeçalho para tirar o chat do painel lateral e abri-lo numa janela que você arrasta pelo cabeçalho (ou move com as setas do teclado na alça), e em **Fixar na lateral** para devolvê-lo. O navegador lembra o modo e onde a janela estava. No celular o chat continua como painel.\n\n"
    "Enquanto o agente trabalha, uma linha de status diz se ele está pensando ou o que está fazendo (\"Consultando suas contas…\", \"Olhando suas transações…\"). As ferramentas que uma resposta usou se juntam numa linha **Chamadas de ferramenta**, que abre com um clique e mostra os argumentos e o resultado de cada chamada, também nas conversas que você reabre. As sugestões que o agente propõe continuam visíveis como cartões.\n"
)

EN_K8S_OLD = "With your own database, set `jit = off` there instead |"
EN_K8S_NEW = "The API sends the same value on its own connections; with your own database, also set `jit = off` there to cover its other clients |"
PT_K8S_OLD = "Com banco próprio, defina `jit = off` lá |"
PT_K8S_NEW = "A API envia o mesmo valor nas próprias conexões; com banco próprio, defina também `jit = off` lá para cobrir os outros clientes |"

EDITS = [
    ("en/deployment/docker.mdx", EN_FRONTEND_ROW, EN_FRONTEND_ROW + EN_ROWS),
    ("pt-BR/deployment/docker.mdx", PT_FRONTEND_ROW, PT_FRONTEND_ROW + PT_ROWS),
    ("en/features/agents.mdx", EN_CHAT_OLD, EN_CHAT_NEW),
    ("pt-BR/features/agents.mdx", PT_CHAT_OLD, PT_CHAT_NEW),
    ("en/deployment/kubernetes.mdx", EN_K8S_OLD, EN_K8S_NEW),
    ("pt-BR/deployment/kubernetes.mdx", PT_K8S_OLD, PT_K8S_NEW),
]

for rel, old, new in EDITS:
    path = ROOT / rel
    text = path.read_text(encoding="utf-8")
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"{rel}: expected 1 match, found {count}")
    path.write_text(text.replace(old, new), encoding="utf-8")
    print("edited", rel)
