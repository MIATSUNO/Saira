import sqlite3
from datetime import datetime, timedelta, timezone
from .configuracoes import PASTA_DADOS, CAMINHO_BANCO


def conectar():
    PASTA_DADOS.mkdir(parents=True, exist_ok=True)
    conexao = sqlite3.connect(CAMINHO_BANCO)
    conexao.row_factory = sqlite3.Row
    return conexao


def inicializar_banco():
    with conectar() as conexao:
        conexao.execute(
            """
            CREATE TABLE IF NOT EXISTS eventos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                criado_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                categoria TEXT NOT NULL,
                gravidade TEXT NOT NULL,
                titulo TEXT NOT NULL,
                detalhe TEXT NOT NULL,
                evidencia TEXT NOT NULL DEFAULT ''
            )
            """
        )
        conexao.execute(
            """
            CREATE TABLE IF NOT EXISTS linhas_base (
                grupo TEXT NOT NULL,
                caminho TEXT NOT NULL,
                sha256 TEXT NOT NULL,
                atualizado_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (grupo, caminho)
            )
            """
        )
        conexao.commit()


def registrar_evento(categoria, gravidade, titulo, detalhe, evidencia=""):
    with conectar() as conexao:
        conexao.execute(
            "INSERT INTO eventos(categoria,gravidade,titulo,detalhe,evidencia) VALUES(?,?,?,?,?)",
            (categoria, gravidade, titulo, detalhe, evidencia),
        )
        conexao.commit()


def eventos_recentes(limite=100):
    with conectar() as conexao:
        linhas = conexao.execute(
            "SELECT * FROM eventos ORDER BY id DESC LIMIT ?", (limite,)
        ).fetchall()
        return [dict(linha) for linha in linhas]


def contagem_por_gravidade():
    with conectar() as conexao:
        linhas = conexao.execute(
            "SELECT gravidade, COUNT(*) AS total FROM eventos GROUP BY gravidade"
        ).fetchall()
        contagens = {"critica": 0, "alta": 0, "media": 0, "baixa": 0, "informativa": 0}
        for linha in linhas:
            if linha["gravidade"] in contagens:
                contagens[linha["gravidade"]] = linha["total"]
        return contagens


def serie_eventos_por_dia(dias=14):
    limite_inicial = (datetime.now(timezone.utc) - timedelta(days=dias - 1)).date()
    with conectar() as conexao:
        linhas = conexao.execute(
            "SELECT criado_em, gravidade FROM eventos WHERE date(criado_em) >= date(?)",
            (limite_inicial.isoformat(),),
        ).fetchall()
    serie = {}
    cursor = limite_inicial
    hoje = datetime.now(timezone.utc).date()
    while cursor <= hoje:
        serie[cursor.isoformat()] = 0
        cursor = cursor + timedelta(days=1)
    for linha in linhas:
        data_texto = str(linha["criado_em"])[:10]
        if data_texto in serie:
            serie[data_texto] += 1
    return [{"data": data, "total": total} for data, total in serie.items()]


def salvar_linha_base(grupo, caminho, sha256):
    with conectar() as conexao:
        conexao.execute(
            """
            INSERT INTO linhas_base(grupo,caminho,sha256) VALUES(?,?,?)
            ON CONFLICT(grupo,caminho) DO UPDATE SET
                sha256 = excluded.sha256,
                atualizado_em = CURRENT_TIMESTAMP
            """,
            (grupo, caminho, sha256),
        )
        conexao.commit()


def obter_linha_base(grupo, caminho):
    with conectar() as conexao:
        linha = conexao.execute(
            "SELECT sha256 FROM linhas_base WHERE grupo = ? AND caminho = ?",
            (grupo, caminho),
        ).fetchone()
        return linha["sha256"] if linha else None


def listar_linha_base_do_grupo(grupo):
    with conectar() as conexao:
        linhas = conexao.execute(
            "SELECT caminho, sha256 FROM linhas_base WHERE grupo = ?", (grupo,)
        ).fetchall()
        return {linha["caminho"]: linha["sha256"] for linha in linhas}


def remover_linha_base_do_grupo(grupo):
    with conectar() as conexao:
        conexao.execute("DELETE FROM linhas_base WHERE grupo = ?", (grupo,))
        conexao.commit()
