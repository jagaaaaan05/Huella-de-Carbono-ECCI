"""Equivalencia entre los códigos de fuente del sistema y las categorías de la NTC-ISO 14064-1:2020.

PROPUESTA pendiente de confirmar con el área ambiental de la universidad (hallazgo 10.1.2 del
documento del proyecto). Sale de cómo presenta el Informe ECCI 2022 sus resultados por categorías.
El motor de cálculo no usa esta tabla: solo sirve para presentar resultados por categoría.
"""

# código de fuente -> categoría de la norma (texto)
ISO_CATEGORY_BY_SOURCE = {
    "ED1": "Categoría 1 (emisiones directas)",
    "ED2": "Categoría 1 (emisiones directas)",
    "ED3": "Categoría 1 (emisiones directas)",
    "ED4": "Categoría 1 (emisiones directas)",
    "ED5": "Categoría 1 (emisiones directas)",
    "RE1": "Categoría 1 (remociones)",
    "EI1": "Categoría 2 (electricidad importada)",
    # EI2 se reparte según el tipo de registro: ver ISO_CATEGORY_EI2_BY_RECORD.
    "EI2": "Categoría 3 (transporte) / Categoría 4 (prácticas de campo)",
    "EI3": "Categoría 4",
    "EI4": "Categoría 4",
}

# Dentro de EI2 (transporte y hospedaje), según el tipo de registro del cálculo.
ISO_CATEGORY_EI2_BY_RECORD = {
    "flight": "Categoría 3 (transporte)",
    "field_practice": "Categoría 4",
}
