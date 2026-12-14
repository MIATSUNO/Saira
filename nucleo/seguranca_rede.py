import ipaddress
import socket
from urllib.parse import urlparse

ENDERECO_METADADOS_NUVEM = "169.254.169.254"


def resolver_host(nome_host):
    try:
        resultados = socket.getaddrinfo(nome_host, None, type=socket.SOCK_STREAM)
        return sorted({item[4][0] for item in resultados})
    except socket.gaierror:
        return []


def endereco_e_interno(texto_endereco):
    endereco = ipaddress.ip_address(texto_endereco)
    return (
        endereco.is_private
        or endereco.is_loopback
        or endereco.is_link_local
        or endereco.is_reserved
        or endereco.is_multicast
        or endereco.is_unspecified
    )


class EnderecoNaoAutorizado(ValueError):
    pass


def validar_alvo_web(endereco, modo_laboratorio=False):
    analisado = urlparse(endereco)
    if analisado.scheme not in ("http", "https"):
        raise EnderecoNaoAutorizado("Utilize um endereço iniciado por http:// ou https://.")
    if not analisado.hostname:
        raise EnderecoNaoAutorizado("Endereço sem um nome de servidor válido.")
    if analisado.username or analisado.password:
        raise EnderecoNaoAutorizado("Endereços com credenciais embutidas não são aceitos.")

    nome_servidor = analisado.hostname.lower()
    enderecos = resolver_host(nome_servidor) if nome_servidor != "localhost" else ["127.0.0.1"]
    if not enderecos:
        raise EnderecoNaoAutorizado("Não foi possível resolver esse nome de servidor.")

    if ENDERECO_METADADOS_NUVEM in enderecos:
        raise EnderecoNaoAutorizado(
            "Esse endereço aponta para um serviço interno de metadados e foi bloqueado."
        )

    algum_interno = any(endereco_e_interno(endereco) for endereco in enderecos)
    todos_internos = all(endereco_e_interno(endereco) for endereco in enderecos)

    if modo_laboratorio:
        if not todos_internos:
            raise EnderecoNaoAutorizado(
                "No modo laboratório somente endereços locais ou de rede privada são aceitos."
            )
    else:
        if algum_interno:
            raise EnderecoNaoAutorizado(
                "Esse endereço resolve para uma rede privada ou local. "
                "Ative o modo laboratório caso essa análise seja intencional."
            )
    return analisado
