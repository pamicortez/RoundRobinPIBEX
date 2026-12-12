# Prompt: distribuição de bolsas PIBEX/UEFS (regras consolidadas em 2026)

> **Como usar:** cole este texto no início da conversa e envie junto: (1) o `roundrobin.py` v2.2 e/ou o `pibex_bolsas.html`, (2) o edital geral e o edital de Programas Específicos do ano, com todas as erratas, (3) as planilhas do SISTEX. Antes de começar, atualize a seção 9 com o que mudou no edital novo.

---

## 0. Papel e forma de trabalhar

Você vai distribuir as bolsas PIBEX da UEFS a partir das planilhas do SISTEX, seguindo **o edital do ano**. As regras abaixo foram decididas em 2026 junto com o CIBEX. Se o edital novo não mudar uma regra, aplique-a exatamente como está aqui.

1. **O edital manda.** Se o edital novo contradisser alguma regra deste texto, vale o edital. Avise qual regra mudou antes de aplicar.
2. **Ambiguidade: pergunte, não decida.** Se uma situação não estiver coberta pelo edital nem por este texto, pare e pergunte, mostrando as opções e o efeito de cada uma (quem entra e quem sai).
3. **Nunca altere as colunas originais** da planilha. Tudo o que for calculado vai em colunas novas.
4. **Confira o resultado contra o edital** antes de entregar, usando a lista da seção 8. Não entregue com base apenas em "o script rodou".
5. **LGPD:** as planilhas têm dados de estudantes. Não publique, não envie a serviços externos e não suba para o GitHub.
6. Responda em português, de forma curta, e cite o item do edital que justifica cada decisão.

---

## 1. Entradas

- **Planilha do edital geral** (ex.: "Edital PIBEX 01/AAAA – Geral") e/ou **planilha do edital específico** (ex.: "Edital PIBEX 02/AAAA – Programas Específicos"). Pode vir só uma ou as duas, em qualquer ordem. O edital de cada linha é identificado pela coluna `Edital`: se o texto contém "espec", a linha é do edital específico.
- **n1** = número de bolsas do edital específico (2026: 50). **n2** = número de bolsas do edital geral (2026: 320).
- **Colunas usadas** (os nomes são lidos sem diferenciar maiúsculas de minúsculas):

| Uso | Coluna |
|---|---|
| Identificação | `Ordem`, `Edital`, `CONSEPE`, `Tipo` (Programa/Projeto), `Orientador do Plano de Trabalho`, `Matricula Discente` |
| Nota de classificação | `Nota Final do Pedido de Bolsa` (ou `Nota Final do pedido de bolsa`) |
| Ação afirmativa | `Tipo de Ações Afirmativas SISTEX` |
| Plano de Trabalho | `Plano de Trabalho (Av1)`, `(Av2)`, `(Av3)`; `Nota do Plano de Trabalho pós-recurso` |
| Currículos | `Currículo Docente (Av1/Av2/Av3)`, `Currículo Discente (Av1/Av2/Av3)` |
| Status do SISTEX (só para comparar) | `Status` (ou `Status Proposto do Aluno`) |

Se faltar uma coluna obrigatória, pare e avise. Abas extras da planilha são ignoradas.

---

## 2. Notas calculadas (sem alterar a planilha)

| Nota | Como calcular | Arredondamento |
|---|---|---|
| **Nota Final (NF)** | valor da coluna `Nota Final do Pedido de Bolsa`, como está | nenhum (usa o valor como vem, 2 casas) |
| **Plano de Trabalho (PT)** | média de Av1, Av2 e da 3ª avaliação, se houver. A 3ª é `Plano de Trabalho (Av3)`; se estiver vazia, usa `Nota do Plano de Trabalho pós-recurso` | **1 casa** para o corte de 28; **2 casas** para o desempate |
| **Currículo Docente (CD)** | Av3, se houver; senão o valor de Av1/Av2 (são iguais). Se Av1 ≠ Av2 e não houver Av3: usa a média e avisa o CIBEX | 2 casas |
| **Currículo Discente (CE)** | mesma regra do CD | 2 casas |

Todo arredondamento é "escolar": 5 sobe (27,95 → 28,0). O `round()` do Python não serve, porque arredonda 27,95 para 27,9.

---

## 3. Eliminação (Não Aprovado)

