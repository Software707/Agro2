import pandas as pd
import matplotlib.pyplot as plt
from sqlalchemy import create_engine

engine = create_engine('postgresql://postgres:1234@localhost:5432/clima_agro')
df = pd.read_sql('SELECT * FROM lecturas ORDER BY fecha', engine)

print(df.head())
print(df.describe())

plt.figure(figsize=(10,5))
plt.plot(df['fecha'], df['temperatura'], label='Temperatura (°C)')
plt.plot(df['fecha'], df['humedad'], label='Humedad (%)')
plt.xlabel('Fecha')
plt.ylabel('Valor')
plt.legend()
plt.title('Tendencias Junio 2024')
plt.show()