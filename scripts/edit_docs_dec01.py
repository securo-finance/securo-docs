import pathlib

ROOT = pathlib.Path("/home/agentes/agentes/securo/alcione-38f338d3/repos/securo-finance/securo-docs/content/docs")

EDITS = [
    # Invitations (#2102)
    (
        "en/features/workspaces.mdx",
        "Open **Workspace settings** to invite people by email. If the email isn't registered yet, you can set an initial password and the account is created on the spot, handy for setting someone up in person.\n",
        "Open **Workspace settings** and click **Add member** to invite someone by email with a role. Nobody joins until the invited person accepts:\n\n"
        "- When the instance can send email (see [Password Recovery by Email](/docs/deployment/docker#password-recovery-by-email)), Securo emails the invitation link. Without email, the dialog shows the link once, with **Copy link**, for you to send yourself\n"
        "- The link works once, only for the address it was sent to, and expires in 7 days. Sending again to the same address cancels the earlier link\n"
        "- The link opens a page with the workspace, who invited them and the role. Someone with an account signs in with the invited address and clicks **Accept invitation**; someone without one chooses their own password under **Create account and join**. On an instance that signs in only through SSO, the person signs in through the provider and accepts\n\n"
        "The answer is the same whether the address has an account or not, so inviting never tells you who is registered. **Pending invitations** are listed in the workspace settings, where an owner can **Revoke** them until they are used. Only owners send and revoke invitations, and a suspended workspace takes no new ones.\n",
    ),
    (
        "pt-BR/features/workspaces.mdx",
        "Abra as **Configurações do workspace** para convidar pessoas por email. Se o email ainda não estiver registrado, você pode definir uma senha inicial e a conta é criada na hora, útil para configurar alguém pessoalmente.\n",
        "Abra as **Configurações do workspace** e clique em **Adicionar membro** para convidar alguém por email, com um papel. Ninguém entra até a pessoa convidada aceitar:\n\n"
        "- Quando a instância pode enviar email (veja [Recuperação de senha por e-mail](/pt-BR/docs/deployment/docker#recuperação-de-senha-por-e-mail)), o Securo manda o link do convite por email. Sem email, o diálogo mostra o link uma vez, com **Copiar link**, para você mesmo enviar\n"
        "- O link vale uma vez, só para o endereço convidado, e expira em 7 dias. Enviar de novo para o mesmo endereço cancela o link anterior\n"
        "- O link abre uma página com o workspace, quem convidou e o papel. Quem já tem conta entra com o endereço convidado e clica em **Aceitar convite**; quem não tem escolhe a própria senha em **Criar conta e entrar**. Numa instância que só entra por SSO, a pessoa entra pelo provedor e aceita\n\n"
        "A resposta é a mesma se o endereço tem conta ou não, então convidar nunca revela quem está cadastrado. Os **Convites pendentes** ficam listados nas configurações do workspace, onde o proprietário pode **Cancelar convite** até ele ser usado. Só proprietários enviam e cancelam convites, e um workspace suspenso não aceita convites novos.\n",
    ),
    # Passwords and sessions (#2098), invitations (#2102)
    (
        "en/features/security.mdx",
        "Password login is available whenever local auth is on. You can change your password from account settings, and workspace owners who create accounts for new members set only an initial password, which the member can change after their first login.\n",
        "Password login is available whenever local auth is on. You can change your password from account settings. People who join a workspace through an [invitation](/docs/features/workspaces#sharing-a-workspace) choose their own password; nobody sets one for them.\n\n"
        "Changing or resetting the password ends every other session of the account right away: a browser still signed in with the old password is signed out at its next request. The browser where you changed it stays signed in.\n",
    ),
    (
        "pt-BR/features/security.mdx",
        "O login com senha está disponível sempre que a autenticação local estiver ligada. Você pode trocar sua senha nas configurações da conta, e proprietários de workspace que criam contas para novos membros definem apenas uma senha inicial, que o membro pode trocar depois do primeiro login.\n",
        "O login com senha está disponível sempre que a autenticação local estiver ligada. Você pode trocar sua senha nas configurações da conta. Quem entra num workspace por [convite](/pt-BR/docs/features/workspaces#compartilhando-um-workspace) escolhe a própria senha; ninguém define por ela.\n\n"
        "Trocar ou redefinir a senha encerra na hora todas as outras sessões da conta: um navegador ainda conectado com a senha antiga é desconectado na próxima requisição. O navegador em que você trocou a senha continua conectado.\n",
    ),
    # token-info (#1998)
    (
        "en/features/security.mdx",
        "- `DELETE /api/access-tokens/{id}` revokes one\n",
        "- `DELETE /api/access-tokens/{id}` revokes one\n\n"
        "A script can ask about the token it holds with `GET /api/auth/token-info`, sent with the token itself: the answer has the token's id, name and prefix, its workspace (id and name), its scopes and when it expires. A session login gets a 400 there.\n",
    ),
    (
        "pt-BR/features/security.mdx",
        "- `DELETE /api/access-tokens/{id}` revoga um\n",
        "- `DELETE /api/access-tokens/{id}` revoga um\n\n"
        "Um script pode consultar o token que usa com `GET /api/auth/token-info`, enviado com o próprio token: a resposta traz o id, o nome e o prefixo do token, o workspace dele (id e nome), os escopos e quando expira. Um login de sessão recebe 400 nessa rota.\n",
    ),
    # Reimbursements (#1776): new section
    (
        "en/features/transactions.mdx",
        "## Flagging for Later\n",
        "## Reimbursements and Refunds\n\n"
        "When someone pays you back, or a store refunds a purchase, link the payback to what it pays back so reports and budgets count only the **net**. A dinner of 400 paid by you for four people, with three friends sending 100 each, counts as a 100 expense, and the three payments stop counting as income.\n\n"
        "- From the expense: open it and use **Reimbursements & refunds** in the dialog, or **Add reimbursements…** in the row's context menu. A picker suggests rows close in date and searches all transactions; set how much of each one goes to this expense\n"
        "- From the payback: **Link as reimbursement of…** picks the transaction it pays back\n\n"
        "It works both ways: an income can have refunds linked to it too, as long as each link goes in the opposite direction. One payment can be split among several expenses, but never linked for more than its amount. Each link comes off the payback in its own month and category, and off the expense in its own. An expense paid back more than in full counts the excess as income in its category.\n\n"
        "In the list, a linked expense shows the net it counts as under its bank amount, and a fully linked payback shows a **Reimbursement** badge in place of its category. The links stay in [backups](/docs/deployment/docker#managed-backups-in-the-app) and in restores.\n\n"
        "A transfer, an ignored or excluded transaction, a row in an ignored or transfer category, a row [split among people](#sharing-with-other-people) and a reimbursement itself can't be linked. Edits that would break a link are refused: shrinking a payback below what is linked out of it, changing a linked row's direction or splitting it among people (unlink first). When a bank sync lowers a linked amount, the sync wins and reports scale its links down.\n\n"
        "## Flagging for Later\n",
    ),
    (
        "pt-BR/features/transactions.mdx",
        "## Marcando para Depois\n",
        "## Reembolsos e Estornos\n\n"
        "Quando alguém te devolve um dinheiro, ou uma loja estorna uma compra, vincule esse pagamento ao que ele reembolsa para que relatórios e orçamentos contem só o **líquido**. Um jantar de 400 pago por você para quatro pessoas, com três amigos mandando 100 cada, conta como uma despesa de 100, e os três pagamentos deixam de contar como entrada.\n\n"
        "- Pela despesa: abra a transação e use **Reembolsos e estornos** no diálogo, ou **Adicionar reembolsos…** no menu de contexto da linha. Um seletor sugere linhas de datas próximas e busca em todas as transações; defina quanto de cada uma vai para esta despesa\n"
        "- Pelo pagamento: **Vincular como reembolso de…** escolhe a transação que ele reembolsa\n\n"
        "Funciona nos dois sentidos: uma entrada também pode ter estornos vinculados, desde que cada vínculo vá na direção oposta. Um pagamento pode ser dividido entre várias despesas, mas nunca vinculado por mais do que o seu valor. Cada vínculo sai do pagamento no mês e na categoria dele, e da despesa nos dela. Uma despesa reembolsada além do total conta o excedente como entrada na sua categoria.\n\n"
        "Na lista, uma despesa vinculada mostra o líquido com que conta abaixo do valor do banco, e um pagamento totalmente vinculado mostra o selo **Reembolso** no lugar da categoria. Os vínculos entram nos [backups](/pt-BR/docs/deployment/docker#backups-gerenciados-no-app) e nas restaurações.\n\n"
        "Uma transferência, uma transação ignorada ou fora dos relatórios, uma linha em categoria ignorada ou de transferência, uma linha [dividida entre pessoas](#dividindo-com-outras-pessoas) e um reembolso não podem ser vinculados. Edições que quebrariam um vínculo são recusadas: reduzir um pagamento abaixo do que está vinculado a partir dele, mudar a direção de uma linha vinculada ou dividi-la entre pessoas (desvincule antes). Quando a sincronização do banco reduz um valor vinculado, vale a sincronização, e os relatórios reduzem os vínculos na mesma proporção.\n\n"
        "## Marcando para Depois\n",
    ),
    # Reimbursement filter
    (
        "en/features/transactions.mdx",
        "- **Flagged**: All flagged, **Overdue** or **Due this week**. These views open on the whole history instead of the current month\n",
        "- **Flagged**: All flagged, **Overdue** or **Due this week**. These views open on the whole history instead of the current month\n"
        "- **Reimbursements**: rows **linked to reimbursements** on either side, rows that **have reimbursements**, rows that **are a reimbursement**, or rows **not linked**. The export takes the same filter\n",
    ),
    (
        "pt-BR/features/transactions.mdx",
        "- **Marcadas**: todas marcadas, **Vencidas** ou **Vencendo esta semana**. Essas visões abrem no histórico inteiro em vez do mês atual\n",
        "- **Marcadas**: todas marcadas, **Vencidas** ou **Vencendo esta semana**. Essas visões abrem no histórico inteiro em vez do mês atual\n"
        "- **Reembolsos**: linhas **vinculadas a reembolsos** de qualquer lado, linhas que **têm reembolsos**, linhas que **são um reembolso** ou linhas **sem vínculo**. A exportação aceita o mesmo filtro\n",
    ),
    # Dashboard balance switch
    (
        "en/features/dashboard.mdx",
        "When an exchange rate is missing, the chart says the total is incomplete instead of mixing currencies silently.\n",
        "When an exchange rate is missing, the chart says the total is incomplete instead of mixing currencies silently.\n\n"
        "The **Net reimbursements** switch, on by default, counts transactions linked as [reimbursements and refunds](/docs/features/transactions#reimbursements-and-refunds) for your share only: a dinner paid for four dips the line once, by your part, and the paybacks don't bump it. Turned off, the line is the real balance of your accounts. The switch isn't offered when the chart is scoped to a collection, which always shows the real balance.\n",
    ),
    (
        "pt-BR/features/dashboard.mdx",
        "Quando falta um câmbio, o gráfico avisa que o total está incompleto em vez de misturar moedas em silêncio.\n",
        "Quando falta um câmbio, o gráfico avisa que o total está incompleto em vez de misturar moedas em silêncio.\n\n"
        "A chave **Líquido de reembolsos**, ligada por padrão, conta as transações vinculadas como [reembolsos e estornos](/pt-BR/docs/features/transactions#reembolsos-e-estornos) só pela sua parte: um jantar pago para quatro pessoas baixa a linha uma vez, pela sua parte, e os reembolsos não a fazem subir. Desligada, a linha é o saldo real das suas contas. A chave não aparece quando o gráfico está restrito a uma coleção, que sempre mostra o saldo real.\n",
    ),
    # Theme and language (#2088)
    (
        "en/getting-started/first-launch.mdx",
        "where system follows whatever your operating system is set to.",
        "where system follows whatever your operating system is set to. Light is the default. The language you pick in the account menu is saved on your account, so a browser where you never chose one opens in it after you sign in.",
    ),
    (
        "pt-BR/getting-started/first-launch.mdx",
        "em que sistema acompanha o que o seu sistema operacional estiver usando.",
        "em que sistema acompanha o que o seu sistema operacional estiver usando. O claro é o padrão. O idioma escolhido no menu da conta fica salvo na conta, então um navegador em que você nunca escolheu um idioma abre nele depois do login.",
    ),
]

for rel, old, new in EDITS:
    p = ROOT / rel
    text = p.read_text()
    n = text.count(old)
    if n != 1:
        raise SystemExit(f"{rel}: expected 1 match, found {n}: {old[:60]!r}")
    p.write_text(text.replace(old, new))
    print("ok", rel)
