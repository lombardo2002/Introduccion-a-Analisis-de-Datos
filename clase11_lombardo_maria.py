#llaman las librerias
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
#cargan los datos
df = pd.read_csv('clientes.csv')
print("Primeras filas del dataset:")
print(df.head())
#analisis descriptivo
print("\n--- Descripción estadística ---")
print(df.describe())
print("\n--- Conteo por género ---")
print(df['Genero'].value_counts())
#graficos
#grafico de barras
sns.countplot(x='Genero', data=df)
plt.title("Cantidad de clientes por género")
plt.show()
#graficos de dispersión
sns.scatterplot(x='Satisfaccion', y='Gasto_Mensual', hue='Genero', data=df)
plt.title("Relación entre Satisfacción y Gasto Mensual")
plt.show()