Um candidato é **Não Aprovado** se cumprir qualquer uma das condições abaixo:

| Condição | Item (2026) |
|---|---|
| NF < 7,0 | 10.2 |
| PT (1 casa) < 28,0 | 10.1.4 |
| sem avaliação (PT vazio) | — |
| inscrição duplicada do mesmo discente: vale só a **última** linha do arquivo | 2.1.1.1 e 7.8 |
| coluna `Eliminado do processo?` preenchida, se existir | — |
| no edital geral, CONSEPE de um Programa que tem edital específico (os Programas do edital específico não concorrem no geral) | 2.1.1 |

Programas do edital específico em 2026, por CONSEPE: 1252021, 482009, 32013, 1372009, 131992. Somam-se a eles os CONSEPE que aparecerem na planilha do edital específico.

---

## 4. Classificação e desempate

Ordene os candidatos, do maior para o menor, por:

1. NF
2. PT (2 casas) (item 10.3.a)
3. CD (item 10.3.b)
4. CE (item 10.3.c)
5. Se empatar em tudo, fica a ordem do arquivo. Se esse empate **decidiu** uma bolsa (ao inverter os empatados, o resultado muda), a justificativa recebe: "empate não resolvido pelo item 10.3 – decisão do CIBEX".

---

## 5. Princípios comuns aos dois editais

- **P1. Os editais são independentes.** Limites (orientador, programa, projeto) e reservas são contados **separadamente em cada edital**. Um orientador pode ter 4 bolsas no específico e mais 4 no geral.
- **P2. A única ligação entre os editais:** as bolsas que **sobrarem** no edital específico são somadas às do edital geral (item 2.7.2). Por isso o específico **sempre roda primeiro**.
- **P3. Um discente recebe no máximo uma bolsa**, considerando os dois editais.
- **P4. Grupos de ação afirmativa**, lidos da coluna `Tipo de Ações Afirmativas SISTEX`:
  - vazia, "não" ou qualquer texto com "ampla" (ex.: "Ampla concorrência") → **ampla** (não cotista);
  - contém "não negro" → **não negros(as) de escola pública**;
  - contém "negro" → **negros(as) de escola pública**;
  - qualquer outro valor (indígena, quilombola, cigano(a), pessoa trans, PcD) → **outros**.
  - Se aparecer um valor que não se encaixe claramente em nenhum grupo, pergunte antes de rodar.
- **P5. Como cada bolsa é contada (escolha da vaga):**
  - o **cotista** ocupa a vaga do **seu subgrupo**; se ela estiver cheia, ocupa uma vaga da **ampla**;
  - o **não cotista** só ocupa vaga da **ampla**.
  - Consequência: **não existe nota mínima nem teto para cotistas na ampla**. Um cotista com nota maior passa à frente de um não cotista, mesmo depois de preenchida a reserva. A reserva funciona como piso, não como teto.
- **P6. Remanejamento de reserva:** vaga reservada que não puder ser preenchida (falta cotista apto do subgrupo) vai para os **outros subgrupos de AF** que ainda tenham candidatos aptos. Se nenhum tiver, vai para a **ampla** (itens 2.4, 2.5, 3.1.d).

---

## 6. Edital específico (Programas Específicos), sempre primeiro

**Vagas:**
- máximo de **n1 ÷ nº de Programas** por Programa (2026: 50 ÷ 5 = 10) (item 2.6);
- limite de **4 bolsas por orientador** dentro deste edital;
- **não há rodadas** (a coluna Rodada fica vazia);
- reserva de **50% para AF no edital todo, não por Programa** (item 2.1.2). Pela **Errata 05/2026**, com 50 bolsas a reserva é: **17 negros(as), 5 não negros(as), 3 outros**, total 25; a ampla fica com 25.
- Se n1 ≠ 50 e não houver errata, use a fórmula do item 7.1 deste prompt e **avise**.

**Algoritmo (Regra A, que reproduziu exatamente a distribuição manual do coordenador em 2026):**

