# MÉTODOS NUMÉRICOS — SISTEMAS LINEARES

Trabalho da disciplina de Métodos Numéricos Computacionais (UFSM).

Implementação de três métodos numéricos para resolução de sistemas de equações lineares em Python: Eliminação de Gauss, Fatoração LU e Gauss-Jacobi.

## MÉTODOS IMPLEMENTADOS

- **Eliminação de Gauss:** transforma a matriz aumentada do sistema em uma matriz triangular superior por meio de operações elementares entre linhas. Em seguida, utiliza substituição retroativa para encontrar as incógnitas.
- **Fatoração LU:** decompõe a matriz dos coeficientes em matrizes triangulares inferior e superior. A implementação utiliza pivoteamento e matriz de permutação.
- **Gauss-Jacobi:** método iterativo que calcula novas aproximações das incógnitas utilizando exclusivamente os valores da iteração anterior.

## ESTRUTURA DO PROJETO

```text
SistemasLineares/
│
├── eliminacao_gauss.py
├── fatoracao_lu.py
├── gauss_jacobi.py
├── interface.py
└── README.md
```

## COMO RODAR

1. Clone o repositório e acesse a pasta principal:

```bash
git clone https://github.com/guusther/metodosnumericos
cd metodosnumericos
```

2. Para executar os métodos pelo terminal, não é necessário instalar bibliotecas externas. As implementações utilizam recursos da biblioteca padrão do Python.

3. Para abrir a interface gráfica, instale o Streamlit:

```bash
pip install streamlit
```

4. Execute, na raiz do projeto:

```bash
streamlit run SistemasLineares/interface.py
```

5. Na interface, escolha o método, informe o número de incógnitas, preencha os coeficientes da matriz A e os termos independentes do vetor b. Depois, clique em **Resolver sistema**.

## OBSERVAÇÕES

- Os sistemas inseridos na interface devem ser quadrados, com o mesmo número de equações e incógnitas.
- A Eliminação de Gauss e a Fatoração LU utilizam pivoteamento parcial.
- O método de Gauss-Jacobi utiliza aproximações iniciais iguais a zero, tolerância de `0.0001` e limite de 1000 iterações.
- O método de Gauss-Jacobi pode não convergir para todos os sistemas.
