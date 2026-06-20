"""
====================================================
El Poder de los Personajes - One Piece Social Analysis
Utilidades y Funciones Helper
====================================================

Autor: César Adrián Delgado Díaz
Portfolio: https://tu-portfolio.com
LinkedIn: https://linkedin.com/in/tu-perfil
GitHub: https://github.com/tu-usuario
Licencia: MIT
====================================================
"""

import os
import re
import json
import logging
from datetime import datetime
from typing import List, Dict, Optional, Tuple, Any
from collections import Counter
from pathlib import Path

import pandas as pd
import numpy as np
from tqdm import tqdm

# Configuración de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)


# ====================================================
# CONFIGURACIÓN DE PERSONAJES Y ARCOS
# ====================================================

ONE_PIECE_CHARACTERS = {
    # Mugiwara (Straw Hats)
    'luffy': ['luffy', 'mugiwara', 'straw hat', 'gomu gomu', 'gear 5', 'nika', 'joyboy'],
    'zoro': ['zoro', 'roronoa', 'marimo', 'santoryu', 'three sword'],
    'nami': ['nami', 'cat burglar', 'navigator'],
    'usopp': ['usopp', 'sogeking', 'god usopp', 'sniper king'],
    'sanji': ['sanji', 'vinsmoke', 'black leg', 'mr prince', 'stealth black'],
    'chopper': ['chopper', 'tony tony', 'cotton candy lover', 'tanuki'],
    'robin': ['robin', 'nico robin', 'devil child', 'ohara'],
    'franky': ['franky', 'cutty flam', 'super', 'cyborg'],
    'brook': ['brook', 'soul king', 'dead bones', 'yohoho'],
    'jinbe': ['jinbe', 'jimbei', 'knight of the sea', 'first son'],
    
    # Yonkos y Emperadores
    'shanks': ['shanks', 'red hair', 'akagami'],
    'blackbeard': ['blackbeard', 'teach', 'marshall d', 'kurohige', 'yami yami'],
    'kaido': ['kaido', 'kaido of the beasts', 'strongest creature'],
    'big_mom': ['big mom', 'linlin', 'charlotte linlin', 'mama'],
    'whitebeard': ['whitebeard', 'newgate', 'shirohige', 'edward newgate'],
    
    # Supernovas / Worst Generation
    'law': ['law', 'trafalgar', 'surgeon of death', 'room', 'ope ope'],
    'kid': ['kid', 'eustass', 'captain kid'],
    'killer': ['killer', 'massacre soldier'],
    'bonney': ['bonney', 'jewelry bonney', 'big eater'],
    'hawkins': ['hawkins', 'basil hawkins', 'magician'],
    'apoo': ['apoo', 'scratchmen', 'roar of the sea'],
    'drake': ['drake', 'x drake', 'red flag'],
    'bege': ['bege', 'capone', 'gang bege'],
    'urouge': ['urouge', 'mad monk'],
    
    # Marines y Gobierno
    'akainu': ['akainu', 'sakazuki', 'magma'],
    'aokiji': ['aokiji', 'kuzan', 'ice'],
    'kizaru': ['kizaru', 'borsalino', 'light'],
    'garp': ['garp', 'hero garp', 'fist'],
    'sengoku': ['sengoku', 'buddha'],
    'coby': ['coby', 'koby', 'hero coby'],
    'fujitora': ['fujitora', 'issho', 'gravity'],
    'greenbull': ['greenbull', 'ryokugyu', 'aramaki'],
    
    # Shichibukai
    'mihawk': ['mihawk', 'dracule', 'hawk eye', 'greatest swordsman'],
    'crocodile': ['crocodile', 'mr 0', 'sir crocodile', 'sand'],
    'doflamingo': ['doflamingo', 'doffy', 'joker', 'donquixote', 'heavenly demon'],
    'hancock': ['hancock', 'boa hancock', 'pirate empress', 'snake princess'],
    'kuma': ['kuma', 'bartholomew', 'tyrant', 'pacifista'],
    'moria': ['moria', 'gecko moria', 'shadow'],
    'buggy': ['buggy', 'clown', 'buggy the star', 'genius jester'],
    
    # Revolucionarios
    'dragon': ['dragon', 'monkey d dragon', 'revolutionary', "world's worst criminal"],
    'sabo': ['sabo', 'flame emperor', 'no 2', 'chief of staff'],
    'ivankov': ['ivankov', 'iva', 'okama king'],
    
    # Otros personajes importantes
    'ace': ['ace', 'portgas', 'fire fist', 'mera mera'],
    'roger': ['roger', 'gol d roger', 'pirate king', 'gold roger'],
    'rayleigh': ['rayleigh', 'silvers', 'dark king'],
    'yamato': ['yamato', 'oni princess', 'oden'],
    'carrot': ['carrot', 'sulong'],
    'vivi': ['vivi', 'nefertari', 'princess vivi'],
    'imu': ['imu', 'im sama', 'im-sama', 'empty throne'],
    'vegapunk': ['vegapunk', 'dr vegapunk', 'scientist'],
}

