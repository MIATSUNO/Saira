from .configuracoes import PORTAS_SENSIVEIS

try:
    import psutil
    PSUTIL_DISPONIVEL = True
except ImportError:
    PSUTIL_DISPONIVEL = False


def inspecionar_portas_locais():
    if not PSUTIL_DISPONIVEL:
        return {
            "disponivel": False,
            "mensagem": "Biblioteca de introspecção de processos não está disponível neste ambiente.",
            "portas": [],
        }

    portas_encontradas = {}
    try:
        conexoes = psutil.net_connections(kind="inet")
    except (psutil.AccessDenied, PermissionError, OSError):
        return {
            "disponivel": False,
            "mensagem": "Permissão insuficiente para inspecionar as conexões de rede deste dispositivo.",
            "portas": [],
        }

    for conexao in conexoes:
        if conexao.status != psutil.CONN_LISTEN or not conexao.laddr:
            continue
        porta = conexao.laddr.port
        if porta in portas_encontradas:
            continue
        nome_processo = None
        if conexao.pid:
            try:
                nome_processo = psutil.Process(conexao.pid).name()
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                nome_processo = None
        portas_encontradas[porta] = {
            "porta": porta,
            "endereco": conexao.laddr.ip,
            "processo": nome_processo,
            "observacao": PORTAS_SENSIVEIS.get(porta),
            "sensivel": porta in PORTAS_SENSIVEIS,
        }

    lista_ordenada = sorted(portas_encontradas.values(), key=lambda item: item["porta"])
    return {"disponivel": True, "mensagem": None, "portas": lista_ordenada}
