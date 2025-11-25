import pandas as pd

# Carrega o CSV
df = pd.read_csv('city_bike_travels.csv', sep=';')

# Remover distance == 0
df = df[df['distance'] > 0]

# Converter distance (m → km) com 3 casas decimais
df['distance_km'] = (df['distance'] / 1000).round(3)

# Converter duration (s → h) com 3 casas decimais
df['duration_h'] = (df['duration'] / 3600).round(3)

# Calcular velocidade média em km/h com 3 casas decimais
df['speed_kmh'] = (df['distance_km'] / df['duration_h']).round(3)

# Remover viagens com velocidade média > 40 km/h
df = df[df['speed_kmh'] <= 40]

# Remover colunas antigas
df = df.drop(columns=['distance', 'duration'])

# Salvar resultado
df.to_csv('city_bike_travels_clean.csv', sep=';', index=False)

print("Arquivo gerado: city_bike_travels_clean.csv")
