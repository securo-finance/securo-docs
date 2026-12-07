import pathlib

ROOT = pathlib.Path("/home/agentes/agentes/securo/alcione-38f338d3/repos/securo-finance/securo-docs/content/docs")

# ---------------------------------------------------------------- agents (EN)
EN_PROVIDERS_OLD = (
    "## LLM Connections\n\n"
    "An agent needs a **connection** to a language model provider. Open **Manage connections** and click **Add connection**. Securo supports:\n"
)
EN_PROVIDERS_NEW = (
    "## AI Providers\n\n"
    "An agent needs an **AI provider**: a language model service you add once, with its address and key. Open **Manage AI providers** and click **Add provider**. Securo supports:\n"
)
EN_PROVIDER_ROW_OLD = "Each connection has a **name**, an optional **default model**, and a **Test** button to verify it works. You can mark one connection as the default for new agents.\n"
EN_PROVIDER_ROW_NEW = (
    "Each provider has a **name**, an optional **default model**, and a **Test** button to verify it works. You can mark one as the default for new agents.\n\n"
    "Each feature picks its own model from a provider: an agent its chat model, document reading its reading model, [voice input](#voice-input) its transcription model. So one key serves every use. A provider's row shows what it can do (**Chat**, **Documents**, and **Voice** for OpenAI and OpenAI-compatible providers), what this workspace uses it for, and the model each use runs on it.\n"
)

EN_VOICE_ANCHOR = "## Creating an Agent\n"
EN_VOICE = (
    "## Voice Input\n\n"
    "A microphone button next to **Send** lets people speak to the agent instead of typing. The recording goes to the transcription server of one of the workspace's AI providers, and the text lands in the message box, after anything already typed, for you to check before sending. Nothing is sent on its own, since speech recognition gets amounts, dates and payee names wrong often enough. The server detects the spoken language.\n\n"
    "Voice input is off until a workspace owner turns it on, in the workspace settings under **Voice input** or with **Use for voice input** on the provider's row. Only **OpenAI** and **OpenAI-compatible** providers can transcribe: OpenAI itself, Groq, or a self-hosted server such as speaches, LocalAI or whisper.cpp's server. Pick a **Transcription model** too: `whisper-1` is the default on OpenAI, and an OpenAI-compatible provider must name its own. There are no environment variables for it beyond `AGENTS_ENABLED=true`.\n\n"
    "A recording stops after two minutes and is capped at 10 MB. Securo stores nothing of it; whether the provider keeps recordings is up to the provider. Browsers offer the microphone only on HTTPS or `localhost`, so on plain HTTP over the network the button stays hidden. If the provider is deleted, or its owner leaves the workspace, voice input turns off.\n\n"
    "<Callout>\n"
    "With a self-hosted transcription server added as an OpenAI-compatible provider, the audio never leaves your machines.\n"
    "</Callout>\n\n"
)

EN_FORM_OLD = (
    "3. **Connection**: Which LLM connection to use\n"
    "4. **Model** (optional): Overrides the connection's default model\n"
)
EN_FORM_NEW = (
    "3. **Provider**: Which AI provider to use\n"
    "4. **Model** (optional): Overrides the provider's default model\n"
)

EN_MCP_ANCHOR = "## Chatting with an Agent\n"
EN_MCP = (
    "## MCP Servers\n\n"
    "Besides Securo's own tools, an agent can use tools from other MCP servers, such as a web reader, a search engine or a code host. They are listed under **Agents → AI providers → MCP servers**, next to Securo's built-in server and any the instance sets. A workspace owner adds one in two ways:\n\n"
    "- **Add server**: a name, the server's http(s) address and, optionally, one header with a key (for example `Authorization: Bearer <key>`; a key pasted alone in `Authorization` is sent as `Bearer <key>`). The key is kept encrypted and never shown again. A server added by hand can be on your own network\n"
    "- **From a plugin**: a plugin can bring MCP servers without running any code (see [Plugins](/docs/features/plugins)). Installing it adds the server, **Set up** asks for the values it needs, and removing the plugin removes the server. A plugin's server is reached only on public addresses, on the hosts the plugin declares\n\n"
    "**Check** asks a server for its tools. A server's tools reach an agent only after you switch them on in that agent's **Tools** tab, and the tab names any server that didn't answer, so missing tools aren't mistaken for none. Only the owner adds, changes or removes servers; other members see the list.\n\n"
    "Each server gets only what was set for it, never a Securo token, and its address is never logged, since some services take the key in the address. Servers must speak MCP over HTTP: servers that only accept signing in with OAuth, or that run as a local command, aren't supported. Workspace servers are left out of backups, like AI providers, so after a restore add them again or reinstall their plugin.\n\n"
    "Whoever runs the instance can also give every workspace's agents internal servers with `AGENTS_EXTRA_MCP_SERVERS` (`URL[|name]`, comma separated). Those get a token only they accept.\n\n"
)

