# -*- coding: utf-8 -*-
# ==========================================
# MGPEB - Módulo de Gerenciamento de Pouso
# e Estabilização de Base
# ==========================================

# -------------------------------
# 1. Cadastro dos módulos
# -------------------------------

modulos = [
    {
        "id": 1,
        "nome": "Habitação",
        "prioridade": 5,
        "combustivel": 78,
        "massa": 1200,
        "criticidade": "alta",
        "horario_chegada": 14
    },
    {
        "id": 2,
        "nome": "Energia",
        "prioridade": 4,
        "combustivel": 52,
        "massa": 1500,
        "criticidade": "alta",
        "horario_chegada": 12
    },
    {
        "id": 3,
        "nome": "Laboratório Científico",
        "prioridade": 3,
        "combustivel": 65,
        "massa": 1000,
        "criticidade": "media",
        "horario_chegada": 16
    },
    {
        "id": 4,
        "nome": "Logística",
        "prioridade": 2,
        "combustivel": 40,
        "massa": 1800,
        "criticidade": "media",
        "horario_chegada": 13
    },
    {
        "id": 5,
        "nome": "Suporte Médico",
        "prioridade": 5,
        "combustivel": 88,
        "massa": 900,
        "criticidade": "alta",
        "horario_chegada": 11
    }
]

# --------------------------------
# 2. Estruturas lineares
# --------------------------------

fila_pouso = modulos.copy()       # fila principal
modulos_pousados = []             # lista de módulos que já pousaram
modulos_espera = []               # lista de módulos adiados
pilha_alertas = []                # pilha de alertas

# --------------------------------
# 3. Funções de busca
# --------------------------------

def buscar_menor_combustivel(lista):
    menor = lista[0]
    for modulo in lista:
        if modulo["combustivel"] < menor["combustivel"]:
            menor = modulo
    return menor


def buscar_maior_prioridade(lista):
    maior = lista[0]
    for modulo in lista:
        if modulo["prioridade"] > maior["prioridade"]:
            maior = modulo
    return maior


def buscar_por_criticidade(lista, criticidade):
    encontrados = []
    for modulo in lista:
        if modulo["criticidade"].lower() == criticidade.lower():
            encontrados.append(modulo)
    return encontrados


# --------------------------------
# 4. Funções de ordenação
# --------------------------------

def ordenar_por_prioridade(lista):
    # Bubble Sort simples
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j]["prioridade"] < lista[j + 1]["prioridade"]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista


def ordenar_por_horario_chegada(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j]["horario_chegada"] > lista[j + 1]["horario_chegada"]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista


# --------------------------------
# 5. Regras booleanas de pouso
# --------------------------------

def autorizar_pouso(modulo, condicao_atmosferica, area_livre, sensores_ok):
    combustivel_ok = modulo["combustivel"] >= 50
    atmosfera_ok = condicao_atmosferica == True
    area_ok = area_livre == True
    sensores_funcionando = sensores_ok == True

    # Regra principal:
    # pouso_autorizado = combustivel_ok AND atmosfera_ok AND area_ok AND sensores_funcionando
    pouso_autorizado = combustivel_ok and atmosfera_ok and area_ok and sensores_funcionando

    return pouso_autorizado


def verificar_motivos_bloqueio(modulo, condicao_atmosferica, area_livre, sensores_ok):
    motivos = []

    if modulo["combustivel"] < 50:
        motivos.append("Combustível insuficiente")

    if not condicao_atmosferica:
        motivos.append("Condição atmosférica desfavorável")

    if not area_livre:
        motivos.append("Área de pouso indisponível")

    if not sensores_ok:
        motivos.append("Sensores com falha")

    return motivos


# --------------------------------
# 6. Função matemática aplicada
# --------------------------------
# Exemplo: consumo de combustível em função do tempo
# C(t) = C0 - k*t
# onde:
# C0 = combustível inicial
# k = taxa de consumo por unidade de tempo
# t = tempo

def combustivel_restante(combustivel_inicial, taxa_consumo, tempo):
    return combustivel_inicial - taxa_consumo * tempo


# --------------------------------
# 7. Simulação principal
# --------------------------------

def simular_operacao():
    global fila_pouso

    print("===== MGPEB - SIMULAÇÃO DE POUSO =====\n")

    print("Módulos cadastrados:")
    for modulo in modulos:
        print(
            f"ID: {modulo['id']} | Nome: {modulo['nome']} | "
            f"Prioridade: {modulo['prioridade']} | Combustível: {modulo['combustivel']}% | "
            f"Criticidade: {modulo['criticidade']} | Chegada: {modulo['horario_chegada']}h"
        )

    print("\n===== BUSCAS =====")
    menor_comb = buscar_menor_combustivel(modulos)
    print(f"Módulo com menor combustível: {menor_comb['nome']} ({menor_comb['combustivel']}%)")

    maior_prio = buscar_maior_prioridade(modulos)
    print(f"Módulo com maior prioridade: {maior_prio['nome']} (prioridade {maior_prio['prioridade']})")

    modulos_alta = buscar_por_criticidade(modulos, "alta")
    print("Módulos com criticidade alta:")
    for m in modulos_alta:
        print(f"- {m['nome']}")

    print("\n===== ORDENAÇÃO DA FILA =====")
    fila_pouso = ordenar_por_prioridade(fila_pouso)
    for modulo in fila_pouso:
        print(f"{modulo['nome']} - prioridade {modulo['prioridade']}")

    print("\n===== AUTORIZAÇÃO DE POUSO =====")

    # Condições simuladas
    condicao_atmosferica = True
    area_livre = True
    sensores_ok = True

    for modulo in fila_pouso:
        autorizado = autorizar_pouso(modulo, condicao_atmosferica, area_livre, sensores_ok)

        if autorizado:
            print(f"{modulo['nome']} -> POUSO AUTORIZADO")
            modulos_pousados.append(modulo)
        else:
            print(f"{modulo['nome']} -> POUSO ADIADO")
            modulos_espera.append(modulo)

            motivos = verificar_motivos_bloqueio(modulo, condicao_atmosferica, area_livre, sensores_ok)
            for motivo in motivos:
                pilha_alertas.append(f"{modulo['nome']}: {motivo}")

    print("\n===== MÓDULOS POUSADOS =====")
    for modulo in modulos_pousados:
        print(f"- {modulo['nome']}")

    print("\n===== MÓDULOS EM ESPERA =====")
    for modulo in modulos_espera:
        print(f"- {modulo['nome']}")

    print("\n===== PILHA DE ALERTAS =====")
    if len(pilha_alertas) == 0:
        print("Nenhum alerta registrado.")
    else:
        while len(pilha_alertas) > 0:
            print("-", pilha_alertas.pop())

    print("\n===== FUNÇÃO MATEMÁTICA =====")
    exemplo_modulo = modulos[0]
    restante = combustivel_restante(exemplo_modulo["combustivel"], taxa_consumo=4, tempo=5)
    print(
        f"Combustível restante do módulo {exemplo_modulo['nome']} "
        f"após 5 unidades de tempo: {restante}%"
    )


# --------------------------------
# 8. Execução
# --------------------------------

simular_operacao()