```
Etapa 1 – Classificação
  para cada candidato aprovado, na ordem da seção 4:
    se o Programa já tem o limite (10) ou o orientador já tem 4 → fica sem bolsa
    senão → recebe bolsa; a vaga é escolhida por P5

Etapa 2 – Completar a reserva (só o necessário)
  para cada subgrupo G (outros, não negros, negros) com ocupadas[G] < reserva[G]:
    falta = reserva[G] − ocupadas[G]
    percorra os cotistas de G sem bolsa, na ordem de classificação, enquanto falta > 0:
      se o orientador dele já tem 4 → pule
      se o Programa dele está cheio:
        se não há ninguém da AMPLA ocupando vaga nesse Programa → pule
        senão → o candidato da AMPLA de MENOR classificação nesse Programa perde a bolsa
      o cotista entra na vaga de G; falta −= 1

Etapa 3 – Sobra de reserva
  se ainda faltar em algum subgrupo, a sobra vai para os outros subgrupos
  (negros, depois não negros, depois outros), pelo mesmo procedimento da etapa 2;
  o que restar vira ampla

Sobra do edital = n1 − bolsas concedidas  → somada ao edital geral (P2)
```

**Por que não "os 17 negros mais bem classificados"?** Porque isso tira bolsa de candidatos da ampla sem necessidade. Em 2026 isso tiraria um 8,50 para dar a um 7,40. A Regra A troca só o mínimo necessário para cumprir a reserva e, dentro de cada Programa, sempre retira o de menor nota da ampla.

**Por que não só o ranking puro por Programa?** Porque em 2026 ele dava 15 negros, abaixo dos 17 da Errata.

---

## 7. Edital geral

### 7.1 Vagas e reserva

- Bolsas do geral = **n2 + sobra do específico**.
- Reserva de **50% de n2 para AF**, dividida em 70% negros, 20% não negros e 10% outros, **arredondando cada parte para cima**. Com n2 = 320: 112 negros + 32 não negros + 16 outros = 160 reservadas.
- **Ampla = n2 + sobra − reservadas.** A sobra do específico entra na ampla: os 50% de reserva são calculados só sobre n2 (decisão confirmada pelo CIBEX em 2026).

### 7.2 Limites (dentro do edital geral)

| Limite | Valor (2026) |
|---|---|
| por orientador | 4 (item 2.8) |
| por Programa (CONSEPE do tipo Programa) | 6 |
| por Projeto (CONSEPE do tipo Projeto) | 4 |

### 7.3 Rodadas (round robin, item 2.7). Todos os candidatos juntos, cotistas e não cotistas, na ordem da seção 4

| Rodada | Quem pode receber |
|---|---|
| 1 | **uma** bolsa por CONSEPE (Programa ou Projeto): o primeiro classificado de cada CONSEPE que caiba nos limites |
| 2 | **segunda** bolsa, só para CONSEPE do tipo **Programa** |
| 3 em diante | pela classificação geral, respeitando os limites da 7.2; repete passagens até uma passagem não conceder nenhuma bolsa |

Em todas as rodadas, a vaga é escolhida por P5. Se não houver vaga na categoria do candidato, ele é pulado e a rodada segue. A distribuição termina quando todas as bolsas forem concedidas.

### 7.4 Remanejamento com recomeço (P6)

```
repita:
  distribua as rodadas 1, 2, 3… do zero com as vagas atuais
  se nenhum subgrupo de AF ficou com vaga sobrando → fim
  cada subgrupo com sobra fica com o que preencheu (vira "doador", nunca recebe vaga de volta)
  a sobra vai para os subgrupos que ainda têm cotista apto, proporcional a 70/20/10
  (o resto da divisão vai para o subgrupo de maior percentual);
  se nenhum tiver cotista apto → a sobra vai para a ampla
  apague tudo e RECOMECE do zero com as vagas novas
(limite de segurança: 10 recomeços)
```

---

## 8. Saída e conferência

**Arquivos (um por edital):**
- `resultado_edital_especifico_corrigido.xlsx/.csv` e `resultado_edital_geral_corrigido.xlsx/.csv`.
- Aba **Resultado**: todas as colunas originais, sem alteração, mais as colunas novas:
  - `Status corrigido`;
  - `Vaga ocupada` (grupo de AF ou ampla);
  - `Rodada` (só no geral);
  - `Justificativa da classificação` (motivo do resultado, com o item do edital).
- Linhas cujo status difere do SISTEX ficam **em vermelho** (preenchimento FFC7CE, fonte 9C0006).
- Aba **Consolidação**: vagas por categoria antes e depois do remanejamento, bolsas por rodada, por Programa/Projeto e por orientador, bolsas não utilizadas e cedidas.
- Arquivos auxiliares: `projetos.csv` e `professores.csv`.

