"""Genera las graficas del articulo a partir de los CSV del Laboratorio 2.
Uso: python generar_figuras.py  (desde paper/figuras)"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import pandas as pd

RES = os.path.join("..", "..", "laboratorios", "lab2_interfaz", "resultados")
coma = FuncFormatter(lambda v, _: f"{v:g}".replace(".", ","))
plt.rcParams.update({"font.family": "serif", "font.size": 8, "axes.linewidth": 0.6})

# DHT22: registro de 3 min
d = pd.read_csv(os.path.join(RES, "lecturas_DHT22_20261117_150649.csv"))
fig, ax = plt.subplots(figsize=(3.45, 2.05))
ax.plot(d.t_s, d.temp_C, "k-", lw=1, label="Temperatura")
ax.set_xlabel("Tiempo (s)"); ax.set_ylabel("Temperatura (°C)")
ax2 = ax.twinx()
ax2.plot(d.t_s, d["hum_%"], "k--", lw=1, label="Humedad relativa")
ax2.set_ylabel("Humedad relativa (%)")
for a in (ax, ax2):
    a.xaxis.set_major_formatter(coma); a.yaxis.set_major_formatter(coma)
ax.axvspan(9, 25, color="0.85", lw=0); ax.axvspan(73, 130, color="0.93", lw=0)
ax.text(17, 29.6, "(a)", ha="center"); ax.text(84, 27.35, "(b)", ha="center"); ax.set_ylim(27.2, 30.1)
ax.set_xlim(0, 182)
h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
ax.legend(h1 + h2, l1 + l2, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, frameon=False, fontsize=7)
fig.tight_layout(pad=0.3); fig.savefig("dht22_serie.pdf"); plt.close(fig)

# HC-SR04: registro de 3 min
h = pd.read_csv(os.path.join(RES, "lecturas_HCSR04_20261117_151013.csv"))
fig, ax = plt.subplots(figsize=(3.45, 1.9))
ax.semilogy(h.t_s, h.dist_cm, "k.-", lw=0.6, ms=2.5)
ax.axvspan(84, 180, color="0.9", lw=0)
ax.axhline(5.4, color="0.4", lw=0.6, ls=":")
ax.set_xlabel("Tiempo (s)"); ax.set_ylabel("Distancia (cm)")
ax.xaxis.set_major_formatter(coma); ax.yaxis.set_major_formatter(coma)
ax.set_xlim(0, 182)
fig.tight_layout(pad=0.3); fig.savefig("hcsr04_serie.pdf"); plt.close(fig)
print("listo")
