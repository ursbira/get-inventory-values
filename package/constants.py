"""
Módulo de constantes e configurações para o sistema summarize-budget.
Inclui registros de empresas, departamentos, contas contábeis
e caminhos de arquivos.
Autor: Ubiratan Rocha da Silva
Data: 12/02/2026
"""
import sys
from pathlib import Path
from dataclasses import dataclass, field
from typing import Dict, List


def get_project_root() -> Path:
    """
    Determina a raiz do projeto, tratando a diferença entre
    execução via script (.py) ou executável (.exe).
    """
    # sys.frozen é um atributo que o PyInstaller adiciona ao executável
    if getattr(sys, "frozen", False):
        # Se for .exe, pega o diretório onde o arquivo .exe está salvo
        return Path(sys.executable).parent.resolve()

    # Se for script, usamos o caminho do arquivo constants.py
    # e subimos os níveis necessários (ex: de package/ para raiz)
    return Path(__file__).parent.parent.resolve()


# --- CAMINHOS DE PASTAS ---
BASE_DIR: Path = get_project_root()
LOG_DIR = BASE_DIR / "log"           # Pasta para arquivos de log
DATA_DIR = BASE_DIR / "data"         # Pasta para arquivos de entrada
OUTPUT_DIR = BASE_DIR / "output"     # Pasta para arquivos de saída
FILE_NAME_LOG = "configproject.log"  # Arquivo de log
FILE_NAME_CONFIG = "config.json"     # Arquivo de configuração JSON

# Garantir que as pastas existam assim que o módulo for importado
LOG_DIR.mkdir(exist_ok=True)
DATA_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

# Valores padrão para os fatores, que podem ser sobrescritos por empresa
factor_credit = 1
factor_debit = -1
factor_additional = 1


# Registro das empresas com seus respectivos fatores
@dataclass(frozen=True)
class InputConfig:
    """Configuração dos arquivos de entrada Excel por departamento."""
    company_name: str
    file_name: str
    sheet_name: str
    accounting_dept_name: str
    internal_dept_code: str


@dataclass(frozen=True)
class CompanyConfig:
    """Configuração mestre da empresa e seus respectivos inputs."""
    id: int
    factor_credit: int
    factor_debit: int
    factor_additional: int = 1
    # Lista para armazenar as configurações de arquivos/departamentos
    inputs: List[InputConfig] = field(default_factory=list)


