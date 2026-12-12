# Como o `roundrobin.py` v2.2 distribui as bolsas PIBEX: decisões, algoritmo e porquês

Este documento descreve o que o script faz, por que faz e qual ideia de algoritmo está por trás de cada passo. A versão de partida é a 1.0 (2025). A versão final, a 2.2, foi construída ao longo de 2026, com correções feitas a partir das observações do CIBEX.

---

## Visão geral (o algoritmo inteiro em 12 linhas)

```
1. LER as planilhas (geral e/ou específico) e juntar numa tabela só
2. CALCULAR notas auxiliares (NF, PT, CD, CE) sem tocar nas colunas originais
3. ELIMINAR quem não atinge os mínimos            → "Não Aprovado"
4. ORDENAR todos por NF, PT, CD, CE (ordenação estável)
5. MAPEAR cada candidato para um grupo: ampla, negro, não negro, outros
6. EDITAL ESPECÍFICO (primeiro):
     classificação gulosa com teto por Programa
     + "troca mínima" para completar a reserva (Regra A)
     sobra = n1 − bolsas usadas
7. EDITAL GERAL (depois), com contadores de orientador zerados:
     vagas = n2 (reserva de 50% sobre n2) + sobra (na ampla)
     round robin em rodadas (1 por CONSEPE → 2ª p/ Programa → ranking)
     remanejamento de reserva com RECOMEÇO até estabilizar
8. DETECTAR empates que decidiram vaga (teste de perturbação)
9. ROTULAR: Habilitado / Cadastro Reserva / Não Aprovado
10. JUSTIFICAR cada linha com o motivo e o item do edital
11. COMPARAR com o status do SISTEX e pintar de vermelho as diferenças
12. GRAVAR um arquivo por edital (Resultado + Consolidação)
```

---

## Passo 1. Leitura

```
para cada arquivo enviado:
    ler .xlsx ou .csv
    marcar de qual arquivo veio a linha (para gravar separado no final)
resolver nomes de colunas sem diferenciar maiúsculas
    e aceitando nomes alternativos ("Status" ou "Status Proposto do Aluno", etc.)
se faltar coluna obrigatória → parar com ERRO
```

**Por quê:** depois dos recursos, o SISTEX renomeou colunas e o script quebrou. Ler os nomes de forma tolerante, mas parar com erro se uma coluna obrigatória faltar, evita os dois riscos: quebrar à toa e calcular com dado errado sem perceber.

**Ideia algorítmica:** separar a entrada do processamento. O resto do código não sabe como a coluna se chamava na planilha.

---

## Passo 2. Notas auxiliares

```
NF  = Nota Final do Pedido de Bolsa                       (como está)
PT  = média(Av1, Av2, Av3 ou "Plano pós-recurso")
      PT_corte     = arredonda(PT, 1 casa)
      PT_desempate = arredonda(PT, 2 casas)
CD  = Av3 se existir, senão Av1/Av2 (se diferentes: média + aviso)
CE  = idem
arredonda = "5 sobe" (Decimal ROUND_HALF_UP)
```

**Por quê:**
- A NF não é recalculada porque é o número oficial do SISTEX. Recalcular abriria divergência entre o nosso valor e o publicado.
- O PT do corte usa 1 casa porque o edital fala em "28" e 27,95 arredondado dá 28,0.
- O `round()` do Python usa o "arredondamento do banqueiro" e daria 27,9, eliminando alguém indevidamente. Por isso o script usa `Decimal`.
- Os currículos não são média: os avaliadores 1 e 2 dão a mesma nota, e o 3º avaliador, quando existe, substitui.

**Ideia algorítmica:** colunas internas (`_nota`, `_plano_corte`…). Os dados originais ficam intocados e o cálculo fica auditável.

---

## Passo 3. Eliminação

```
Não Aprovado se:
    NF < 7,0                         (item 10.2)
    PT_corte < 28,0                  (item 10.1.4)
    sem avaliação
    inscrição duplicada → mantém só a ÚLTIMA (itens 2.1.1.1 e 7.8)
    edital geral + CONSEPE de Programa com edital específico (item 2.1.1)
```

