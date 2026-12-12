# RoundRobin PIBEX – Distribuição de Bolsas (UEFS)

Corrige o resultado do SISTEX segundo os **Editais PIBEX 01/2026 – Geral** e **02/2026 – Programas Específicos**: você envia a planilha de um edital ou as duas e recebe cada planilha com a classificação corrigida.

**Versão 2.2** (dez/2026). Trata o Edital PIBEX 01/2026 – Geral e o Edital PIBEX 02/2026 – Programas Específicos, com uma ou as duas planilhas do SISTEX (preliminar ou pós-recursos). A versão 1.0 foi usada nos editais PIBEX 2025.

## Como usar

**Site (sem instalar nada):** abra o `pibex_bolsas.html` no navegador, envie a planilha do edital geral, a do específico ou as duas, informe o número de bolsas e baixe as planilhas corrigidas. A planilha é processada no próprio navegador e não é enviada a nenhum servidor.

**Script:**

```bash
pip install pandas openpyxl
```

```bash
python3 roundrobin.py geral.xlsx especifico.xlsx 50 320
```

Os parâmetros são uma ou duas planilhas (em qualquer ordem), as `bolsas do edital específico` e as `bolsas do edital geral`. Com as duas planilhas, o edital específico é distribuído primeiro e as bolsas que sobrarem vão para o edital geral.

## O que sai

Sai uma planilha por edital (`resultado_edital_geral_corrigido.xlsx` e/ou `resultado_edital_especifico_corrigido.xlsx`), cada uma com duas abas:
- **Resultado:** a planilha original, sem nenhum valor alterado, com as colunas **Status corrigido**, **Vaga ocupada**, **Rodada** e **Justificativa da classificação**. O Status corrigido é **Habilitado** (recebeu bolsa), **Cadastro Reserva** (aprovado, com Nota Final ≥ 7,0 e plano ≥ 28, mas sem bolsa) ou **Não Aprovado** (eliminado). As linhas cujo status difere do SISTEX ficam em **vermelho**.
- **Consolidação:** bolsas por programa, projeto, orientador e subgrupo de cota.

## Regras

- **Eliminação:** Nota Final < 7,0, ou média do plano de trabalho < 28. A média do plano é arredondada para 1 casa, então 27,95 é aprovado.
- **Classificação:** pela "Nota Final do pedido de bolsa".
- **Desempate (item 10.3):** plano de trabalho (média com 2 casas), depois currículo docente, depois currículo discente.
- **Edital específico:** distribuído primeiro, com até 10 bolsas por Programa: pela classificação. Se faltar cotista para completar a reserva porque o Programa encheu, o cotista mais bem classificado entra no lugar do candidato de menor nota da ampla no mesmo Programa, só o necessário. A reserva de 50% para ações afirmativas vale para o edital todo (item 2.1.2, Errata 05: 17 negros, 5 não negros e 3 outros). As bolsas que sobrarem vão para o edital geral (item 2.7.2).
- **Rodadas (edital geral):** 1 bolsa por programa ou projeto; depois a 2ª bolsa para programas; depois a classificação geral.
- **Limites:** 4 bolsas por orientador em cada edital (os editais são independentes); no edital geral, 4 por projeto e 6 por programa.
- **Cotas:** 50% das bolsas são reservadas, divididas em 70% para negros, 20% para não negros e 10% para outros, calculadas sobre as bolsas do edital (no geral, as bolsas cedidas pelo específico entram na ampla). A sobra vai primeiro para os outros subgrupos de cota e depois para a ampla, e a distribuição recomeça do zero com as novas vagas.

Os trechos alterados em relação à 1.0 estão marcados no código com `# ALTERADO` e `# NOVO`.

## Documentação

- [`ALGORITMO_PIBEX.md`](ALGORITMO_PIBEX.md): o algoritmo passo a passo, com o porquê de cada decisão.
- [`PROMPT_PIBEX_2027.md`](PROMPT_PIBEX_2027.md): todas as regras e decisões de 2026, prontas para usar como prompt no próximo edital.

> ⚠️ Não faça commit de planilhas com dados de estudantes (LGPD). O `.gitignore` já as ignora.

## Autoria

Profa. Dra. Pamela Michele Candida Cortez, UEFS. As versões 2.x foram desenvolvidas com apoio do Claude Code (Anthropic).
É vedada a reprodução.
