#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
====================================================
🏴‍☠️ El Poder de los Personajes
Análisis de Redes Sociales de One Piece
====================================================

Script principal para ejecutar el análisis completo de
menciones de personajes, sentimientos y tendencias en
la comunidad de One Piece.

Autor: César Adrián Delgado Díaz
Portfolio: https://tu-portfolio.com
LinkedIn: https://linkedin.com/in/tu-perfil
GitHub: https://github.com/tu-usuario
Licencia: MIT
====================================================
"""

import argparse
import sys
from pathlib import Path
from datetime import datetime
from collections import Counter

# Importar utilidades
from utils import (
    OnePieceScraper,
    OnePieceNLP,
    OnePieceVisualizer,
    process_dataframe,
    explode_characters,
    calculate_co_mentions,
    generate_summary_stats,
    save_results,
    logger,
    ONE_PIECE_CHARACTERS,
    ONE_PIECE_ARCS
)


def print_banner():
    """Imprime el banner del proyecto."""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║   🏴‍☠️  EL PODER DE LOS PERSONAJES                            ║
    ║   Análisis de Redes Sociales de One Piece                    ║
    ║                                                              ║
    ║   "¡El Rey de los Piratas seré yo!" - Monkey D. Luffy       ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)


def parse_arguments():
    """
    Parsea argumentos de línea de comandos.
    
    Returns:
        Namespace con argumentos
    """
    parser = argparse.ArgumentParser(
        description='🏴‍☠️ El Poder de los Personajes - Análisis de One Piece',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  python character_power.py --source demo --limit 100
  python character_power.py --source reddit --limit 500
  python character_power.py --source demo --output results/
        """
    )
    
    parser.add_argument(
        '--source',
        type=str,
        choices=['reddit', 'twitter', 'demo'],
        default='demo',
        help='Fuente de datos (default: demo)'
    )
    
    parser.add_argument(
        '--limit',
        type=int,
        default=500,
        help='Número máximo de posts a recolectar (default: 500)'
    )
    
    parser.add_argument(
        '--output',
        type=str,
        default='output',
        help='Directorio de salida (default: output/)'
    )
    
    parser.add_argument(
        '--no-viz',
        action='store_true',
        help='Deshabilitar generación de visualizaciones'
    )
    
    parser.add_argument(
        '--lang',
        type=str,
        choices=['en', 'es'],
        default='en',
        help='Idioma principal para NLP (default: en)'
    )
    
    parser.add_argument(
        '--subreddit',
        type=str,
        default='OnePiece',
        help='Subreddit a scrapear (default: OnePiece)'
    )
    
    return parser.parse_args()


def collect_data(args):
    """
    Recolecta datos según la fuente especificada.
    
    Args:
        args: Argumentos parseados
        
    Returns:
        DataFrame con datos recolectados
    """
    logger.info(f"Iniciando recolección de datos desde: {args.source}")
    
    scraper = OnePieceScraper()
    
    if args.source == 'reddit':
        df = scraper.scrape_reddit(
            subreddit=args.subreddit,
            limit=args.limit
        )
    elif args.source == 'twitter':
        logger.warning("Twitter scraping no disponible. Usando datos de demo.")
        df = scraper.generate_demo_data(args.limit)
    else:  # demo
        df = scraper.generate_demo_data(args.limit)
    
    logger.info(f"Datos recolectados: {len(df)} registros")
    return df


def analyze_data(df, nlp_processor):
    """
    Procesa y analiza los datos.
    
    Args:
        df: DataFrame con datos crudos
        nlp_processor: Instancia de OnePieceNLP
        
    Returns:
        DataFrame procesado y estadísticas
    """
    logger.info("Iniciando análisis NLP...")
    
    # Procesar DataFrame
    df_processed = process_dataframe(df, nlp_processor)
    
    # Calcular estadísticas
    stats = generate_summary_stats(df_processed)
    
    # Conteo de personajes
    all_characters = [c for chars in df_processed['characters'] for c in chars]
    character_counts = Counter(all_characters)
    stats['character_counts'] = dict(character_counts)
    
    # Conteo de arcos
    all_arcs = [a for arcs in df_processed['arcs'] for a in arcs]
    arc_counts = Counter(all_arcs)
    stats['arc_counts'] = dict(arc_counts)
    
    # Co-menciones
    co_mentions = calculate_co_mentions(df_processed)
    stats['top_co_mentions'] = dict(
        sorted(co_mentions.items(), key=lambda x: x[1], reverse=True)[:10]
    )
    
    return df_processed, stats


