"""
Questões 6 a 10 — Visualização e análise de dados com pandas.
"""

import io

import numpy as np
import pandas as pd


def separador(titulo: str) -> None:
    print("\n" + "=" * 70)
    print(titulo)
    print("=" * 70)


# ---------------------------------------------------------------------------
# Questão 6 - Identificar e tratar outliers usando desvio padrão ou quartis.
# ---------------------------------------------------------------------------
def questao_06_outliers() -> None:
    separador("Questão 6 - Detecção e tratamento de outliers")

    df = pd.DataFrame({"valor": [10, 12, 11, 13, 12, 11, 14, 10, 13, 250]})
    print("Dados originais:")
    print(df["valor"].tolist())

    # --- Método 1: Desvio padrão (regra dos 3 sigmas / z-score) ---
    media = df["valor"].mean()
    desvio = df["valor"].std()
    limite_inf = media - 3 * desvio
    limite_sup = media + 3 * desvio
    outliers_std = df[(df["valor"] < limite_inf) | (df["valor"] > limite_sup)]
    print(f"\n[Desvio padrão] média={media:.2f}, desvio={desvio:.2f}")
    print(f"Limites aceitáveis: [{limite_inf:.2f}, {limite_sup:.2f}]")
    print(f"Outliers detectados: {outliers_std['valor'].tolist()}")

    # --- Método 2: Quartis (IQR - Intervalo Interquartil) ---
    q1 = df["valor"].quantile(0.25)
    q3 = df["valor"].quantile(0.75)
    iqr = q3 - q1
    lim_inf = q1 - 1.5 * iqr
    lim_sup = q3 + 1.5 * iqr
    outliers_iqr = df[(df["valor"] < lim_inf) | (df["valor"] > lim_sup)]
    print(f"\n[IQR] Q1={q1:.2f}, Q3={q3:.2f}, IQR={iqr:.2f}")
    print(f"Limites aceitáveis: [{lim_inf:.2f}, {lim_sup:.2f}]")
    print(f"Outliers detectados: {outliers_iqr['valor'].tolist()}")

    # --- Tratamento: remover ou substituir ---
    df_sem_outliers = df[(df["valor"] >= lim_inf) & (df["valor"] <= lim_sup)]
    print(f"\nTratamento 1 (remoção): {df_sem_outliers['valor'].tolist()}")

    df_clip = df.copy()
    df_clip["valor"] = df_clip["valor"].clip(lower=lim_inf, upper=lim_sup)
    print(f"Tratamento 2 (clipping): {df_clip['valor'].tolist()}")


# ---------------------------------------------------------------------------
# Questão 7 — Concatenar vários DataFrames (linhas ou colunas).
# ---------------------------------------------------------------------------
def questao_07_concat() -> None:
    separador("Questão 7 - Concatenação de DataFrames")

    df1 = pd.DataFrame({"nome": ["Ana", "Bruno"], "idade": [25, 30]})
    df2 = pd.DataFrame({"nome": ["Carla", "Diego"], "cidade": ["Recife", "Fortaleza"]})

    empilhado = pd.concat([df1, df2], axis=0, ignore_index=True)
    print("Concatenação por LINHAS (axis=0):")
    print(empilhado)

    lado_a_lado = pd.concat([df1, df2], axis=1)
    print("\nConcatenação por COLUNAS (axis=1):")
    print(lado_a_lado)


# ---------------------------------------------------------------------------
# Questão 8 — Leitura de CSV e exibição das primeiras linhas.
# ---------------------------------------------------------------------------
def questao_08_leitura_csv() -> None:
    separador("Questão 8 - Leitura de CSV e head()")

    csv_texto = (
        "nome,idade,cidade\n"
        "Ana,25,Recife\n"
        "Bruno,30,Fortaleza\n"
        "Carla,28,Natal\n"
        "Diego,35,Salvador\n"
        "Elena,22,Maceio\n"
        "Fabio,40,Joao Pessoa\n"
    )
    df = pd.read_csv(io.StringIO(csv_texto))

    print(df.head())


# ---------------------------------------------------------------------------
# Questão 9 — Selecionar coluna e filtrar linhas por condição.
# ---------------------------------------------------------------------------
def questao_09_selecao_filtro() -> None:
    separador("Questão 9 - Seleção de coluna e filtragem por condição")

    df = pd.DataFrame(
        {
            "nome": ["Ana", "Bruno", "Carla", "Diego"],
            "idade": [25, 30, 28, 35],
            "cidade": ["Recife", "Fortaleza", "Natal", "Salvador"],
        }
    )

    print("Coluna 'nome':")
    print(df["nome"].tolist())

    maiores_28 = df[df["idade"] > 28]
    print("\nLinhas com idade > 28:")
    print(maiores_28)

    filtro = df[(df["idade"] > 25) & (df["cidade"] != "Salvador")]
    print("\nidade > 25 E cidade != 'Salvador':")
    print(filtro)

    print("\nNomes de quem tem idade >= 30 (usando .loc):")
    print(df.loc[df["idade"] >= 30, "nome"].tolist())


# ---------------------------------------------------------------------------
# Questão 10 — Lidar com valores ausentes (NaN).
# ---------------------------------------------------------------------------
def questao_10_valores_ausentes() -> None:
    separador("Questão 10 - Tratamento de valores ausentes (NaN)")

    df = pd.DataFrame(
        {
            "nome": ["Ana", "Bruno", "Carla", "Diego"],
            "idade": [25, np.nan, 28, np.nan],
            "salario": [3000, 4000, np.nan, 5000],
        }
    )
    print("DataFrame com NaN:")
    print(df)

    print("\nContagem de NaN por coluna (df.isnull().sum()):")
    print(df.isnull().sum())

    print("\ndropna() - remove linhas com NaN:")
    print(df.dropna())

    print("\nfillna(0) - preenche com valor fixo:")
    print(df.fillna(0))

    df_media = df.copy()
    df_media["idade"] = df_media["idade"].fillna(df_media["idade"].mean())
    df_media["salario"] = df_media["salario"].fillna(df_media["salario"].mean())
    print("\nPreenchimento pela média de cada coluna:")
    print(df_media)


if __name__ == "__main__":
    questao_06_outliers()
    questao_07_concat()
    questao_08_leitura_csv()
    questao_09_selecao_filtro()
    questao_10_valores_ausentes()
