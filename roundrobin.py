'''
RoundRobin PIBEX – Sistema de Distribuição de Bolsas
Desenvolvido por Profa. Dra. Pamela Michele Candida Cortez, UEFS-BA (2025)
Corrigido por Claude Code (2026)
Contato: pamela@uefs.br
Versão: 2.2 (dezembro de 2026) - edital específico (PIBEX 02/2026) e envio de uma ou das duas planilhas.
Versão 2.1 (dezembro de 2026) - aceita também a planilha "Situação pós-recursos" (colunas renomeadas pelo SISTEX).
Versão 2.0 (dezembro de 2026) - adaptada ao Edital PIBEX 01/2026 Geral. Versão 1.0: editais PIBEX 2025.

Realiza a distribuição de bolsas com base nas regras dos editais PIBEX/UEFS, garantindo as bolsas reservadas para ações afirmativas, considerando o limite de bolsas por orientador e por projeto.
rodada 1 = 1 por consepe
rodada 2 = 1 por consepe se Programa
rodada 3 = ranking

Classificação: coluna "Nota Final do pedido de bolsa" (usada como está, sem alteração)
Desempate (item 10.3):
a) Maior nota no Plano de Trabalho: média das avaliações (Av1, Av2 e a 3ª, se houver), arredondada para 2 casas
b) Maior nota de Currículo Docente: valor de Av3, se houver; senão o valor de Av1/Av2
c) Maior nota de Currículo Discente: valor de Av3, se houver; senão o valor de Av1/Av2

Instruções de Uso
O usuário fornece: uma ou duas planilhas (CSV ou XLSX: a do edital geral, a do edital específico ou as duas, em qualquer ordem),
número de bolsas para o edital específico (n1) e número de bolsas para o edital geral (n2). Com as duas planilhas, o edital
específico é distribuído primeiro e as bolsas que ele não usar são somadas às do edital geral (item 2.7.2 do edital 02/2026).
O programa retorna: arquivo "resultado_preliminar_corrigido.xlsx" com a aba "Resultado" (planilha do SISTEX com as colunas
"Status corrigido", "Vaga ocupada", "Rodada" e "Justificativa da classificação"; linhas com status diferente do SISTEX
em vermelho) e a aba "Consolidação"; "resultado.csv" com os mesmos dados da aba Resultado; arquivos auxiliares
"projetos.csv" e "professores.csv" com a quantidade de bolsas para cada projeto e orientador.

Para executar no VS Code:
cd <nome do diretório onde está o programa e o arquivo de entrada>
python -m venv myenv
source myenv/bin/activate
pip install pandas openpyxl
python3 roundrobin.py <arquivo(s)> n1 n2
exemplo 2026 (os dois editais): python3 roundrobin.py geral.xlsx especifico.xlsx 50 320
exemplo 2025: python3 roundrobin.py entrada.csv 50 320
exemplo 2026 (só edital geral): python3 roundrobin.py Resultado_preliminar.xlsx 0 320

=====================================================================================================
ALTERAÇÕES PARA O EDITAL PIBEX 01/2026 – GERAL (cada trecho alterado está marcado com "ALTERADO" ou "NOVO")
 1. Limite por orientador: 6 -> 4 (item 2.8).
 2. Eliminação: Nota Final < 7,0 (item 10.2, coluna "Nota Final do pedido de bolsa" como está) ou média do Plano de
    Trabalho < 28 (item 10.1.4), com a média arredondada para 1 casa decimal (27,95 -> 28,0: aprovado).
 3. Desempate pelo item 10.3 com as notas descritas acima. Nenhum valor das colunas originais é alterado.
    Arredondamento "escolar" (5 sobe): o round() do Python arredonda 27,95 para 27,9.
 4. Ações afirmativas lidas da coluna "Tipo de Ações Afirmativas SISTEX" com mapeamento explícito
    (antes, quem não era cotista caía no grupo "outros" e "Não Negros" também casava com "negro").
 5. Round robin único para todas as categorias: as rodadas 1, 2 e 3 valem para todos os candidatos juntos (item 2.7) e a
    reserva de ações afirmativas é garantida porque cada bolsa é contada numa categoria de vaga
    (cotista ocupa vaga do seu subgrupo; se estiver cheia, ocupa vaga da ampla; não cotista só ocupa vaga da ampla).
 6. Remanejamento com recomeço: se sobrar vaga reservada, ela vai para os outros subgrupos de ações afirmativas que ainda
    tenham candidatos (ou para a ampla, se nenhum tiver) e a distribuição RECOMEÇA DO ZERO com as vagas ajustadas,
    até as vagas pararem de mudar (itens 2.4, 2.5 e 3.1.d; regra 5.1 do documento do SISTEX).
 7. Correção: a rodada 3 não era executada se a rodada 2 não aprovasse ninguém.
 8. Edital específico opcional (em 2026 só existe o edital geral na planilha).
 9. Inscrição duplicada do mesmo discente: vale apenas a última (itens 2.1.1.1 e 7.8).
10. Empate em todos os critérios que decidiu uma vaga: "empate não resolvido pelo item 10.3 – decisão do CIBEX".
12. (v2.2) Edital específico (PIBEX 02/2026): até n1/5 = 10 bolsas por Programa (item 2.6), pela ordem de classificação;
    se faltar cotista para completar a reserva porque o Programa encheu, o cotista mais bem classificado entra no lugar do
    candidato de menor nota da ampla no mesmo Programa, só o necessário (função rrEspecifico),
    com a reserva de 50% para ações afirmativas contada no edital todo (item 2.1.2; Errata 05: 17 negros(as), 5 não
    negros(as) e 3 indígenas, quilombolas, ciganos(as), trans e PcD, de 25 reservadas). Sobra de vagas reservadas vai
    para os outros subgrupos e depois para a ampla. Limite de 4 por orientador contado em cada edital (os editais são independentes).
    Bolsas que sobrarem vão para o edital geral (item 2.7.2). Entrada com uma ou duas planilhas; uma planilha por edital.
13. (v2.2) "Status corrigido" com três situações: Habilitado (recebeu bolsa), Cadastro Reserva (aprovado, com Nota Final
    >= 7,0 e Plano >= 28, mas sem bolsa) e Não Aprovado (eliminado).
11. (v2.1) Nomes de colunas lidos sem diferenciar maiúsculas/minúsculas e com nomes alternativos: a planilha pós-recursos
    usa "Nota Final do Pedido de Bolsa" e "Status" no lugar de "Nota Final do pedido de bolsa" e "Status Proposto do Aluno".
    A comparação com o SISTEX considera Habilitado x não Habilitado (o "Status" pós-recursos tem também situações do
    recurso, como "Reavaliação em andamento", que são listadas como aviso).
=====================================================================================================

É vedada a reprodução, total ou parcial, com ou sem alterações, sem a devida citação da fonte.
'''

import sys
import math
import pandas as pd
from decimal import Decimal, ROUND_HALF_UP # NOVO: arredondamento "escolar"

