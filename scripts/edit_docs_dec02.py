import pathlib

ROOT = pathlib.Path("/home/agentes/agentes/securo/alcione-38f338d3/repos/securo-finance/securo-docs/content/docs")

EN_UPGRADE = """- **Deleting a user keeps what they entered in workspaces they don't own**

### Updating to v0.24.0

- **Everyone is signed out once.** Sessions now end when a password is changed or reset, and sessions issued before v0.24.0 are refused, so every browser signs in again after the update. Access tokens keep working
- **People join a workspace only through an invitation they accept.** The owner sends a link, by email when `EMAIL_ENABLED` is on or shown once to pass on, and nobody sets a password for someone else anymore (see [Workspaces](/docs/features/workspaces#sharing-a-workspace)). Scripts that called `POST /api/workspaces/{id}/members` must use `POST /api/workspaces/{id}/invitations`
- **New browsers open in the light theme and in the account's language.** A theme or language someone already picked stays
- **The backend image installs its packages with `uv sync` into `/opt/venv`,** and the Compose files now set `working_dir: /app` on every service built from it, which fixes migrations on some podman-compose setups. If you keep your own compose file, add `working_dir: /app` to `migrate`, `backend`, `celery-worker` and `celery-beat`
"""

PT_UPGRADE = """- **Excluir um usuário mantém o que ele lançou nos workspaces que não são dele**

### Atualizando para a v0.24.0

- **Todo mundo sai da conta uma vez.** As sessões agora acabam quando a senha é trocada ou redefinida, e as sessões emitidas antes da v0.24.0 são recusadas, então todo navegador entra de novo depois da atualização. Os tokens de acesso continuam funcionando
- **Só se entra num workspace aceitando um convite.** O proprietário envia um link, por email quando `EMAIL_ENABLED` está ligado ou mostrado uma vez para repassar, e ninguém mais define a senha de outra pessoa (veja [Workspaces](/pt-BR/docs/features/workspaces#compartilhando-um-workspace)). Scripts que chamavam `POST /api/workspaces/{id}/members` devem usar `POST /api/workspaces/{id}/invitations`
- **Navegadores novos abrem no tema claro e no idioma da conta.** O tema ou o idioma que alguém já escolheu continua
- **A imagem do backend instala os pacotes com `uv sync` em `/opt/venv`,** e os arquivos do Compose agora definem `working_dir: /app` em todo serviço feito a partir dela, o que corrige as migrações em algumas instalações com podman-compose. Se você mantém um compose próprio, adicione `working_dir: /app` em `migrate`, `backend`, `celery-worker` e `celery-beat`
"""

EDITS = [
    (
        "en/features/dashboard.mdx",
        "The **Net reimbursements** switch, on by default, counts transactions linked as [reimbursements and refunds](/docs/features/transactions#reimbursements-and-refunds) for your share only: a dinner paid for four dips the line once, by your part, and the paybacks don't bump it. Turned off, the line is the real balance of your accounts. The switch isn't offered when the chart is scoped to a collection, which always shows the real balance.\n",
        "The chart counts transactions linked as [reimbursements and refunds](/docs/features/transactions#reimbursements-and-refunds) for your share only: a dinner paid for four dips the line once, by your part, and the paybacks don't bump it. When the chart is scoped to a collection, it shows the real balance of those accounts instead.\n",
    ),
    (
        "pt-BR/features/dashboard.mdx",
        "A chave **Líquido de reembolsos**, ligada por padrão, conta as transações vinculadas como [reembolsos e estornos](/pt-BR/docs/features/transactions#reembolsos-e-estornos) só pela sua parte: um jantar pago para quatro pessoas baixa a linha uma vez, pela sua parte, e os reembolsos não a fazem subir. Desligada, a linha é o saldo real das suas contas. A chave não aparece quando o gráfico está restrito a uma coleção, que sempre mostra o saldo real.\n",
        "O gráfico conta as transações vinculadas como [reembolsos e estornos](/pt-BR/docs/features/transactions#reembolsos-e-estornos) só pela sua parte: um jantar pago para quatro pessoas baixa a linha uma vez, pela sua parte, e os reembolsos não a fazem subir. Quando o gráfico está restrito a uma coleção, ele mostra o saldo real dessas contas.\n",
    ),
    (
        "en/deployment/docker.mdx",
        "- **Deleting a user keeps what they entered in workspaces they don't own**\n",
        EN_UPGRADE,
    ),
    (
        "pt-BR/deployment/docker.mdx",
        "- **Excluir um usuário mantém o que ele lançou nos workspaces que não são dele**\n",
        PT_UPGRADE,
    ),
]

for rel, old, new in EDITS:
    path = ROOT / rel
    text = path.read_text(encoding="utf-8")
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"{rel}: expected 1 match, found {count}")
    path.write_text(text.replace(old, new), encoding="utf-8")
    print("edited", rel)
