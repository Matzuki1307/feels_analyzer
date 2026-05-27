# FeelsAnalyzer

Analizador simple de sentimientos usando TextBlob.

Descripción
- Programa en Python que solicita una frase al usuario y devuelve una etiqueta de sentimiento (Positivo / Neutral / Negativo) junto con la puntuación de polaridad.

Requisitos
- Python 3.8+
- textblob

Instalación rápida

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m textblob.download_corpora
```

Uso

```bash
python feels_analyzer.py
```

Luego ingresa la frase cuando se solicite.

Ejemplo

> Escribe la frase que deseas analizar: Me encanta programar

Salida esperada:

El resultado del análisis es: Positivo (0.5)

Notas
- Si el análisis de sentimientos no detecta fuertes polaridades, el resultado será `Neutral`.
- Para mejores resultados en algunos entornos puede ser necesario instalar la dependencia `pattern` (TextBlob la usa internamente para ciertas operaciones).

Licencia
- Código de ejemplo, libre para uso y modificación.