N_PROFESSOR = 4 # ALTERADO: limite de bolsas por orientador passou de 6 para 4 (item 2.8 do edital 2026)
N_PROGRAM = 6   # limite de bolsas por programa
N_PROJECT = 4   # limite de bolsas por projeto
N_SPECIFIC_PROJECTS = 5 # número de projetos no edital específico - considera-se que todos recebem a mesma qtde de bolsas
NOTA_MINIMA = 7.0    # NOVO: nota final mínima (item 10.2)
PLANO_MINIMO = 28.0  # NOVO: nota mínima do Plano de Trabalho (item 10.1.4)
MAX_PASSAGENS = 10   # NOVO: limite de segurança de recomeços da distribuição
cotas = {"outros": 0.1, "não negro" : 0.2, "negro" : 0.7, "ampla": 0.0} # porcentagens

# NOVO: Programas que têm edital específico e não podem concorrer ao edital geral (item 2.1.1), no formato da coluna CONSEPE
# ALTERADO (v2.2): Programas do edital 02/2026 (item 2.1.1). Os CONSEPE da planilha do edital específico também são incluídos.
PROGRAMAS_EDITAL_ESPECIFICO = [1252021, 482009, 32013, 1372009, 131992]
# NOVO (v2.2): vagas reservadas do edital específico fixadas pela Errata 05 do Edital PIBEX 02/2026 (item 2.1.2), para 50 bolsas:
# 25 reservadas = 17 negros(as), 5 não negros(as) de escola pública e 3 indígenas, quilombolas, ciganos(as), trans e PcD
VAGAS_AF_ESPECIFICO = {"bolsas": 50, "outros": 3, "não negro": 5, "negro": 17}

# NOVO: nomes das colunas da planilha do SISTEX
COL_NOTA   = "Nota Final do pedido de bolsa"  # ALTERADO (v2.1): ajustado em colunasSISTEX conforme a planilha
COL_AA     = "Tipo de Ações Afirmativas SISTEX"
COL_STATUS = "Status Proposto do Aluno"      # ALTERADO (v2.1): ou "Status", na planilha pós-recursos
# NOVO (v2.1): nomes alternativos aceitos para cada coluna (o primeiro encontrado na planilha é usado)
NOMES_ALTERNATIVOS = {"COL_NOTA": ["Nota Final do pedido de bolsa"],
                      "COL_AA": ["Tipo de Ações Afirmativas SISTEX"],
                      "COL_STATUS": ["Status Proposto do Aluno", "Status"]}
CLASSIFICACAO = ["_nota", "_plano_desempate", "_docente", "_discente"] # NOVO: colunas internas de classificação (item 10.3)
EMPATE = "empate não resolvido pelo item 10.3 – decisão do CIBEX"     # NOVO

NOMES_GRUPOS = {"negro": "negros(as) de escola pública", "não negro": "não negros(as) de escola pública",
                "outros": "indígenas, quilombolas, ciganos(as), pessoas trans e PcD", "ampla": "ampla concorrência"} # NOVO

def grupoAA(valor):
    # NOVO: mapeamento explícito da coluna do SISTEX para os grupos de cotas.
    # Antes era usada regex: "negro" também casava com "Não Negros" e quem não era cotista (célula vazia) caía em "outros".
    v = "" if pd.isna(valor) else str(valor).strip().lower()
    if v == "" or v in ("não", "nao") or "ampla" in v: # ALTERADO (v2.2): "Ampla concorrência" também é ampla
        return "ampla"
    if "não negro" in v or "nao negro" in v:
        return "não negro"
    if "negro" in v:
        return "negro"
    return "outros" # indígena, quilombola, cigano(a), pessoa trans, pessoa com deficiência

def podeReceber(row, i, project, professor, students):
    # NOVO: a condição que estava dentro do "if" do roundRobin foi movida para esta função (sem mudar a lógica),
    # para ser reutilizada no remanejamento de vagas
    edital     = row["Edital"]
    consepe    = row["CONSEPE"]
    orientador = row["Orientador do Plano de Trabalho"]
    aluno      = row["Matricula Discente"]
    tipo       = row["Tipo"]
    return aluno not in students and professor[orientador] < N_PROFESSOR and (i != 2 or tipo == "Programa") and\
        ( ("espec" in edital.lower() and project[consepe] < n1//N_SPECIFIC_PROJECTS) or ( ((tipo == "Programa" and project[consepe] < N_PROGRAM) or project[consepe] < N_PROJECT) and\
        (i > 2 or project[consepe] < max(i - (0 if tipo == "Programa" else 1), 1)) ) )

def motivoBloqueio(row, project, professor):
    # NOVO (justificativa): diz qual limite impede o candidato de receber bolsa neste momento.
    # Retorna os limites atingidos ("orientador", "programa", "projeto", "especifico")
    # ou None se nenhum limite foi atingido (nesse caso o motivo é falta de vaga na categoria do candidato).
    motivos = []
    if professor[row["Orientador do Plano de Trabalho"]] >= N_PROFESSOR:
        motivos.append("orientador")
    if "espec" in row["Edital"].lower():
        if project[row["CONSEPE"]] >= n1//N_SPECIFIC_PROJECTS:
            motivos.append("especifico")
    elif row["Tipo"] == "Programa" and project[row["CONSEPE"]] >= N_PROGRAM:
        motivos.append("programa")
    elif row["Tipo"] != "Programa" and project[row["CONSEPE"]] >= N_PROJECT:
        motivos.append("projeto")
    return ",".join(motivos) if motivos else None

def escolheVaga(grupo, vagas, ocupadas):
    # NOVO: decide em qual categoria de vaga a bolsa é contada.
    # Cotista ocupa vaga do seu subgrupo; se estiver cheia, concorre na ampla (regra 5.1, 3º passo, do documento do SISTEX).
    # Não cotista só ocupa vaga da ampla. Assim, quando a ampla enche, só entram cotistas: a reserva fica garantida (item 2.7.4).
    if grupo != "ampla" and ocupadas[grupo] < vagas[grupo]:
        return grupo
    if ocupadas["ampla"] < vagas["ampla"]:
        return "ampla"
    return None

# ALTERADO: em vez de receber o número de bolsas de um único grupo, recebe as vagas de todas as categorias (vagas)
# e quantas já foram ocupadas (ocupadas). Assim as rodadas valem para todos os candidatos juntos (item 2.7).
def roundRobin(df, vagas, ocupadas, project, professor, students):
    min_mark = 128
    i = approvals = 0
    approved = True

    while approved or i < 3: # ALTERADO: antes era "while approved", e a rodada 3 não acontecia se a rodada 2 não aprovasse ninguém
        approved = False
        i += 1
        for pos, (index, row) in enumerate(df.iterrows()):
            if sum(ocupadas.values()) >= sum(vagas.values()): # todas as bolsas já foram distribuídas
                # NOVO (justificativa): quem vem depois nesta passagem não chegou a ser analisado porque as bolsas acabaram;
                # registra o motivo com a situação deste momento (limite atingido ou vagas esgotadas)
                for idx, r in df.iloc[pos:].iterrows():
                    if df.loc[idx, "Resultado"] != "Convocado":
                        df.loc[idx, "_motivo"] = motivoBloqueio(r, project, professor) or "vagas"
                return approvals, min_mark, df

            consepe    = row["CONSEPE"]
            orientador = row["Orientador do Plano de Trabalho"]
            aluno      = row["Matricula Discente"]

            if podeReceber(row, i, project, professor, students):
                vaga = escolheVaga(row["Grupo AA"], vagas, ocupadas) # NOVO
                if vaga is None: # NOVO: não há vaga na categoria deste candidato; segue para o próximo
                    if i > 2:
                        df.loc[index, "_motivo"] = "vagas" # NOVO (justificativa): vagas da categoria esgotadas
                    continue

                df.loc[index, "Resultado"] = "Convocado"
                df.loc[index, "Vaga ocupada"] = vaga # NOVO: categoria da vaga ocupada
                df.loc[index, "Rodada"] = i          # NOVO: rodada em que foi convocado
                ocupadas[vaga] += 1                  # NOVO
                project[consepe] += 1
                professor[orientador] += 1

                students.add(aluno)
                if i > 2 and min_mark > row["_nota"]:
                    min_mark = row["_nota"]

                approved = True
                approvals += 1
            elif i > 2 and aluno not in students:
                # NOVO (justificativa): na rodada 3 em diante só os limites impedem a convocação; guarda qual foi
                df.loc[index, "_motivo"] = motivoBloqueio(row, project, professor) or "vagas"

    return approvals, min_mark, df