EN_RUNS_OLD = "Past conversations are saved and listed in the sidebar.\n"
EN_RUNS_NEW = (
    "Past conversations are saved and listed in the sidebar.\n\n"
    "Once you send a message, the answer keeps going on the server: closing the tab, reloading or losing the network doesn't stop it, and opening the conversation again, in this browser or another one, shows the answer arriving from where it is. A second message waits until the answer finishes, and **Stop** cancels it. An answer cut off by the server (a restart, Redis out of reach) shows as interrupted.\n"
)

EN_ATTACH_OLD = "or every visitor shares one limit.\n"
EN_ATTACH_NEW = (
    "or every visitor shares one limit.\n\n"
    "### Attaching Photos and PDFs\n\n"
    "**Attach a photo or PDF** sends up to three files with a message, 10 MB together: PNG, JPEG or WebP photos, and PDFs. A photo goes to the model as an image, so the agent's model must read images (the chat says so when it doesn't). A PDF goes as its text, and a scanned one as images of its first four pages; a password-protected PDF is refused. With a receipt or an invoice, the agent offers to record it as a proposal you confirm; a bank statement with many lines is better brought in through [Import](/docs/features/import).\n\n"
    "Files are read for that one message and never stored. The conversation keeps only their names, kinds and sizes, so to ask about a file in a later message, attach it again. Photos show as thumbnails, and any file opens larger on click. The file goes to the agent's provider; with a local model it never leaves your machine.\n"
)

EN_RESIZE_OLD = "On phones the chat stays a panel.\n"
EN_RESIZE_NEW = "Drag any edge or corner of the window to resize it (Shift and the arrow keys on the grip do it from the keyboard), and double-click a handle to get the preferred size back. On phones the chat stays a panel.\n"

EN_BUTTON_OLD = "Suggestions the agent proposes stay visible as cards.\n"
EN_BUTTON_NEW = (
    "Suggestions the agent proposes stay visible as cards.\n\n"
    "While an answer runs, a ring turns around the agent button's icon, and hovering the button lists what each running answer was asked, what it is doing (thinking, writing, using a tool) and for how long; a click opens its conversation. Answers that finished while the chat was closed are counted on the button until you see them.\n"
)

# ---------------------------------------------------------------- agents (PT)
PT_PROVIDERS_OLD = (
    "## Conexões com LLMs\n\n"
    "Um agente precisa de uma **conexão** com um provedor de modelo de linguagem. Abra **Gerenciar conexões** e clique em **Adicionar conexão**. O Securo suporta:\n"
)
PT_PROVIDERS_NEW = (
    "## Provedores de IA\n\n"
    "Um agente precisa de um **provedor de IA**: um serviço de modelo de linguagem que você adiciona uma vez, com endereço e chave. Abra **Gerenciar provedores de IA** e clique em **Adicionar provedor**. O Securo suporta:\n"
)
PT_PROVIDER_ROW_OLD = "Cada conexão tem um **nome**, um **modelo padrão** opcional e um botão **Testar** para confirmar que funciona. Você pode marcar uma conexão como padrão para novos agentes.\n"
PT_PROVIDER_ROW_NEW = (
    "Cada provedor tem um **nome**, um **modelo padrão** opcional e um botão **Testar** para confirmar que funciona. Você pode marcar um deles como padrão para novos agentes.\n\n"
    "Cada recurso escolhe o próprio modelo num provedor: um agente, o modelo de chat; a leitura de documentos, o de leitura; a [entrada por voz](#entrada-por-voz), o de transcrição. Assim uma chave serve para tudo. A linha de cada provedor mostra o que ele sabe fazer (**Chat**, **Documentos**, e **Voz** nos provedores OpenAI e compatíveis com OpenAI), para que este workspace o usa e o modelo de cada uso.\n"
)

