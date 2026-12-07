import pathlib

ROOT = pathlib.Path("/home/agentes/agentes/securo/alcione-38f338d3/repos/securo-finance/securo-docs/content/docs")

EDITS = {
    "en/features/assets.mdx": (
        "dragging across the chart works under both methods\n",
        "dragging across the chart works under both methods\n"
        "- **Risk**: under the time-weighted return, a table beside the chart shows, for your portfolio and each benchmark, the **annualized return**, the **volatility**, the **max drawdown** (the deepest fall from an earlier peak) and the **Sharpe**, **Sortino** and **Calmar** ratios, all measured over the same window. The window starts on the first date your holdings have real valuations, and the table says from when to when it was observed and how many returns it counts. Sharpe, Sortino and Calmar need at least 60 returns, and a ratio that can't be worked out shows no value instead of a zero. The money-weighted method has no risk table, since an IRR is a single rate, not a series of returns\n",
    ),
    "pt-BR/features/assets.mdx": (
        "arrastar sobre o gráfico funciona nos dois métodos\n",
        "arrastar sobre o gráfico funciona nos dois métodos\n"
        "- **Risco**: no método ponderado pelo tempo, uma tabela ao lado do gráfico mostra, para a sua carteira e para cada índice, o **retorno anualizado**, a **volatilidade**, a **queda máxima** (a maior queda a partir de um pico anterior) e os índices **Sharpe**, **Sortino** e **Calmar**, todos medidos na mesma janela. A janela começa na primeira data em que os seus investimentos têm avaliações reais, e a tabela diz de quando a quando observou e quantos retornos conta. Sharpe, Sortino e Calmar exigem ao menos 60 retornos, e um índice que não dá para calcular fica sem valor em vez de aparecer como zero. O método ponderado pelo dinheiro não tem tabela de risco, porque a TIR é uma taxa única, não uma série de retornos\n",
    ),
}

for rel, (old, new) in EDITS.items():
    path = ROOT / rel
    text = path.read_text(encoding="utf-8")
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"{rel}: expected 1 match, found {count}")
    path.write_text(text.replace(old, new), encoding="utf-8")
    print("edited", rel)
