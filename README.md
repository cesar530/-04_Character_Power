# 🏴‍☠️ El Poder de los Personajes - Análisis de Redes Sociales de One Piece

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![NLP](https://img.shields.io/badge/NLP-spaCy%20%7C%20Transformers-green.svg)](https://spacy.io/)

## 📋 Descripción

Este proyecto realiza un análisis exhaustivo de la comunidad de One Piece en redes sociales (Twitter/X y Reddit), utilizando técnicas de **Web Scraping**, **Procesamiento de Lenguaje Natural (NLP)** y **Análisis de Sentimientos** para descubrir:

- 🎭 **Personajes más mencionados** - ¿Quién domina las conversaciones?
- 💭 **Análisis de sentimientos** - ¿Qué opinan los fans sobre cada personaje?
- 📚 **Arcos más populares** - ¿Cuáles son los favoritos de la comunidad?
- 🔥 **Temas trending** - ¿De qué habla la comunidad?

## 🛠️ Tecnologías Utilizadas

| Categoría | Tecnologías |
| --------- | ----------- |
| **Scraping** | `snscrape`, `PRAW`, `BeautifulSoup`, `requests` |
| **NLP** | `spaCy`, `transformers`, `nltk` |
| **Análisis de Sentimientos** | `transformers` (BERT), `TextBlob` |
| **Visualización** | `plotly`, `matplotlib`, `seaborn`, `wordcloud` |
| **Data Processing** | `pandas`, `numpy` |
| **Redes/Grafos** | `networkx`, `pyvis` |

## 📁 Estructura del Proyecto

04_Character_Power/
│
├── 📓 character_power_analysis.ipynb  # Notebook principal con análisis completo
├── 🐍 character_power.py              # Script principal ejecutable
├── 🔧 utils.py                        # Funciones utilitarias
├── 📋 requirements.txt                # Dependencias del proyecto
├── 📖 README.md                       # Documentación
├── 🚫 .gitignore                      # Archivos a ignorar
│
├── 📂 config/
│   └── characters.json                # Configuración de personajes y arcos
│
├── 📂 data/
│   ├── raw/                          # Datos crudos del scraping
│   └── processed/                    # Datos procesados
│
└── 📂 output/
    ├── figures/                      # Visualizaciones generadas
    └── reports/                      # Reportes exportados

## 🚀 Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/character-power-onepiece.git
cd character-power-onepiece
```

### 2. Crear entorno virtual

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
python -m spacy download es_core_news_md
python -m spacy download en_core_web_sm
```

### 4. Configurar credenciales (opcional para Reddit)

Crear archivo `.env` con:

```env
REDDIT_CLIENT_ID=tu_client_id
REDDIT_CLIENT_SECRET=tu_client_secret
REDDIT_USER_AGENT=OnePieceAnalyzer/1.0
```

## 📊 Uso

### Ejecutar el notebook interactivo

```bash
jupyter notebook character_power_analysis.ipynb
```

### Ejecutar el script principal

```bash
python character_power.py --source reddit --limit 1000
```

#### Opciones disponibles

| Argumento | Descripción | Default |
| --------- | ----------- | ------- |
| `--source` | Fuente de datos (`reddit`, `twitter`, `demo`) | `demo` |
| `--limit` | Número máximo de posts a recolectar | `500` |
| `--output` | Directorio de salida | `output/` |
| `--no-viz` | Deshabilitar visualizaciones | `False` |

## 🎯 Características Principales

### 1. Scraping Inteligente

- Recolección de posts y comentarios de r/OnePiece
- Manejo de rate limits y errores
- Caché de datos para evitar re-scraping

### 2. Procesamiento NLP

- Extracción de entidades nombradas (personajes)
- Tokenización y lematización
- Detección de idioma (ES/EN)

### 3. Análisis de Sentimientos

- Modelo BERT fine-tuned para español/inglés
- Clasificación: Positivo, Negativo, Neutral
- Scores de confianza

### 4. Visualizaciones Interactivas

- Gráficos de barras interactivos
- Word clouds por personaje
- Redes de co-menciones
- Dashboards con Plotly

## 📈 Resultados de Ejemplo

### Top 10 Personajes Más Mencionados

1. Luffy      ████████████████████ 2,345
2. Zoro       ███████████████░░░░░ 1,823
3. Nami       ██████████░░░░░░░░░░ 1,234
4. Sanji      █████████░░░░░░░░░░░ 1,156
5. Law        ████████░░░░░░░░░░░░ 1,045
...

### Sentimiento por Personaje

| Personaje | Positivo | Neutral | Negativo |
| --------- | -------- | ------- | -------- |
| Luffy     | 72%      | 20%     | 8%       |
| Zoro      | 68%      | 25%     | 7%       |
| Nami      | 65%      | 22%     | 13%      |

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea tu Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add: AmazingFeature'`)
4. Push a la Branch (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para más detalles.

## 👤 Autor

César Adrián Delgado Díaz

- 🌐 Portfolio: [tu-portfolio.com](https://tu-portfolio.com)
- 💼 LinkedIn: [linkedin.com/in/tu-perfil](https://linkedin.com/in/tu-perfil)
- 🐙 GitHub: [github.com/tu-usuario](https://github.com/tu-usuario)

## 🙏 Agradecimientos

- Comunidad de r/OnePiece por su contenido
- Eiichiro Oda por crear One Piece
- Hugging Face por los modelos de transformers

---

*"¡El Rey de los Piratas seré yo!"* - Monkey D. Luffy