PT_VOICE_ANCHOR = "## Criando um Agente\n"
PT_VOICE = (
    "## Entrada por Voz\n\n"
    "Um botão de microfone ao lado de **Enviar** deixa as pessoas falarem com o agente em vez de digitar. A gravação vai para o servidor de transcrição de um dos provedores de IA do workspace, e o texto cai na caixa de mensagem, depois do que já estiver digitado, para você conferir antes de enviar. Nada é enviado sozinho, porque o reconhecimento de fala erra valores, datas e nomes de beneficiários com frequência. O servidor detecta o idioma falado.\n\n"
    "A entrada por voz fica desligada até um dono do workspace ligar, nas configurações do workspace em **Entrada por voz** ou com **Usar para entrada por voz** na linha do provedor. Só provedores **OpenAI** e **Compatível com OpenAI** transcrevem: a própria OpenAI, a Groq ou um servidor próprio como speaches, LocalAI ou o servidor do whisper.cpp. Escolha também um **Modelo de transcrição**: `whisper-1` é o padrão na OpenAI, e um provedor compatível com OpenAI precisa informar o seu. Não há variáveis de ambiente para isso além de `AGENTS_ENABLED=true`.\n\n"
    "Uma gravação para depois de dois minutos e tem limite de 10 MB. O Securo não guarda nada dela; se o provedor guarda as gravações é decisão do provedor. Os navegadores só oferecem o microfone em HTTPS ou em `localhost`, então em HTTP simples pela rede o botão fica escondido. Se o provedor for excluído, ou se o dono dele sair do workspace, a entrada por voz é desligada.\n\n"
    "<Callout>\n"
    "Com um servidor de transcrição próprio adicionado como provedor compatível com OpenAI, o áudio nunca sai das suas máquinas.\n"
    "</Callout>\n\n"
)

PT_FORM_OLD = (
    "3. **Conexão**: qual conexão de LLM usar\n"
    "4. **Modelo** (opcional): sobrescreve o modelo padrão da conexão\n"
)
PT_FORM_NEW = (
    "3. **Provedor**: qual provedor de IA usar\n"
    "4. **Modelo** (opcional): sobrescreve o modelo padrão do provedor\n"
)

PT_MCP_ANCHOR = "## Conversando com um Agente\n"
PT_MCP = (
    "## Servidores MCP\n\n"
    "Além das ferramentas do próprio Securo, um agente pode usar ferramentas de outros servidores MCP, como um leitor de páginas, um buscador ou um serviço de código. Eles ficam listados em **Agentes → Provedores de IA → Servidores MCP**, ao lado do servidor embutido do Securo e dos que a instância define. Um dono do workspace adiciona um de dois jeitos:\n\n"
    "- **Adicionar servidor**: um nome, o endereço http(s) do servidor e, se quiser, um cabeçalho com uma chave (por exemplo `Authorization: Bearer <chave>`; uma chave colada sozinha em `Authorization` é enviada como `Bearer <chave>`). A chave fica criptografada e nunca é mostrada de novo. Um servidor adicionado manualmente pode estar na sua própria rede\n"
    "- **De um plugin**: um plugin pode trazer servidores MCP sem rodar código nenhum (veja [Plugins](/pt-BR/docs/features/plugins)). Instalar o plugin adiciona o servidor, **Configurar** pede os valores de que ele precisa, e remover o plugin remove o servidor. O servidor de um plugin só é acessado em endereços públicos, nos hosts que o plugin declara\n\n"
    "**Testar** pede ao servidor as ferramentas dele. As ferramentas de um servidor só chegam a um agente depois que você as liga na aba **Ferramentas** desse agente, e a aba diz quais servidores não responderam, para ferramentas que faltam não parecerem inexistentes. Só o dono adiciona, altera ou remove servidores; os outros membros veem a lista.\n\n"
    "Cada servidor recebe só o que foi configurado para ele, nunca um token do Securo, e o endereço dele nunca vai para o log, já que alguns serviços levam a chave no endereço. Os servidores precisam falar MCP por HTTP: servidores que só aceitam login por OAuth, ou que rodam como um comando local, não são suportados. Os servidores do workspace ficam fora dos backups, como os provedores de IA, então depois de uma restauração adicione-os de novo ou reinstale o plugin.\n\n"
    "Quem administra a instância também pode dar aos agentes de todos os workspaces servidores internos com `AGENTS_EXTRA_MCP_SERVERS` (`URL[|nome]`, separados por vírgula). Esses recebem um token que só eles aceitam.\n\n"
)

