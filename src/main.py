import pandas as pd


def carregar_dados(caminho: str) -> pd.DataFrame:
    """Carrega dados a partir de um arquivo CSV."""
    return pd.read_csv(caminho)


def resumo(df: pd.DataFrame) -> dict:
    """Retorna um resumo estatistico do DataFrame."""
    return {
        "linhas": len(df),
        "colunas": len(df.columns),
        "tipos": df.dtypes.to_dict(),
        "descricao": df.describe().to_dict(),
    }


def main():
    print("Analise - projeto de analise de dados")
    print("Use carregar_dados() para comecar.")


if __name__ == "__main__":
    main()
