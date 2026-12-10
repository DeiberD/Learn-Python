"""Genera los conjuntos de datos SIMULADOS de la carpeta datos/.

Uso, desde la raíz del repositorio:

    python scripts/generar_datos.py

La semilla es fija, así que el resultado es siempre el mismo.
"""
from pathlib import Path

import numpy as np
import pandas as pd

SALIDA = Path(__file__).resolve().parent.parent / "datos"
SEMILLA = 2026


def productos():
  filas = [
    (101, "Café", "Bebidas", 18000), (102, "Chocolate", "Bebidas", 9500),
    (103, "Aguapanela", "Bebidas", 6000), (201, "Arequipe", "Dulces", 12000),
    (202, "Bocadillo", "Dulces", 7500), (203, "Panela", "Dulces", 5500),
    (301, "Mochila", "Artesanías", 95000), (302, "Sombrero", "Artesanías", 120000),
    (303, "Hamaca", "Artesanías", 150000),
  ]
  return pd.DataFrame(filas, columns=["id_producto", "producto", "categoria", "precio"])


def clientes(rng, n=120):
  ciudades = ["Bogotá", "Medellín", "Cali", "Barranquilla", "Bucaramanga"]
  return pd.DataFrame({
    "id_cliente": np.arange(1, n + 1),
    "ciudad": rng.choice(ciudades, n, p=[0.36, 0.24, 0.18, 0.13, 0.09]),
    "edad": np.clip(rng.normal(36, 11, n), 18, 75).round().astype(int),
  })


def ventas(rng, prod, n=1200):
  dias = pd.date_range("2024-01-01", "2025-12-31")
  # Se vende más en fin de semana y en diciembre, con una leve tendencia al alza
  peso = (1 + 0.5 * (dias.day_of_week >= 5) + 0.8 * (dias.month == 12)
          + 0.4 * np.arange(len(dias)) / len(dias))
  fechas = np.sort(rng.choice(dias, n, p=peso / peso.sum()))
  pesos_prod = np.array([20, 12, 9, 14, 13, 10, 9, 8, 5]) / 100
  df = pd.DataFrame({
    "id_venta": np.arange(1, n + 1),
    "fecha": pd.to_datetime(fechas).strftime("%Y-%m-%d"),
    "id_cliente": rng.integers(1, 121, n),
    "id_producto": rng.choice(prod["id_producto"], n, p=pesos_prod),
    "cantidad": rng.poisson(1.6, n) + 1,
    "medio_pago": rng.choice(["Tarjeta", "Efectivo", "Transferencia"], n, p=[.45, .25, .30]),
  })
  # Las artesanías se compran casi siempre de a una unidad
  artesania = df["id_producto"] >= 300
  df.loc[artesania, "cantidad"] = 1 + (rng.random(artesania.sum()) < 0.15)
  return df


def ventas_sucias(rng, ven, prod, cli, n=300):
  df = (ven.sample(n, random_state=SEMILLA).sort_values("id_venta")
        .merge(prod, on="id_producto").merge(cli, on="id_cliente"))
  df = df[["id_venta", "fecha", "ciudad", "producto", "cantidad", "precio", "medio_pago"]]
  df = df.astype({"ciudad": object, "producto": object, "precio": object,
                  "cantidad": object, "fecha": object})

  def filas(k):
    return rng.choice(df.index, k, replace=False)

  for f in (str.upper, str.lower, lambda s: "  " + s + " "):
    i = filas(25)
    df.loc[i, "ciudad"] = df.loc[i, "ciudad"].map(f)
  i = filas(40)
  df.loc[i, "precio"] = df.loc[i, "precio"].map(lambda v: f"${v:,}".replace(",", "."))
  i = filas(30)
  df.loc[i, "fecha"] = pd.to_datetime(df.loc[i, "fecha"]).dt.strftime("%d/%m/%Y")
  df.loc[filas(18), "cantidad"] = np.nan
  df.loc[filas(12), "medio_pago"] = np.nan
  df.loc[filas(9), "ciudad"] = np.nan
  df.loc[filas(3), "cantidad"] = [150, 200, 999]
  return pd.concat([df, df.sample(12, random_state=1)], ignore_index=True)


def estudiantes(rng, n=200):
  horas = np.clip(rng.gamma(4, 1.6, n), 0.5, 18)
  asistencia = np.clip(rng.normal(82, 11, n), 40, 100)
  jornada = rng.choice(["Diurna", "Nocturna"], n, p=[0.6, 0.4])
  nota = (0.6 + 0.16 * horas + 0.022 * asistencia
          - 0.18 * (jornada == "Nocturna") + rng.normal(0, 0.42, n))
  return pd.DataFrame({
    "id_estudiante": np.arange(1, n + 1), "jornada": jornada,
    "horas_estudio": horas.round(1), "asistencia": asistencia.round(1),
    "nota_final": np.clip(nota, 0, 5).round(1),
  })


def temperaturas(rng):
  dias = pd.date_range("2023-01-01", "2025-12-31")
  t = np.arange(len(dias))
  base = {"Bogotá": (14.0, 0.8), "Medellín": (22.0, 0.9), "Barranquilla": (28.0, 1.0)}
  partes = []
  for ciudad, (media, amplitud) in base.items():
    ruido = np.zeros(len(t))
    for k in range(1, len(t)):  # cada día se parece al anterior
      ruido[k] = 0.6 * ruido[k - 1] + rng.normal(0, 0.7)
    temp = media + amplitud * np.sin(2 * np.pi * (t - 30) / 365.25) + 0.0005 * t + ruido
    partes.append(pd.DataFrame({"fecha": dias, "ciudad": ciudad, "temperatura": temp.round(1)}))
  return pd.concat(partes, ignore_index=True)


def main():
  rng = np.random.default_rng(SEMILLA)
  SALIDA.mkdir(exist_ok=True)
  prod, cli = productos(), clientes(rng)
  ven = ventas(rng, prod)
  tablas = {
    "productos": prod, "clientes": cli, "ventas": ven,
    "ventas_sucias": ventas_sucias(rng, ven, prod, cli),
    "estudiantes": estudiantes(rng), "temperaturas": temperaturas(rng),
  }
  for nombre, df in tablas.items():
    df.to_csv(SALIDA / f"{nombre}.csv", index=False)
    print(f"{nombre}.csv: {df.shape[0]} filas x {df.shape[1]} columnas")


if __name__ == "__main__":
  main()