COMPANIES_REGISTRY: Dict[str, CompanyConfig] = {
    "Tropical Fiat": CompanyConfig(
        id=65, factor_credit=1, factor_debit=-1,
        inputs=[]
    ),
    "Tropical Multimarcas": CompanyConfig(
        id=66, factor_credit=1, factor_debit=-1,
        inputs=[]
    ),
    "Amauto Kia": CompanyConfig(
        id=94, factor_credit=-1, factor_debit=1,
        inputs=[
            InputConfig('Amauto Kia', 'ORÇAMENTO VN AMAUTO KIA.xlsx', 'O_VN', 'Veiculos Novos"', 'VN'),
            InputConfig('Amauto Kia', 'ORÇAMENTO SN AMAUTO KIA.xlsx', 'O_SN', 'Veiculos Semi-Novos', 'SN2'),
            InputConfig('Amauto Kia', 'ORÇAMENTO PÇ AMAUTO KIA.xlsx', 'O_PC', 'peças', 'PC2'),
            InputConfig('Amauto Kia', 'ORÇAMENTO AT AMAUTO KIA.xlsx', 'O_SG', 'Mecânica', 'SG'),
        ]
    ),
    "Amauto Mitsubishi": CompanyConfig(
        id=72, factor_credit=1, factor_debit=-1,
        inputs=[
            InputConfig('Amauto Mitsubishi', 'ORÇAMENTO VN AMAUTO MIT.xlsx', 'O_VN AMAUTO MIT', 'veiculos novos', 'VN'),
            InputConfig('Amauto Mitsubishi', 'ORÇAMENTO SN AMAUTO MIT.xlsx', 'O_SN', 'Veiculos Semi-Novos', 'SN2'),
            InputConfig('Amauto Mitsubishi', 'ORÇAMENTO PÇ AMAUTO MIT.xlsx', 'O_PC', 'peças', 'PC2'),
            InputConfig('Amauto Mitsubishi', 'ORÇAMENTO AT AMAUTO MIT.xlsx', 'O_SG', 'Mecânica', 'SG'),
        ]
    ),
    "Dubai Nissan": CompanyConfig(
        id=73, factor_credit=1, factor_debit=-1,
        inputs=[
            InputConfig('Dubai Nissan', 'ORÇAMENTO VN DUBAI NISSAN.xlsx', 'O_VN', 'veiculos novos', 'VN'),
            InputConfig('Dubai Nissan', 'ORÇAMENTO SN DUBAI NISSAN.xlsx', 'O_SN', 'Veiculos Semi-Novos', 'SN2'),
            InputConfig('Dubai Nissan', 'ORÇAMENTO PÇ DUBAI.xlsx', 'O_PC', 'peças', 'PC2'),
            InputConfig('Dubai Nissan', 'ORÇAMENTO AT DUBAI.xlsx', 'O_SG', 'Mecânica', 'SG'),
        ]
    ),
    "Grand Cite Renault": CompanyConfig(
        id=74, factor_credit=1, factor_debit=-1,
        inputs=[
            InputConfig('Grand Cite Renault', 'ORÇAMENTO VN GRAND CITE RENAULT.xlsx', 'O_VN', 'veiculos novos', 'VN'),
            InputConfig('Grand Cite Renault', 'ORÇAMENTO SN GRAND CITE RENAULT.xlsx', 'O_SN', 'Veiculos Semi-Novos', 'SN2'),
            InputConfig('Grand Cite Renault', 'ORÇAMENTO PÇ GRAND CITE.xlsx', 'O_PC', 'peças', 'PC2'),
            InputConfig('Grand Cite Renault', 'ORÇAMENTO AT GRAND CITE.xlsx', 'O_SG', 'Mecânica', 'SG'),
        ]
    ),
    "Autobel": CompanyConfig(
        id=81, factor_credit=-1, factor_debit=1,
        inputs=[
            InputConfig('Autobel', 'ORÇAMENTO VN AUTOBEL MATRIZ.xlsx', 'O_VN', 'VEICULOS NOVOS', 'VN'),
            InputConfig('Autobel', 'ORÇAMENTO SN AUTOBEL 2026.xlsx', 'O_SN', 'VEICULOS USADOS', 'SN'),
            InputConfig('Autobel', 'ORÇAMENTO PEÇAS AUTOBEL.xlsx', 'O_PC', 'PECAS', 'PC'),
            InputConfig('Autobel', 'ORÇAMENTO SG AUTOBEL.xlsx', 'O_SG', 'MECANICA', 'SG'),
        ]
    ),

    "Contorno": CompanyConfig(
        id=96, factor_credit=1, factor_debit=-1,
        inputs=[
            InputConfig('Contorno', 'ORÇAMENTO VN GRUPO CONTORNO -JARDINS 2026.xlsx', 'O_VN', 'VEICULOS NOVOS', 'VN'),
            InputConfig('Contorno', 'ORÇAMENTO SN GRUPO CONTORNO  2026.xlsx', 'O_SN', 'VEICULOS USADOS', 'SN2'),
            InputConfig('Contorno', 'ORÇAMENTO PÇ GRUPO CONTORNO 2026.xlsx', 'O_PC', 'PECAS/ACESSORIOS', 'PC'),
            InputConfig('Contorno', 'ORÇAMENTO AT GRUPO CONTORNO 2026.xlsx', 'O_SG', 'OFICINA MECANICA', 'SG'),
        ]
    ),
    "Rio Mar": CompanyConfig(
        id=101, factor_credit=1, factor_debit=-1,
        inputs=[
            InputConfig('Rio Mar', 'ORÇAMENTO VN GRUPO CONTORNO -RIO MAR 2026..xlsx', 'O_VN', 'VEICULOS NOVOS', 'VN'),
        ]
    ),
    "Nettai": CompanyConfig(
        id=62, factor_credit=1, factor_debit=-1,
        inputs=[
            InputConfig('Nettai', 'ORÇAMENTO VN NETTAI 2026.xlsx', 'O_VN', 'VEICULOS NOVOS', 'VN'),
            InputConfig('Nettai', 'ORÇAMENTO SN NETTAI 2026.xlsx', 'O_SN', 'VEICULOS USADOS', 'SN2'),
            InputConfig('Nettai', 'ORÇAMENTO PÇ NETTAI 2026.xlsx', 'O_PC', 'PEÇAS E ACESSÓRIOS', 'PC3'),
            InputConfig('Nettai', 'ORÇAMENTO SG NETTAI 2026.xlsx', 'O_SG', 'ASSISTÊNCIA TÉCNICA', 'SG'),
        ]
    ),
    "BPCar": CompanyConfig(
        id=90, factor_credit=1, factor_debit=-1,
        inputs=[
            InputConfig('BPCar', 'ORÇAMENTO VN NISCAR KIA 2026.xlsx', 'O_VN', 'VEICULOS NOVOS', 'VN'),
            InputConfig('BPCar', 'Não_tem_ORÇAMENTO SN NISCAR 2026.xlsx', 'O_SN', 'VEICULOS USADOS', 'SN2'),
            InputConfig('BPCar', 'Não_tem_ORÇAMENTO VD NISCAR 2026.xlsx', 'O_VD', 'VENDA DIRETA', 'VD'),
            InputConfig('BPCar', 'ORÇAMENTO PÇ NISCAR KIA 2026.xlsx', 'O_PC', 'PEÇAS E ACESSÓRIOS', 'PC3'),
            InputConfig('BPCar', 'ORÇAMENTO SG NISCAR KIA 2026.xlsx', 'O_SG', 'ASSISTÊNCIA TÉCNICA', 'SG'),
        ]
    ),
    "Patos - Niscar": CompanyConfig(
        id=89, factor_credit=1, factor_debit=-1,
        inputs=[
            InputConfig('Patos - Niscar', 'ORÇAMENTO VN NISCAR NISSAN PT 2026.xlsx', 'O_VN', 'VEICULOS NOVOS', 'VN'),
            InputConfig('Patos - Niscar', 'Não_tem_ORÇAMENTO SN 2026.xlsx', 'O_SN', 'VEICULOS USADOS', 'SN2'),
            InputConfig('Patos - Niscar', 'ORÇAMENTO VD NISCAR NISSAN PT 2026.xlsx', 'O_VD', 'VENDA DIRETA', 'VD'),
            InputConfig('Patos - Niscar', 'ORÇAMENTO PÇ NISCAR NISSAN PT 2026.xlsx', 'O_PC', 'PEÇAS E ACESSÓRIOS', 'PC3'),
            InputConfig('Patos - Niscar', 'ORÇAMENTO SG NISCAR NISSAN PT 2026.xlsx', 'O_SG', 'ASSISTÊNCIA TÉCNICA', 'SG'),
        ]
    ),
    "Niscar": CompanyConfig(
        id=60, factor_credit=1, factor_debit=-1,
        inputs=[
            InputConfig('Niscar', 'ORÇAMENTO VN NISCAR NISSAN CG 2026.xlsx', 'O_VN', 'VEICULOS NOVOS', 'VN'),
            InputConfig('Niscar', 'ORÇAMENTO SN NISCAR NISSAN 2026.xlsx', 'O_SN', 'VEICULOS USADOS', 'SN2'),
            InputConfig('Niscar', 'ORÇAMENTO VD NISCAR NISSAN CG 2026.xlsx', 'O_VD', 'VENDA DIRETA', 'VD'),
            InputConfig('Niscar', 'ORÇAMENTO PÇ NISCAR NISSAN CG 2026.xlsx', 'O_PC', 'PEÇAS E ACESSÓRIOS', 'PC3'),
            InputConfig('Niscar', 'ORÇAMENTO SG NISCAR NISSAN CG 2026.xlsx', 'O_SG', 'ASSISTÊNCIA TÉCNICA', 'SG'),
        ]
    ),
    "Renovel": CompanyConfig(
        id=61, factor_credit=1, factor_debit=-1,
        inputs=[
            InputConfig('Renovel', 'ORÇAMENTO VN RENOVEL RENAULT 2026.xlsx', 'O_VN', 'VEICULOS NOVOS', 'VN'),
            InputConfig('Renovel', 'ORÇAMENTO SN GRUPO ROLLEMBERG 2026.xlsx', 'O_SN', 'VEICULOS USADOS', 'SN2'),
            InputConfig('Renovel', 'ORÇAMENTO PÇ RENOVEL RENAULT 2026.xlsx', 'O_PC', 'PEÇAS', 'PC'),
            InputConfig('Renovel', 'ORÇAMENTO SG RENOVEL RENAULT 2026.xlsx', 'O_SG', 'ASSISTÊNCIA TÉCNICA', 'SG'),
        ]
    ),
    "Autojin": CompanyConfig(
        id=102, factor_credit=1, factor_debit=-1,
        inputs=[
            InputConfig('Autojin', 'ORÇAMENTO VN AUTOGIN 2026.xlsx', 'O_VN', 'VEICULOS NOVOS', 'VN'),
            InputConfig('Autojin', 'ORÇAMENTO SN xxxxxxx xxxx.xlsx', 'O_SN', 'VEICULOS USADOS', 'SN2'),
            InputConfig('Autojin', 'ORÇAMENTO PÇ AUTOJIN GEELY 2026.xlsx', 'O_PC', 'PEÇAS', 'PC'),
            InputConfig('Autojin', 'ORÇAMENTO SG AUTOJIN GEELY 2026.xlsx', 'O_SG', 'ASSISTÊNCIA TÉCNICA', 'SG'),
        ]
    ),
    "Guima": CompanyConfig(
        id=71, factor_credit=1, factor_debit=-1,
        inputs=[
            InputConfig('Guima', 'ORÇAMENTO VN GUIMA CHERY 2026.xlsx', 'O_VN', 'VEICULOS NOVOS', 'VN'),
            InputConfig('Guima', 'ORÇAMENTO SN GUIMA CHERY  2026.xlsx', 'O_SN', 'VEICULOS USADOS', 'SN2'),
            InputConfig('Guima', 'ORÇAMENTO PÇ GUIMA CHERY 2026.xlsx', 'O_PC', 'PECAS', 'PC'),
            InputConfig('Guima', 'ORÇAMENTO SG GUIMA CHERY 2026.xlsx', 'O_SG', 'ASSISTENCIA TECNICA', 'SG'),
        ]
    ),
    "Bajaj Guima": CompanyConfig(
        id=101, factor_credit=1, factor_debit=-1,
        inputs=[
            InputConfig('Bajaj Guima', 'ORÇAMENTO VN GUIMA BAJAJ 2026.xlsx', 'O_VN', 'VEICULOS NOVOS', 'VN'),
            InputConfig('Bajaj Guima', 'ORÇAMENTO SN GUIMA BAJAJ_não_tem_2026.xlsx', 'O_SN', 'VEICULOS USADOS', 'SN2'),
            InputConfig('Bajaj Guima', 'ORÇAMENTO PÇ GUIMA BAJAJ 2026.xlsx', 'O_PC', 'PECAS', 'PC'),
            InputConfig('Bajaj Guima', 'ORÇAMENTO SG GUIMA BAJAJ 2026.xlsx', 'O_SG', 'ASSISTENCIA TECNICA', 'SG'),
        ]
    ),
    "Retirauto": CompanyConfig(
        id=82, factor_credit=1, factor_debit=-1,
        inputs=[
            InputConfig('Retirauto', 'ORÇAMENTO VN RETIRAUTO 2026.xlsx', 'O_VN', 'Veiculos Novos', 'VN'),
            InputConfig('Retirauto', 'ORÇAMENTO SN RETIRAUTO 2026.xlsx', 'O_SN', 'Veiculos Usados', 'SN2'),
            InputConfig('Retirauto', 'ORÇAMENTO VD RETIRAUTO 2026.xlsx', 'O_VD', 'Venda Direta', 'VD'),
            InputConfig('Retirauto', 'ORÇAMENTO PÇ RETIRAUTO 2026.xlsx', 'O_PC', 'Pecas', 'PC'),
            InputConfig('Retirauto', 'ORÇAMENTO SG RETIRAUTO 2026.xlsx', 'O_SG', 'Mecanica', 'SG'),
            InputConfig('Retirauto', 'ORÇAMENTO SC RETIRAUTO 2026.xlsx', 'O_SC', 'Funilaria', 'SC')
        ]
    ),
    "Paraguassu Feira": CompanyConfig(
        id=83, factor_credit=1, factor_debit=-1,
        inputs=[
            InputConfig('Paraguassu Feira', 'ORÇAMENTO VN PARAGUASSU FSA 2026.xlsx', 'O_VN', 'Veiculos Novos', 'VN'),
            InputConfig('Paraguassu Feira', 'ORÇAMENTO SN PARAGUASSU FSA 2026.xlsx', 'O_SN', 'Veiculos Usados', 'SN2'),
            InputConfig('Paraguassu Feira', 'ORÇAMENTO VD PARAGUASSU FSA 2026.xlsx', 'O_VD', 'Venda Direta', 'VD'),
            InputConfig('Paraguassu Feira', 'ORÇAMENTO DE PÇ PARAGUASSU FSA 2026.xlsx', 'O_PC', 'Pecas', 'PC'),
            InputConfig('Paraguassu Feira', 'ORÇAMENTO SG PARAGUASSU FSA 2026.xlsx', 'O_SG', 'Mecanica', 'SG'),
            InputConfig('Paraguassu Feira', 'ORÇAMENTO SC RETIRAUTO 2026_Não_tem.xlsx', 'O_SC', 'Funilaria', 'SC')
        ]
    ),
    "Feira_SR": CompanyConfig(
        id=84, factor_credit=1, factor_debit=-1,
        inputs=[
            InputConfig('Feira_SR', 'ORÇAMENTO VN PARAGUASSU FSA SR 2026.xlsx', 'O_VN', 'Veiculos Novos', 'VN'),
            InputConfig('Feira_SR', 'ORÇAMENTO SN PARAGUASSU SR 2026.xlsx', 'O_SN', 'Veiculos Usados', 'SN2'),
            InputConfig('Feira_SR', 'ORÇAMENTO VD PARAGUASSU FSA SR 2026.xlsx', 'O_VD', 'Venda Direta', 'VD'),
            InputConfig('Feira_SR', 'ORÇAMENTO PÇ PARAGUASSU SR 2026.xlsx', 'O_PC', 'Pecas', 'PC'),
            InputConfig('Feira_SR', 'ORÇAMENTO SG PARAGUASSU FSA SR 2026.xlsx', 'O_SG', 'Mecanica', 'SG'),
            InputConfig('Feira_SR', 'ORÇAMENTO SC PARAGUASSU FSA SR 2026_Não_tem.xlsx', 'O_SC', 'Funilaria', 'SC')
        ]
    ),
    "Feira_Serrinha": CompanyConfig(
        id=85, factor_credit=1, factor_debit=-1,
        inputs=[
            InputConfig('Feira_Serrinha', 'ORÇAMENTO VN PARAGUASSU SERR 2026.xlsx', 'O_VN', 'Veiculos Novos', 'VN'),
            InputConfig('Feira_Serrinha', 'ORÇAMENTO SN PARAGUASSU SERR 2026.xlsx', 'O_SN', 'Veiculos Usados', 'SN2'),
            InputConfig('Feira_Serrinha', 'ORÇAMENTO VD PARAGUASSU SERR 2026.xlsx', 'O_VD', 'Venda Direta', 'VD'),
            InputConfig('Feira_Serrinha', 'ORÇAMENTO PÇ PARAGUASSU SERR 2026.xlsx', 'O_PC', 'Pecas', 'PC'),
            InputConfig('Feira_Serrinha', 'ORÇAMENTO SG PARAGUASSU SERR 2026.xlsx', 'O_SG', 'Mecanica', 'SG'),
            InputConfig('Feira_Serrinha', 'ORÇAMENTO SC PARAGUASSU SERR 2026_Não_tem.xlsx', 'O_SC', 'Funilaria', 'SC')
        ]
    ),
    "Avanta": CompanyConfig(
        id=100, factor_credit=1, factor_debit=-1,
        inputs=[
            InputConfig('Avanta', 'ORÇAMENTO VN AVANTA KIA 2026.xlsx', 'O_VN', 'Veiculos Novos', 'VN'),
            InputConfig('Avanta', 'ORÇAMENTO SN AVANTA KIA 2026.xlsx', 'O_SN', 'Veiculos Usados', 'SN2'),
            InputConfig('Avanta', 'ORÇAMENTO SN AVANTA KIA 2026_Não_tem.xlsx', 'O_VD', 'Venda Direta', 'VD'),
            InputConfig('Avanta', 'ORÇAMENTO PÇ  AVANTA KIA 2026.xlsx', 'O_PC', 'Pecas', 'PC'),
            InputConfig('Avanta', 'ORÇAMENTO SG AVANTA KIA 2026.xlsx', 'O_SG', 'Mecanica', 'SG'),
            InputConfig('Avanta', 'ORÇAMENTO SC AVANTA KIA 2026_Não_tem.xlsx', 'O_SC', 'Funilaria', 'SC')
        ]
    )
}


