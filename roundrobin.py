'''
RoundRobin PIBEX – Sistema de Distribuição de Bolsas
Desenvolvido por Profa. Dra. Pamela Michele Candida Cortez, UEFS-BA (2025)
Corrigido por Claude Code (2026)
Contato: pamela@uefs.br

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
O usuário fornece: nome do arquivo (CSV ou XLSX), número de bolsas para o edital específico (n1), número de bolsas para o edital geral (n2)
O programa retorna: arquivo "resultado_preliminar_corrigido.xlsx" com a aba "Resultado" (planilha do SISTEX com as colunas
"Status corrigido", "Vaga ocupada", "Rodada" e "Justificativa da classificação"; linhas com status diferente do SISTEX
em vermelho) e a aba "Consolidação"; "resultado.csv" com os mesmos dados da aba Resultado; arquivos auxiliares
"projetos.csv" e "professores.csv" com a quantidade de bolsas para cada projeto e orientador.

Para executar no VS Code:
cd <nome do diretório onde está o programa e o arquivo de entrada>
python -m venv myenv
source myenv/bin/activate
pip install pandas openpyxl
python3 roundrobin.py <nome do arquivo> n1 n2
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
=====================================================================================================

É vedada a reprodução, total ou parcial, com ou sem alterações.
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
PROGRAMAS_EDITAL_ESPECIFICO = [52016, 1252021, 482009, 32013, 1372009, 1892011, 131992, 1342019]

# NOVO: nomes das colunas da planilha do SISTEX
COL_NOTA   = "Nota Final do pedido de bolsa"
COL_AA     = "Tipo de Ações Afirmativas SISTEX"
COL_STATUS = "Status Proposto do Aluno"
CLASSIFICACAO = ["_nota", "_plano_desempate", "_docente", "_discente"] # NOVO: colunas internas de classificação (item 10.3)
EMPATE = "empate não resolvido pelo item 10.3 – decisão do CIBEX"     # NOVO

NOMES_GRUPOS = {"negro": "negros(as) de escola pública", "não negro": "não negros(as) de escola pública",
                "outros": "indígenas, quilombolas, ciganos(as), pessoas trans e PcD", "ampla": "ampla concorrência"} # NOVO

def grupoAA(valor):
    # NOVO: mapeamento explícito da coluna do SISTEX para os grupos de cotas.
    # Antes era usada regex: "negro" também casava com "Não Negros" e quem não era cotista (célula vazia) caía em "outros".
    v = "" if pd.isna(valor) else str(valor).strip().lower()
    if v == "" or v in ("não", "nao", "ampla"):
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

def rrUtil(df, nscholarships, project, professor, students, surplus = 0):
    # ALTERADO: calcula as vagas de cada categoria (mesma fórmula de antes) e chama o roundRobin para todos os
    # candidatos juntos, em vez de uma vez por grupo de cotas.
    vagas = {}
    for (key, value) in cotas.items():
        vagas[key] = int(math.ceil(nscholarships/2*value)) if key != "ampla" else 0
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
                  f"{df.loc[divergente, 'Ordem'].tolist() if 'Ordem' in df.columns else list(df.index[divergente])}")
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
    af_prof  = conv[conv["Vaga ocupada"] != "ampla"].groupby("Orientador do Plano de Trabalho").size()
    amp_prof = conv[conv["Vaga ocupada"] == "ampla"].groupby("Orientador do Plano de Trabalho").size()

    textos = []
    for _, row in df.iterrows():
        resultado = row["Resultado"]
        if resultado == "Convocado":
            vaga = row["Vaga ocupada"]
            tipo_vaga = "ampla concorrência" if vaga == "ampla" else f"AF - {NOMES_GRUPOS[vaga]}"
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
                               f"({af_prof.get(orientador, 0)} via AF, {amp_prof.get(orientador, 0)} ampla concorrência)")
            elif m in ("programa", "projeto", "especifico"):
                limite = {"programa": N_PROGRAM, "projeto": N_PROJECT, "especifico": n1//N_SPECIFIC_PROJECTS}[m]
                nome = "Programa" if m == "programa" else "Projeto"
                motivos.append(f"{nome} já alocado com o limite de {limite} bolsas "
                               f"({af_proj.get(consepe, 0)} via AF, {amp_proj.get(consepe, 0)} ampla concorrência)")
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
        print(f"Atenção: {len(marcados)} candidato(s) com {EMPATE} - Ordem: {sorted(df.loc[list(marcados), 'Ordem'].tolist())}")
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
        resumo.append(("Linhas com status diferente do SISTEX", int((df["Status corrigido"] != df[COL_STATUS]).sum())))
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

    rod = conv.groupby("Rodada").size().reset_index(name="Bolsas")
    rod["Rodada"] = rod["Rodada"].astype(int).map({1: "1 - uma por Programa/Projeto", 2: "2 - segunda bolsa para Programas"}).fillna("3 - classificação geral")
    tabelas.append(("Bolsas por rodada", rod))

    for tipo in ("Programa", "Projeto"):
        t = contagem(df[df["Tipo"] == tipo], ["CONSEPE", "Programa/Projeto/Curso"])
        t.insert(2, "Orientadores", df[df["Tipo"] == tipo].groupby("CONSEPE")["Orientador do Plano de Trabalho"].nunique().reindex(t["CONSEPE"]).values)
        t["Limite"] = N_PROGRAM if tipo == "Programa" else N_PROJECT
        t.loc[len(t)] = ["Total", f"{len(t)} {tipo.lower()}s", ""] + [t[c].sum() for c in t.columns[3:-1]] + [""]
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
            alterados = (df["Status corrigido"] != df[COL_STATUS]).tolist()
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
        approvals1, df1, vagas1 = rrUtil(df1, n1, project, professor, students) # Edital PIBEX Programas Específicos (espec)
        vagas_edital[callForScholarships1] = vagas1
    print(callForScholarships2)
    approvals2, df2, vagas2 = rrUtil(df2, n2, project, professor, students, n1 - approvals1) # Edital PIBEX Geral
    vagas_edital[callForScholarships2] = vagas2

    # ALTERADO: o resultado dos editais é gravado de volta (antes era feito concat com os não aprovados)
    resultado = df[["Resultado", "Vaga ocupada", "Rodada", "_motivo"]].copy()
    resultado.update(df1[["Resultado", "Vaga ocupada", "Rodada", "_motivo"]])
    resultado.update(df2[["Resultado", "Vaga ocupada", "Rodada", "_motivo"]])
    return resultado, vagas_edital, (approvals1, approvals2)

def main(filename, n1, n2):
    df = lerEntrada(filename)
    colunas_originais = list(df.columns) # NOVO: as colunas originais são mantidas sem alteração de valores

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
    mask_esp = ~mask_call1 & df["CONSEPE"].isin(PROGRAMAS_EDITAL_ESPECIFICO) & ~mask_notapproved
    df.loc[mask_esp, "Resultado"] = "Não Aprovado - Programa com edital específico"

    # ALTERADO: a distribuição dos dois editais foi movida para a função distribui (reutilizada no teste de empates)
    resultado, vagas_edital, (approvals1, approvals2) = distribui(df, callForScholarships1, n1, n2)
    df.update(resultado)
    print(f"Total de aprovados: {approvals1} + {approvals2} = {approvals1+approvals2}")

    # NOVO: "Status corrigido" (Habilitado = recebeu bolsa) e justificativa; a coluna do SISTEX não é alterada
    df["Status corrigido"] = df["Resultado"].map(lambda r: "Habilitado" if r == "Convocado" else "Não Habilitado")
    df["Justificativa da classificação"] = textoJustificativa(df, vagas_edital)
    n_empates = marcaEmpates(df, callForScholarships1, n1, n2)
    aba_consolidacao = abaConsolidacao(df, vagas_edital, n_empates) # NOVO

    # ALTERADO: ordenação da saída - edital específico primeiro, depois Habilitados, Cadastro Reserva e Não Aprovados,
    # cada bloco pela classificação (nota e desempates). A coluna "Ordem" do SISTEX é mantida como está.
    df["_edital"] = (df["Edital"] != callForScholarships1).astype(int)
    df["_situacao"] = df["Resultado"].map(lambda r: 0 if r == "Convocado" else (1 if r == "Cadastro Reserva" else 2))
    df = df.sort_values(by=["_edital", "_situacao"] + CLASSIFICACAO, ascending=[True, True, False, False, False, False],
                        kind="stable").reset_index(drop=True)

    # NOVO: colunas originais sem alteração + "Status corrigido" ao lado do status do SISTEX + 3 colunas no fim
    df["Vaga ocupada"] = df["Vaga ocupada"].map(lambda v: "" if v == "" else ("ampla concorrência" if v == "ampla" else f"AF - {NOMES_GRUPOS[v]}"))
    colunas = list(colunas_originais)
    colunas.insert(colunas.index(COL_STATUS) + 1 if COL_STATUS in colunas else len(colunas), "Status corrigido")
    df = df[colunas + ["Vaga ocupada", "Rodada", "Justificativa da classificação"]]

    salvarXlsx(df, aba_consolidacao, "resultado_preliminar_corrigido.xlsx")
    df.to_csv("resultado.csv", sep=";", index=False, decimal=",") # ALTERADO: decimal="," substitui o .replace(".", ",") que não funcionava
    habilitados = df[df["Status corrigido"] == "Habilitado"] # ALTERADO: contagens a partir do resultado final
    saveDict(habilitados["CONSEPE"].value_counts().to_dict(), "projetos")
    saveDict(habilitados["Orientador do Plano de Trabalho"].value_counts().to_dict(), "professores")
    if COL_STATUS in df.columns:
        print(f"Linhas com status diferente do SISTEX: {(df['Status corrigido'] != df[COL_STATUS]).sum()}")

# ALTERADO: aceita "arquivo n1 n2" (como antes) ou "arquivo n2" (apenas edital geral)
try:
    if len(sys.argv) == 3:
        n1, n2 = 0, int(sys.argv[2])
    else:
        n1 = int(sys.argv[2])
        n2 = int(sys.argv[3])
except (ValueError, IndexError):
    print("Uso: python3 roundrobin.py <arquivo .csv ou .xlsx> n1 n2  (n1 = bolsas do edital específico, n2 = bolsas do edital geral)")
    sys.exit(1)

main(sys.argv[1], n1, n2)
