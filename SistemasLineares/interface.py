from pathlib import Path
import sys

# Permite executar a interface diretamente com "streamlit run".
RAIZ_PROJETO = Path(__file__).resolve().parent.parent
PASTA_SISTEMAS = Path(__file__).resolve().parent
for caminho in (str(RAIZ_PROJETO), str(PASTA_SISTEMAS)):
    if caminho not in sys.path:
        sys.path.insert(0, caminho)

import pandas as pd
import streamlit as st

from eliminacao_gauss import montar_matriz_aumentada, resolver_sistema
from fatoracao_lu import resolver_sistema_lu
from gauss_jacobi import calcular_novas_aproximacoes


st.set_page_config(page_title="Sistemas Lineares", page_icon="📐", layout="wide")
st.title("Resolução de Sistemas Lineares")
st.caption("Informe os coeficientes da matriz A e os termos independentes do vetor b.")

METODOS = {
    "Eliminação de Gauss": (
        "Transforma a matriz aumentada em uma matriz triangular superior "
        "e encontra as incógnitas por substituição retroativa."
    ),
    "Fatoração LU": (
        "Decompõe a matriz dos coeficientes em matrizes L, U e P e resolve "
        "o sistema por substituições progressiva e retroativa."
    ),
    "Gauss-Jacobi": (
        "Calcula aproximações sucessivas das incógnitas usando os valores "
        "da iteração anterior. A implementação utiliza aproximação inicial "
        "nula, tolerância 0,0001 e limite de 1000 iterações."
    ),
}

with st.sidebar:
    st.header("Configurações")
    metodo = st.selectbox("Método", list(METODOS))
    n = st.number_input(
        "Número de incógnitas",
        min_value=1,
        value=3,
        step=1,
        help="Não há um limite máximo definido pela interface.",
    )

st.info(METODOS[metodo])

n = int(n)
st.subheader("Dados do sistema")
st.write(
    "Edite a tabela: cada linha representa uma equação, "
    "as colunas x1, x2, ... contêm os coeficientes e a coluna b "
    "contém o termo independente."
)

colunas = [f"x{i + 1}" for i in range(n)] + ["b"]

# Usa a matriz identidade como exemplo inicial, com b = 0.
dados_iniciais = []
for i in range(n):
    linha = [1.0 if i == j else 0.0 for j in range(n)]
    linha.append(0.0)
    dados_iniciais.append(linha)

dados_iniciais = pd.DataFrame(dados_iniciais, columns=colunas)

with st.form("form_sistema_linear"):
    dados = st.data_editor(
        dados_iniciais,
        num_rows="fixed",
        hide_index=True,
        use_container_width=True,
        key=f"tabela_sistema_{n}",
        column_config={
            coluna: st.column_config.NumberColumn(
                coluna,
                required=True,
                format="%.6f",
            )
            for coluna in colunas
        },
    )

    calcular = st.form_submit_button(
        "Resolver sistema",
        type="primary",
        use_container_width=True,
    )

if calcular:
    try:
        if dados.isnull().values.any():
            raise ValueError("Preencha todos os campos da tabela.")

        matriz = [
            [float(dados.iloc[i, j]) for j in range(n)]
            for i in range(n)
        ]
        termos = [float(dados.iloc[i, n]) for i in range(n)]

        valores = [valor for linha in matriz for valor in linha] + termos
        if not all(pd.notna(valor) and abs(valor) != float("inf") for valor in valores):
            raise ValueError("Todos os valores precisam ser números finitos.")

        if metodo == "Eliminação de Gauss":
            matriz_aumentada = montar_matriz_aumentada(
                [linha[:] for linha in matriz],
                termos[:],
            )
            solucoes = resolver_sistema(matriz_aumentada)

        elif metodo == "Fatoração LU":
            solucoes = resolver_sistema_lu(
                [linha[:] for linha in matriz],
                termos[:],
            )

        else:
            solucoes = calcular_novas_aproximacoes(
                [linha[:] for linha in matriz],
                termos[:],
                [0.0] * n,
            )

        st.success("Sistema resolvido com sucesso!")
        st.subheader("Soluções")

        tabela_resultados = pd.DataFrame({
            "Incógnita": [f"x{i + 1}" for i in range(n)],
            "Valor": solucoes,
        })
        st.dataframe(
            tabela_resultados,
            hide_index=True,
            use_container_width=True,
        )

    except (ValueError, ZeroDivisionError) as erro:
        st.error(f"Não foi possível resolver o sistema: {erro}")
    except Exception as erro:
        st.error(f"Ocorreu um erro inesperado: {erro}")
