import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

# 1. Ler os gastos
df = pd.read_csv("gastos.csv", parse_dates=["data"])

# 2. Somar os gastos de cada dia (dia sem gasto conta como zero)
dia = df.groupby("data")["valor"].sum().asfreq("D", fill_value=0)

# 3. Separar fim de semana (sábado=5, domingo=6) e dias úteis
fim_de_semana = dia[dia.index.dayofweek >= 5]
dias_uteis = dia[dia.index.dayofweek < 5]

# 4. Testar se a diferença pode ser acaso
t, p = stats.ttest_ind(fim_de_semana, dias_uteis, equal_var=False)
print(f"Média fim de semana: R$ {fim_de_semana.mean():.2f}")
print(f"Média dias úteis:    R$ {dias_uteis.mean():.2f}")
print(f"p-valor: {p:.4f}")
if p < 0.05:
    print("Há evidência de diferença")
else:
    print("Não há evidência suficiente de diferença")

# 5. Desenhar o gráfico de barras
medias = [dias_uteis.mean(), fim_de_semana.mean()]
barras = plt.bar(["Dias úteis", "Fim de semana"], medias)
plt.bar_label(barras, labels=[f"R$ {m:.2f}" for m in medias])
plt.title("Gasto médio por dia")
plt.ylabel("R$")
plt.ylim(0, max(medias) * 1.15)
plt.savefig("grafico.png")
plt.show()
