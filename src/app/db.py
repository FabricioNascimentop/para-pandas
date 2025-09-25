from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class DadosCidade(db.Model):
    __tablename__ = 'dados_cidade'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    Municipios = db.Column(db.String(255), nullable=False)
    Gentilico = db.Column(db.String(255))
    Percentual_populacao_meio_salario = db.Column(db.Float)
    Populacao_ultimo_censo = db.Column(db.Integer)
    Populacao_estimada = db.Column(db.Integer)
    Densidade_demografica = db.Column(db.Float)
    Pessoal_ocupado_formal = db.Column(db.Integer)
    Salario_medio_formal = db.Column(db.Float)
    IDEB_finais_fundamental = db.Column(db.Float)
    IDEB_iniciais_fundamental = db.Column(db.Float)
    Matriculas_fundamental = db.Column(db.Integer)
    Matriculas_medio = db.Column(db.Integer)
    Docentes_fundamental = db.Column(db.Integer)
    Taxa_escolarizacao_6a14 = db.Column(db.Float)
    IDHM = db.Column(db.Float)
    Docentes_medio = db.Column(db.Integer)
    Escolas_fundamental = db.Column(db.Integer)
    Escolas_medio = db.Column(db.Integer)
    PIB_per_capita = db.Column(db.Float)
    Receitas_brutas = db.Column(db.Float)
    Estabelecimentos_SUS = db.Column(db.Integer)
    Mortalidade_infantil = db.Column(db.Float)
    Internacoes_diarreia_SUS = db.Column(db.Integer)
    Despesas_brutas = db.Column(db.Float)
    Transferencias_correntes_pct = db.Column(db.Float)
    Area_urbanizada = db.Column(db.Float)
    Urbanizacao_vias = db.Column(db.Float)
    Arborizacao_vias = db.Column(db.Float)
    Esgotamento_sanitario = db.Column(db.Float)
    Populacao_risco = db.Column(db.Integer)
    Sistema_costeiro_marinho = db.Column(db.String(255))
    Bioma_predominante = db.Column(db.String(255))
    Area_unidade_territorial = db.Column(db.Float)
    Hierarquia_urbana = db.Column(db.String(255))
    Regiao_influencia = db.Column(db.String(255))
    Regiao_intermediaria = db.Column(db.String(255))
    Regiao_imediata = db.Column(db.String(255))
    Mesorregiao = db.Column(db.String(255))
    Microrregiao = db.Column(db.String(255))

    @classmethod
    def from_dict(cls, data: dict):
        mapping = {
            'Municípios': 'Municipios',
            'Gentílico': 'Gentilico',
            'Percentual da população com rendimento nominal mensal per capita de até 1/2 salário mínimo': 'Percentual_populacao_meio_salario',
            'População no último censo': 'Populacao_ultimo_censo',
            'População estimada': 'Populacao_estimada',
            'Densidade demográfica': 'Densidade_demografica',
            'Pessoal ocupado em postos de trabalho formais': 'Pessoal_ocupado_formal',
            'Salário médio mensal dos trabalhadores formais': 'Salario_medio_formal',
            'IDEB – Anos finais do ensino fundamental (Rede pública)': 'IDEB_finais_fundamental',
            'IDEB – Anos iniciais do ensino fundamental (Rede pública)': 'IDEB_iniciais_fundamental',
            'Matrículas no ensino fundamental': 'Matriculas_fundamental',
            'Matrículas no ensino médio': 'Matriculas_medio',
            'Docentes no ensino fundamental': 'Docentes_fundamental',
            'Taxa de escolarização de 6 a 14 anos de idade': 'Taxa_escolarizacao_6a14',
            'Índice de Desenvolvimento Humano Municipal (IDHM)': 'IDHM',
            'Docentes no ensino médio': 'Docentes_medio',
            'Número de estabelecimentos de ensino fundamental': 'Escolas_fundamental',
            'Número de estabelecimentos de ensino médio': 'Escolas_medio',
            'PIB per capita': 'PIB_per_capita',
            'Total de receitas brutas realizadas': 'Receitas_brutas',
            'Estabelecimentos de Saúde SUS': 'Estabelecimentos_SUS',
            'Mortalidade Infantil': 'Mortalidade_infantil',
            'Internações por diarreia pelo SUS': 'Internacoes_diarreia_SUS',
            'Total de despesas brutas empenhadas': 'Despesas_brutas',
            'Transferências correntes (Percentual em relação às receitas correntes brutas realizadas)': 'Transferencias_correntes_pct',
            'Área urbanizada': 'Area_urbanizada',
            'Urbanização de vias públicas': 'Urbanizacao_vias',
            'Arborização de vias públicas': 'Arborizacao_vias',
            'Esgotamento sanitário por rede geral, rede pluvial ou fossa ligada à rede': 'Esgotamento_sanitario',
            'População exposta ao risco': 'Populacao_risco',
            'Sistema Costeiro-Marinho': 'Sistema_costeiro_marinho',
            'Bioma predominante': 'Bioma_predominante',
            'Área da unidade territorial': 'Area_unidade_territorial',
            'Hierarquia urbana': 'Hierarquia_urbana',
            'Região de Influência': 'Regiao_influencia',
            'Região intermediária': 'Regiao_intermediaria',
            'Região imediata': 'Regiao_imediata',
            'Mesorregião': 'Mesorregiao',
            'Microrregião': 'Microrregiao'
        }

        kwargs = {}
        for k, v in data.items():
            if k in mapping:
                attr = mapping[k]
                try:
                    if isinstance(v, str):
                        v = v.replace(".", "").replace(",", ".")
                        if v.replace(".", "", 1).isdigit():
                            v = float(v) if "." in v else int(v)
                    kwargs[attr] = v
                except Exception:
                    kwargs[attr] = v
        return cls(**kwargs)
