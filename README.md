# RoundRobin PIBEX – Distribuição de Bolsas (UEFS)

Corrige o resultado preliminar do SISTEX segundo o **Edital PIBEX 01/2026 – Geral**: você envia a planilha do SISTEX e recebe a mesma planilha com a classificação corrigida.

**Versão 2.0** (dez/2026). A versão 1.0 foi usada nos editais PIBEX 2025.

## Como usar

**Site (sem instalar nada):** abra o `pibex_bolsas.html` no navegador, envie a planilha, informe o número de bolsas e baixe o resultado. A planilha é processada no próprio navegador e não é enviada a nenhum servidor.

**Script:**

```bash
pip install pandas openpyxl
```

```bash
python3 roundrobin.py Resultado_preliminar.xlsx 0 320
```

Os parâmetros são `arquivo`, `bolsas do edital específico` e `bolsas do edital geral`.

## O que sai

O arquivo `resultado_preliminar_corrigido.xlsx` tem duas abas:
- **Resultado:** a planilha original, sem nenhum valor alterado, com as colunas **Status corrigido**, **Vaga ocupada**, **Rodada** e **Justificativa da classificação**. As linhas cujo status difere do SISTEX ficam em **vermelho**.
- **Consolidação:** bolsas por programa, projeto, orientador e subgrupo de cota.

## Regras

- **Eliminação:** Nota Final < 7,0, ou média do plano de trabalho < 28. A média do plano é arredondada para 1 casa, então 27,95 é aprovado.
- **Classificação:** pela "Nota Final do pedido de bolsa".
- **Desempate (item 10.3):** plano de trabalho (média com 2 casas), depois currículo docente, depois currículo discente.
- **Rodadas:** 1 bolsa por programa ou projeto; depois a 2ª bolsa para programas; depois a classificação geral.
- **Limites:** 4 bolsas por orientador, 4 por projeto e 6 por programa.
- **Cotas:** 50% das bolsas são reservadas, divididas em 70% para negros, 20% para não negros e 10% para outros. A sobra vai primeiro para os outros subgrupos de cota e depois para a ampla, e a distribuição recomeça do zero com as novas vagas.

Os trechos alterados em relação à 1.0 estão marcados no código com `# ALTERADO` e `# NOVO`.

## Autoria

Profa. Dra. Pamela Michele Candida Cortez, UEFS. A versão 2.0 foi desenvolvida com apoio do Claude Code (Anthropic).
É vedada a reprodução.
