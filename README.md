# NEXUS 360

Dashboard para inversionistas construido con Python y Streamlit
(curso Lenguajes de Programación · Ingeniería Financiera · ITM).

**Integrantes:** Lady Natalia Murillo

## Portafolio
Activos: NVDA, V, LLY, CVX, WMT, CAT · Benchmark: SPY · Período: 2023-01-01 a 2026-11-21

## Ejecución local
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Fuente de datos
Yahoo Finance mediante yfinance. Si la descarga falla, la app usa `precios_respaldo.csv` y lo indica en pantalla.

> Rendimientos pasados no garantizan rendimientos futuros. Uso académico; no es una recomendación de inversión.