@dataclass
class AccountEntry:
    """Estrutura para mapear as contas contábeis do orçamento."""
    account_code: str
    description: str
    factor: Union[str, int] = 1


# Refatoração do departments_config para usar AccountEntry
# Agora cada entrada é um objeto AccountEntry com o multiplicador de sinal
DEPARTMENTS_CONFIG: Dict[str, Dict[int, AccountEntry]] = {
    "VN": {
        38: AccountEntry("3.1.1.999.000001", "Venda de Veículos Novos", factor_credit),
        69: AccountEntry("3.3.1.999.000001", "Custo de Veículos Novos", factor_debit),
        76: AccountEntry("3.2.1.999.000001", "Impostos Outros - Veículos Novos", factor_debit),
        40: AccountEntry("3.7.1.999.000016", "Bônus - Veículos Novos", factor_credit),
        44: AccountEntry("3.1.1.999.000026", "Comissão Emplacamento", factor_credit),
        49: AccountEntry("3.1.1.999.000025", "Comissão Financiamento", factor_credit),
        53: AccountEntry("3.1.1.999.000023", "Comissão Seguro", factor_credit),
        82: AccountEntry("3.4.2.999.000001", "Outras Despesas com Pessoal", factor_debit),
        88: AccountEntry("3.4.1.999.000001", "Outras Despesas com Vendas", factor_debit),
        94: AccountEntry("3.4.3.999.000002", "Outras Despesa com Ocupação", factor_debit),
        100: AccountEntry("3.4.3.999.000001", "Outras Despesa com Funcionamento", factor_debit),
        37: AccountEntry("9.9.9.99.01.001", "Volume de Vendas VN", factor_additional)
    },
    "VD": {
        38: AccountEntry("3.1.1.999.000018", "Comissão Venda Direta", factor_credit),
        69: AccountEntry("3.3.1.999.000005", "Custo de Venda Direta", factor_debit),
        76: AccountEntry("3.2.1.999.000003", "Impostos Outros - Venda Direta", factor_debit),
        40: AccountEntry("3.7.1.999.000019", "Bônus - Venda Direta", factor_credit),
        44: AccountEntry("3.1.1.999.000026", "Comissão Emplacamento", factor_credit),
        49: AccountEntry("3.1.1.999.000025", "Comissão Financiamento", factor_credit),
        53: AccountEntry("3.1.1.999.000023", "Comissão Seguro", factor_credit),
        82: AccountEntry("3.4.2.999.000001", "Outras Despesas com Pessoal", factor_debit),
        88: AccountEntry("3.4.1.999.000001", "Outras Despesas com Vendas", factor_debit),
        94: AccountEntry("3.4.3.999.000002", "Outras Despesa com Ocupação", factor_debit),
        100: AccountEntry("3.4.3.999.000001", "Outras Despesa com Funcionamento", factor_debit),
        37: AccountEntry("9.9.9.99.01.003", "Volume de Vendas Venda Direta", factor_additional)
    },
    "SN": {
        38: AccountEntry("3.1.1.999.000002", "Venda de Veículos Seminovos", factor_credit),
        69: AccountEntry("3.3.1.999.000003", "Custo de Veículos Seminovos", factor_debit),
        76: AccountEntry("3.2.1.999.000002", "Impostos Outros - Veículos Seminovos", factor_debit),
        40: AccountEntry("3.7.1.999.000017", "Bônus - Veículos Seminovos", factor_credit),
        44: AccountEntry("3.1.1.999.000026", "Comissão Emplacamento", factor_credit),
        49: AccountEntry("3.1.1.999.000025", "Comissão Financiamento", factor_credit),
        53: AccountEntry("3.1.1.999.000023", "Comissão Seguro", factor_credit),
        82: AccountEntry("3.4.2.999.000001", "Outras Despesas com Pessoal", factor_debit),
        88: AccountEntry("3.4.1.999.000001", "Outras Despesas com Vendas", factor_debit),
        94: AccountEntry("3.4.3.999.000002", "Outras Despesa com Ocupação", factor_debit),
        100: AccountEntry("3.4.3.999.000001", "Outras Despesa com Funcionamento", factor_debit),
        37: AccountEntry("9.9.9.99.01.002", "Volume de Vendas Seminovos", factor_additional)
    },
    "SN2": {
        42: AccountEntry("3.1.1.999.000002", "Venda de Veículos Seminovos", factor_credit),
        73: AccountEntry("3.3.1.999.000003", "Custo de Veículos Seminovos", factor_debit),
        80: AccountEntry("3.2.1.999.000002", "Impostos Outros - Veículos Seminovos", factor_debit),
        44: AccountEntry("3.7.1.999.000017", "Bônus - Veículos Seminovos", factor_credit),
        48: AccountEntry("3.1.1.999.000026", "Comissão Emplacamento", factor_credit),
        53: AccountEntry("3.1.1.999.000025", "Comissão Financiamento", factor_credit),
        57: AccountEntry("3.1.1.999.000023", "Comissão Seguro", factor_credit),
        86: AccountEntry("3.4.2.999.000001", "Outras Despesas com Pessoal", factor_debit),
        92: AccountEntry("3.4.1.999.000001", "Outras Despesas com Vendas", factor_debit),
        98: AccountEntry("3.4.3.999.000002", "Outras Despesa com Ocupação", factor_debit),
        104: AccountEntry("3.4.3.999.000001", "Outras Despesa com Funcionamento", factor_debit),
        41: AccountEntry("9.9.9.99.01.002", "Volume de Vendas Seminovos", factor_additional)
    },
    "PC": {
        97: AccountEntry("3.1.1.999.000010", "Venda de Peças", factor_credit),
        109: AccountEntry("3.3.2.999.000001", "Custo de Peças", factor_debit),
        100: AccountEntry("3.5.1.999.000010", "Outras Receitas - Peças", factor_credit),
        116: AccountEntry("3.2.3.999.000001", "Impostos Outros - Peças", factor_debit),
        122: AccountEntry("3.4.2.999.000001", "Outras Despesas com Pessoal", factor_debit),
        128: AccountEntry("3.4.1.999.000001", "Outras Despesas com Vendas", factor_debit),
        134: AccountEntry("3.4.3.999.000002", "Outras Despesa com Ocupação", factor_debit),
        140: AccountEntry("3.4.3.999.000001", "Outras Despesa com Funcionamento", factor_debit)
    },
    "PC2": {
        88: AccountEntry("3.1.1.999.000010", "Venda de Peças", factor_credit),
        100: AccountEntry("3.3.2.999.000001", "Custo de Peças", factor_debit),
        107: AccountEntry("3.2.3.999.000001", "Impostos Outros - Peças", factor_debit),
        113: AccountEntry("3.4.2.999.000001", "Outras Despesas com Pessoal", factor_debit),
        119: AccountEntry("3.4.1.999.000001", "Outras Despesas com Vendas", factor_debit),
        125: AccountEntry("3.4.3.999.000002", "Outras Despesa com Ocupação", factor_debit),
        131: AccountEntry("3.4.3.999.000001", "Outras Despesa com Funcionamento", factor_debit)
    },
    "PC3": {
        78: AccountEntry("3.1.1.999.000010", "Venda de Peças", factor_credit),
        90: AccountEntry("3.3.2.999.000001", "Custo de Peças", factor_debit),
        97: AccountEntry("3.2.3.999.000001", "Impostos Outros - Peças", factor_debit),
        103: AccountEntry("3.4.2.999.000001", "Outras Despesas com Pessoal", factor_debit),
        109: AccountEntry("3.4.1.999.000001", "Outras Despesas com Vendas", factor_debit),
        115: AccountEntry("3.4.3.999.000002", "Outras Despesa com Ocupação", factor_debit),
        121: AccountEntry("3.4.3.999.000001", "Outras Despesa com Funcionamento", factor_debit)
    },
    "SG": {
        43: AccountEntry("3.1.1.999.000011", "Venda de M.O. Mecânica", factor_credit),
        55: AccountEntry("3.3.2.999.000002", "Custo Mão de Obra Mecânica", factor_debit),
        62: AccountEntry("3.2.3.999.000002", "Impostos Outros - Mecânica", factor_debit),
        68: AccountEntry("3.4.2.999.000001", "Outras Despesas com Pessoal", factor_debit),
        74: AccountEntry("3.4.1.999.000001", "Outras Despesas com Vendas", factor_debit),
        80: AccountEntry("3.4.3.999.000002", "Outras Despesa com Ocupação", factor_debit),
        86: AccountEntry("3.4.3.999.000001", "Outras Despesa com Funcionamento", factor_debit),
        42: AccountEntry("9.9.9.99.01.010", "Passagem Oficina Mecânica", factor_additional)
    },
    "SC": {
        43: AccountEntry("3.1.1.999.000012", "Venda de M.O. Funil/Pintura", factor_credit),
        55: AccountEntry("3.3.2.999.000003", "Custo Mão de Obra  Funilaria e Pintura", factor_debit),
        62: AccountEntry("3.2.3.999.000003", "Impostos Outros - Funilaria e Pintura", factor_debit),
        68: AccountEntry("3.4.2.999.000001", "Outras Despesas com Pessoal", factor_debit),
        74: AccountEntry("3.4.1.999.000001", "Outras Despesas com Vendas", factor_debit),
        80: AccountEntry("3.4.3.999.000002", "Outras Despesa com Ocupação", factor_debit),
        86: AccountEntry("3.4.3.999.000001", "Outras Despesa com Funcionamento", factor_debit),
        42: AccountEntry("9.9.9.99.01.011", "Passagem Oficina Funilaria", factor_additional)
    }
}

# Configuração fixa das colunas do arquivo Excel de saída
OUTPUT_COLUMNS = [
    'emp', 'mes', 'ano', 'origem', 'historico',
    'centro_custo_bal', 'conta', 'des_conta', 'movimento', 'view'
]
