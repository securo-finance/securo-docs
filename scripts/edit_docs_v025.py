import sys

ROOT = "/home/agentes/agentes/securo/alcione-38f338d3/repos/securo-finance/securo-docs/content/docs/"


def rep(path, old, new):
    p = ROOT + path
    s = open(p, encoding="utf-8").read()
    n = s.count(old)
    if n != 1:
        sys.exit(f"{path}: expected 1 match, got {n}: {old[:60]!r}")
    open(p, "w", encoding="utf-8").write(s.replace(old, new))


# ---------- Docker: Updating to v0.25.0 ----------
rep("en/deployment/docker.mdx", "add `working_dir: /app` to `migrate`, `backend`, `celery-worker` and `celery-beat`\n\n## Monitoring",
    "add `working_dir: /app` to `migrate`, `backend`, `celery-worker` and `celery-beat`\n\n"
    "### Updating to v0.25.0\n\n"
    "- **The API turns PostgreSQL JIT off on its own connections,** so a database created before v0.23.0 gets the same speed-up as a new one. `DB_JIT=on` brings the PostgreSQL default back on both\n"
    "- **`docker-compose.prod.yml` reads `WEB_CONCURRENCY`** (default `1`) to run more API processes. Each one keeps its own database pool, so keep `WEB_CONCURRENCY` × (`DB_POOL_SIZE` + `DB_MAX_OVERFLOW`) under the database's `max_connections` (see [Other Tuning Knobs](#other-tuning-knobs))\n"
    "- **A new account starts with a short conversation** instead of the language dialog and the sidebar tour (see [First Launch](/docs/getting-started/first-launch)). Accounts that already exist are not affected\n"
    "- **The Compose files and the Helm chart pass the Pluggy webhook settings** to the containers. If you keep your own compose file and want the [webhook](/docs/features/bank-sync/pluggy#webhook-optional), add `PLUGGY_WEBHOOK_SECRET`, `PLUGGY_WEBHOOK_SECRET_PREVIOUS` and `PLUGGY_WEBHOOK_ROTATING` to the backend's environment\n\n"
    "## Monitoring")

rep("pt-BR/deployment/docker.mdx", "adicione `working_dir: /app` em `migrate`, `backend`, `celery-worker` e `celery-beat`\n\n## Monitoramento",
    "adicione `working_dir: /app` em `migrate`, `backend`, `celery-worker` e `celery-beat`\n\n"
    "### Atualizando para a v0.25.0\n\n"
    "- **A API desliga o JIT do PostgreSQL nas próprias conexões,** então um banco criado antes da v0.23.0 ganha a mesma aceleração de um banco novo. `DB_JIT=on` traz o padrão do PostgreSQL de volta nos dois\n"
    "- **O `docker-compose.prod.yml` lê `WEB_CONCURRENCY`** (padrão `1`) para rodar mais processos da API. Cada um mantém o próprio pool de conexões, então mantenha `WEB_CONCURRENCY` × (`DB_POOL_SIZE` + `DB_MAX_OVERFLOW`) abaixo do `max_connections` do banco (veja [Outros ajustes](#outros-ajustes))\n"
    "- **Uma conta nova começa com uma conversa curta** no lugar da escolha de idioma e do tour pela barra lateral (veja [Primeira Inicialização](/pt-BR/docs/getting-started/first-launch)). Contas que já existem não mudam\n"
    "- **Os arquivos do Compose e o chart do Helm repassam as configurações do webhook da Pluggy** para os containers. Se você mantém um compose próprio e quer o [webhook](/pt-BR/docs/features/bank-sync/pluggy#webhook-opcional), adicione `PLUGGY_WEBHOOK_SECRET`, `PLUGGY_WEBHOOK_SECRET_PREVIOUS` e `PLUGGY_WEBHOOK_ROTATING` ao ambiente do backend\n\n"
    "## Monitoramento")