PT_RUNS_OLD = "Conversas anteriores ficam salvas e listadas na barra lateral.\n"
PT_RUNS_NEW = (
    "Conversas anteriores ficam salvas e listadas na barra lateral.\n\n"
    "Depois que você envia uma mensagem, a resposta continua no servidor: fechar a aba, recarregar a página ou perder a rede não a interrompe, e abrir a conversa de novo, neste navegador ou em outro, mostra a resposta chegando de onde ela está. Uma segunda mensagem espera a resposta terminar, e **Parar** a cancela. Uma resposta cortada pelo servidor (um reinício, o Redis fora do ar) aparece como interrompida.\n"
)

PT_ATTACH_OLD = "ou todos os visitantes dividem o mesmo limite.\n"
PT_ATTACH_NEW = (
    "ou todos os visitantes dividem o mesmo limite.\n\n"
    "### Anexando Fotos e PDFs\n\n"
    "**Anexar foto ou PDF** envia até três arquivos com uma mensagem, 10 MB no total: fotos PNG, JPEG ou WebP, e PDFs. Uma foto vai para o modelo como imagem, então o modelo do agente precisa ler imagens (o chat avisa quando ele não lê). Um PDF vai como texto, e um escaneado como imagens das quatro primeiras páginas; um PDF protegido por senha é recusado. Com um recibo ou uma nota fiscal, o agente oferece registrá-lo numa proposta que você confirma; um extrato bancário com muitas linhas entra melhor pela [Importação](/pt-BR/docs/features/import).\n\n"
    "Os arquivos são lidos só para aquela mensagem e nunca ficam guardados. A conversa guarda apenas o nome, o tipo e o tamanho de cada um, então para perguntar sobre um arquivo numa mensagem seguinte, anexe-o de novo. As fotos aparecem em miniatura, e qualquer arquivo abre maior com um clique. O arquivo vai para o provedor do agente; com um modelo local, ele nunca sai da sua máquina.\n"
)

PT_RESIZE_OLD = "No celular o chat continua como painel.\n"
PT_RESIZE_NEW = "Arraste qualquer borda ou canto da janela para redimensioná-la (Shift e as setas do teclado na alça fazem o mesmo), e dê um clique duplo numa alça para voltar ao tamanho preferido. No celular o chat continua como painel.\n"

PT_BUTTON_OLD = "As sugestões que o agente propõe continuam visíveis como cartões.\n"
PT_BUTTON_NEW = (
    "As sugestões que o agente propõe continuam visíveis como cartões.\n\n"
    "Enquanto uma resposta roda, um anel gira em volta do ícone do botão do agente, e passar o mouse sobre o botão lista o que foi pedido em cada resposta em andamento, o que ela está fazendo (pensando, escrevendo, usando uma ferramenta) e há quanto tempo; um clique abre a conversa. Respostas que terminaram com o chat fechado ficam contadas no botão até você vê-las.\n"
)