ONE_PIECE_ARCS = {
    'romance_dawn': ['romance dawn', 'east blue'],
    'arlong_park': ['arlong park', 'arlong', 'fishman'],
    'alabasta': ['alabasta', 'arabasta', 'crocodile arc', 'baroque works'],
    'skypiea': ['skypiea', 'sky island', 'enel', 'skypeia'],
    'water_seven': ['water 7', 'water seven', 'cp9', 'enies lobby'],
    'thriller_bark': ['thriller bark', 'moria arc', 'zombie'],
    'sabaody': ['sabaody', 'archipelago', 'celestial dragon'],
    'marineford': ['marineford', 'paramount war', 'war of the best', 'ace death'],
    'fishman_island': ['fishman island', 'fishmen', 'hody jones'],
    'punk_hazard': ['punk hazard', 'caesar clown', 'shinokuni'],
    'dressrosa': ['dressrosa', 'doffy arc', 'colosseum', 'rebecca'],
    'zou': ['zou', 'mink tribe', 'zunisha'],
    'whole_cake': ['whole cake', 'wci', 'big mom arc', 'totland', 'cake island'],
    'wano': ['wano', 'wano kuni', 'samurai', 'kaido arc', 'onigashima'],
    'egghead': ['egghead', 'vegapunk arc', 'egghead island'],
    'elbaf': ['elbaf', 'giant island', 'giants'],
}


# ====================================================
# CLASE: DataScraper - Recolección de Datos
# ====================================================

