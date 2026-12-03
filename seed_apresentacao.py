from datetime import datetime, timedelta
from decimal import Decimal

import banco

# Cenario da apresentacao: comeca com 4 ativos conhecidos, 25% cada (soma 100%).
# Ao vivo, adicionar so o ticker da WEGE3 (digitar "weg" mostra a sugestao).
# Ela entra com qtd 1 e alvo 10%, de proposito, e a soma passa de 100%. O app bloqueia
# o calculo (regra RN03). Depois: WEGE3 qtd 30, e todos os 5 alvos em 20%.
# Com aporte de R$ 2.000 o resultado e (planejado):
#   PETR4 fica de fora (acima do ideal), os outros 4 recebem aporte.
#   A WEGE3, ultima do ranking, recebe so o que sobra do aporte.
# Os precos iniciais sao de uma semana atras, de proposito, para o botao de
# atualizar cotacoes mudar os valores ao vivo.
CARTEIRA_APRESENTACAO = [
    ("PETR4", "Acao", "50", "42.30", "0.25"),
    ("VALE3", "Acao", "25", "58.10", "0.25"),
    ("ITUB4", "Acao", "35", "40.70", "0.25"),
    ("ABEV3", "Acao", "90", "16.30", "0.25"),
]


def main():
    conn = banco.conectar()
    semana_passada = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d %H:%M:%S")

    # Apaga a carteira e o historico atuais para o cenario comecar do zero.
    conn.execute("DELETE FROM ativos")
    conn.execute("DELETE FROM historico")
    conn.execute("DELETE FROM operacoes")
    conn.commit()

    for ticker, tipo, qtd, preco, pct_alvo in CARTEIRA_APRESENTACAO:
        banco.salvar_ativo(conn, {
            "ticker": ticker,
            "tipo": tipo,
            "qtd": Decimal(qtd),
            "preco_atual": Decimal(preco),
            "pct_alvo": Decimal(pct_alvo),
            "preco_origem": "api",
            "atualizado_em": semana_passada,
        })

    conn.close()
    print("Cenario da apresentacao carregado em " + banco.NOME_BD_PADRAO + ".")


if __name__ == "__main__":
    main()
