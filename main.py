"""
Controle de Gastos - aplicativo de linha de comando (CLI)

Permite registrar gastos, listar, remover e ver um resumo por categoria.
Os dados ficam salvos em um arquivo JSON (gastos.json), na mesma pasta do script.

Como executar:
    python controle_gastos.py

Requisitos: Python 3.9 ou superior (nenhuma biblioteca externa).
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from datetime import date, datetime
from pathlib import Path

ARQUIVO_DADOS = Path(__file__).with_name("gastos.json")


@dataclass
class Gasto:
    """Representa um gasto registrado pelo usuário."""

    id: int
    descricao: str
    valor: float
    categoria: str
    data: str  # formato AAAA-MM-DD


# ---------------------------------------------------------------------------
# Persistência (ler e salvar no arquivo JSON)
# ---------------------------------------------------------------------------
def carregar_gastos() -> list[Gasto]:
    """Lê os gastos do arquivo JSON. Retorna lista vazia se não existir."""
    if not ARQUIVO_DADOS.exists():
        return []
    try:
        with ARQUIVO_DADOS.open(encoding="utf-8") as arquivo:
            return [Gasto(**item) for item in json.load(arquivo)]
    except (json.JSONDecodeError, TypeError):
        print("Aviso: arquivo de dados inválido. Começando uma lista nova.")
        return []


def salvar_gastos(gastos: list[Gasto]) -> None:
    """Grava a lista de gastos no arquivo JSON."""
    with ARQUIVO_DADOS.open("w", encoding="utf-8") as arquivo:
        json.dump([asdict(g) for g in gastos], arquivo, ensure_ascii=False, indent=2)


# ---------------------------------------------------------------------------
# Funções auxiliares de entrada e formatação
# ---------------------------------------------------------------------------
def formatar_reais(valor: float) -> str:
    """Formata um número no padrão brasileiro: R$ 1.234,56."""
    texto = f"{valor:,.2f}"
    return "R$ " + texto.replace(",", "X").replace(".", ",").replace("X", ".")


def ler_texto(mensagem: str) -> str:
    """Pede um texto ao usuário e repete a pergunta se vier vazio."""
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("  Este campo não pode ficar vazio.")


def ler_valor(mensagem: str) -> float:
    """Pede um valor positivo (aceita vírgula ou ponto)."""
    while True:
        entrada = input(mensagem).strip().replace(",", ".")
        try:
            valor = float(entrada)
            if valor > 0:
                return valor
            print("  O valor precisa ser maior que zero.")
        except ValueError:
            print("  Valor inválido. Exemplo: 25,90")


def ler_data(mensagem: str) -> str:
    """Pede uma data no formato DD/MM/AAAA. Enter usa a data de hoje."""
    while True:
        entrada = input(mensagem).strip()
        if not entrada:
            return date.today().isoformat()
        try:
            return datetime.strptime(entrada, "%d/%m/%Y").date().isoformat()
        except ValueError:
            print("  Data inválida. Use o formato DD/MM/AAAA.")


def data_para_exibicao(data_iso: str) -> str:
    """Converte AAAA-MM-DD para DD/MM/AAAA."""
    return datetime.strptime(data_iso, "%Y-%m-%d").strftime("%d/%m/%Y")


# ---------------------------------------------------------------------------
# Ações do menu
# ---------------------------------------------------------------------------
def adicionar_gasto(gastos: list[Gasto]) -> None:
    """Cadastra um novo gasto."""
    print("\n--- Novo gasto ---")
    descricao = ler_texto("Descrição: ")
    valor = ler_valor("Valor (R$): ")
    categoria = ler_texto("Categoria (ex.: Alimentação, Transporte): ").title()
    data = ler_data("Data (DD/MM/AAAA) [Enter = hoje]: ")

    novo_id = max((g.id for g in gastos), default=0) + 1
    gastos.append(Gasto(novo_id, descricao, valor, categoria, data))
    salvar_gastos(gastos)
    print(f"Gasto #{novo_id} salvo com sucesso!")


def listar_gastos(gastos: list[Gasto]) -> None:
    """Mostra todos os gastos em formato de tabela, do mais recente ao mais antigo."""
    print("\n--- Seus gastos ---")
    if not gastos:
        print("Nenhum gasto registrado ainda.")
        return

    print(f"{'ID':<4} {'Data':<11} {'Categoria':<14} {'Descrição':<22} {'Valor':>12}")
    print("-" * 66)
    for g in sorted(gastos, key=lambda item: item.data, reverse=True):
        print(
            f"{g.id:<4} {data_para_exibicao(g.data):<11} {g.categoria[:13]:<14} "
            f"{g.descricao[:21]:<22} {formatar_reais(g.valor):>12}"
        )
    print("-" * 66)
    total = sum(g.valor for g in gastos)
    print(f"{'TOTAL':<53} {formatar_reais(total):>12}")


def mostrar_resumo(gastos: list[Gasto]) -> None:
    """Mostra o total gasto por categoria, com porcentagem e uma barra visual."""
    print("\n--- Resumo por categoria ---")
    if not gastos:
        print("Nenhum gasto registrado ainda.")
        return

    totais: dict[str, float] = {}
    for g in gastos:
        totais[g.categoria] = totais.get(g.categoria, 0) + g.valor

    total_geral = sum(totais.values())
    for categoria, total in sorted(totais.items(), key=lambda par: par[1], reverse=True):
        porcentagem = total / total_geral * 100
        barra = "█" * round(porcentagem / 5)
        print(f"{categoria:<14} {formatar_reais(total):>12}  {porcentagem:5.1f}%  {barra}")
    print(f"\nTotal geral: {formatar_reais(total_geral)}")


def remover_gasto(gastos: list[Gasto]) -> None:
    """Remove um gasto pelo ID."""
    print("\n--- Remover gasto ---")
    if not gastos:
        print("Nenhum gasto para remover.")
        return

    try:
        id_alvo = int(input("ID do gasto a remover: ").strip())
    except ValueError:
        print("ID inválido.")
        return

    for g in gastos:
        if g.id == id_alvo:
            gastos.remove(g)
            salvar_gastos(gastos)
            print(f"Gasto #{id_alvo} ('{g.descricao}') removido.")
            return
    print(f"Não encontrei nenhum gasto com ID {id_alvo}.")


# ---------------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------------
def mostrar_menu() -> None:
    print("\n=============================")
    print("      CONTROLE DE GASTOS     ")
    print("=============================")
    print("1 - Adicionar gasto")
    print("2 - Listar gastos")
    print("3 - Resumo por categoria")
    print("4 - Remover gasto")
    print("0 - Sair")


def main() -> None:
    gastos = carregar_gastos()
    acoes = {
        "1": adicionar_gasto,
        "2": listar_gastos,
        "3": mostrar_resumo,
        "4": remover_gasto,
    }

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "0":
            print("Até logo!")
            break
        acao = acoes.get(opcao)
        if acao:
            acao(gastos)
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()