def candidatosAptos(df, grupo, project, professor, students):
    # NOVO: verifica se ainda há, no subgrupo, candidato sem bolsa que poderia recebê-la (limites da rodada 3)
    livres = df[(df["Resultado"] != "Convocado") & (df["Grupo AA"] == grupo)]
    return any(podeReceber(row, 3, project, professor, students) for _, row in livres.iterrows())

def rrUtil(df, nscholarships, project, professor, students, surplus = 0, vagas_af = None):
    # ALTERADO: calcula as vagas de cada categoria (mesma fórmula de antes) e chama o roundRobin para todos os
    # candidatos juntos, em vez de uma vez por grupo de cotas.
    vagas = {}
    for (key, value) in cotas.items():
        vagas[key] = int(math.ceil(nscholarships/2*value)) if key != "ampla" else 0
    if vagas_af is not None: # NOVO (v2.2): vagas reservadas definidas no edital (Errata 05 do edital específico)
        vagas.update({k: v for k, v in vagas_af.items() if k in cotas})
    vagas["ampla"] = nscholarships + surplus - sum(vagas.values())
    vagas_iniciais = dict(vagas) # NOVO: guarda as vagas antes do remanejamento (aba de consolidação)
    print("Bolsas por categoria: " + ", ".join(f"{k} = {v}" for k, v in vagas.items()))

    # NOVO: remanejamento com recomeço (resolve o "ovo e a galinha" entre cotas, limites e rodadas).
    # 1. Simula a distribuição completa com as vagas atuais.
    # 2. Se sobrou vaga num subgrupo de cota (não restou cotista dele que pudesse receber bolsa), o subgrupo fica com o que
    #    conseguiu preencher e a sobra vai para os outros subgrupos de cota que ainda têm candidatos aptos (na proporção
    #    das cotas) ou, se nenhum tiver, para a ampla concorrência (itens 2.4, 2.5 e 3.1.d; regra 5.1 do SISTEX).
    # 3. Apaga tudo e RECOMEÇA DO ZERO com as vagas ajustadas, até as vagas pararem de mudar.
    # Um subgrupo que doou vagas nunca recebe vagas de volta (garante que o processo termina).
    inicio = (dict(project), dict(professor), set(students)) # estado antes deste edital (para recomeçar do zero)
    df_inicio = df.copy()
    doadores = set()
    passagem = 0
    while True:
        passagem += 1
        project.clear(); project.update(inicio[0])
        professor.clear(); professor.update(inicio[1])
        students.clear(); students.update(inicio[2])
        df = df_inicio.copy()
        ocupadas = dict.fromkeys(cotas, 0)
        approvals, min_mark, df = roundRobin(df, vagas, ocupadas, project, professor, students)

        sobra = {g: vagas[g] - ocupadas[g] for g in cotas if g != "ampla" and vagas[g] > ocupadas[g]}
        if not sobra:
            break
        total = sum(sobra.values())
        receptores = [g for g in cotas if g != "ampla" and g not in sobra and g not in doadores and
                      candidatosAptos(df, g, project, professor, students)]
        for g in sobra:
            vagas[g] = ocupadas[g]
            doadores.add(g)

        if passagem >= MAX_PASSAGENS:
            # limite de segurança: em vez de recomeçar, completa a distribuição atual com a sobra na ampla
            vagas["ampla"] += total
            print(f"ATENÇÃO: limite de {MAX_PASSAGENS} passagens atingido; sobra {sobra} -> ampla = {total} sem recomeçar")
            a, m, df = roundRobin(df, vagas, ocupadas, project, professor, students)
            approvals += a
            min_mark = min(min_mark, m)
            break
        if receptores:
            peso = sum(cotas[g] for g in receptores)
            partes = {g: int(total * cotas[g] / peso) for g in receptores}
            partes[max(receptores, key=cotas.get)] += total - sum(partes.values())
            for g, k in partes.items():
                vagas[g] += k
            print(f"Passagem {passagem} - remanejamento: {sobra} -> {partes}; recomeçando do zero")
        else:
            vagas["ampla"] += total
            print(f"Passagem {passagem} - remanejamento: {sobra} -> ampla = {total}; recomeçando do zero")
    print(f"Distribuição concluída em {passagem} passagem(ns)")

    # ALTERADO: resumo por grupo (a vaga "ampla" inclui cotistas que excederam a reserva do seu subgrupo)
    convocados = df[df["Resultado"] == "Convocado"]
    for key in cotas:
        print(f"Ações afirmativas {key:^9}: bolsas = {vagas[key]:3d}, vagas ocupadas = {ocupadas[key]:3d}, "
              f"convocados do grupo = {(convocados['Grupo AA'] == key).sum():3d}/{(df['Grupo AA'] == key).sum():3d} aprovados")
    nota_corte = convocados["_nota"].min() if min_mark > 100 else min_mark
    print(f"Nota de corte (rodada 3) = {nota_corte:.2f}, total convocados = {approvals}, total geral = {len(students)}")
    return approvals, df, (vagas_iniciais, vagas, passagem) # ALTERADO: devolve também as vagas (aba de consolidação)