# ---------------------------------------------------------------- dashboard
EN_DASH_OLD = "One pick saves it, and the panel stays open on the next row\n"
EN_DASH_NEW = "One pick saves it, and the panel stays open on the next row. The confirmation then offers **Create Rule**, which opens the rule dialog filled in from that row (description contains, the new category), so the other rows with the same description get the category too. Its preview shows how many rows the rule would change, and it applies to existing rows by default. It shows only with the Rules module on\n"
PT_DASH_OLD = "Uma escolha já salva, e o painel continua aberto na próxima linha\n"
PT_DASH_NEW = "Uma escolha já salva, e o painel continua aberto na próxima linha. A confirmação então oferece **Criar Regra**, que abre o diálogo de regra preenchido a partir dessa linha (descrição contém, a nova categoria), para as outras linhas com a mesma descrição ganharem a categoria também. A prévia mostra quantas linhas a regra mudaria, e ela se aplica às linhas existentes por padrão. Só aparece com o módulo Regras ligado\n"

# ---------------------------------------------------------------- assets
EN_RISK_OLD = "and the table says from when to when it was observed and how many returns it counts. Sharpe, Sortino and Calmar need at least 60 returns,"
EN_RISK_NEW = "and the table says from when to when it was observed, how many returns it counts and, when the valuations start after the period you picked, that they limited the window. The annualized return, and the Calmar ratio built on it, show only once the window spans a full year (365 days), compounded over the calendar days that passed. Sharpe, Sortino and Calmar need at least 60 returns,"
PT_RISK_OLD = "e a tabela diz de quando a quando observou e quantos retornos conta. Sharpe, Sortino e Calmar exigem ao menos 60 retornos,"
PT_RISK_NEW = "e a tabela diz de quando a quando observou, quantos retornos conta e, quando as avaliações começam depois do período escolhido, que foram elas que limitaram a janela. O retorno anualizado, e o índice Calmar que depende dele, só aparecem quando a janela cobre um ano inteiro (365 dias), compostos pelos dias corridos. Sharpe, Sortino e Calmar exigem ao menos 60 retornos,"

# ---------------------------------------------------------------- plugins index
EN_KINDS_OLD = "There are two kinds:\n"
EN_KINDS_NEW = "There are three kinds:\n"
EN_KIND_ANCHOR = "They need an extra container; see [Plugins with code](#plugins-with-code)\n"
EN_KIND_NEW = EN_KIND_ANCHOR + "- **MCP server plugins** give the [agents](/docs/features/agents#mcp-servers) tools from an outside MCP server. They run no code: the plugin only describes the server and the fields you fill in (a key, say), and the server is reached only on the hosts the plugin declares. The catalog lists them under **Agents**, and only while agents are enabled\n"
PT_KINDS_OLD = "Há dois tipos:\n"
PT_KINDS_NEW = "Há três tipos:\n"
PT_KIND_ANCHOR = "Eles precisam de um container a mais; veja [Plugins com código](#plugins-com-código)\n"
PT_KIND_NEW = PT_KIND_ANCHOR + "- **Plugins de servidor MCP** dão aos [agentes](/pt-BR/docs/features/agents#servidores-mcp) ferramentas de um servidor MCP de fora. Eles não rodam código: o plugin só descreve o servidor e os campos que você preenche (uma chave, por exemplo), e o servidor só é acessado nos hosts que o plugin declara. O catálogo os lista em **Agentes**, e só enquanto os agentes estão habilitados\n"

# ---------------------------------------------------------------- plugins authoring
EN_CONTRIB_OLD = "| `contributes` | What the plugin adds: `category_groups`, `categories`, `rules`, `themes` and `reports` |"
EN_CONTRIB_NEW = "| `contributes` | What the plugin adds: `category_groups`, `categories`, `rules`, `themes`, `reports`, `widgets` and `mcp_servers` |"
PT_CONTRIB_OLD = "| `contributes` | O que o plugin adiciona: `category_groups`, `categories`, `rules`, `themes` e `reports` |"
PT_CONTRIB_NEW = "| `contributes` | O que o plugin adiciona: `category_groups`, `categories`, `rules`, `themes`, `reports`, `widgets` e `mcp_servers` |"