# ---------- Pluggy webhook ----------
rep("en/features/bank-sync/pluggy.mdx", "\n## Reconnecting\n",
    "\n## Webhook (Optional)\n\n"
    "Without a webhook, Securo syncs Pluggy connections on its hourly schedule. With a licensed Pluggy account, Pluggy can instead tell Securo when something changed, and the connection syncs right away. Your instance must be reachable from the internet over HTTPS for this.\n\n"
    "1. In the [Pluggy Dashboard](https://dashboard.pluggy.ai), open your application and go to **Webhooks**\n"
    "2. Point a webhook at `https://<your domain>/api/webhooks/pluggy`\n"
    "3. Choose **Generate signing secret** and put it in `.env`:\n\n"
    "```bash\nPLUGGY_WEBHOOK_SECRET=whsec_...\n```\n\n"
    "4. Apply it with `docker compose up -d` (`docker compose restart` keeps the old values). On Kubernetes, the same value is `secret.pluggyWebhookSecret` in the Helm chart\n\n"
    "With the secret empty, the default, the route doesn't exist. Every notification is checked against its signature, and repeated or other clients' events are dropped. A notification only queues work: a sync when an item is created or updated, and a fresh read of the item's status from Pluggy's API on errors, pending MFA or deletion. While the webhook is on, the hourly job still asks Pluggy to refresh each item once a day, so a connector without auto-sync keeps updating.\n\n"
    "### Rotating the Secret\n\n"
    "Pluggy signs with the new secret as soon as you regenerate it and never retries a notification answered with 401, so rotate in this order, applying `.env` after each step:\n\n"
    "1. Set `PLUGGY_WEBHOOK_ROTATING=true`: a signature that doesn't verify now answers 503, which Pluggy retries\n"
    "2. Choose **Regenerate** in the Pluggy Dashboard and copy the new secret\n"
    "3. Put the new secret in `PLUGGY_WEBHOOK_SECRET` and the old one in `PLUGGY_WEBHOOK_SECRET_PREVIOUS`. The retried notifications now verify\n"
    "4. A few minutes later, empty `PLUGGY_WEBHOOK_SECRET_PREVIOUS` and set `PLUGGY_WEBHOOK_ROTATING=false`, so a bad signature is refused with 401 again\n\n"
    "## Reconnecting\n")

rep("pt-BR/features/bank-sync/pluggy.mdx", "\n## Reconectando\n",
    "\n## Webhook (opcional)\n\n"
    "Sem webhook, o Securo sincroniza as conexões da Pluggy no agendamento de hora em hora. Com uma conta licenciada da Pluggy, ela pode avisar o Securo quando algo mudou, e a conexão sincroniza na hora. Para isso, sua instância precisa estar acessível pela internet via HTTPS.\n\n"
    "1. No [Pluggy Dashboard](https://dashboard.pluggy.ai), abra sua aplicação e vá em **Webhooks**\n"
    "2. Aponte um webhook para `https://<seu domínio>/api/webhooks/pluggy`\n"
    "3. Escolha **Generate signing secret** e coloque o segredo no `.env`:\n\n"
    "```bash\nPLUGGY_WEBHOOK_SECRET=whsec_...\n```\n\n"
    "4. Aplique com `docker compose up -d` (`docker compose restart` mantém os valores antigos). No Kubernetes, o mesmo valor é `secret.pluggyWebhookSecret` no chart do Helm\n\n"
    "Com o segredo vazio, que é o padrão, a rota não existe. Cada notificação é conferida pela assinatura, e eventos repetidos ou de outros clientes são descartados. Uma notificação só coloca trabalho na fila: uma sincronização quando um item é criado ou atualizado, e uma nova leitura do status do item na API da Pluggy em caso de erro, MFA pendente ou exclusão. Com o webhook ligado, a rotina de hora em hora ainda pede à Pluggy que atualize cada item uma vez por dia, para que um conector sem auto-sync continue atualizando.\n\n"
    "### Trocando o segredo\n\n"
    "A Pluggy assina com o segredo novo assim que você o regenera e nunca reenvia uma notificação respondida com 401, então troque nesta ordem, aplicando o `.env` depois de cada passo:\n\n"
    "1. Defina `PLUGGY_WEBHOOK_ROTATING=true`: uma assinatura que não confere passa a responder 503, que a Pluggy tenta de novo\n"
    "2. Escolha **Regenerate** no Pluggy Dashboard e copie o segredo novo\n"
    "3. Coloque o segredo novo em `PLUGGY_WEBHOOK_SECRET` e o antigo em `PLUGGY_WEBHOOK_SECRET_PREVIOUS`. As notificações reenviadas passam a conferir\n"
    "4. Alguns minutos depois, esvazie `PLUGGY_WEBHOOK_SECRET_PREVIOUS` e defina `PLUGGY_WEBHOOK_ROTATING=false`, para que uma assinatura errada volte a ser recusada com 401\n\n"
    "## Reconectando\n")