def generate_visualizations(df, stats, visualizer, output_dir):
    """
    Genera todas las visualizaciones.
    
    Args:
        df: DataFrame procesado
        stats: Estadísticas
        visualizer: Instancia de OnePieceVisualizer
        output_dir: Directorio de salida
    """
    logger.info("Generando visualizaciones...")
    
    output_path = Path(output_dir) / 'figures'
    output_path.mkdir(parents=True, exist_ok=True)
    
    # 1. Personajes más mencionados
    if stats.get('character_counts'):
        fig = visualizer.plot_character_mentions(stats['character_counts'])
        fig.write_html(str(output_path / 'character_mentions.html'))
        logger.info("✓ Gráfico de personajes generado")
    
    # 2. Distribución de sentimientos
    fig = visualizer.plot_sentiment_distribution(df)
    fig.write_html(str(output_path / 'sentiment_distribution.html'))
    logger.info("✓ Gráfico de sentimientos generado")
    
    # 3. Sentimiento por personaje
    df_exploded = explode_characters(df)
    if len(df_exploded) > 0:
        fig = visualizer.plot_sentiment_by_character(df_exploded)
        fig.write_html(str(output_path / 'sentiment_by_character.html'))
        logger.info("✓ Gráfico de sentimiento por personaje generado")
    
    # 4. Arcos populares
    if stats.get('arc_counts'):
        fig = visualizer.plot_arc_popularity(stats['arc_counts'])
        fig.write_html(str(output_path / 'arc_popularity.html'))
        logger.info("✓ Gráfico de arcos generado")
    
    # 5. Actividad en el tiempo
    fig = visualizer.plot_mentions_over_time(df)
    fig.write_html(str(output_path / 'activity_timeline.html'))
    logger.info("✓ Timeline de actividad generado")
    
    # 6. Word Cloud
    all_text = ' '.join(df['clean_text'].dropna())
    if all_text.strip():
        fig = visualizer.create_wordcloud(all_text, "Términos Más Frecuentes")
        fig.savefig(str(output_path / 'wordcloud.png'), dpi=150, bbox_inches='tight')
        logger.info("✓ Word Cloud generado")
    
    # 7. Red de co-menciones
    co_mentions = calculate_co_mentions(df)
    if co_mentions:
        network = visualizer.create_character_network(co_mentions, min_weight=2)
        if network:
            network.save_graph(str(output_path / 'character_network.html'))
            logger.info("✓ Red de personajes generada")


def print_summary(stats):
    """
    Imprime resumen del análisis.
    
    Args:
        stats: Diccionario con estadísticas
    """
    print("\n" + "="*60)
    print("📊 RESUMEN DEL ANÁLISIS")
    print("="*60)
    
    print(f"\n📝 Total de posts analizados: {stats['total_posts']:,}")
    print(f"📅 Período: {stats['date_range']['start']} a {stats['date_range']['end']}")
    print(f"👥 Autores únicos: {stats['unique_authors']:,}")
    print(f"⭐ Score promedio: {stats['avg_score']:.1f}")
    print(f"💬 Comentarios totales: {stats['total_comments']:,}")
    
    print("\n💭 Distribución de Sentimientos:")
    for sentiment, count in stats['sentiment_distribution'].items():
        pct = count / stats['total_posts'] * 100
        bar = "█" * int(pct / 5)
        print(f"   {sentiment:10} {bar:20} {pct:.1f}%")
    
    print("\n🎭 Top 5 Personajes Más Mencionados:")
    for i, (char, count) in enumerate(stats.get('top_5_characters', {}).items(), 1):
        char_name = char.replace('_', ' ').title()
        print(f"   {i}. {char_name}: {count:,} menciones")
    
    if stats.get('arc_counts'):
        print("\n📚 Top 5 Arcos Más Discutidos:")
        top_arcs = sorted(stats['arc_counts'].items(), key=lambda x: x[1], reverse=True)[:5]
        for i, (arc, count) in enumerate(top_arcs, 1):
            arc_name = arc.replace('_', ' ').title()
            print(f"   {i}. {arc_name}: {count:,} menciones")
    
    print("\n" + "="*60)


def main():
    """Función principal del script."""
    print_banner()
    
    # Parsear argumentos
    args = parse_arguments()
    
    logger.info("="*50)
    logger.info("Iniciando análisis de One Piece")
    logger.info("="*50)
    logger.info(f"Configuración:")
    logger.info(f"  - Fuente: {args.source}")
    logger.info(f"  - Límite: {args.limit}")
    logger.info(f"  - Output: {args.output}")
    logger.info(f"  - Idioma: {args.lang}")
    
    try:
        # 1. Recolectar datos
        df = collect_data(args)
        
        if df.empty:
            logger.error("No se obtuvieron datos. Abortando.")
            sys.exit(1)
        
        # 2. Inicializar procesador NLP
        logger.info("Cargando modelos de NLP...")
        nlp_processor = OnePieceNLP(lang=args.lang)
        
        # 3. Analizar datos
        df_processed, stats = analyze_data(df, nlp_processor)
        
        # 4. Generar visualizaciones
        if not args.no_viz:
            visualizer = OnePieceVisualizer(output_dir=f"{args.output}/figures")
            generate_visualizations(df_processed, stats, visualizer, args.output)
        
        # 5. Guardar resultados
        save_results(df_processed, stats, args.output)
        
        # 6. Mostrar resumen
        print_summary(stats)
        
        logger.info(f"\n✅ Análisis completado exitosamente!")
        logger.info(f"📁 Resultados guardados en: {args.output}/")
        
    except KeyboardInterrupt:
        logger.warning("\n⚠️ Análisis interrumpido por el usuario")
        sys.exit(0)
    except Exception as e:
        logger.error(f"\n❌ Error durante el análisis: {e}")
        raise


if __name__ == '__main__':
    main()
