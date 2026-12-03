# Handoff: apresentação final do Capital Injection

Leia este arquivo inteiro ANTES de qualquer coisa. Ele foi escrito pelo Claude que trabalhou com o Bruno no PC, na véspera da entrega final (02/12/2026). A apresentação é em 03/12/2026 (Sprint 12), neste notebook. O Bruno quer que tudo funcione perfeito, sem imprevistos.

## O que fazer quando o Bruno abrir o VS Code aqui

Não pergunte nada, execute nesta ordem e avise quando estiver pronto:

1. Se a pasta `capital-injection` ainda não existe neste computador, clone `https://github.com/Brunera14/capital-injection.git`. Se existe, rode `git pull`.
2. Confirme que o arquivo `.env` existe dentro da pasta, com a linha `BRAPI_TOKEN=...` preenchida. Ele NÃO vem do GitHub (o repositório é público). Se faltar, pare e avise o Bruno para copiar o `.env` do PC dele. Sem o token, a WEGE3 e a ABEV3 não são encontradas e as cotações falham.
3. Confirme `python --version` e `git --version`. Se faltar algum, avise com o passo exato de instalação (Python com "Add to PATH").
4. Rode `apresentacao.bat` (ele instala as dependências, recarrega o cenário da apresentação, abre o navegador em http://127.0.0.1:5000/ e inicia o app). Se o `.bat` falhar, faça manual: `python -m pip install -r requirements.txt`, `python seed_apresentacao.py`, `python app.py`.
5. Rode `python -m pytest -q` e confirme que dá 32 passando.
6. Faça a conferência abaixo ("Conferência rápida") e diga ao Bruno que está pronto.

## Preferências do Bruno (valem sempre)

- Responder em português do Brasil, linguagem simples e direta. NUNCA usar travessão (o traço longo) em nenhum texto, nem em código, comentários ou commits.
- Fazer em vez de perguntar. Ser curto, o custo de tokens importa.
- Ele é iniciante em código. Explicar em português simples.
- Commits em português, claros. Nunca commitar o `.env`.

## O projeto

Projeto Integrador da faculdade (CEUB). Calculadora de aporte que rebalanceia uma carteira pelo método "sem venda": o aporte é distribuído só entre os ativos que estão abaixo do valor alvo, sem vender nada. Uso pessoal, 1 usuário, roda local.

- Stack: Python, Flask, HTML/CSS/JavaScript puro, SQLite, brapi.dev (cotações), pytest.
- Arquivos: `app.py` (rotas), `calculo.py` (motor de cálculo, funções puras), `banco.py` (SQLite, consolidar, histórico, desfazer/refazer), `cotacao.py` (brapi), `static/app.js`, `static/style.css`, `templates/index.html`, `seed_apresentacao.py` (cenário), `apresentacao.bat` (atalho), `docs/` (fonte de verdade das regras).
- O banco `capital_injection.db` é local e ignorado pelo git. Cada computador tem o seu. O cenário vem do seed.
- Estado: app completo. Testes: 32 passando. Pendência no README: issue #87 "Testes completos e validação final" ainda marcada como "A fazer" (pode marcar como Feita depois da apresentação, com commit e push).

## O cenário da apresentação (já planejado, NÃO mude sem o Bruno pedir)

`python seed_apresentacao.py` apaga carteira, histórico e operações e carrega o ponto de partida. Rode de novo sempre que ele quiser reiniciar (ou use o `apresentacao.bat`).

Ponto de partida: 4 ativos, 25% de alvo cada (soma 100%), preços de uma semana atrás DE PROPÓSITO (para o botão "Atualizar cotações" mostrar mudança ao vivo, já que o mercado estará fechado e o preço real é o último fechamento):

| Ativo | Qtd | Preço inicial (semana passada) | Preço real (fechamento de 02/12) |
|---|---|---|---|
| PETR4 | 50 | 42,30 | 41,81 |
| VALE3 | 25 | 58,10 | 57,25 |
| ITUB4 | 35 | 40,70 | 41,34 |
| ABEV3 | 90 | 16,30 | 15,90 |

Histórico começa vazio e COLAPSADO (o `<details>` do histórico não tem `open`; o Bruno abre na hora).

## Roteiro ao vivo (10 a 15 min)

1. Abertura: problema (investir o aporte sem vender nada) e persona.
2. Mostrar a carteira inicial.
3. Clicar em "Atualizar cotações": os preços mudam de verdade.
4. Adicionar só a **WEGE3**: digitar "weg" e escolher na sugestão. Ela entra com qtd 1 e alvo 10% de propósito. A soma passa de 100% e o app bloqueia o cálculo com o aviso.
5. Ajustar a qtd da WEGE3 para **30**.
6. Ajustar os alvos para 20% nesta ordem (o aviso vai diminuindo): WEGE3 10 para 20 ("Reduza 20%"), PETR4 25 para 20, VALE3 25 para 20, ITUB4 25 para 20, ABEV3 25 para 20 (fecha 100% e libera o cálculo). Cada campo salva com Enter ou clicando fora.
7. Digitar o aporte **2000** e mostrar o resultado.
8. Consolidar (janelinha de confirmação), abrir o histórico, mostrar editar, excluir, desfazer e refazer.
9. Falha da API: sem internet o app usa o último preço salvo e aceita preço manual.
10. Rodar `pytest` e mostrar os 32 passando.
11. Fechamento: low code vs código e próximos passos.

## Resultado esperado com aporte de R$ 2.000 (5 ativos, 20% cada, cotações de 02/12)

| Ativo | Defasagem | Aporte recomendado | Cotas |
|---|---|---|---|
| PETR4 | -R$ 119 | fica de fora (acima do ideal) | 0 |
| ABEV3 | R$ 541 | R$ 541 | 34 |
| VALE3 | R$ 540 | R$ 540 | 9 |
| ITUB4 | R$ 525 | R$ 525 | 12 |
| WEGE3 | R$ 513 | R$ 394 (última do ranking, recebe só o que sobra) | 8 |

Esses números foram calculados com o motor de cálculo usando os fechamentos de 02/12. Se a cotação mexer, os valores variam uns reais, mas a PETR4 continua de fora e os outros 4 recebem aporte. Confira rodando de verdade (ver "Conferência rápida").

Como explicar: a PETR4 já passou do valor ideal (20% da carteira depois do aporte), então a defasagem é negativa e o app não manda comprar. A soma das defasagens positivas é maior que o aporte, então o último do ranking recebe só o que sobra ("o menor entre a defasagem e o que resta do aporte").

## Fórmulas (para o Bruno explicar)

- Valor Atual = Qtd x Preço
- Valor Alvo pós-aporte = % Alvo x (Total da carteira + Aporte)
- Defasagem = Valor Alvo pós-aporte - Valor Atual (é a necessidade de aporte do ativo, igual à planilha do PI3)
- Defasagem maior que 0: "APORTAR". Menor ou igual a 0: "NÃO APORTAR".
- Ranking da maior para a menor defasagem; cada ativo recebe o menor valor entre a defasagem e o que resta do aporte.
- RN03: a soma dos % Alvo tem que ser 100%, senão o cálculo é bloqueado.
- Um ativo pode estar acima do alvo HOJE e ainda receber aporte, porque a comparação é com o valor pós-aporte (ponto comum de dúvida).

## O que foi feito na véspera (02/12), para você saber o que existe

- Janelinhas no estilo do app (confirmar/cancelar) no lugar dos popups do Chrome. Consolidar só pede confirmação, sem janela de "OK" depois.
- Sugestão de tickers ao digitar no campo Ticker, por código (b3, mxrf) e por nome da empresa (petro, ambev). Usa a lista da brapi baixada uma vez e guardada na memória (cerca de 2 mil ativos, leve). Precisa de internet na primeira digitação. Dica: digitar um ticker qualquer antes de começar, só para aquecer a lista.
- Adicionar ativo só com o ticker: qtd vira 1 e % alvo vira 10% (de propósito, para disparar o aviso). O preço vem da brapi na hora.
- Aviso da regra dos 100% reescrito: "Os percentuais somam mais de 100%. Reduza X% para fechar a porcentagem alvo." (ou "menos de 100%. Adicione X%...").
- Histórico começa colapsado.
- Ajustes visuais: o cartão da carteira não corta mais a lista de sugestões, com cantos arredondados corrigidos.
- `apresentacao.bat` para iniciar do ponto de partida.

## Armadilhas e soluções

- Tela não mudou depois de uma alteração: Ctrl+F5.
- Porta 5000 ocupada (app já rodando): feche o terminal antigo ou outro `python app.py` e rode de novo.
- Cotações falham ou ativo "não encontrado": quase sempre é falta do `.env` ou do token. Sem internet, o app mantém o último preço e o Bruno pode digitar preço manual.
- Quer voltar ao início: `python seed_apresentacao.py` e recarregar a página.
- A brapi grátis permite 1 ativo por chamada; o código já faz uma chamada por ticker.
- Mercado fechado na hora: o preço devolvido é o último fechamento. Isso é esperado.
- O seed apaga os dados locais. Existe um backup antigo dos dados do PC (`capital_injection_antes_da_apresentacao.db`), só no PC, que não está no GitHub.

## Conferência rápida (faça antes de dizer "pronto")

1. A página abre em http://127.0.0.1:5000/ com os 4 ativos do ponto de partida e o histórico fechado.
2. "Atualizar cotações" muda os preços (a lista "Atualizados" deve citar os 4 tickers).
3. Adicionar WEGE3 só com ticker funciona e mostra o aviso de soma acima de 100%.
4. Depois de ajustar tudo como no roteiro e digitar 2000, a PETR4 fica de fora e os outros 4 recebem aporte.
5. Ao final, rodar `python seed_apresentacao.py` para devolver o app ao ponto de partida e recarregar a página (Ctrl+F5). O Bruno precisa encontrá-lo exatamente como no passo 1.

Se algo da conferência falhar, conserte, rode os 32 testes de novo e avise o Bruno com clareza o que mudou.

## Ao terminar

Se mudar qualquer coisa no código, faça commit em português (sem travessão, com o rodapé de coautoria padrão) e push, para o PC e o notebook ficarem iguais. Não commite o `.env` nem arquivos `.db`.