def rrEspecifico(df, nscholarships, project, professor, students, vagas_af):
    # NOVO (v2.2): edital específico (PIBEX 02/2026). Aqui sobram bolsas, porque cada Programa tem no máximo
    # nscholarships/N_SPECIFIC_PROJECTS = 10 (item 2.6); por isso a vaga da ampla nunca se esgota e, só pela classificação,
    # candidatos da ampla podem encher um Programa antes dos cotistas, deixando vagas reservadas sem uso.
    # 1. Classificação: cada candidato, pela ordem, recebe bolsa se cabe nos limites do Programa (10) e do orientador (4);
    #    o cotista ocupa a vaga do seu subgrupo e, se ela estiver cheia, a da ampla (como no edital geral).
    # 2. Reserva (item 2.1.2 e Errata 05): se um subgrupo ficou abaixo da sua cota porque o Programa do cotista encheu, o
    #    cotista mais bem classificado que está esperando entra no lugar do candidato de menor nota que ocupa vaga da ampla no
    #    mesmo Programa - só o necessário para completar a cota, nada além disso.
    # 3. Se ainda faltar cotista do subgrupo, a sobra vai para os cotistas dos outros subgrupos (mesmo procedimento) e,
    #    se não houver, fica na ampla (itens 2.4 e 2.5).
    vagas = {g: (vagas_af[g] if g != "ampla" else 0) for g in cotas}
    vagas["ampla"] = nscholarships - sum(vagas.values())
    vagas_iniciais = dict(vagas)
    print("Bolsas por categoria: " + ", ".join(f"{k} = {v}" for k, v in vagas.items()))
    ocupadas = dict.fromkeys(cotas, 0)
    df[["Resultado", "Vaga ocupada", "Rodada", "_motivo"]] = ["Cadastro Reserva", "", None, None]

    def convoca(ix, vaga):
        row = df.loc[ix]
        df.loc[ix, ["Resultado", "Vaga ocupada", "_motivo"]] = ["Convocado", vaga, None]
        ocupadas[vaga] += 1
        project[row["CONSEPE"]] += 1
        professor[row["Orientador do Plano de Trabalho"]] += 1
        students.add(row["Matricula Discente"])

    def desconvoca(ix, motivo):
        row = df.loc[ix]
        ocupadas[row["Vaga ocupada"]] -= 1
        project[row["CONSEPE"]] -= 1
        professor[row["Orientador do Plano de Trabalho"]] -= 1
        students.discard(row["Matricula Discente"])
        df.loc[ix, ["Resultado", "Vaga ocupada", "_motivo"]] = ["Cadastro Reserva", "", motivo]

    for ix, row in df.iterrows(): # etapa 1: classificação
        if row["Matricula Discente"] in students:
            continue
        motivo = motivoBloqueio(row, project, professor)
        if motivo:
            df.loc[ix, "_motivo"] = motivo
            continue
        vaga = escolheVaga(row["Grupo AA"], vagas, ocupadas)
        if vaga is None:
            df.loc[ix, "_motivo"] = "vagas"
            continue
        convoca(ix, vaga)

    def completa(grupo, quantos):
        # etapas 2 e 3: completa "quantos" vagas com cotistas do grupo que estão esperando, pela classificação
        for ix, row in df.iterrows():
            if quantos == 0:
                break
            if row["Grupo AA"] != grupo or df.loc[ix, "Resultado"] == "Convocado" or row["Matricula Discente"] in students:
                continue
            if professor[row["Orientador do Plano de Trabalho"]] >= N_PROFESSOR:
                continue
            if project[row["CONSEPE"]] >= nscholarships // N_SPECIFIC_PROJECTS: # Programa cheio: troca com a ampla
                ampla = df[(df["CONSEPE"] == row["CONSEPE"]) & (df["Resultado"] == "Convocado") & (df["Vaga ocupada"] == "ampla")]
                if ampla.empty:
                    continue
                desconvoca(ampla.index[-1], f"reserva:{grupo}") # o de menor classificação (df está na ordem de classificação)
            convoca(ix, grupo)
            df.loc[ix, "_motivo"] = "entrou_reserva" # para a justificativa
            quantos -= 1
        return quantos

    falta = {}
    for g in cotas:
        if g != "ampla" and ocupadas[g] < vagas[g]:
            falta[g] = completa(g, vagas[g] - ocupadas[g])
    sobra = {g: k for g, k in falta.items() if k}
    if sobra:
        total = sum(sobra.values())
        for g, k in sobra.items():
            vagas[g] -= k
        for g in sorted((g for g in cotas if g != "ampla" and g not in sobra), key=cotas.get, reverse=True):
            antes = total
            total = completa(g, total)
            vagas[g] += antes - total
        vagas["ampla"] += total
        print(f"Remanejamento: sobra de vagas reservadas {sobra} -> outros subgrupos e ampla")
    approvals = sum(ocupadas.values())
    convocados = df[df["Resultado"] == "Convocado"]
    for key in cotas:
        print(f"Ações afirmativas {key:^9}: bolsas = {vagas[key]:3d}, vagas ocupadas = {ocupadas[key]:3d}, "
              f"convocados do grupo = {(convocados['Grupo AA'] == key).sum():3d}/{(df['Grupo AA'] == key).sum():3d} aprovados")
    print(f"Edital específico: {approvals} de {nscholarships} bolsas usadas; {nscholarships - approvals} cedidas ao edital geral")
    return approvals, df, (vagas_iniciais, vagas, 1)

def saveDict(data, filename):
    data = dict(sorted(data.items(), key=lambda item: item[1], reverse=True))
    df = pd.DataFrame(list(data.items()), columns=["nome", "quantidade"])
    df.to_csv(filename+".csv", sep=";", index=False)

def num(df, coluna):
    # NOVO: lê uma coluna como número (aceita vírgula decimal do CSV); coluna inexistente ou célula vazia = NaN
    if coluna not in df.columns:
        return pd.Series(float("nan"), index=df.index)
    return pd.to_numeric(df[coluna].astype(str).str.replace(",", ".", regex=False), errors="coerce")

def arredonda(serie, casas):
    # NOVO: arredondamento "escolar" (5 sobe). O round() do Python dá round(27.95, 1) = 27.9, porque 27,95 é guardado
    # como 27,9499999... e porque ele arredonda o 5 para o par. round(v, 6) remove esse resíduo antes de arredondar.
    q = Decimal(1).scaleb(-casas)
    return serie.map(lambda v: float(Decimal(repr(round(v, 6))).quantize(q, rounding=ROUND_HALF_UP)) if pd.notna(v) else v)

def colunasSISTEX(df):
    # NOVO (v2.1): encontra as colunas sem diferenciar maiúsculas/minúsculas nem espaços extras e ajusta COL_NOTA,
    # COL_AA e COL_STATUS para os nomes exatos da planilha (os nomes das colunas não são alterados)
    global COL_NOTA, COL_AA, COL_STATUS
    chave = lambda nome: " ".join(str(nome).split()).lower()
    existentes = {chave(c): c for c in df.columns}
    achadas = {}
    for var, nomes in NOMES_ALTERNATIVOS.items():
        achadas[var] = next((existentes[chave(n)] for n in nomes if chave(n) in existentes), nomes[0])
    COL_NOTA, COL_AA, COL_STATUS = achadas["COL_NOTA"], achadas["COL_AA"], achadas["COL_STATUS"]
    for nome in ["Edital", "CONSEPE", "Tipo", "Orientador do Plano de Trabalho", "Matricula Discente", COL_NOTA]:
        if nome not in df.columns:
            if chave(nome) in existentes: # mesmo nome com outra grafia: usa a coluna da planilha sem alterá-la
                df[nome] = df[existentes[chave(nome)]]
            else:
                print(f"ERRO: a planilha não tem a coluna obrigatória \"{nome}\"")
                sys.exit(1)

def ordens(df, indices):
    # NOVO (v2.2): valores da coluna "Ordem" para os avisos; com os dois editais, indica de qual edital é cada um
    dois = df["Edital"].nunique() > 1
    return ", ".join(f"{df.loc[i, 'Ordem']}" + ((" (específico)" if "espec" in str(df.loc[i, "Edital"]).lower() else " (geral)")
                                              if dois else "") for i in indices)

def difereSISTEX(df):
    # NOVO (v2.1): linhas em que o Status corrigido difere do status da planilha.
    # ALTERADO (v2.2): se a planilha já separa "Cadastro reserva", compara as três situações (Habilitado, Cadastro Reserva,
    # Não Aprovado); senão ("Habilitado"/"Não habilitado"), compara só Habilitado x não Habilitado
    if COL_STATUS not in df.columns:
        return pd.Series(False, index=df.index)
    sistex = df[COL_STATUS].fillna("").astype(str).str.strip().str.lower()
    if (sistex == "cadastro reserva").any():
        sistex = sistex.map(lambda v: "Habilitado" if v == "habilitado" else ("Cadastro Reserva" if v == "cadastro reserva" else "Não Aprovado"))
        return df["Status corrigido"] != sistex
    return (df["Status corrigido"] == "Habilitado") != (sistex == "habilitado")