**Por quê:** é a aplicação literal do edital. A duplicidade vale a última porque o edital diz que a nova inscrição substitui a anterior.

---

## Passo 4. Ordenação

```
ordenar decrescente por (NF, PT_desempate, CD, CE), ordenação ESTÁVEL
```

**Por quê:** o item 10.3 define exatamente essa ordem de desempate. A ordenação estável faz com que um empate total mantenha a ordem do arquivo, de forma previsível e repetível, nunca aleatória.

**Ideia algorítmica:** todo o resto é "guloso sobre uma lista ordenada". Percorre-se a lista de cima para baixo e cada candidato leva a bolsa se couber. Com isso, **quem tem nota maior sempre é analisado antes**, e esse é o princípio de justiça do edital.

---

## Passo 5. Grupos de ação afirmativa

```
vazio / "não" / contém "ampla"   → ampla
contém "não negro"               → não negro
contém "negro"                   → negro
outro valor                      → outros (indígena, quilombola, cigano, trans, PcD)
```

**Por quê:** a v1.0 usava expressão regular. "Não Negros" casava com "negro", e quem não era cotista caía em "outros". O mapeamento explícito, testando "não negro" **antes** de "negro", elimina esse erro.

---

## Passo 6. A ideia central: contar cada bolsa numa "categoria de vaga"

Esta é a ideia que resolve as ações afirmativas nos dois editais.

```
vagas    = {negro: R1, não negro: R2, outros: R3, ampla: total − reservadas}
ocupadas = {negro: 0, não negro: 0, outros: 0, ampla: 0}

escolheVaga(candidato):
    se é cotista do grupo G e ocupadas[G] < vagas[G]:  return G
    se ocupadas[ampla] < vagas[ampla]:                return ampla
    return nenhuma
```

**Por quê:**
- A v1.0 rodava um round robin **separado para cada grupo**. Isso quebrava a lógica das rodadas (um CONSEPE podia levar a "1ª bolsa" em cada grupo) e criava um teto artificial para cotistas.
- Com as categorias, o round robin é **um só para todos**, e a reserva é garantida automaticamente: quando a ampla enche, só cotistas ainda conseguem vaga.
- O cotista tenta primeiro a própria vaga e depois a ampla. Assim, **a reserva é um piso e não um teto**: um cotista com nota 7,94 passa à frente de um não cotista com 7,89, mesmo que já existam mais de 160 cotistas com bolsa. Foi exatamente o que você apontou como correto.

**Ideia algorítmica:** "contabilidade de vagas" (*slot accounting*). Não se separam as pessoas em filas; separam-se as vagas em baldes, e a escolha do balde é determinística.

---

## Passo 7. Edital específico: guloso com teto + troca mínima (Regra A)

```
teto_programa = n1 / nº de Programas            (50/5 = 10, item 2.6)
reserva = Errata 05: negro 17, não negro 5, outros 3   (no EDITAL TODO)

ETAPA 1 – guloso pela classificação
  para cada candidato (ordem do passo 4):
     se Programa cheio ou orientador com 4 → pula
     senão → convoca com escolheVaga

ETAPA 2 – reparo mínimo da reserva
  para cada grupo G abaixo da sua reserva:
     para cada cotista de G sem bolsa (ordem de classificação):
        se orientador cheio → pula
        se Programa cheio:
            sai = convocado da AMPLA de MENOR classificação nesse Programa
            se não existe → pula
            desconvoca(sai)
        convoca(cotista, vaga G)
        até completar a reserva de G

ETAPA 3 – o que não se completou vai para outros grupos (mesma etapa 2); o resto fica na ampla

sobra = n1 − convocados   → vai para o edital geral
```

**Por que existe a etapa 2:** no específico sobram bolsas (cada Programa tem teto 10). A vaga da ampla nunca acaba, e o guloso puro deixa candidatos da ampla de nota alta encherem o Programa antes dos cotistas. Em 2026 o guloso puro dava **15 negros, abaixo dos 17 da Errata**.

