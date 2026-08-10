# Sistema de Cálculo Industrial

> Aplicação desktop em Python para análise simplificada de esforços combinados em eixos circulares submetidos a força axial e torque.

## Sobre o projeto

O **Sistema de Cálculo Industrial** é uma ferramenta gráfica voltada a estudos de engenharia mecânica. A aplicação recebe o raio de um eixo, torque aplicado, força axial e material selecionado e calcula tensões normal e de cisalhamento, tensão equivalente de Von Mises e fator de segurança.

O resultado é apresentado em um relatório técnico simplificado com indicação visual de falha, atenção ou condição aceitável conforme os critérios definidos no código.

## Funcionalidades identificadas

- seleção de material a partir de uma lista predefinida;
- entrada do raio do eixo em milímetros;
- entrada do torque em N·m;
- entrada da força axial em newtons;
- cálculo da área da seção circular;
- cálculo do momento polar de inércia para eixo circular maciço;
- cálculo da tensão normal axial;
- cálculo da tensão máxima de cisalhamento por torção;
- cálculo da tensão equivalente de Von Mises;
- cálculo do fator de segurança em relação ao limite de escoamento cadastrado;
- classificação visual do resultado;
- tratamento de entradas inválidas e raio igual a zero;
- interface em tema escuro com CustomTkinter.

## Modelo de cálculo

Para um eixo circular maciço de raio `r`:

```text
Área:
A = π · r²

Momento polar de inércia:
J = π · r⁴ / 2

Tensão normal:
σ = F / A

Tensão de cisalhamento máxima:
τ = T · r / J

Von Mises:
σ_vm = √(σ² + 3τ²)

Fator de segurança:
FS = Sy / σ_vm
```

Onde:

- `F` é a força axial;
- `T` é o torque;
- `Sy` é o limite de escoamento definido para o material.

## Materiais cadastrados

O código possui uma tabela interna com valores de limite de escoamento para diferentes materiais, incluindo exemplos de:

- SAE 1010;
- SAE 1045;
- aço ferramenta P20;
- alumínio;
- latão;
- cobre;
- aço carbono SAE 1020;
- aço inox 304;
- alumínio 6061-T6;
- titânio Grau 5.

Esses valores são definidos diretamente no código e devem ser verificados antes de qualquer aplicação técnica real.

## Critérios apresentados pela aplicação

```text
σ_vm > limite de escoamento
→ FALHA

σ_vm ≤ limite de escoamento e FS < 1,5
→ ATENÇÃO

FS ≥ 1,5
→ PROJETO SEGURO (classificação interna da aplicação)
```

A expressão "projeto seguro" representa apenas o critério simplificado implementado no código e **não constitui validação de projeto de engenharia**.

## Tecnologias

- Python 3
- CustomTkinter
- módulo `math`

## Estrutura

```text
SistemaCalculoIndustrial/
├── SistemaCalculoIndustrial.py
└── README.md
```

## Instalação

```bash
git clone https://github.com/leticiazooe/SistemaCalculoIndustrial.git
cd SistemaCalculoIndustrial
python -m pip install customtkinter
python SistemaCalculoIndustrial.py
```

## Como usar

1. selecione o material;
2. informe o raio do eixo em milímetros;
3. informe o torque em N·m;
4. informe a força axial em N;
5. clique em **Calcular e Verificar**;
6. analise as tensões, fator de segurança e status apresentados.

## Limitações técnicas

O cálculo atual considera um modelo simplificado. Entre os fatores que **não são avaliados automaticamente** estão:

- concentração de tensões;
- entalhes, chavetas, furos ou variações de seção;
- fadiga;
- carregamentos cíclicos ou dinâmicos;
- flambagem;
- temperatura;
- tratamentos térmicos;
- tolerâncias e defeitos;
- dispersão das propriedades mecânicas;
- critérios normativos específicos;
- combinação com flexão ou outros esforços não implementados.

Os limites de escoamento também variam com condição metalúrgica, geometria, tratamento e especificação do material.

## Uso responsável

Esta aplicação é adequada como ferramenta de estudo, estimativa preliminar ou apoio educacional. Para dimensionamento de componentes reais, os resultados devem ser revisados por profissional habilitado e confrontados com normas, dados certificados de material e condições reais de carregamento.

## Possíveis evoluções

- cadastro externo de materiais;
- inclusão de flexão e esforços adicionais;
- cálculo de concentração de tensões;
- análise de fadiga;
- seleção de fator de segurança de projeto;
- sistema de unidades;
- exportação do relatório;
- testes automatizados das equações.

## Autoria

Desenvolvido por **Letícia Vitória**.

GitHub: **@leticiazooe**