# ---------- First launch: conversation instead of the tour ----------
rep("en/getting-started/first-launch.mdx", "description: Create your admin account, see what Securo sets up for you, and take the guided tour.",
    "description: Create your admin account, see what Securo sets up for you, and answer a short first conversation.")
rep("en/getting-started/first-launch.mdx",
    "## The Guided Tour\n\nAfter setup you land on the [Dashboard](/docs/features/dashboard) and a short six-step tour points out the essentials: the sidebar navigation, the dashboard itself, accounts, transactions, file import, and categories. You can skip it at any point, it exists purely to orient you.\n",
    "## A Short First Conversation\n\n"
    "After setup, Securo opens on its logo and a welcome, then asks a few questions you answer with a tap: your name (skipped when the account already has one), who the workspace is for, what you hope Securo helps with, and where your numbers come from. You can skip it at any point.\n\n"
    "The answers shape the **first steps** card on the [Dashboard](/docs/features/dashboard): it numbers the steps and puts the next one first, with a **Start** button. A couple, a family, or a business where several people spend also gets a step to [invite them](/docs/features/workspaces). Picking a business from a personal workspace takes you to your business workspace, or opens one.\n\n"
    "If the workspace has an agent for the [global chat](/docs/features/agents#the-global-chat), you can also answer in a sentence of your own, and the agent may ask one follow-up question. When the conversation ends, the chat opens with the agent's first look at your own numbers, and the goal or budget it suggests comes as proposals you apply in one click.\n\n"
    "Every new account gets this conversation, including people who sign up later. Accounts created before v0.25.0 don't see it.\n")
rep("en/getting-started/first-launch.mdx", "## After the Tour\n", "## What to Do Next\n")
rep("en/getting-started/installation.mdx", "to create your admin account, take the guided tour, and start tracking.",
    "to create your admin account, answer the first conversation, and start tracking.")

rep("pt-BR/getting-started/first-launch.mdx", "description: Crie sua conta de administrador, veja o que o Securo configura para você e faça o tour guiado.",
    "description: Crie sua conta de administrador, veja o que o Securo configura para você e responda uma conversa curta de boas-vindas.")
rep("pt-BR/getting-started/first-launch.mdx",
    "## O Tour Guiado\n\nDepois da configuração você chega ao [Dashboard](/pt-BR/docs/features/dashboard) e um tour rápido de seis passos aponta o essencial: a navegação lateral, o próprio dashboard, contas, transações, importação de arquivos e categorias. Dá para pular a qualquer momento, ele existe só para orientar.\n",
    "## Uma Conversa Curta de Boas-vindas\n\n"
    "Depois da configuração, o Securo abre com o logo e uma mensagem de boas-vindas, e então faz algumas perguntas que você responde com um toque: seu nome (pulado quando a conta já tem um), para quem é o workspace, como você espera que o Securo ajude e de onde vêm os seus números. Dá para pular a qualquer momento.\n\n"
    "As respostas montam o cartão de **primeiros passos** no [Dashboard](/pt-BR/docs/features/dashboard): ele numera os passos e põe o próximo em primeiro, com um botão **Começar**. Um casal, uma família ou uma empresa em que várias pessoas gastam ganha também um passo para [convidá-las](/pt-BR/docs/features/workspaces). Escolher empresa a partir de um workspace pessoal leva você ao seu workspace empresarial, ou abre um.\n\n"
    "Se o workspace tem um agente para o [chat global](/pt-BR/docs/features/agents#o-chat-global), você também pode responder com uma frase sua, e o agente pode fazer uma pergunta a mais. Quando a conversa termina, o chat abre com o primeiro olhar do agente sobre os seus números, e a meta ou o orçamento que ele sugere chegam como propostas que você aplica com um clique.\n\n"
    "Toda conta nova passa por essa conversa, inclusive quem se cadastra depois. Contas criadas antes da v0.25.0 não a veem.\n")