**Por que "troca mínima" e não as alternativas:**

| Alternativa | O que faz | Problema |
|---|---|---|
| Reserva por Programa (50% em cada) | 5 por Programa | O edital prevê 50% no edital todo |
| Fórmula com arredondamento para cima | 18/5/3 = 26 | A Errata fixa 17/5/3 = 25 |
| Reserva primeiro ("os 17 negros mais bem classificados") | Ocupa as vagas reservadas antes | Pôs 18 negros e tirou um 8,50 para dar a um 7,40 |
| Ranking puro por Programa | Só a etapa 1 | 15 negros, descumpre a Errata |
| **Regra A (troca mínima)** | Guloso + só as trocas necessárias, sempre retirando a menor nota da ampla no mesmo Programa | Cumpre a reserva e mexe o mínimo na classificação. **Bateu 100% com a distribuição manual do coordenador** |

**Ideia algorítmica:** "solução gulosa + reparo local". Primeiro a solução que respeita a nota; depois, se uma restrição (a reserva) não foi atendida, faz o menor número de trocas possível e escolhe para sair quem tem a menor nota. Assim a violação da ordem de classificação fica no mínimo possível.

---

## Passo 8. Edital geral: round robin em rodadas

```
zerar contadores de orientador        (editais independentes)
manter conjunto de alunos já com bolsa (um aluno, uma bolsa)
vagas reservadas = ceil(n2/2 × 70%), ceil(n2/2 × 20%), ceil(n2/2 × 10%)   → 112/32/16
vagas ampla      = n2 + sobra − reservadas                               → 160 + 4

limites: orientador 4, Programa 6, Projeto 4

rodada 1: percorre a lista; cada CONSEPE pode ter no máximo 1 bolsa
rodada 2: idem, só Programas, no máximo 2 bolsas
rodada 3+: percorre a lista com os limites cheios; repete passagens
           até uma passagem não conceder nenhuma bolsa
em todas: a vaga é escolhida por escolheVaga; pare quando acabarem as bolsas
```

**Por quê:**
- As rodadas 1 e 2 implementam o item 2.7: espalhar as bolsas (todo CONSEPE aprovado leva ao menos uma, e os Programas, duas) antes de premiar só a nota.
- Os contadores de orientador são zerados porque **os editais são independentes**: um professor pode ter 4 no específico e mais 4 no geral. Isso foi corrigido depois da sua observação, já que a v1.0 somava os dois.
- Só a sobra é somada, e na ampla, porque a reserva de 50% é sobre as 320 (confirmado por você).
- Correção de bug da v1.0: ela parava se a rodada 2 não aprovasse ninguém, e então a rodada 3 nunca acontecia.

**Ideia algorítmica:** *round robin* (rodízio) com prioridade. Dentro de cada rodada o critério é a classificação; entre rodadas, a regra é distributiva.

---

## Passo 9. Remanejamento com recomeço (ponto fixo)

```
doadores = {}
repita (até 10 vezes):
    zerar tudo e rodar o passo 8 com as vagas atuais
    sobra[G] = vagas[G] − ocupadas[G] para cada grupo de cota
    se não há sobra → FIM
    para cada G com sobra: vagas[G] = ocupadas[G]; doadores += G
    receptores = grupos de cota fora de doadores com cotista apto
    se há receptores: dividir a sobra entre eles na proporção 70/20/10
    senão:            sobra vai para a ampla
```

**O problema ("ovo e galinha"):** só se sabe que sobrou vaga reservada **depois** de distribuir. Mas mudar as vagas muda quem entra nas rodadas 1 e 2, que muda os limites de orientador e projeto, que muda quem entra depois. Remendar no final daria um resultado que não seria o de uma distribuição feita "do zero" com as vagas certas.

**A solução:** recomeçar do zero com as vagas ajustadas até as vagas pararem de mudar (ponto fixo).

**Por que termina:** um grupo que doou vagas **nunca recebe de volta**. Cada recomeço reduz o conjunto de grupos que podem mudar, então o processo para em, no máximo, 3 passagens úteis. O limite de 10 é só uma trava de segurança.

