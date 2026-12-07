import pathlib

ROOT = pathlib.Path("/home/agentes/agentes/securo/alcione-38f338d3/repos/securo-finance/securo-docs/content/docs")

EN_PERF = "- **Any stretch of the period**: drag across the chart to read the return between two dates. With the keyboard, focus the chart, move with the arrow keys, mark the start and the end with Enter or Space, and clear with Escape\n"
PT_PERF = "- **Qualquer trecho do período**: arraste sobre o gráfico para ler o retorno entre duas datas. Pelo teclado, foque o gráfico, ande com as setas, marque o início e o fim com Enter ou Espaço e limpe com Esc\n"

EN_PLUGIN = "A plugin can also send **notes** (up to 1,000 characters) with a transaction and correct text it sent earlier: the row takes the correction unless you edited that text or a rule manages it."
PT_PLUGIN = "Um plugin também pode enviar **notas** (até 1.000 caracteres) com uma transação e corrigir um texto que enviou antes: a linha recebe a correção, a não ser que você tenha editado aquele texto ou uma regra cuide dele."

EDITS = [
    (
        "en/features/assets.mdx",
        EN_PERF,
        EN_PERF
        + "- **Return method**: switch between **Time-weighted** and **Money-weighted**. The money-weighted return (IRR) is the single rate at which what you held, plus what you put in and less what you took out, grows into what the holdings are worth now, compounded over the time your money was invested. Here timing counts: money added before a rise raises it, money added before a fall lowers it. Each benchmark is measured the same way, as if the same amounts had gone into or out of it on the same days. The choice is remembered with the period and the scope, and dragging across the chart works under both methods\n",
    ),
    (
        "pt-BR/features/assets.mdx",
        PT_PERF,
        PT_PERF
        + "- **Método de cálculo**: alterne entre **Ponderado pelo tempo** e **Ponderado pelo dinheiro**. A rentabilidade ponderada pelo dinheiro (TIR) é a taxa única com que o que você tinha, mais os aportes e menos os resgates, chega ao valor atual dos investimentos, composta pelo tempo em que o dinheiro ficou investido. Aqui o momento conta: aportar antes de uma alta aumenta o resultado, e antes de uma queda o reduz. Cada índice é medido da mesma forma, como se os mesmos valores tivessem entrado ou saído dele nos mesmos dias. A escolha fica guardada junto com o período e o escopo, e arrastar sobre o gráfico funciona nos dois métodos\n",
    ),
    (
        "en/features/plugins/authoring.mdx",
        "list in `inputs` the data it gets: `transactions`, `accounts` and `categories`, each with its read scope (`transactions:read`, `accounts:read`, `categories:read`) in `api_scopes`.",
        "list in `inputs` the data it gets: `transactions`, `accounts`, `categories` and `goals`, each with its read scope (`transactions:read`, `accounts:read`, `categories:read`, `goals:read`) in `api_scopes`. Goals come with their amounts also in the viewer's currency.",
    ),
    (
        "pt-BR/features/plugins/authoring.mdx",
        "liste em `inputs` os dados que ele recebe: `transactions`, `accounts` e `categories`, cada um com seu escopo de leitura (`transactions:read`, `accounts:read`, `categories:read`) em `api_scopes`.",
        "liste em `inputs` os dados que ele recebe: `transactions`, `accounts`, `categories` e `goals`, cada um com seu escopo de leitura (`transactions:read`, `accounts:read`, `categories:read`, `goals:read`) em `api_scopes`. As metas vêm com os valores também na moeda de quem está vendo.",
    ),
    (
        "en/features/plugins/index.mdx",
        EN_PLUGIN,
        EN_PLUGIN + " It can send the last four characters of the card a purchase was charged on, too: Securo shows them on the transaction and, on a credit card account, links that card to the account, as it does for a built-in bank.",
    ),
    (
        "pt-BR/features/plugins/index.mdx",
        PT_PLUGIN,
        PT_PLUGIN + " Ele também pode enviar os quatro últimos caracteres do cartão em que a compra foi feita: o Securo mostra esse final na transação e, numa conta de cartão de crédito, vincula o cartão à conta, como faz com um banco nativo.",
    ),
    (
        "en/features/agents.mdx",
        "(with `aggregate`, add `status='all'` and `exclude_transfers=false` to match the full table count).",
        "(with `aggregate`, add `status='all'` and `exclude_transfers=false` to match the full table count).\n"
        "\n"
        "To plan card bills, `aggregate` takes the same `accounting_mode` as `list_transactions`: with `accrual`, a card charge counts on its effective bill date, for the period filter and the day or month buckets alike. `list_accounts` returns each card's `statement_close_day` and `payment_due_day`, and `list_transactions` returns a charge's installment position and purchase date, its `effective_bill_date` and `bill_id`, and whether it is paid or ignored; pass `exclude_ignored=true` to leave out ignored rows. These are the transactions already recorded: an installment the bank hasn't sent yet is not in them.",
    ),
    (
        "pt-BR/features/agents.mdx",
        "(no `aggregate`, junte `status='all'` e `exclude_transfers=false` para bater com a contagem da tabela inteira).",
        "(no `aggregate`, junte `status='all'` e `exclude_transfers=false` para bater com a contagem da tabela inteira).\n"
        "\n"
        "Para planejar faturas de cartão, o `aggregate` aceita o mesmo `accounting_mode` do `list_transactions`: com `accrual`, uma compra no cartão conta na data efetiva da fatura, tanto no filtro de período quanto nos agrupamentos por dia ou mês. O `list_accounts` traz o `statement_close_day` e o `payment_due_day` de cada cartão, e o `list_transactions` traz a posição da parcela e a data da compra, o `effective_bill_date` e o `bill_id`, e se a transação está paga ou ignorada; passe `exclude_ignored=true` para deixar de fora as ignoradas. São as transações já registradas: uma parcela que o banco ainda não enviou não aparece nelas.",
    ),
    (
        "en/features/transactions.mdx",
        "editing the manual side of a transfer never changes the amount or date of a synced counterpart either.\n",
        "editing the manual side of a transfer never changes the amount or date of a synced counterpart either. When you open a transaction, the dialog lists the **Collections** its account belongs to; for a synced one it also names the **Account** it came from, with the bank's logo, even when that account has since been closed.\n",
    ),
    (
        "pt-BR/features/transactions.mdx",
        "editar o lado manual de uma transferência também nunca muda o valor ou a data da contraparte sincronizada.\n",
        "editar o lado manual de uma transferência também nunca muda o valor ou a data da contraparte sincronizada. Ao abrir uma transação, a janela lista as **Coleções** de que a conta dela faz parte; numa sincronizada, mostra também a **Conta** de onde ela veio, com o logo do banco, mesmo que essa conta já tenha sido encerrada.\n",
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
