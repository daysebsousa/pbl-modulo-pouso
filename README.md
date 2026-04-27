# 🚀 MGPEB - Módulo de Gerenciamento de Pouso e Estabilização de Base

## 📌 Descrição do Projeto

Este projeto simula um **Módulo de Gerenciamento de Pouso e Estabilização de Base (MGPEB)** para a missão fictícia **Aurora Siger**, voltada à colonização de Marte.

O sistema tem como objetivo organizar o pouso de módulos da colônia, gerenciar informações operacionais e tomar decisões automatizadas com base em regras lógicas.

---

## 🧠 Conceitos Aplicados

O projeto integra diversos conceitos estudados:

- Lógica booleana (AND, OR, NOT)
- Estruturas de decisão em Python (if, elif, else)
- Estruturas de dados lineares:
  - Listas
  - Filas
  - Pilhas
- Algoritmos de:
  - Busca
  - Ordenação
- Modelagem matemática (função linear)
- Contextualização histórica da computação
- Princípios de ESG (ambiental, social e governança)

---

## 🛰️ Módulos Simulados

Foram considerados os seguintes módulos:

- 🏠 Habitação
- ⚡ Energia
- 🔬 Laboratório Científico
- 📦 Logística
- 🏥 Suporte Médico

Cada módulo possui atributos como:

- prioridade de pouso
- nível de combustível
- massa
- criticidade da carga
- horário de chegada

---

## 📊 Estruturas de Dados Utilizadas

- **Fila:** módulos aguardando autorização de pouso  
- **Lista:** módulos já pousados e em espera  
- **Pilha:** registro de alertas e falhas  

---

## 🔍 Funcionalidades

✔ Cadastro de módulos  
✔ Organização em fila de pouso  
✔ Busca por:

- menor combustível
- maior prioridade
- criticidade  

✔ Ordenação da fila por prioridade  

✔ Sistema de decisão para pouso com lógica booleana  

✔ Simulação de cenários:

- pouso autorizado
- pouso adiado  

✔ Registro de alertas  

✔ Modelagem matemática do consumo de combustível  

---

## ⚙️ Regra de Decisão

A autorização de pouso segue a lógica:

 ```py
Pouso_Autorizado =
Combustível_OK AND
Atmosfera_OK AND
Área_Livre AND
Sensores_OK
```

---

## 📈 Modelagem Matemática

Foi utilizada uma função linear para representar o consumo de combustível:

```bash
C(t) = C0 - k·t
```

Onde:

- C(t): combustível restante
- C0: combustível inicial
- k: taxa de consumo
- t: tempo

---

## ▶️ Como Executar

1. Clone o repositório:

```bash
git clone https://github.com/daysesousa/pbl_modulo-pouso.git
```

2. Acesse a pasta:

```bash
cd pbl_modulo-pouso
```

3. Execute o script:

```bash
python src/main.py
```

## 🖥️ Exemplo de Saída

```bash
===== MGPEB - SIMULAÇÃO DE POUSO =====

Habitação -> POUSO AUTORIZADO
Energia -> POUSO AUTORIZADO
Logística -> POUSO ADIADO

Motivo:
- Combustível insuficiente
```

## 📸 Execução do Sistema

Prints da execução:

![Execução](assets/execucao01.png)
![Execução](assets/execucao02.png)

## 🌍 ESG e Sustentabilidade

O projeto considera princípios de governança ambiental, social e corporativa:

- Uso responsável de recursos
- Minimização de impactos ambientais em Marte
- Transparência nas decisões
- Segurança e bem-estar da colônia

## 🧠 Contextualização

O MGPEB reflete a evolução da computação, desde sistemas simples até sistemas embarcados modernos, que operam com:

- restrições de energia
- limitações de processamento
- necessidade de alta confiabilidade

## 📚 Observações

Este projeto foi desenvolvido com fins acadêmicos, com o objetivo de integrar conceitos de programação, lógica e engenharia de sistemas.

## 👨‍💻 Integrantes

- Dayse Borges de Sousa
- Lucas Borges de Sousa

---