def lerEntrada(filename):
    # NOVO: aceita a planilha .xlsx do SISTEX ou o .csv usado antes
    if filename.lower().endswith((".xlsx", ".xls")):
        return pd.read_excel(filename)
    return pd.read_csv(filename, sep=",", quotechar='"', escapechar="\\", engine="python")

def notasClassificacao(df):
    # NOVO: colunas internas usadas para eliminar e classificar (as colunas originais não são alteradas)
    df["_nota"] = num(df, COL_NOTA) # classificação: a Nota Final do SISTEX, como está (item 10.2)

    # Plano de Trabalho: média de Av1, Av2 e da 3ª avaliação, se houver (item 12.1.3).
    # A 3ª avaliação é a coluna "Plano de Trabalho (Av3)"; se estiver vazia, a "Nota do Plano de Trabalho pós-recurso".
    terceira = num(df, "Plano de Trabalho (Av3)").fillna(num(df, "Nota do Plano de Trabalho pós-recurso"))
    plano = pd.concat([num(df, "Plano de Trabalho (Av1)"), num(df, "Plano de Trabalho (Av2)"), terceira], axis=1).mean(axis=1)
    df["_plano_corte"] = arredonda(plano, 1)     # corte de 28 com 1 casa decimal (27,95 -> 28,0)
    df["_plano_desempate"] = arredonda(plano, 2) # desempate com 2 casas decimais
    df["_sem_avaliacao"] = plano.isna()

    # Currículos: não são média; vale o valor de Av3, se houver, senão o de Av1/Av2 (que devem ser iguais).
    # Se Av1 e Av2 forem diferentes e não houver Av3, usa a média dos dois e avisa para conferência do CIBEX.
    for coluna, nome in (("_docente", "Currículo Docente"), ("_discente", "Currículo Discente")):
        av1, av2, av3 = num(df, f"{nome} (Av1)"), num(df, f"{nome} (Av2)"), num(df, f"{nome} (Av3)")
        df[coluna] = arredonda(av3.fillna(pd.concat([av1, av2], axis=1).mean(axis=1)), 2)
        divergente = av3.isna() & av1.notna() & av2.notna() & (av1 != av2)
        if divergente.any():
            print(f"Atenção: {nome} diferente em Av1 e Av2, sem Av3 (usada a média) - Ordem: "
                  f"{ordens(df, df.index[divergente])}") # ALTERADO (v2.2)
    for c in CLASSIFICACAO:
        df[c] = df[c].fillna(0)
    return df