class OnePieceScraper:
    """Clase para scraping de datos de redes sociales."""
    
    def __init__(self, cache_dir: str = 'data/raw'):
        """
        Inicializa el scraper.
        
        Args:
            cache_dir: Directorio para cachear datos
        """
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        
    def scrape_reddit(
        self,
        subreddit: str = 'OnePiece',
        limit: int = 500,
        time_filter: str = 'month'
    ) -> pd.DataFrame:
        """
        Scrape posts de Reddit usando PRAW.
        
        Args:
            subreddit: Nombre del subreddit
            limit: Número máximo de posts
            time_filter: Filtro de tiempo ('hour', 'day', 'week', 'month', 'year', 'all')
            
        Returns:
            DataFrame con los posts
        """
        try:
            import praw
            from dotenv import load_dotenv
            load_dotenv()
            
            # Verificar credenciales
            client_id = os.getenv('REDDIT_CLIENT_ID')
            client_secret = os.getenv('REDDIT_CLIENT_SECRET')
            user_agent = os.getenv('REDDIT_USER_AGENT', 'OnePieceAnalyzer/1.0')
            
            if not client_id or not client_secret:
                logger.warning("Credenciales de Reddit no encontradas. Usando datos de demo.")
                return self.generate_demo_data(limit)
            
            reddit = praw.Reddit(
                client_id=client_id,
                client_secret=client_secret,
                user_agent=user_agent
            )
            
            posts_data = []
            subreddit_obj = reddit.subreddit(subreddit)
            
            logger.info(f"Scraping r/{subreddit}...")
            
            for post in tqdm(subreddit_obj.top(time_filter=time_filter, limit=limit)):
                posts_data.append({
                    'id': post.id,
                    'title': post.title,
                    'text': post.selftext,
                    'score': post.score,
                    'num_comments': post.num_comments,
                    'created_utc': datetime.fromtimestamp(post.created_utc),
                    'author': str(post.author),
                    'url': post.url,
                    'source': 'reddit'
                })
                
                # Obtener top comentarios
                post.comments.replace_more(limit=0)
                for comment in post.comments[:5]:
                    posts_data.append({
                        'id': comment.id,
                        'title': '',
                        'text': comment.body,
                        'score': comment.score,
                        'num_comments': 0,
                        'created_utc': datetime.fromtimestamp(comment.created_utc),
                        'author': str(comment.author),
                        'url': '',
                        'source': 'reddit_comment'
                    })
            
            df = pd.DataFrame(posts_data)
            logger.info(f"Recolectados {len(df)} registros de Reddit")
            return df
            
        except ImportError:
            logger.warning("PRAW no instalado. Usando datos de demo.")
            return self.generate_demo_data(limit)
        except Exception as e:
            logger.error(f"Error en scraping de Reddit: {e}")
            return self.generate_demo_data(limit)
    
    def generate_demo_data(self, n_samples: int = 500) -> pd.DataFrame:
        """
        Genera datos de demostración para testing.
        
        Args:
            n_samples: Número de muestras a generar
            
        Returns:
            DataFrame con datos de demo
        """
        logger.info(f"Generando {n_samples} registros de demostración...")
        
        np.random.seed(42)
        
        # Templates de posts
        templates = [
            # Positivos
            "Luffy is the best protagonist ever! Gear 5 was amazing!",
            "Zoro's fight against King was incredible! Best swordsman!",
            "Law is such a great character, I love his development",
            "The Wano arc ending was so satisfying! Kaido defeated!",
            "Nico Robin's backstory in Ohara always makes me cry",
            "Shanks finally showing his power was worth the wait!",
            "Nami's new climatact is so powerful now!",
            "Sanji vs Queen was an amazing fight! Vinsmoke powers!",
            "Brook's Soul King moment in WCI was legendary",
            "Jinbe officially joining was the best moment!",
            "Ace's death in Marineford still hurts...",
            "Roger's laugh at Laugh Tale was perfect",
            "Whitebeard died standing! What a legend!",
            "Doflamingo is the best villain in One Piece!",
            "Sabo inheriting Ace's will was emotional",
            "Yamato is so cool! Hope she joins the crew!",
            "The Egghead arc with Vegapunk is mind-blowing!",
            "Imu is the most mysterious character ever",
            
            # Neutrales
            "What do you think about Luffy's new power?",
            "Zoro vs Sanji - who's stronger?",
            "Will Law survive the end of the series?",
            "Theories about the One Piece treasure?",
            "When will Shanks meet Luffy again?",
            "Is Big Mom really defeated?",
            "Chapter discussion - thoughts on Elbaf arc?",
            "Blackbeard's plan is still unclear to me",
            "Dragon and the Revolutionary Army theories",
            "Who is Joy Boy really?",
            
            # Negativos
            "I didn't like how the Kaido fight ended...",
            "Wano was too long in my opinion",
            "Big Mom felt underwhelming in Wano",
            "The pacing in the anime is terrible",
            "Not a fan of Gear 5 design honestly",
            "Carrot deserved more screen time",
            "Disappointed with the final saga so far",
        ]
        
        # Generar datos
        data = []
        for i in range(n_samples):
            template = np.random.choice(templates)
            
            # Añadir variación
            if np.random.random() > 0.5:
                extras = np.random.choice([
                    " What do you think?",
                    " Agree or disagree?",
                    " 🔥🔥🔥",
                    " Can't wait for more!",
                    " Discussion welcome!",
                    ""
                ])
                template += extras
            
            data.append({
                'id': f'demo_{i}',
                'title': template if np.random.random() > 0.5 else '',
                'text': template,
                'score': np.random.randint(1, 5000),
                'num_comments': np.random.randint(0, 500),
                'created_utc': pd.Timestamp.now() - pd.Timedelta(days=np.random.randint(0, 30)),
                'author': f'user_{np.random.randint(1000, 9999)}',
                'url': '',
                'source': 'demo'
            })
        
        df = pd.DataFrame(data)
        logger.info(f"Generados {len(df)} registros de demo")
        return df


# ====================================================
# CLASE: TextProcessor - Procesamiento NLP
# ====================================================