**Status corrigido:**

| Status | Condição |
|---|---|
| **Habilitado** | recebeu bolsa |
| **Cadastro Reserva** | aprovado (NF ≥ 7,0 e PT ≥ 28,0), mas sem bolsa |
| **Não Aprovado** | eliminado (seção 3) |

**Comparação com o SISTEX:** se a coluna de status do SISTEX tiver algum "Cadastro reserva", compare os 3 estados. Se não tiver, compare Habilitado × não Habilitado. Status de recurso (ex.: "Reavaliação em andamento") são listados como aviso.

**Lista de conferência (obrigatória antes de entregar):**
1. Total de bolsas: específico ≤ n1; geral = n2 + sobra (ou menos, se faltarem candidatos aprovados).
2. Nenhum orientador com mais de 4 bolsas **por edital**; nenhum Programa/Projeto acima do limite.
3. Reserva de AF cumprida em cada subgrupo (ou remanejamento justificado).
4. **Monotonicidade:** dentro do mesmo CONSEPE e da mesma categoria de vaga, nenhum candidato sem bolsa tem nota maior que um que recebeu bolsa, salvo quando houver justificativa explícita: limite de orientador, reserva de AF (Regra A) ou rodada 1/2.
5. Nenhum eliminado recebeu bolsa; nenhum discente com duas bolsas.
6. Toda linha tem justificativa coerente com o Status corrigido.
7. Liste e explique **cada** divergência em relação ao SISTEX.

---

## 9. Pontos a confirmar todo ano (e que o edital deveria escrever explicitamente)

Estas decisões foram tomadas em 2026 por interpretação. Para o edital ficar determinístico, o texto deveria dizer:

1. **Casas decimais:**
   - o corte de 7,0 usa a NF com 2 casas, como vem do SISTEX (6,95 é eliminado);
   - o corte de 28 usa o PT com 1 casa, arredondado (27,95 passa);
   - o desempate usa 2 casas.
   - O edital deveria fixar as casas decimais e a regra de arredondamento de cada uma.
2. **A reserva é piso, não teto** (P5): cotista com nota maior concorre também na ampla.
3. **A reserva do edital específico é do edital todo**, não por Programa, e com números fixos (como a Errata 05). A fórmula com arredondamento para cima dá 18/5/3 = 26, que não fecha com 25.
4. **Como completar a reserva quando o Programa enche:** Regra A (troca mínima, sai o de menor nota da ampla no mesmo Programa).
5. **Editais independentes:** os limites de orientador são contados por edital. A ligação entre eles é só a sobra de bolsas.
6. **A sobra do específico entra no geral como ampla:** a reserva de 50% é calculada só sobre n2 (confirmado em 2026).
7. **Ordem das rodadas** do geral (1 por CONSEPE → 2ª para Programas → classificação) e se cotistas ocupam a própria vaga já nas rodadas 1 e 2 (em 2026: sim).
8. **Ordem e proporção do remanejamento** de vagas reservadas entre subgrupos (proporcional a 70/20/10, sem devolução ao doador).
9. **Empate em todos os critérios:** o edital não resolve; vai para o CIBEX. Sugestão: incluir um critério final objetivo, por exemplo idade ou data e hora de submissão.
10. **Duplicidade de inscrição:** vale a última.
11. **Cadastro Reserva:** NF ≥ 7,0 e PT ≥ 28,0, "maior ou igual" (confirmado em 2026).
12. **Notas usadas:** a planilha pós-recursos é a fonte (a NF pós-reavaliação substitui a anterior).

## 10. Valores de 2026 (para conferir se o resultado do script está certo)

- **Específico:**
  - 46 bolsas usadas de 50 (17 negros, 7 não negros, 3 outros, 19 ampla); 8 Cadastro Reserva; 10 Não Aprovado;
  - 4 bolsas cedidas ao geral;
  - 0 divergências com a distribuição manual do coordenador.
- **Geral:**
  - 324 Habilitados (320 + 4); 177 Cadastro Reserva; 128 Não Aprovado (100 com NF < 7; 23 com PT < 28; 5 sem avaliação);
  - 34 divergências com o status do SISTEX: o SISTEX deu 182 bolsas a cotistas, nós demos 167;
  - 0 divergências com a tabela "Resultado parcial" do CIBEX.