**Ideia algorítmica:** iteração até ponto fixo com uma medida que só diminui (o conjunto de doadores só cresce), que é a técnica clássica para garantir que o laço termina.

---

## Passo 10. Empate que decide vaga: teste de perturbação

```
para cada grupo de candidatos empatados em (NF, PT, CD, CE)
        cujos resultados são diferentes:
    inverter a ordem deles na lista
    refazer a distribuição inteira (específico + geral)
    se o resultado de algum deles mudar → o empate DECIDIU a vaga
        → justificativa: "empate não resolvido pelo item 10.3 – decisão do CIBEX"
```

**Por quê:** não basta olhar se dois candidatos têm notas iguais. Por causa das rodadas, dos limites e das cotas, um empate pode ou não mudar o resultado. Simular a ordem inversa responde isso com certeza.

**Ideia algorítmica:** análise de sensibilidade por perturbação. Muda-se uma entrada e observa-se se a saída muda.

---

## Passo 11. Rótulos, justificativas e comparação

```
Status corrigido:
    convocado                               → Habilitado
    aprovado (NF ≥ 7 e PT ≥ 28) sem bolsa   → Cadastro Reserva
    eliminado                               → Não Aprovado

Justificativa: guardada no momento da decisão (_motivo):
    "Convocado na rodada R (vaga X)", "orientador com 4 bolsas",
    "Programa com o limite de 10", "vaga cedida a cotista (Errata 05)",
    "as bolsas acabaram (nota de corte …)", etc.

Comparação com o SISTEX:
    se o SISTEX usa "Cadastro reserva" → compara os 3 estados
    senão                              → compara Habilitado × não Habilitado
    linhas diferentes → fundo vermelho
```

**Por quê:** o resultado precisa ser explicável a cada candidato, inclusive em recurso. Por isso o motivo é registrado **na hora** em que o algoritmo decide, e não deduzido depois.

---

## Passo 12. Conferência independente (como validei)

- **Simulação independente:** um segundo programa, escrito separadamente, refaz a distribuição e precisa dar os mesmos convocados. Deu 324 e 46, com 0 diferenças.
- **Verificações de restrição:** nenhum orientador acima de 4 por edital, nenhum CONSEPE acima do limite, reserva cumprida, nenhum eliminado com bolsa, nenhum aluno com duas bolsas.
- **Monotonicidade:** no mesmo CONSEPE e na mesma categoria de vaga, ninguém sem bolsa tem nota maior que um convocado sem justificativa explícita. Foi esse tipo de verificação que faltou no caso do 8,50 × 7,40.
- **Site:** o `pibex_bolsas.html` roda o mesmo `.py` no navegador (Pyodide). O teste automático confirmou saída idêntica à do script.
- **Comparação com documentos oficiais:**

| Comparação | Resultado |
|---|---|
| Distribuição manual do coordenador (específico) | 0 diferenças |
| Tabela "Resultado parcial" do CIBEX (geral) | 0 diferenças |
| Status do SISTEX (geral) | 34 diferenças, documentadas uma a uma |

---

## Resumo das ideias algorítmicas

| Ideia | Onde | Para quê |
|---|---|---|
| Guloso sobre lista ordenada (ordenação estável) | Tudo | Quem tem nota maior é sempre analisado antes |
| Contabilidade de vagas por categoria | Passos 6–9 | Reserva como piso, um só round robin para todos |
| Round robin em rodadas | Geral | Distribuir entre CONSEPEs antes de premiar só a nota |
| Guloso + reparo local mínimo (Regra A) | Específico | Cumprir a Errata mexendo o mínimo na classificação |
| Ponto fixo com recomeço + medida monotônica | Remanejamento | Resultado igual ao de uma distribuição "do zero" com as vagas certas, e garantia de término |
| Perturbação | Empates | Saber se um empate realmente decidiu uma bolsa |
| Colunas internas + registro do motivo na decisão | Saída | Auditabilidade, sem alterar a planilha original |
| Contadores independentes por edital | Integração | Editais independentes, ligados só pela sobra |