rep("pt-BR/getting-started/first-launch.mdx", "## Depois do Tour\n", "## Próximos Passos\n")
rep("pt-BR/getting-started/installation.mdx", "para criar sua conta de administrador, fazer o tour guiado e começar a acompanhar.",
    "para criar sua conta de administrador, responder a conversa de boas-vindas e começar a acompanhar.")

# ---------- Agents: routines, memory, opening pages, bubbles ----------
EN_ROUTINES_MEMORY = (
    "## Routines\n\n"
    "A routine is work an agent does on its own, on a schedule: what to check, with what goal, and when it is worth telling you. Create one with **New routine** on the agent's **Routines** tab, or ask the agent in the chat to set one up: it proposes it as a card, and nothing exists until you apply it. A routine runs every few hours, every day, on chosen weekdays, every month, or once, at times read in the workspace's timezone.\n\n"
    "Each run happens as the person who set the routine up, in a conversation of its own, and reads the routine's last reports to tell news apart. Under **Report**, pick **Only when there is something new** or **Every time**. A report arrives as a [notification](/docs/features/notifications) and opens on the **Routines** tab, where **Ask about this** carries it on as an ordinary conversation and **Run now** starts a run right away. From the chat, the agent can also list routines, read their reports, and propose to change, pause, remove or run one.\n\n"
    "A routine runs one at a time, a run that takes longer than 10 minutes fails, and five failures pause the routine, as does its creator leaving the workspace. An agent can have up to twenty routines. Runs use the Celery worker and beat the stack already has, with nothing else to set.\n\n"
    "## Memory\n\n"
    "Agents remember what they learn in conversations: your pay day, your employer, how you like answers. Alongside the first answer of a turn, a short call to the agent's own model reads your message and says what to add, update or forget. The agent itself has no memory tool, so a page or document a tool brings in can't plant an entry. Each save shows in the chat as one line (**Remembered:**, **Updated:** or **Forgot:**) with **Undo**.\n\n"
    "Facts **about you** are yours alone: only you see them, they are used only in your conversations, and they are deleted with your account. General entries are read by everyone in the workspace, and by every agent unless kept for one (\"with you, be blunt\"). The **Memory** section of the agent's **Knowledge** tab lists, adds, edits and forgets entries, moves them between agents, and turns memory off for that agent with **Remember across conversations**.\n\n"
    "Memory holds up to 40 entries and 4,000 characters, counting every agent's, and the chat says when it is full. Secrets such as a PIN are not saved. Routines read memory but learn nothing.\n\n"
    "## Chatting with an Agent\n")
rep("en/features/agents.mdx", "## Chatting with an Agent\n", EN_ROUTINES_MEMORY)