MCP_JSON_EN = (
    "```json\n"
    "\"network\": [\n"
    "  { \"host\": \"mcp.example.com\", \"purpose\": \"The Example MCP server your agents call\" }\n"
    "],\n"
    "\"contributes\": {\n"
    "  \"mcp_servers\": [\n"
    "    {\n"
    "      \"key\": \"example\",\n"
    "      \"name\": { \"en\": \"Example search\", \"pt-BR\": \"Busca Example\" },\n"
    "      \"url\": \"https://mcp.example.com/mcp\",\n"
    "      \"headers\": { \"Authorization\": \"Bearer {{api_key}}\" },\n"
    "      \"fields\": [{ \"key\": \"api_key\", \"label\": \"API key\", \"secret\": true }]\n"
    "    }\n"
    "  ]\n"
    "}\n"
    "```\n"
)
MCP_JSON_PT = MCP_JSON_EN.replace("The Example MCP server your agents call", "O servidor MCP da Example que os seus agentes chamam").replace("\"label\": \"API key\"", "\"label\": \"Chave de API\"")

EN_AUTH_ANCHOR = "## Testing Locally\n"
EN_AUTH = (
    "### MCP servers\n\n"
    "A plugin can give the [agents](/docs/features/agents#mcp-servers) tools from an MCP server it doesn't run. It's a description, so it needs no `runtime`: where the server is, what to send it, and the fields the person fills in when setting it up. A plugin can declare up to 10.\n\n"
    + MCP_JSON_EN + "\n"
    "| Field | Description |\n"
    "|-------|-------------|\n"
    "| `key` | Up to 40 characters, without `__` and not ending in `_`: tool calls carry it as `<key>__<tool>` |\n"
    "| `name`, `description` | Shown in the list of MCP servers |\n"
    "| `url` | Over `https`, on a host declared in `network`. A field can fill the path or the query, never the host |\n"
    "| `headers` | Up to 10. Securo sets the protocol headers itself (`Host`, `Content-Type`, `Accept`, `Mcp-Session-Id`, `Cookie` and the like), so those are refused |\n"
    "| `fields` | Up to 10 text fields (no files), with `key`, `label`, `secret` and `required` as in a [connection form](/docs/features/plugins/code). `{{field}}` in `url` or `headers` is replaced by what the person filled in, kept encrypted |\n\n"
    "An MCP server plugin needs `network` even without code. The server is reached only when every address its host resolves to is public, and it never gets a Securo token. The catalog offers these plugins only on instances with agents enabled, and an update keeps the values already filled in.\n\n"
)
PT_AUTH_ANCHOR = "## Testando Localmente\n"
PT_AUTH = (
    "### Servidores MCP\n\n"
    "Um plugin pode dar aos [agentes](/pt-BR/docs/features/agents#servidores-mcp) ferramentas de um servidor MCP que ele não roda. É uma descrição, então não precisa de `runtime`: onde o servidor está, o que enviar a ele e os campos que a pessoa preenche ao configurá-lo. Um plugin pode declarar até 10.\n\n"
    + MCP_JSON_PT + "\n"
    "| Campo | Descrição |\n"
    "|-------|-----------|\n"
    "| `key` | Até 40 caracteres, sem `__` e sem terminar em `_`: as chamadas de ferramenta a levam como `<key>__<ferramenta>` |\n"
    "| `name`, `description` | Mostrados na lista de servidores MCP |\n"
    "| `url` | Em `https`, num host declarado em `network`. Um campo pode preencher o caminho ou a query, nunca o host |\n"
    "| `headers` | Até 10. O Securo define sozinho os cabeçalhos do protocolo (`Host`, `Content-Type`, `Accept`, `Mcp-Session-Id`, `Cookie` e afins), então esses são recusados |\n"
    "| `fields` | Até 10 campos de texto (sem arquivos), com `key`, `label`, `secret` e `required` como num [formulário de conexão](/pt-BR/docs/features/plugins/code). `{{campo}}` em `url` ou `headers` é trocado pelo que a pessoa preencheu, guardado criptografado |\n\n"
    "Um plugin de servidor MCP precisa de `network` mesmo sem código. O servidor só é acessado quando todos os endereços para os quais o host resolve são públicos, e ele nunca recebe um token do Securo. O catálogo só oferece esses plugins em instâncias com os agentes habilitados, e uma atualização mantém os valores já preenchidos.\n\n"
)

