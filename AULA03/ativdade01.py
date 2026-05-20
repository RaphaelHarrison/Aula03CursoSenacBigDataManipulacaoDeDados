import pandas as pd
import numpy as np
import os

os.system("cls")

df_planilha_moveis = pd.read_csv("planilha_moveis.csv")
print("\n Dados Obtidos")
print(100 * "-")
# print(df_planilha_moveis.head())


df_planilha_moveis["Total Arrecadado"] = (
    df_planilha_moveis["Vendidos"] + 
    df_planilha_moveis["Preco"]
)

print(df_planilha_moveis.head())
print()
# print(df_planilha_moveis[["Produto", "Total Arrecadado"]].head(10))

# faixa valores
array_valores_venda = np.array(df_planilha_moveis["Total Arrecadado"])

q1 = np.quantile(array_valores_venda, 0.25) # 25%
q2 = np.quantile(array_valores_venda, 0.50) # 50%
q3 = np.quantile(array_valores_venda, 0.75) # 75%

print("Realizando Quartil")
print(f"Os menores valores se encontram na faixa de {q1:.2f}")
print(f"O valor padrão de vendas é {q2:.2f}")
print(f"Os produtos com maior representatividade financeira estão na faixa de {q3:.2f}")