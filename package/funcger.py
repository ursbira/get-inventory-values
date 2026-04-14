"""
Módulo de funções auxiliares para o sistema summarize-budget. Inclusive
configuração de logging.
Autor: Ubiratan Rocha da Silva
Data: 12/02/2026
"""

import logging
import sys
from pathlib import Path
from package import LOG_DIR, FILE_NAME_LOG


def setup_logging():
    """
    Configura o sistema de logs para o projeto.
    As mensagens serão exibidas no console e salvas em um arquivo .log.
    """
    log_file = LOG_DIR / FILE_NAME_LOG
    log_format = "%(asctime)s - %(levelname)s - %(message)s"
    date_format = "%Y-%m-%d %H:%M:%S"

    # Criando o logger básico
    logging.basicConfig(
        level=logging.INFO,
        format=log_format,
        datefmt=date_format,
        handlers=[
            logging.FileHandler(log_file, encoding="utf-8"),
            logging.StreamHandler(sys.stdout)
        ]
    )

    logger = logging.getLogger("get-inventory-values")
    # logger.info("Sistema de Logs inicializado com sucesso.")
    return logger


# Cria o logger para este módulo
logger = logging.getLogger(__name__)


def get_excel_files(directory: Path, pattern: str = "*.xlsx") -> list[Path]:
    """
    Localiza e retorna uma lista de arquivos Excel em um diretório.

    Args:
        directory (Path): O caminho da pasta para buscar.
        pattern (str): O padrão de busca (default: todos .xlsx).

    Returns:
        list[Path]: Lista de caminhos encontrados, ordenada alfabeticamente.
    """
    # Usamos list() para transformar o gerador em uma lista real
    # para podermos contar quantos arquivos existem antes de processar.
    files: list[Path] = sorted(list(directory.glob(pattern)))
    logger.info(f"Encontrados {len(files)} arquivos Excel.")
    return files