EDITS = [
    ("en/features/agents.mdx", EN_PROVIDERS_OLD, EN_PROVIDERS_NEW),
    ("en/features/agents.mdx", EN_PROVIDER_ROW_OLD, EN_PROVIDER_ROW_NEW),
    ("en/features/agents.mdx", EN_VOICE_ANCHOR, EN_VOICE + EN_VOICE_ANCHOR),
    ("en/features/agents.mdx", EN_FORM_OLD, EN_FORM_NEW),
    ("en/features/agents.mdx", EN_MCP_ANCHOR, EN_MCP + EN_MCP_ANCHOR),
    ("en/features/agents.mdx", EN_RUNS_OLD, EN_RUNS_NEW),
    ("en/features/agents.mdx", EN_ATTACH_OLD, EN_ATTACH_NEW),
    ("en/features/agents.mdx", EN_RESIZE_OLD, EN_RESIZE_NEW),
    ("en/features/agents.mdx", EN_BUTTON_OLD, EN_BUTTON_NEW),
    ("pt-BR/features/agents.mdx", PT_PROVIDERS_OLD, PT_PROVIDERS_NEW),
    ("pt-BR/features/agents.mdx", PT_PROVIDER_ROW_OLD, PT_PROVIDER_ROW_NEW),
    ("pt-BR/features/agents.mdx", PT_VOICE_ANCHOR, PT_VOICE + PT_VOICE_ANCHOR),
    ("pt-BR/features/agents.mdx", PT_FORM_OLD, PT_FORM_NEW),
    ("pt-BR/features/agents.mdx", PT_MCP_ANCHOR, PT_MCP + PT_MCP_ANCHOR),
    ("pt-BR/features/agents.mdx", PT_RUNS_OLD, PT_RUNS_NEW),
    ("pt-BR/features/agents.mdx", PT_ATTACH_OLD, PT_ATTACH_NEW),
    ("pt-BR/features/agents.mdx", PT_RESIZE_OLD, PT_RESIZE_NEW),
    ("pt-BR/features/agents.mdx", PT_BUTTON_OLD, PT_BUTTON_NEW),
    ("en/features/dashboard.mdx", EN_DASH_OLD, EN_DASH_NEW),
    ("pt-BR/features/dashboard.mdx", PT_DASH_OLD, PT_DASH_NEW),
    ("en/features/assets.mdx", EN_RISK_OLD, EN_RISK_NEW),
    ("pt-BR/features/assets.mdx", PT_RISK_OLD, PT_RISK_NEW),
    ("en/features/plugins/index.mdx", EN_KINDS_OLD, EN_KINDS_NEW),
    ("en/features/plugins/index.mdx", EN_KIND_ANCHOR, EN_KIND_NEW),
    ("pt-BR/features/plugins/index.mdx", PT_KINDS_OLD, PT_KINDS_NEW),
    ("pt-BR/features/plugins/index.mdx", PT_KIND_ANCHOR, PT_KIND_NEW),
    ("en/features/plugins/authoring.mdx", EN_CONTRIB_OLD, EN_CONTRIB_NEW),
    ("en/features/plugins/authoring.mdx", EN_AUTH_ANCHOR, EN_AUTH + EN_AUTH_ANCHOR),
    ("pt-BR/features/plugins/authoring.mdx", PT_CONTRIB_OLD, PT_CONTRIB_NEW),
    ("pt-BR/features/plugins/authoring.mdx", PT_AUTH_ANCHOR, PT_AUTH + PT_AUTH_ANCHOR),
]

# Check every match first, then write, so a miss leaves the files untouched.
texts = {}
for rel, old, _ in EDITS:
    if rel not in texts:
        texts[rel] = (ROOT / rel).read_text(encoding="utf-8")
for rel, old, new in EDITS:
    count = texts[rel].count(old)
    if count != 1:
        raise SystemExit(f"{rel}: expected 1 match, found {count}: {old[:60]!r}")
    texts[rel] = texts[rel].replace(old, new)
for rel, text in texts.items():
    (ROOT / rel).write_text(text, encoding="utf-8")
    print("edited", rel)
