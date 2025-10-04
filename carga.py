import pandas as pd
from datetime import datetime, timedelta
from sqlalchemy import create_engine

df = pd.read_csv('datos_guayas.csv', skiprows=10)

if 'DOY' not in df.columns:
    raise ValueError("La columna 'DOY' no existe en el archivo CSV.")

df['DOY'] = pd.to_numeric(df['DOY'], errors='coerce')

df['fecha'] = df['DOY'].apply(lambda x: datetime(2024, 1, 1) + timedelta(days=int(x) - 1) if pd.notnull(x) else None)

columnas_necesarias = ['fecha', 'T2M', 'RH2M']
for col in ['T2M', 'RH2M']:
    if col not in df.columns:
        raise ValueError(f"La columna '{col}' no existe en el CSV.")

df = df[columnas_necesarias].rename(columns={'T2M': 'temperatura', 'RH2M': 'humedad'})

engine = create_engine('postgresql://postgres:1234@localhost:5432/clima_agro')

df.to_sql('lecturas', engine, if_exists='replace', index=False)