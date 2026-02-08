import pandas as pd
from src.main import carregar_dados, resumo


def test_resumo():
    df = pd.DataFrame({"a": [1, 2, 3], "b": [4, 5, 6]})
    resultado = resumo(df)
    assert resultado["linhas"] == 3
    assert resultado["colunas"] == 2
