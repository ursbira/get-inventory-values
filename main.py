# get-inventory-values
# Projeto que lê Balancetes de Verificação do Sistema de Automação
# Comercial NBS utilizado no Grupo Paraguassu e extrai dele os
# valores das Contas Contábeis referente a Estoques de:
# Peças e Acessórios, Veículos Novos e Veículos Seminovos.

import logging
from package import DATA_DIR
from package import setup_logging, get_excel_files

# Cria o logger para este módulo
logger = logging.getLogger(__name__)


def main() -> None:
    # Ativa o sistema de logging
    setup_logging()
    # Ler os arquivos Excel do diretório de dados
    excel_files = get_excel_files(DATA_DIR)
    for file in excel_files:
        print(file)


if __name__ == "__main__":
    main()
