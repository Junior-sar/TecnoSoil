# Artículo en formato IEEE

- `tecnosoil_ieee.tex`: fuente LaTeX con la plantilla `IEEEtran` (revista, dos columnas).
- `tecnosoil_ieee.pdf`: versión compilada (8 páginas, 39 referencias).
- `figuras/`: gráficas generadas con los CSV de `laboratorios/lab2_interfaz/resultados` (script `figuras/generar_figuras.py`), fotos del montaje y captura de la interfaz.

## Cómo compilar

Con una distribución LaTeX (TeX Live o MiKTeX) que incluya `IEEEtran` y `babel` en español:

```
cd paper
latexmk -pdf tecnosoil_ieee.tex
```

También se puede subir la carpeta a Overleaf y compilar con pdfLaTeX.

## De dónde salen los datos

| Dato del artículo | Fuente en el repositorio |
|---|---|
| DHT22 frente al 7 en 1 (26,50 frente a 25,92 °C; 2,24 %) | `laboratorios/lab1_sensores/resultados/05_registro_dht22_referencia.txt` |
| HC-SR04: 5,440 cm, desviación de 0,018 cm y error de 0,74 % en 84 lecturas | `laboratorios/lab2_interfaz/resultados/lecturas_HCSR04_20261117_151013.csv` (tramo de 84 a 180 s) |
| Registro de 3 min del DHT22 e intervalos de 2,273 s y 1,169 s | `laboratorios/lab2_interfaz/resultados/*.csv` |
| Referencia de 5,4 cm del ultrasonido (confirmada en el montaje) | `laboratorios/lab1_sensores/Informe_Laboratorio_1.pdf` |
| 272 ms por medición del DHT22 y valores repetidos con intervalos cortos | `laboratorios/lab1_sensores/resultados/07_prueba_intervalo_dht22.txt` |
| Detalles del protocolo (tramas, tiempos de seguridad, carga por REPL) | `app/esp32_puente.py` y `app/esp32_tecnosoil.py` |
| 33 pruebas unitarias aprobadas | `app/test_tecnosoil.py` (`python -m unittest -v test_tecnosoil`) |
| Umbrales de P y K | Cenicafé (2025), MAGyP y Universidad de Delaware (referencias 36 a 38) |

## Pendientes antes de enviarlo

1. Revisar los nombres, el orden de los autores y la afiliación de cada uno (programa y semestre).
2. Conseguir una fuente agronómica para los rangos de temperatura, humedad, pH y N de la base de 37 cultivos, y para P y K de los 30 cultivos que no se revisaron con Cenicafé.
3. Si se quiere, medir el costo de los materiales y agregar una tabla de costo frente a equipos comerciales (casi todos los artículos Q1 la incluyen).
4. Medir la altura real del tanque y repetir la prueba del ultrasonido sobre el agua.
5. Comprobar que los enlaces de las hojas de datos sigan disponibles y poner la fecha de consulta si la revista la pide.