PT_ROUTINES_MEMORY = (
    "## Rotinas\n\n"
    "Uma rotina é um trabalho que o agente faz sozinho, num horário: o que conferir, com que objetivo e quando vale a pena avisar você. Crie uma com **Nova rotina** na aba **Rotinas** do agente, ou peça no chat para o agente montar uma: ele a propõe como um cartão, e nada existe até você aplicar. Uma rotina roda a cada algumas horas, todo dia, em dias da semana escolhidos, todo mês ou uma vez só, em horários lidos no fuso do workspace.\n\n"
    "Cada execução acontece como a pessoa que criou a rotina, numa conversa própria, e lê os últimos relatórios da rotina para separar o que é novidade. Em **Relatório**, escolha **Só quando houver novidade** ou **Toda vez**. O relatório chega como [notificação](/pt-BR/docs/features/notifications) e abre na aba **Rotinas**, onde **Perguntar sobre isso** continua o assunto como uma conversa normal e **Executar agora** começa uma execução na hora. Pelo chat, o agente também lista as rotinas, lê os relatórios e propõe mudar, pausar, remover ou rodar uma.\n\n"
    "Cada rotina roda uma execução por vez, uma execução que passa de 10 minutos falha, e cinco falhas pausam a rotina, assim como a saída de quem a criou do workspace. Um agente pode ter até vinte rotinas. As execuções usam o worker e o beat do Celery que a stack já tem, sem nada a mais para configurar.\n\n"
    "## Memória\n\n"
    "Os agentes lembram o que aprendem nas conversas: o dia do seu pagamento, onde você trabalha, como você prefere as respostas. Junto com a primeira resposta de um turno, uma chamada curta ao próprio modelo do agente lê a sua mensagem e diz o que acrescentar, atualizar ou esquecer. O agente em si não tem ferramenta de memória, então uma página ou documento trazido por uma ferramenta não consegue plantar uma entrada. Cada registro aparece no chat como uma linha (**Lembrei:**, **Atualizei:** ou **Esqueci:**) com **Desfazer**.\n\n"
    "Os fatos **sobre você** são só seus: só você os vê, eles valem só nas suas conversas e são apagados junto com a sua conta. As entradas gerais são lidas por todos no workspace, e por todos os agentes, a não ser que fiquem com um só (\"com você, seja direto\"). A seção **Memória** da aba **Conhecimento** do agente lista, acrescenta, edita e esquece entradas, move entre agentes e desliga a memória daquele agente em **Lembrar entre conversas**.\n\n"
    "A memória guarda até 40 entradas e 4.000 caracteres, contando as de todos os agentes, e o chat avisa quando ela enche. Segredos como um PIN não são guardados. As rotinas leem a memória, mas não aprendem nada.\n\n"
    "## Conversando com um Agente\n")
rep("pt-BR/features/agents.mdx", "## Conversando com um Agente\n", PT_ROUTINES_MEMORY)

rep("en/features/agents.mdx", "\n### Attaching Photos and PDFs\n",
    "\n### Opening Securo's Pages\n\n"
    "Ask to see something (\"take me to last month's uncategorized transactions\") and the agent opens the page with its filters set. When you asked to go somewhere, the page opens as the reply arrives; otherwise the reply carries a card with an **Open** button. The floating chat stays beside the page, and links to Securo in an answer open in place. Routines can't open pages.\n"
    "\n### Attaching Photos and PDFs\n")
rep("pt-BR/features/agents.mdx", "\n### Anexando Fotos e PDFs\n",
    "\n### Abrindo Páginas do Securo\n\n"
    "Peça para ver algo (\"me leva para as transações sem categoria do mês passado\") e o agente abre a página com os filtros aplicados. Quando você pediu para ir a algum lugar, a página abre enquanto a resposta chega; senão a resposta traz um cartão com o botão **Abrir**. O chat flutuante fica ao lado da página, e links para o Securo numa resposta abrem ali mesmo. Rotinas não abrem páginas.\n"
    "\n### Anexando Fotos e PDFs\n")

rep("en/features/agents.mdx", "Suggestions the agent proposes stay visible as cards.\n",
    "Suggestions the agent proposes stay visible as cards.\n\n"
    "Messages show as bubbles: the agent's beside the Securo mark, with its name above the reply, and yours on the other side. While an answer is on its way, a typing bubble says what the agent is doing. The time sits above the first message and above any that comes after a fifteen-minute pause or on another day.\n")
rep("pt-BR/features/agents.mdx", "As sugestões que o agente propõe continuam visíveis como cartões.\n",
    "As sugestões que o agente propõe continuam visíveis como cartões.\n\n"
    "As mensagens aparecem em balões: as do agente ao lado da marca do Securo, com o nome dele acima da resposta, e as suas do outro lado. Enquanto a resposta está a caminho, um balão de digitação diz o que o agente está fazendo. O horário fica acima da primeira mensagem e de qualquer uma que venha depois de uma pausa de quinze minutos ou em outro dia.\n")

print("ok")