class OnePieceNLP:
    """Procesamiento de lenguaje natural para análisis de One Piece."""
    
    def __init__(self, lang: str = 'en'):
        """
        Inicializa el procesador NLP.
        
        Args:
            lang: Idioma principal ('en' o 'es')
        """
        self.lang = lang
        self.nlp = None
        self.sentiment_pipeline = None
        self._load_models()
        
    def _load_models(self):
        """Carga los modelos de NLP."""
        try:
            import spacy
            
            # Cargar modelo de spaCy
            model_name = 'en_core_web_sm' if self.lang == 'en' else 'es_core_news_md'
            try:
                self.nlp = spacy.load(model_name)
                logger.info(f"Modelo spaCy '{model_name}' cargado")
            except OSError:
                logger.warning(f"Modelo {model_name} no encontrado. Descargando...")
                os.system(f"python -m spacy download {model_name}")
                self.nlp = spacy.load(model_name)
                
        except ImportError:
            logger.warning("spaCy no instalado. Funcionalidad NLP limitada.")
            self.nlp = None
            
        # Cargar modelo de sentimientos
        try:
            from transformers import pipeline
            self.sentiment_pipeline = pipeline(
                "sentiment-analysis",
                model="nlptown/bert-base-multilingual-uncased-sentiment",
                truncation=True,
                max_length=512
            )
            logger.info("Pipeline de sentimientos cargado")
        except Exception as e:
            logger.warning(f"No se pudo cargar pipeline de sentimientos: {e}")
            self.sentiment_pipeline = None
    
    def clean_text(self, text: str) -> str:
        """
        Limpia y normaliza texto.
        
        Args:
            text: Texto a limpiar
            
        Returns:
            Texto limpio
        """
        if not isinstance(text, str):
            return ""
        
        # Convertir a minúsculas
        text = text.lower()
        
        # Eliminar URLs
        text = re.sub(r'http\S+|www\.\S+', '', text)
        
        # Eliminar menciones de Reddit/Twitter
        text = re.sub(r'@\w+|u/\w+|r/\w+', '', text)
        
        # Eliminar caracteres especiales pero mantener emojis básicos
        text = re.sub(r'[^\w\s\'\-]', ' ', text)
        
        # Eliminar espacios múltiples
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    def extract_characters(self, text: str) -> List[str]:
        """
        Extrae menciones de personajes de One Piece del texto.
        
        Args:
            text: Texto a analizar
            
        Returns:
            Lista de personajes encontrados
        """
        text_lower = text.lower()
        found_characters = []
        
        for character, aliases in ONE_PIECE_CHARACTERS.items():
            for alias in aliases:
                if alias.lower() in text_lower:
                    found_characters.append(character)
                    break  # Evitar duplicados por múltiples aliases
                    
        return list(set(found_characters))
    
    def extract_arcs(self, text: str) -> List[str]:
        """
        Extrae menciones de arcos de One Piece del texto.
        
        Args:
            text: Texto a analizar
            
        Returns:
            Lista de arcos encontrados
        """
        text_lower = text.lower()
        found_arcs = []
        
        for arc, keywords in ONE_PIECE_ARCS.items():
            for keyword in keywords:
                if keyword.lower() in text_lower:
                    found_arcs.append(arc)
                    break
                    
        return list(set(found_arcs))
    
    def analyze_sentiment(self, text: str) -> Dict[str, Any]:
        """
        Analiza el sentimiento de un texto.
        
        Args:
            text: Texto a analizar
            
        Returns:
            Diccionario con label y score
        """
        if not text or len(text.strip()) < 3:
            return {'label': 'NEUTRAL', 'score': 0.5}
            
        if self.sentiment_pipeline:
            try:
                # Truncar texto si es muy largo
                text_truncated = text[:500]
                result = self.sentiment_pipeline(text_truncated)[0]
                
                # Convertir estrellas a sentimiento
                label = result['label']
                stars = int(label[0]) if label[0].isdigit() else 3
                
                if stars >= 4:
                    sentiment = 'POSITIVE'
                elif stars <= 2:
                    sentiment = 'NEGATIVE'
                else:
                    sentiment = 'NEUTRAL'
                    
                return {
                    'label': sentiment,
                    'score': result['score'],
                    'stars': stars
                }
            except Exception as e:
                logger.debug(f"Error en análisis de sentimiento: {e}")
                
        # Fallback: análisis básico con keywords
        return self._basic_sentiment(text)
    
    def _basic_sentiment(self, text: str) -> Dict[str, Any]:
        """
        Análisis de sentimiento básico con keywords.
        
        Args:
            text: Texto a analizar
            
        Returns:
            Diccionario con sentimiento
        """
        text_lower = text.lower()
        
        positive_words = [
            'love', 'amazing', 'best', 'great', 'incredible', 'awesome',
            'perfect', 'legendary', 'epic', 'beautiful', 'favorite',
            'amo', 'increíble', 'mejor', 'genial', 'épico', 'favorito'
        ]
        
        negative_words = [
            'hate', 'worst', 'bad', 'terrible', 'disappointing', 'boring',
            'trash', 'awful', 'weak', 'overrated',
            'odio', 'peor', 'malo', 'terrible', 'decepcionante', 'aburrido'
        ]
        
        pos_count = sum(1 for word in positive_words if word in text_lower)
        neg_count = sum(1 for word in negative_words if word in text_lower)
        
        if pos_count > neg_count:
            return {'label': 'POSITIVE', 'score': 0.7, 'stars': 4}
        elif neg_count > pos_count:
            return {'label': 'NEGATIVE', 'score': 0.7, 'stars': 2}
        else:
            return {'label': 'NEUTRAL', 'score': 0.5, 'stars': 3}
    
    def extract_keywords(self, texts: List[str], top_n: int = 20) -> List[Tuple[str, int]]:
        """
        Extrae keywords más frecuentes de una lista de textos.
        
        Args:
            texts: Lista de textos
            top_n: Número de keywords a retornar
            
        Returns:
            Lista de tuplas (keyword, frecuencia)
        """
        # Stopwords básicas
        stopwords = {
            'the', 'a', 'an', 'is', 'are', 'was', 'were', 'be', 'been',
            'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will',
            'would', 'could', 'should', 'may', 'might', 'must', 'shall',
            'can', 'need', 'dare', 'ought', 'used', 'to', 'of', 'in',
            'for', 'on', 'with', 'at', 'by', 'from', 'as', 'into',
            'through', 'during', 'before', 'after', 'above', 'below',
            'between', 'under', 'again', 'further', 'then', 'once',
            'here', 'there', 'when', 'where', 'why', 'how', 'all',
            'each', 'few', 'more', 'most', 'other', 'some', 'such',
            'no', 'nor', 'not', 'only', 'own', 'same', 'so', 'than',
            'too', 'very', 'just', 'and', 'but', 'if', 'or', 'because',
            'until', 'while', 'this', 'that', 'these', 'those', 'i',
            'me', 'my', 'myself', 'we', 'our', 'ours', 'you', 'your',
            'he', 'him', 'his', 'she', 'her', 'it', 'its', 'they',
            'them', 'their', 'what', 'which', 'who', 'whom',
            # One Piece específicas que no son relevantes
            'one', 'piece', 'anime', 'manga', 'chapter', 'episode'
        }
        
        all_words = []
        for text in texts:
            if isinstance(text, str):
                words = self.clean_text(text).split()
                words = [w for w in words if len(w) > 2 and w not in stopwords]
                all_words.extend(words)
        
        return Counter(all_words).most_common(top_n)


