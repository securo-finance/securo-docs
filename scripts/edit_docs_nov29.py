import pathlib

ROOT = pathlib.Path("/home/agentes/agentes/securo/alcione-38f338d3/repos/securo-finance/securo-docs/content/docs")

EDITS = [
    (
        "en/features/assets.mdx",
        "At the top of the page, the **Portfolio Value** chart shows your total asset value over time as a stacked area chart. Toggle between **By Wallet** and **By Asset** to change how the value is broken down.\n",
        "At the top of the page, the **Portfolio Value** chart shows your total asset value over time. It opens on the **Total** view: one area for what your holdings are worth and a dashed line for the **Net invested**, the money you put in (buys and fees, minus what sales brought in, each at its own day's exchange rate). Under the total, the header shows the **Net invested** and the **Gain/Loss**, the value minus the net invested. Net invested can go below zero once sales have brought in more than you put in.\n"
        "\n"
        "Switch to **By Wallet** or **By Asset** to break the value down. In **Stacked** mode the net invested line shows there too; in **Lines** mode it is left out, since each line has its own scale. The line, the header and the tooltip follow the active [collection](/docs/features/collections).\n"
        "\n"
        "Pick the period above the chart: **3M**, **6M**, **YTD**, **1Y**, **3Y**, **5Y** or **All** (the default). The chart, the net invested and the gain or loss then cover only that period, and the browser remembers your choice for the next visit.\n",
    ),
    (
        "pt-BR/features/assets.mdx",
        "No topo da página, o gráfico **Valor do Portfólio** mostra o valor total dos seus ativos ao longo do tempo, em um gráfico de área empilhada. Alterne entre **Por Carteira** e **Por Ativo** para mudar como o valor é detalhado.\n",
        "No topo da página, o gráfico **Valor do Portfólio** mostra o valor total dos seus ativos ao longo do tempo. Ele abre na visão **Total**: uma área com quanto os seus ativos valem e uma linha tracejada com o **Investido líquido**, o dinheiro que você colocou (compras e taxas, menos o que as vendas trouxeram, cada um no câmbio do seu dia). Abaixo do total, o cabeçalho mostra o **Investido líquido** e o **Ganho/Perda**, que é o valor menos o investido líquido. O investido líquido pode ficar abaixo de zero quando as vendas já trouxeram mais do que você colocou.\n"
        "\n"
        "Mude para **Por Carteira** ou **Por Ativo** para detalhar o valor. No modo **Empilhado**, a linha do investido líquido aparece ali também; no modo **Linhas** ela fica de fora, porque cada linha tem a sua própria escala. A linha, o cabeçalho e a dica seguem a [coleção](/pt-BR/docs/features/collections) ativa.\n"
        "\n"
        "Escolha o período acima do gráfico: **3M**, **6M**, **YTD**, **1A**, **3A**, **5A** ou **Tudo** (o padrão). O gráfico, o investido líquido e o ganho ou perda passam a cobrir só esse período, e o navegador guarda a sua escolha para a próxima visita.\n",
    ),
    (
        "en/features/workspaces.mdx",
        "## What Stays Separate\n",
        "## Suspended Workspaces\n"
        "\n"
        "An instance administrator can suspend a workspace, and reactivate it later, from the **Workspaces** section of **Admin Settings**. Each change asks for a reason, is recorded in the [access log](/docs/features/security#administrator-actions-and-the-access-log), and the workspace owners can read it there.\n"
        "\n"
        "While a workspace is suspended, its members see a notice and can still read and export everything in it, but nobody can change anything, the owner included. That covers renaming it, adding members and changing roles, and the AI agents and MCP tools follow the same rule. Bank and plugin syncs, recurring transactions, invoice schedules and asset price updates stop for it. Leaving the workspace, removing a member and archiving it stay possible, and the suspension belongs to that workspace alone: its owner can keep using their other workspaces. Once it is reactivated, recurring transactions and invoice schedules catch up on the periods they missed.\n"
        "\n"
        "## What Stays Separate\n",
    ),
    (
        "pt-BR/features/workspaces.mdx",
        "## O Que Fica Separado\n",
        "## Workspaces Suspensos\n"
        "\n"
        "Um administrador da instância pode suspender um workspace, e reativá-lo depois, na seção **Espaços de trabalho** das **Configurações Admin**. Cada mudança pede um motivo, fica registrada no [registro de acesso](/pt-BR/docs/features/security#ações-de-administrador-e-o-registro-de-acesso), e os proprietários do workspace podem lê-la lá.\n"
        "\n"
        "Enquanto um workspace está suspenso, os membros veem um aviso e continuam podendo ler e exportar tudo o que há nele, mas ninguém consegue alterar nada, nem o proprietário. Isso inclui renomear, adicionar membros e mudar papéis, e os agentes de IA e as ferramentas MCP seguem a mesma regra. As sincronizações de bancos e de plugins, as transações recorrentes, as faturas agendadas e a atualização de preços dos ativos param para ele. Sair do workspace, remover um membro e arquivá-lo continuam possíveis, e a suspensão vale só para aquele workspace: o proprietário segue usando os outros. Depois de reativado, as transações recorrentes e as faturas agendadas recuperam os períodos que ficaram para trás.\n"
        "\n"
        "## O Que Fica Separado\n",
    ),
    (
        "en/features/bank-sync/enable-banking.mdx",
        "keep the 90-day window PSD2 allows them.\n",
        "keep the 90-day window PSD2 allows them.\n"
        "\n"
        "Each transaction is dated by the day it happened when the bank sends that date. Some banks send only the booking and value dates; then Securo uses the earlier of the two, so a card purchase made on a weekend keeps its own day instead of moving to the next working day. A value date later than the booking date (card statement interest, a forward-dated credit) keeps the booking date. Transactions synced before this keep their date and are not imported twice.\n",
    ),
    (
        "pt-BR/features/bank-sync/enable-banking.mdx",
        "ficam na janela de 90 dias que a PSD2 permite a elas.\n",
        "ficam na janela de 90 dias que a PSD2 permite a elas.\n"
        "\n"
        "Cada transação recebe a data em que aconteceu quando o banco envia essa data. Alguns bancos mandam só as datas de lançamento e de valor; aí o Securo usa a mais antiga das duas, e uma compra no cartão feita num fim de semana fica no próprio dia em vez de passar para o dia útil seguinte. Uma data de valor posterior à de lançamento (juros da fatura do cartão, um crédito com data futura) fica com a data de lançamento. As transações sincronizadas antes disso mantêm a data e não são importadas de novo.\n",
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