def textoJustificativa(df, vagas_edital):
    # NOVO: monta o texto que explica por que cada candidato recebeu ou não a bolsa.
    # Os limites (orientador, programa, projeto) são verificados no momento em que o candidato foi analisado na rodada 3;
    # as quantidades "via AF" e "ampla" mostram como as bolsas daquele Programa/Projeto/orientador foram ocupadas.
    conv = df[df["Resultado"] == "Convocado"]
    af_proj  = conv[conv["Vaga ocupada"] != "ampla"].groupby("CONSEPE").size()
    amp_proj = conv[conv["Vaga ocupada"] == "ampla"].groupby("CONSEPE").size()
    af_prof  = conv[conv["Vaga ocupada"] != "ampla"].groupby(["Edital", "Orientador do Plano de Trabalho"]).size() # ALTERADO (v2.2): por edital
    amp_prof = conv[conv["Vaga ocupada"] == "ampla"].groupby(["Edital", "Orientador do Plano de Trabalho"]).size()

    textos = []
    for _, row in df.iterrows():
        resultado = row["Resultado"]
        if resultado == "Convocado":
            vaga = row["Vaga ocupada"]
            tipo_vaga = "ampla concorrência" if vaga == "ampla" else f"AF - {NOMES_GRUPOS[vaga]}"
            if row["_motivo"] == "entrou_reserva": # NOVO (v2.2): edital específico, entrou para completar a reserva
                textos.append(f"Convocado para completar as vagas reservadas ({tipo_vaga}; item 2.1.2 e Errata 05), "
                              f"no lugar do candidato de menor nota da ampla no Programa")
            elif "espec" in str(row["Edital"]).lower(): # NOVO (v2.2): edital específico, sem rodadas por Programa
                textos.append(f"Convocado pela classificação, dentro do limite do Programa (vaga {tipo_vaga})")
            else:
                textos.append(f"Convocado na rodada {int(row['Rodada'])} (vaga {tipo_vaga})")
            continue
        if resultado.startswith("Não Aprovado"):
            texto = "Eliminado: " + resultado.replace("Não Aprovado - ", "")
            if "Plano de Trabalho" in resultado:
                texto += f" (média do plano = {row['_plano_corte']:.1f})".replace(".", ",")
            textos.append(texto)
            continue
        motivos = []
        consepe, orientador = row["CONSEPE"], row["Orientador do Plano de Trabalho"]
        for m in str(row["_motivo"]).split(","):
            if m == "orientador":
                motivos.append(f"Orientador(a) já atingiu o limite de {N_PROFESSOR} bolsas "
                               f"({af_prof.get((row['Edital'], orientador), 0)} via AF, "
                               f"{amp_prof.get((row['Edital'], orientador), 0)} ampla concorrência)") # ALTERADO (v2.2): neste edital
            elif m in ("programa", "projeto", "especifico"):
                limite = {"programa": N_PROGRAM, "projeto": N_PROJECT, "especifico": n1//N_SPECIFIC_PROJECTS}[m]
                nome = "Programa" if m in ("programa", "especifico") else "Projeto" # ALTERADO (v2.2)
                motivos.append(f"{nome} já alocado com o limite de {limite} bolsas "
                               f"({af_proj.get(consepe, 0)} via AF, {amp_proj.get(consepe, 0)} ampla concorrência)")
            elif m.startswith("reserva:"): # NOVO (v2.2): edital específico, vaga cedida para completar a reserva
                g = m.split(":")[1]
                motivos.append(f"Vaga do Programa cedida a cotista para completar as vagas reservadas a {NOMES_GRUPOS[g]} "
                               f"(item 2.1.2 e Errata 05 do edital específico); Programa com o limite de "
                               f"{n1//N_SPECIFIC_PROJECTS} bolsas ({af_proj.get(consepe, 0)} via AF, {amp_proj.get(consepe, 0)} ampla concorrência)")
            elif m == "vagas":
                vagas = vagas_edital[row["Edital"]][1]
                grupo = row["Grupo AA"]
                if grupo == "ampla":
                    motivos.append(f"Vagas esgotadas: as {vagas['ampla']} vagas de ampla concorrência já estavam preenchidas")
                else:
                    motivos.append(f"Vagas esgotadas: as {vagas[grupo]} vagas AF de {NOMES_GRUPOS[grupo]} e as "
                                   f"{vagas['ampla']} de ampla concorrência já estavam preenchidas")
            else:
                motivos.append("Não convocado (motivo não identificado)")
        textos.append("; ".join(motivos))
    return textos

def marcaEmpates(df, call1, n1, n2):
    # NOVO: empate em todos os critérios (nota final, plano, docente e discente) que DECIDIU uma vaga.
    # Teste: inverte a ordem dos empatados e refaz a distribuição; se o resultado de algum deles mudar, o empate decidiu.
    # O edital não resolve esse caso (item 15.1: casos omissos, decisão do CIBEX).
    import io, contextlib
    aprovados = df[~df["Resultado"].str.startswith("Não Aprovado")]
    marcados = set()
    for _, grupo in aprovados.groupby(CLASSIFICACAO):
        if len(grupo) < 2 or grupo["Resultado"].nunique() < 2: # sem empate, ou todos com o mesmo resultado
            continue
        ordem = list(df.index)
        posicoes = [ordem.index(ix) for ix in grupo.index]
        for pos, ix in zip(posicoes, reversed(list(grupo.index))):
            ordem[pos] = ix
        with contextlib.redirect_stdout(io.StringIO()): # refaz a distribuição sem imprimir
            alternativo, _, _ = distribui(df.loc[ordem].copy(), call1, n1, n2)
        mudou = [ix for ix in grupo.index if alternativo.loc[ix, "Resultado"] != df.loc[ix, "Resultado"]]
        marcados.update(mudou)
    for ix in marcados:
        df.loc[ix, "Justificativa da classificação"] += f"; {EMPATE}"
    if marcados:
        print(f"Atenção: {len(marcados)} candidato(s) com {EMPATE} - Ordem: {ordens(df, sorted(marcados))}") # ALTERADO (v2.2)
    return len(marcados)

def contagem(df, chaves):
    # NOVO: inscritos, aprovados (elegíveis), bolsas, bolsas via AF e via ampla, agrupados pelas colunas "chaves"
    aprovado = ~df["Resultado"].str.startswith("Não Aprovado")
    conv = df["Resultado"] == "Convocado"
    t = pd.DataFrame({
        "Inscritos": df.groupby(chaves).size(),
        "Aprovados": df[aprovado].groupby(chaves).size(),
        "Bolsas": df[conv].groupby(chaves).size(),
        "Bolsas via AF": df[conv & (df["Vaga ocupada"] != "ampla")].groupby(chaves).size(),
        "Bolsas via ampla": df[conv & (df["Vaga ocupada"] == "ampla")].groupby(chaves).size(),
    }).fillna(0).astype(int)
    t["Cadastro Reserva"] = df[df["Resultado"] == "Cadastro Reserva"].groupby(chaves).size().reindex(t.index).fillna(0).astype(int)
    return t.reset_index().sort_values(by=["Bolsas", "Aprovados"], ascending=False)

def abaConsolidacao(df, vagas_edital, n_empates):
    # NOVO: aba de consolidação - lista de (título, tabela) que são gravadas uma abaixo da outra
    tabelas = []
    conv = df[df["Resultado"] == "Convocado"]

    resumo = [("Inscrições", len(df)),
              ("Aprovados (Plano >= 28 e Nota Final >= 7,0)", int((~df["Resultado"].str.startswith("Não Aprovado")).sum())),
              ("Convocados (Habilitados)", len(conv)),
              ("Cadastro Reserva", int((df["Resultado"] == "Cadastro Reserva").sum()))]
    for motivo, qtd in df[df["Resultado"].str.startswith("Não Aprovado")]["Resultado"].value_counts().items():
        resumo.append((motivo, int(qtd)))
    resumo += [("Menor nota entre os convocados", conv["_nota"].min()),
               ("Programas/Projetos com bolsa", conv["CONSEPE"].nunique()),
               ("Orientadores com bolsa", conv["Orientador do Plano de Trabalho"].nunique()),
               ("Passagens da distribuição (recomeços)", ", ".join(str(v[2]) for v in vagas_edital.values())),
               ("Candidatos com empate não resolvido pelo item 10.3", n_empates)]
    if COL_STATUS in df.columns:
        resumo.append(("Linhas com status diferente do SISTEX", int(difereSISTEX(df).sum()))) # ALTERADO (v2.1)
    tabelas.append(("Resumo geral", pd.DataFrame(resumo, columns=["Indicador", "Valor"])))

    for edital, (iniciais, finais, _) in vagas_edital.items():
        cat = pd.DataFrame({"Categoria de vaga": [NOMES_GRUPOS[g] for g in cotas],
                            "Vagas previstas": [iniciais[g] for g in cotas],
                            "Vagas após remanejamento": [finais[g] for g in cotas],
                            "Vagas ocupadas": [int(((conv["Edital"] == edital) & (conv["Vaga ocupada"] == g)).sum()) for g in cotas]})
        cat.loc[len(cat)] = ["Total", cat["Vagas previstas"].sum(), cat["Vagas após remanejamento"].sum(), cat["Vagas ocupadas"].sum()]
        tabelas.append((f"Bolsas por categoria de vaga - {edital}", cat))

    sub = df.assign(**{COL_AA: df[COL_AA].fillna("Não cotista (ampla concorrência)"),
                       "Subgrupo": df["Grupo AA"].map(NOMES_GRUPOS)})
    t = contagem(sub, ["Subgrupo", COL_AA]).sort_values(by=["Subgrupo", "Bolsas"], ascending=[True, False])
    t.loc[len(t)] = ["Total", ""] + [t[c].sum() for c in t.columns[2:]]
    tabelas.append(("Bolsas por cotista de cada subgrupo de ações afirmativas", t))

    especifico = df["Edital"].astype(str).str.lower().str.contains("espec").all() # NOVO (v2.2): planilha do edital específico
    if not especifico: # o edital específico não tem rodadas
        rod = conv.groupby("Rodada").size().reset_index(name="Bolsas")
        rod["Rodada"] = rod["Rodada"].astype(int).map({1: "1 - uma por Programa/Projeto", 2: "2 - segunda bolsa para Programas"}).fillna("3 - classificação geral")
        tabelas.append(("Bolsas por rodada", rod))

    for tipo in ("Programa", "Projeto"):
        t = contagem(df[df["Tipo"] == tipo], ["CONSEPE", "Programa/Projeto/Curso"])
        t.insert(2, "Orientadores", df[df["Tipo"] == tipo].groupby("CONSEPE")["Orientador do Plano de Trabalho"].nunique().reindex(t["CONSEPE"]).values)
        t["Limite"] = (n1 // N_SPECIFIC_PROJECTS if especifico else N_PROGRAM) if tipo == "Programa" else N_PROJECT # ALTERADO (v2.2)
        if especifico: # NOVO (v2.2): bolsas que o Programa não usou (cedidas ao edital geral)
            t["Não utilizadas"] = t["Limite"] - t["Bolsas"]
        if especifico and t.empty: # nenhum Projeto no edital específico
            continue
        t.loc[len(t)] = ["Total", f"{len(t)} {tipo.lower()}s", ""] + [("" if c == "Limite" else t[c].sum()) for c in t.columns[3:]]
        tabelas.append((f"Bolsas por {tipo}", t))

    t = contagem(df, ["Orientador do Plano de Trabalho"])
    t["Limite"] = N_PROFESSOR
    t.loc[len(t)] = [f"Total ({len(t)} orientadores)"] + [t[c].sum() for c in t.columns[1:-1]] + [""]
    tabelas.append(("Bolsas por Orientador", t))
    return tabelas

def salvarXlsx(df, aba_consolidacao, filename):
    # NOVO: salva a aba "Resultado" (linhas com status diferente do SISTEX em vermelho) e a aba "Consolidação"
    from openpyxl.styles import PatternFill, Font
    fill = PatternFill(start_color="FFFFC7CE", end_color="FFFFC7CE", fill_type="solid")
    font = Font(color="FF9C0006", bold=True)
    with pd.ExcelWriter(filename, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Resultado")
        ws = writer.sheets["Resultado"]
        if COL_STATUS in df.columns:
            alterados = difereSISTEX(df).tolist() # ALTERADO (v2.1)
            for r, alterado in enumerate(alterados, start=2):
                if alterado:
                    for cell in ws[r]:
                        cell.fill = fill
                        cell.font = font
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = ws.dimensions

        linha = 0 # aba de consolidação: tabelas uma abaixo da outra, cada uma com um título em negrito
        for titulo, tabela in aba_consolidacao:
            tabela.to_excel(writer, index=False, sheet_name="Consolidação", startrow=linha + 1)
            ws = writer.sheets["Consolidação"]
            ws.cell(row=linha + 1, column=1, value=titulo).font = Font(bold=True, size=12)
            ws.cell(row=linha + 1 + len(tabela) + 1, column=1).font = Font(bold=True) # linha de total em negrito
            linha += len(tabela) + 4
        for col, largura in zip("ABCDEFGHI", [45, 60, 14, 12, 12, 14, 16, 16, 10]):
            ws.column_dimensions[col].width = largura

def distribui(df, callForScholarships1, n1, n2):
    # NOVO: distribui as bolsas do edital específico (se houver) e do edital geral, na ordem das linhas de df.
    # (trecho que estava no main; separado para poder ser refeito no teste de empates)
    students = set()
    project = dict.fromkeys(df["CONSEPE"].unique(), 0)
    professor = dict.fromkeys(df["Orientador do Plano de Trabalho"].unique(), 0)
    callForScholarships2 = next((s for s in df["Edital"].unique() if s != callForScholarships1), None)
    mask_notapproved = df["Resultado"].str.startswith("Não Aprovado")
    df = df.copy() # parte sempre de um estado limpo (os eliminados continuam eliminados)
    df.loc[~mask_notapproved, ["Resultado", "Vaga ocupada", "Rodada", "_motivo"]] = ["Cadastro Reserva", "", None, None]
    mask_call1 = df["Edital"] == callForScholarships1

    df1 = df.loc[~mask_notapproved & mask_call1].copy()
    df2 = df.loc[~mask_notapproved & ~mask_call1].copy()
    approvals1 = 0
    vagas_edital = {} # NOVO: vagas por categoria de cada edital (justificativa e consolidação)
    if callForScholarships1 is not None: # ALTERADO: o edital específico é opcional (em 2026 só há o edital geral)
        print(callForScholarships1)
        # ALTERADO (v2.2): reserva de 50% para ações afirmativas no edital todo (item 2.1.2), com até n1/5 = 10 bolsas por
        # Programa (item 2.6, condição "espec" do podeReceber); as bolsas que sobrarem vão para o edital geral (item 2.7.2)
        if n1 == VAGAS_AF_ESPECIFICO["bolsas"]:
            vagas_af = VAGAS_AF_ESPECIFICO # Errata 05: 17 + 5 + 3 = 25 vagas reservadas
        else:
            vagas_af = {g: int(math.ceil(n1/2*cotas[g])) for g in cotas}
            print(f"Atenção: a Errata 05 fixa as vagas reservadas para {VAGAS_AF_ESPECIFICO['bolsas']} bolsas; com {n1} bolsas "
                  f"foi usada a fórmula do edital geral (50% das bolsas, 70/20/10, arredondando para cima)")
        approvals1, df1, vagas1 = rrEspecifico(df1, n1, project, professor, students, vagas_af) # Edital PIBEX Programas Específicos
        vagas_edital[callForScholarships1] = vagas1
    approvals2 = 0
    if callForScholarships2 is not None: # ALTERADO (v2.2): o edital geral também é opcional (só a planilha do específico)
        print(callForScholarships2)
        sobra = n1 - approvals1 if callForScholarships1 is not None else 0 # bolsas não usadas no específico (item 2.7.2)
        # ALTERADO (v2.2): os editais são independentes - o limite por orientador é contado separadamente em cada edital;
        # a única ligação é a soma das bolsas que sobraram no específico
        professor = dict.fromkeys(df["Orientador do Plano de Trabalho"].unique(), 0)
        approvals2, df2, vagas2 = rrUtil(df2, n2, project, professor, students, sobra) # Edital PIBEX Geral
        vagas_edital[callForScholarships2] = vagas2

    # ALTERADO: o resultado dos editais é gravado de volta (antes era feito concat com os não aprovados)
    resultado = df[["Resultado", "Vaga ocupada", "Rodada", "_motivo"]].copy()
    resultado.update(df1[["Resultado", "Vaga ocupada", "Rodada", "_motivo"]])
    resultado.update(df2[["Resultado", "Vaga ocupada", "Rodada", "_motivo"]])
    return resultado, vagas_edital, (approvals1, approvals2)

def main(filenames, n1, n2):
    # ALTERADO (v2.2): recebe uma ou duas planilhas (edital geral e/ou específico); as linhas são juntadas e cada
    # planilha corrigida é gravada separadamente no final
    partes = []
    for k, filename in enumerate(filenames):
        parte = lerEntrada(filename)
        parte["_arquivo"] = k
        partes.append(parte)
    colunas_originais = [list(p.columns[:-1]) for p in partes] # NOVO: colunas originais de cada planilha, sem alteração
    df = pd.concat(partes, ignore_index=True)
    colunasSISTEX(df) # NOVO (v2.1): aceita os nomes de colunas da planilha preliminar e da pós-recursos
    if COL_STATUS in df.columns: # NOVO (v2.1): situações do recurso que não são resultado (ex.: reavaliação em andamento)
        outras = df[COL_STATUS].fillna("(vazio)").astype(str).str.strip()
        outras = outras[~outras.str.lower().isin(["habilitado", "não habilitado", "cadastro reserva", "não aprovado"])]
        for situacao, qtd in outras.value_counts().items():
            print(f"Atenção: {qtd} pedido(s) com status \"{situacao}\" no SISTEX (contado como não Habilitado na comparação; "
                  f"se a avaliação ainda não terminou, a nota pode mudar). "
                  f"Ordem: {ordens(df, outras[outras == situacao].index)}") # ALTERADO (v2.2)

    df = notasClassificacao(df) # NOVO: notas de corte e desempate em colunas internas
    df["Grupo AA"] = df[COL_AA].map(grupoAA) if COL_AA in df.columns else df["Ação Afirmativa"].map(grupoAA) # NOVO

    # NOVO: inscrição duplicada do mesmo discente - vale apenas a última (itens 2.1.1.1 e 7.8).
    # Considera-se que a ordem das linhas no arquivo é a ordem de submissão.
    df["_duplicado"] = df["Matricula Discente"].duplicated(keep="last")
    if df["_duplicado"].any():
        print(f"Atenção: {df['_duplicado'].sum()} inscrição(ões) duplicada(s) desconsiderada(s): {df.loc[df['_duplicado'], 'Matricula Discente'].tolist()}")

    # ALTERADO: classificação pela Nota Final do SISTEX e desempate pelo item 10.3 (plano, currículo docente, discente).
    # Ordenação estável: se empatar em tudo, fica a ordem do arquivo (e a justificativa avisa, se o empate decidir uma vaga).
    df = df.sort_values(by=CLASSIFICACAO, ascending=[False, False, False, False], kind="stable").reset_index(drop=True)

    df["Resultado"] = "Cadastro Reserva"
    df["Vaga ocupada"] = ""
    df["Rodada"] = None
    df["_motivo"] = None # NOVO: limite que impediu a bolsa (preenchido no roundRobin, usado na justificativa)

    # ALTERADO: critérios eliminatórios do edital 2026
    df.loc[df["_nota"] < NOTA_MINIMA, "Resultado"] = "Não Aprovado - Nota Final < 7,0"
    df.loc[df["_plano_corte"] < PLANO_MINIMO, "Resultado"] = "Não Aprovado - Plano de Trabalho < 28"
    df.loc[df["_sem_avaliacao"], "Resultado"] = "Não Aprovado - sem avaliação"
    df.loc[df["_duplicado"], "Resultado"] = "Não Aprovado - inscrição duplicada (vale a última)"
    if "Eliminado do processo?" in df.columns: # mantido do código original, caso a coluna exista
        df.loc[df["Eliminado do processo?"].fillna("").astype(str).str.strip() != "", "Resultado"] = "Não Aprovado - eliminado do processo"
    mask_notapproved = df["Resultado"].str.startswith("Não Aprovado")

    calls = df["Edital"].unique()
    callForScholarships1 = next((s for s in calls if "espec" in s.lower()), None)
    mask_call1 = df["Edital"] == callForScholarships1

    # NOVO: Programas com edital específico não concorrem no edital geral (item 2.1.1)
    programas_esp = set(PROGRAMAS_EDITAL_ESPECIFICO) | set(df.loc[mask_call1, "CONSEPE"]) # ALTERADO (v2.2)
    mask_esp = ~mask_call1 & df["CONSEPE"].isin(programas_esp) & ~mask_notapproved
    df.loc[mask_esp, "Resultado"] = "Não Aprovado - Programa com edital específico"

    # ALTERADO: a distribuição dos dois editais foi movida para a função distribui (reutilizada no teste de empates)
    resultado, vagas_edital, (approvals1, approvals2) = distribui(df, callForScholarships1, n1, n2)
    df.update(resultado)
    df.loc[df["Edital"] == callForScholarships1, "Rodada"] = None # NOVO (v2.2): o edital específico não tem rodadas
    print(f"Total de aprovados: {approvals1} + {approvals2} = {approvals1+approvals2}")

    # NOVO: "Status corrigido" (Habilitado = recebeu bolsa) e justificativa; a coluna do SISTEX não é alterada
    # ALTERADO (v2.2): Habilitado (recebeu bolsa), Cadastro Reserva (aprovado: Nota Final >= 7,0 e Plano >= 28, sem bolsa)
    # ou Não Aprovado (eliminado)
    df["Status corrigido"] = df["Resultado"].map(lambda r: "Habilitado" if r == "Convocado" else
                                                 ("Cadastro Reserva" if r == "Cadastro Reserva" else "Não Aprovado"))
    df["Justificativa da classificação"] = textoJustificativa(df, vagas_edital)
    marcaEmpates(df, callForScholarships1, n1, n2)

    # ALTERADO: ordenação da saída - Habilitados, Cadastro Reserva e Não Aprovados, cada bloco pela classificação
    # (nota e desempates). A coluna "Ordem" do SISTEX é mantida como está.
    df["_situacao"] = df["Resultado"].map(lambda r: 0 if r == "Convocado" else (1 if r == "Cadastro Reserva" else 2))
    df = df.sort_values(by=["_situacao"] + CLASSIFICACAO, ascending=[True, False, False, False, False],
                        kind="stable").reset_index(drop=True)
    df["_vaga"] = df["Vaga ocupada"] # categoria interna (a coluna "Vaga ocupada" recebe o texto por extenso)
    df["Vaga ocupada"] = df["Vaga ocupada"].map(lambda v: "" if v == "" else ("ampla concorrência" if v == "ampla" else f"AF - {NOMES_GRUPOS[v]}"))

    # ALTERADO (v2.2): uma planilha corrigida por edital, cada uma com as colunas originais da planilha de onde veio
    sobra = n1 - approvals1 if callForScholarships1 is not None else 0
    for edital in [e for e in (callForScholarships1, next((e for e in calls if e != callForScholarships1), None)) if e is not None]:
        parte = df[df["Edital"] == edital].copy()
        especifico = edital == callForScholarships1
        empates = int(parte["Justificativa da classificação"].str.contains(EMPATE, regex=False).sum())
        aba = abaConsolidacao(parte.assign(**{"Vaga ocupada": parte["_vaga"]}), {edital: vagas_edital[edital]}, empates)
        titulo, resumo = aba[0]
        if especifico:
            resumo.loc[len(resumo)] = ["Bolsas do edital específico", n1]
            resumo.loc[len(resumo)] = ["Bolsas não utilizadas, cedidas ao edital geral (item 2.7.2)", sobra]
        else:
            resumo.loc[len(resumo)] = ["Bolsas do edital geral", n2]
            resumo.loc[len(resumo)] = ["Bolsas cedidas pelo edital específico", sobra]
        colunas = list(colunas_originais[int(parte["_arquivo"].iloc[0])])
        colunas.insert(colunas.index(COL_STATUS) + 1 if COL_STATUS in colunas else len(colunas), "Status corrigido")
        parte = parte[colunas + ["Vaga ocupada", "Rodada", "Justificativa da classificação"]]
        nome = "resultado_edital_especifico_corrigido" if especifico else "resultado_edital_geral_corrigido"
        salvarXlsx(parte, aba, nome + ".xlsx")
        parte.to_csv(nome + ".csv", sep=";", index=False, decimal=",") # ALTERADO: decimal="," (antes o .replace não funcionava)
        print(f"{edital}: {nome}.xlsx gravado" + (f" - linhas com status diferente do SISTEX: {difereSISTEX(parte).sum()}"
                                                   if COL_STATUS in parte.columns else ""))
    habilitados = df[df["Status corrigido"] == "Habilitado"] # ALTERADO: contagens a partir do resultado final
    saveDict(habilitados["CONSEPE"].value_counts().to_dict(), "projetos")
    saveDict(habilitados["Orientador do Plano de Trabalho"].value_counts().to_dict(), "professores")

# ALTERADO (v2.2): "arquivo(s) n1 n2" - uma ou duas planilhas (geral e/ou específico, em qualquer ordem),
# ou "arquivo n2" (apenas edital geral, como antes)
arquivos = [a for a in sys.argv[1:] if a.lower().endswith((".xlsx", ".xls", ".csv"))]
numeros = [a for a in sys.argv[1:] if a not in arquivos]
try:
    if not arquivos or len(arquivos) > 2 or len(numeros) not in (1, 2):
        raise ValueError
    n1, n2 = (0, int(numeros[0])) if len(numeros) == 1 else (int(numeros[0]), int(numeros[1]))
except ValueError:
    print("Uso: python3 roundrobin.py <planilha(s) .xlsx ou .csv> n1 n2  (n1 = bolsas do edital específico, n2 = bolsas do edital geral)\n"
          "exemplo: python3 roundrobin.py geral.xlsx especifico.xlsx 50 320")
    sys.exit(1)

main(arquivos, n1, n2)