# ====================================================
# CLASE: Visualizer - Visualizaciones
# ====================================================

class OnePieceVisualizer:
    """Visualizaciones para el análisis de One Piece."""
    
    def __init__(self, output_dir: str = 'output/figures'):
        """
        Inicializa el visualizador.
        
        Args:
            output_dir: Directorio para guardar figuras
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Colores temáticos de One Piece
        self.colors = {
            'primary': '#E63946',      # Rojo (sombrero de Luffy)
            'secondary': '#1D3557',    # Azul oscuro
            'accent': '#F4A261',       # Naranja
            'background': '#F1FAEE',   # Crema
            'text': '#1D3557',         # Azul oscuro
            'positive': '#2A9D8F',     # Verde
            'negative': '#E63946',     # Rojo
            'neutral': '#A8DADC',      # Azul claro
        }
        
        # Paleta para personajes
        self.character_colors = [
            '#E63946', '#F4A261', '#2A9D8F', '#264653', '#E9C46A',
            '#F77F00', '#D62828', '#003049', '#FCBF49', '#EAE2B7'
        ]
    
    def plot_character_mentions(
        self,
        character_counts: Dict[str, int],
        title: str = "Personajes Más Mencionados",
        top_n: int = 15
    ):
        """
        Gráfico de barras de personajes más mencionados.
        
        Args:
            character_counts: Diccionario {personaje: conteo}
            title: Título del gráfico
            top_n: Número de personajes a mostrar
        """
        import plotly.express as px
        import plotly.graph_objects as go
        
        # Preparar datos
        sorted_chars = sorted(character_counts.items(), key=lambda x: x[1], reverse=True)[:top_n]
        chars, counts = zip(*sorted_chars) if sorted_chars else ([], [])
        
        # Formatear nombres
        chars = [c.replace('_', ' ').title() for c in chars]
        
        fig = go.Figure(data=[
            go.Bar(
                x=list(counts),
                y=list(chars),
                orientation='h',
                marker=dict(
                    color=list(counts),
                    colorscale='Reds',
                    showscale=True,
                    colorbar=dict(title="Menciones")
                ),
                text=list(counts),
                textposition='outside'
            )
        ])
        
        fig.update_layout(
            title=dict(text=f"🏴‍☠️ {title}", font=dict(size=20)),
            xaxis_title="Número de Menciones",
            yaxis_title="",
            yaxis=dict(autorange="reversed"),
            template="plotly_white",
            height=500,
            margin=dict(l=120, r=50, t=80, b=50)
        )
        
        return fig
    
    def plot_sentiment_distribution(
        self,
        sentiment_df: pd.DataFrame,
        title: str = "Distribución de Sentimientos"
    ):
        """
        Gráfico de pie de distribución de sentimientos.
        
        Args:
            sentiment_df: DataFrame con columna 'sentiment'
            title: Título del gráfico
        """
        import plotly.express as px
        
        sentiment_counts = sentiment_df['sentiment'].value_counts()
        
        colors = {
            'POSITIVE': self.colors['positive'],
            'NEGATIVE': self.colors['negative'],
            'NEUTRAL': self.colors['neutral']
        }
        
        fig = px.pie(
            values=sentiment_counts.values,
            names=sentiment_counts.index,
            title=f"💭 {title}",
            color=sentiment_counts.index,
            color_discrete_map=colors,
            hole=0.4
        )
        
        fig.update_traces(
            textposition='inside',
            textinfo='percent+label',
            textfont_size=14
        )
        
        fig.update_layout(
            template="plotly_white",
            height=450
        )
        
        return fig
    
    def plot_sentiment_by_character(
        self,
        df: pd.DataFrame,
        top_n: int = 10
    ):
        """
        Gráfico de barras apiladas de sentimiento por personaje.
        
        Args:
            df: DataFrame con columnas 'character' y 'sentiment'
            top_n: Número de personajes a mostrar
        """
        import plotly.express as px
        
        # Contar sentimientos por personaje
        pivot = pd.crosstab(df['character'], df['sentiment'])
        
        # Top N personajes por menciones totales
        pivot['total'] = pivot.sum(axis=1)
        pivot = pivot.nlargest(top_n, 'total').drop('total', axis=1)
        
        # Formatear nombres
        pivot.index = [c.replace('_', ' ').title() for c in pivot.index]
        
        fig = px.bar(
            pivot,
            barmode='stack',
            title="💭 Sentimiento por Personaje",
            color_discrete_map={
                'POSITIVE': self.colors['positive'],
                'NEGATIVE': self.colors['negative'],
                'NEUTRAL': self.colors['neutral']
            }
        )
        
        fig.update_layout(
            xaxis_title="Personaje",
            yaxis_title="Número de Menciones",
            template="plotly_white",
            height=500,
            legend_title="Sentimiento"
        )
        
        return fig
    
    def plot_arc_popularity(
        self,
        arc_counts: Dict[str, int],
        title: str = "Arcos Más Discutidos"
    ):
        """
        Gráfico de barras de arcos más populares.
        
        Args:
            arc_counts: Diccionario {arco: conteo}
            title: Título del gráfico
        """
        import plotly.express as px
        
        # Preparar datos
        sorted_arcs = sorted(arc_counts.items(), key=lambda x: x[1], reverse=True)
        arcs, counts = zip(*sorted_arcs) if sorted_arcs else ([], [])
        
        # Formatear nombres
        arcs = [a.replace('_', ' ').title() for a in arcs]
        
        df = pd.DataFrame({'arc': arcs, 'count': counts})
        
        fig = px.bar(
            df,
            x='arc',
            y='count',
            title=f"📚 {title}",
            color='count',
            color_continuous_scale='Oranges'
        )
        
        fig.update_layout(
            xaxis_title="Arco",
            yaxis_title="Menciones",
            xaxis_tickangle=-45,
            template="plotly_white",
            height=450,
            showlegend=False
        )
        
        return fig
    
    def create_wordcloud(
        self,
        text: str,
        title: str = "Word Cloud",
        mask_shape: str = None
    ):
        """
        Crea una nube de palabras.
        
        Args:
            text: Texto para generar word cloud
            title: Título
            mask_shape: Forma de la máscara (opcional)
            
        Raises:
            ImportError: Si wordcloud no está instalado
        """
        try:
            from wordcloud import WordCloud
        except ImportError:
            raise ImportError(
                "WordCloud no está instalado. Instálalo con: pip install wordcloud"
            )
        import matplotlib.pyplot as plt
        
        # Stopwords adicionales
        stopwords = {
            'one', 'piece', 'would', 'could', 'really', 'think',
            'like', 'just', 'know', 'get', 'got', 'going', 'way',
            'time', 'want', 'see', 'make', 'even', 'still', 'also'
        }
        
        wordcloud = WordCloud(
            width=800,
            height=400,
            background_color='white',
            colormap='Reds',
            stopwords=stopwords,
            max_words=100,
            min_font_size=10,
            max_font_size=100
        ).generate(text)
        
        fig, ax = plt.subplots(figsize=(12, 6))
        ax.imshow(wordcloud, interpolation='bilinear')
        ax.axis('off')
        ax.set_title(f"☁️ {title}", fontsize=16, fontweight='bold')
        plt.tight_layout()
        
        return fig
    
    def plot_mentions_over_time(
        self,
        df: pd.DataFrame,
        date_col: str = 'created_utc',
        title: str = "Actividad en el Tiempo"
    ):
        """
        Gráfico de líneas de menciones en el tiempo.
        
        Args:
            df: DataFrame con columna de fecha
            date_col: Nombre de la columna de fecha
            title: Título del gráfico
        """
        import plotly.express as px
        
        # Agrupar por día
        df_time = df.copy()
        df_time['date'] = pd.to_datetime(df_time[date_col]).dt.date
        daily_counts = df_time.groupby('date').size().reset_index(name='count')
        
        fig = px.line(
            daily_counts,
            x='date',
            y='count',
            title=f"📈 {title}",
            markers=True
        )
        
        fig.update_traces(
            line_color=self.colors['primary'],
            marker=dict(size=8)
        )
        
        fig.update_layout(
            xaxis_title="Fecha",
            yaxis_title="Número de Posts/Comentarios",
            template="plotly_white",
            height=400
        )
        
        return fig
    
    def create_character_network(
        self,
        co_mentions: Dict[Tuple[str, str], int],
        min_weight: int = 2
    ):
        """
        Crea un grafo de red de co-menciones de personajes.
        
        Args:
            co_mentions: Diccionario {(char1, char2): count}
            min_weight: Peso mínimo para incluir arista
        """
        try:
            import networkx as nx
            from pyvis.network import Network
            
            G = nx.Graph()
            
            # Añadir aristas
            for (char1, char2), weight in co_mentions.items():
                if weight >= min_weight:
                    G.add_edge(
                        char1.replace('_', ' ').title(),
                        char2.replace('_', ' ').title(),
                        weight=weight
                    )
            
            # Crear visualización con pyvis
            net = Network(height='600px', width='100%', bgcolor='#ffffff')
            net.from_nx(G)
            
            # Configurar física
            net.set_options("""
            var options = {
                "nodes": {
                    "font": {"size": 14},
                    "scaling": {"min": 10, "max": 30}
                },
                "edges": {
                    "color": {"inherit": true},
                    "smooth": false
                },
                "physics": {
                    "barnesHut": {
                        "gravitationalConstant": -8000,
                        "springConstant": 0.04
                    }
                }
            }
            """)
            
            return net
            
        except ImportError:
            logger.warning("networkx o pyvis no instalados")
            return None


# ====================================================
# FUNCIONES HELPER
# ====================================================

def process_dataframe(df: pd.DataFrame, nlp_processor: OnePieceNLP) -> pd.DataFrame:
    """
    Procesa un DataFrame añadiendo análisis NLP.
    
    Args:
        df: DataFrame con columna 'text'
        nlp_processor: Instancia de OnePieceNLP
        
    Returns:
        DataFrame procesado
    """
    logger.info("Procesando DataFrame con NLP...")
    
    tqdm.pandas(desc="Procesando textos")
    
    # Combinar título y texto
    df['full_text'] = df['title'].fillna('') + ' ' + df['text'].fillna('')
    
    # Limpiar texto
    df['clean_text'] = df['full_text'].apply(nlp_processor.clean_text)
    
    # Extraer personajes
    df['characters'] = df['full_text'].progress_apply(nlp_processor.extract_characters)
    
    # Extraer arcos
    df['arcs'] = df['full_text'].progress_apply(nlp_processor.extract_arcs)
    
    # Analizar sentimiento
    logger.info("Analizando sentimientos...")
    sentiments = df['clean_text'].progress_apply(nlp_processor.analyze_sentiment)
    df['sentiment'] = sentiments.apply(lambda x: x['label'])
    df['sentiment_score'] = sentiments.apply(lambda x: x['score'])
    
    return df


def explode_characters(df: pd.DataFrame) -> pd.DataFrame:
    """
    Expande el DataFrame para tener una fila por personaje mencionado.
    
    Args:
        df: DataFrame con columna 'characters' (lista)
        
    Returns:
        DataFrame expandido
    """
    # Filtrar filas sin personajes
    df_with_chars = df[df['characters'].apply(len) > 0].copy()
    
    # Explotar la columna de personajes
    df_exploded = df_with_chars.explode('characters').rename(columns={'characters': 'character'})
    
    return df_exploded


def calculate_co_mentions(df: pd.DataFrame) -> Dict[Tuple[str, str], int]:
    """
    Calcula co-menciones de personajes.
    
    Args:
        df: DataFrame con columna 'characters' (lista)
        
    Returns:
        Diccionario de co-menciones
    """
    from itertools import combinations
    
    co_mentions = Counter()
    
    for chars in df['characters']:
        if len(chars) >= 2:
            for pair in combinations(sorted(chars), 2):
                co_mentions[pair] += 1
                
    return dict(co_mentions)


def generate_summary_stats(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Genera estadísticas resumen del análisis.
    
    Args:
        df: DataFrame procesado
        
    Returns:
        Diccionario con estadísticas
    """
    stats = {
        'total_posts': len(df),
        'date_range': {
            'start': df['created_utc'].min().strftime('%Y-%m-%d'),
            'end': df['created_utc'].max().strftime('%Y-%m-%d')
        },
        'sentiment_distribution': df['sentiment'].value_counts().to_dict(),
        'avg_score': df['score'].mean(),
        'total_comments': df['num_comments'].sum(),
        'unique_authors': df['author'].nunique(),
        'posts_with_characters': len(df[df['characters'].apply(len) > 0]),
        'top_5_characters': dict(
            Counter([c for chars in df['characters'] for c in chars]).most_common(5)
        )
    }
    
    return stats


def save_results(
    df: pd.DataFrame,
    stats: Dict[str, Any],
    output_dir: str = 'output'
):
    """
    Guarda resultados del análisis.
    
    Args:
        df: DataFrame procesado
        stats: Estadísticas
        output_dir: Directorio de salida
    """
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Guardar CSV
    csv_path = output_path / 'processed_data.csv'
    df.to_csv(csv_path, index=False)
    logger.info(f"Datos guardados en {csv_path}")
    
    # Guardar estadísticas
    stats_path = output_path / 'analysis_stats.json'
    with open(stats_path, 'w', encoding='utf-8') as f:
        json.dump(stats, f, indent=2, ensure_ascii=False, default=str)
    logger.info(f"Estadísticas guardadas en {stats_path}")


# ====================================================
# CONSTANTES PARA EXPORTAR
# ====================================================

__all__ = [
    'ONE_PIECE_CHARACTERS',
    'ONE_PIECE_ARCS',
    'OnePieceScraper',
    'OnePieceNLP',
    'OnePieceVisualizer',
    'process_dataframe',
    'explode_characters',
    'calculate_co_mentions',
    'generate_summary_stats',
    'save_results',
    'logger'
]
