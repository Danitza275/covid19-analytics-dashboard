import pandas as pd

# Cargar los datos desde la URL de Johns Hopkins
url = "https://raw.githubusercontent.com/CSSEGISandData/COVID-19/master/csse_covid_19_data/csse_covid_19_daily_reports/04-18-2022.csv"
print("Cargando datos del COVID-19...")
df = pd.read_csv(url)

# 1. Mostrar las primeras 10 filas
print("\n--- PRIMERAS 10 FILAS ---")
print(df.head(10))

# 2. Información del dataset y valores nulos
print("\n--- ESTRUCTURA DE DATOS ---")
df.info()

print("\n--- VALORES NULOS POR COLUMNA ---")
print(df.isnull().sum())

# 3. Totales por País
totales_pais = df.groupby('Country_Region')[['Confirmed', 'Deaths', 'Recovered', 'Active']].sum()

# 4. China ordenada descendente por Confirmados
china = df[df['Country_Region'] == 'China'].groupby('Province_State')[['Confirmed', 'Deaths']].sum()
china_ordenada = china.sort_values(by='Confirmed', ascending=False)
print("\n--- PROVINCIAS DE CHINA (ORDENADAS) ---")
print(china_ordenada)

# 5. Top 10 Países con más casos y fallecidos
top10_casos = totales_pais.sort_values(by='Confirmed', ascending=False).head(10)
top10_muertes = totales_pais.sort_values(by='Deaths', ascending=False).head(10)

print("\n--- TOP 10 CASOS CONFIRMADOS ---")
print(top10_casos[['Confirmed']])

print("\n--- TOP 10 FALLECIDOS ---")
print(top10_muertes[['Deaths']])

print(f"\nEn el Top 10 de fallecidos:")
print(f" -> Mayor cifra: {top10_muertes['Deaths'].idxmax()} ({top10_muertes['Deaths'].max():,} muertes)")
print(f" -> Menor cifra: {top10_muertes['Deaths'].idxmin()} ({top10_muertes['Deaths'].min():,} muertes)")

# 6. Muestra de 50 filas, eliminar columnas [0, 1, 5, 6, 11] y exportar
muestra = df.sample(n=50, random_state=42)
cols_eliminar = [df.columns[i] for i in [0, 1, 5, 6, 11]]
muestra_filtrada = muestra.drop(columns=cols_eliminar)

# Guardar a Excel y volver a leer
muestra_filtrada.to_excel("muestra_covid.xlsx", index=False)
excel_leido = pd.read_excel("muestra_covid.xlsx")

print("\n--- VERIFICACIÓN EXCEL ---")
print(f"Se exportaron e importaron correctamente {len(excel_leido)} filas.")
