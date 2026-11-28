
# ============================================================
# mi_portafolio.py · LA FICHA DE TU PORTAFOLIO
# Proyecto: NEXUS 360
# ============================================================

# ------------ 1. Identificación -----------------------------

nombre_portafolio = "NEXUS 360"
integrantes = "Lady Natalia Murillo"


# ------------ 2. Composición -------------------------------

activos = ["NVDA", "V", "LLY", "CVX", "WMT", "CAT"]

info_activos = {
    "NVDA": ("NVIDIA", "Tecnología"),
    "V": ("Visa", "Financiero"),
    "LLY": ("Eli Lilly", "Salud"),
    "CVX": ("Chevron", "Energía"),
    "WMT": ("Walmart", "Consumo básico"),
    "CAT": ("Caterpillar", "Industrial"),
}

# Pesos en el mismo orden de activos. Suman 100%.
pesos = [0.20, 0.15, 0.15, 0.15, 0.20, 0.15]

benchmark = "SPY"

fecha_inicio = "2023-01-01"
fecha_fin = "2026-11-21"

monto_inicial = 10000
tasa_libre_riesgo = 0.0418


# ------------ 3. Mensaje para el inversionista --------------

justificacion = (
    "NEXUS 360 reúne seis empresas estadounidenses de seis sectores "
    "económicos diferentes: tecnología, financiero, salud, energía, "
    "consumo básico e industrial. La distribución asigna un 20% a "
    "NVIDIA y Walmart, y un 15% a cada una de las otras cuatro empresas. "
    "Durante el período analizado obtuvo una rentabilidad acumulada "
    "de 253.86%, frente al 89.91% de SPY. Su correlación promedio "
    "entre activos fue de 0.14 y la diversificación redujo "
    "aproximadamente un 45% el riesgo."
)

resumen_ejecutivo = (
    "Entre enero de 2023 y noviembre de 2026, NEXUS 360 obtuvo "
    "un rendimiento acumulado de 253.86%, frente al 89.91% de SPY. "
    "Su rendimiento anualizado fue de 32.66%, con una volatilidad "
    "anualizada de 16.89% y un Sharpe de 1.69. El portafolio superó "
    "al benchmark en rentabilidad, aunque presentó una máxima caída "
    "de 19.89%. Su correlación promedio fue de 0.14 y la diversificación "
    "redujo aproximadamente un 45% el riesgo. Los resultados "
    "corresponden a un análisis histórico y no garantizan "
    "rendimientos futuros."
)

hallazgos = [
    "Rendimiento: NEXUS 360 obtuvo 253.86% de rentabilidad acumulada, superando el 89.91% de SPY.",
    "Riesgo y diversificación: la volatilidad anualizada fue de 16.89%, la correlación promedio entre activos fue de 0.14 y la diversificación redujo aproximadamente un 45% el riesgo.",
    "Eventos extremos: la probabilidad histórica de una pérdida diaria igual o superior al 3% fue de aproximadamente 0.62%; el VaR histórico al 95% fue de -1.54%."
]

riesgos = (
    "Los principales riesgos son la volatilidad de los activos, "
    "la máxima caída histórica de 19.89%, las pérdidas diarias "
    "extremas y los cambios en las condiciones del mercado. "
    "El peor rendimiento diario observado fue de aproximadamente "
    "-6.86%. Aunque la diversificación redujo cerca del 45% el riesgo, "
    "no elimina la posibilidad de pérdidas. El VaR histórico al 95% "
    "fue de -1.54%, equivalente a aproximadamente USD 542 "
    "sobre el valor del portafolio mostrado en el análisis."
)

limitaciones = (
    "El análisis utiliza datos históricos diarios desde enero de 2023 "
    "hasta noviembre de 2026 y supone pesos constantes con rebalanceo "
    "diario. No incorpora comisiones, impuestos, costos de transacción "
    "ni restricciones de liquidez. Los resultados no incluyen una "
    "cobertura del riesgo cambiario entre el dólar y el peso colombiano. "
    "Además, los rendimientos no siguen completamente una distribución "
    "normal. Los resultados históricos no garantizan rendimientos futuros."
)

perfil_inversionista = (
    "Perfil moderado con orientación al crecimiento, horizonte de "
    "inversión de mediano o largo plazo y tolerancia a fluctuaciones "
    "del mercado. La volatilidad anualizada observada fue de 16.89% "
    "y la máxima caída histórica alcanzó el 19.89%."
)
