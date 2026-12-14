import struct

TIPO_POOL_CADEIAS = 0x0001
TIPO_INICIO_ELEMENTO = 0x0102
TIPO_FIM_ELEMENTO = 0x0103

MASCARA_SINALIZADOR_UTF8 = 0x00000100


class ManifestoInvalido(ValueError):
    pass


def _decodificar_tamanho_utf8(dados, posicao):
    primeiro = dados[posicao]
    if primeiro & 0x80:
        segundo = dados[posicao + 1]
        return ((primeiro & 0x7F) << 8) | segundo, posicao + 2
    return primeiro, posicao + 1


def _ler_pool_de_cadeias(dados, inicio):
    (
        quantidade_cadeias,
        _quantidade_estilos,
        sinalizadores,
        inicio_cadeias,
        _inicio_estilos,
    ) = struct.unpack_from("<IIIII", dados, inicio + 8)
    deslocamentos = struct.unpack_from(f"<{quantidade_cadeias}I", dados, inicio + 28)
    usa_utf8 = bool(sinalizadores & MASCARA_SINALIZADOR_UTF8)
    base_cadeias = inicio + inicio_cadeias

    cadeias = []
    for deslocamento in deslocamentos:
        posicao = base_cadeias + deslocamento
        if usa_utf8:
            _quantidade_caracteres, posicao = _decodificar_tamanho_utf8(dados, posicao)
            tamanho_bytes, posicao = _decodificar_tamanho_utf8(dados, posicao)
            texto = dados[posicao:posicao + tamanho_bytes].decode("utf-8", errors="replace")
        else:
            tamanho_utf16 = struct.unpack_from("<H", dados, posicao)[0]
            inicio_texto = posicao + 2
            bruto = dados[inicio_texto:inicio_texto + tamanho_utf16 * 2]
            texto = bruto.decode("utf-16-le", errors="replace")
        cadeias.append(texto)
    return cadeias


def _texto_seguro(cadeias, indice):
    if indice is None or indice < 0 or indice >= len(cadeias):
        return None
    return cadeias[indice]


def interpretar_manifesto(bruto):
    if len(bruto) < 8:
        raise ManifestoInvalido("Arquivo de manifesto vazio ou corrompido.")

    tipo_arquivo = struct.unpack_from("<H", bruto, 0)[0]
    if tipo_arquivo != 0x0003:
        raise ManifestoInvalido("O arquivo não é um manifesto binário reconhecível.")

    posicao = 8
    cadeias = []
    permissoes = set()
    atributos_aplicativo = {}
    nome_pacote = None
    dentro_aplicativo = False
    algum_elemento_lido = False

    while posicao + 8 <= len(bruto):
        tipo, _tamanho_cabecalho, tamanho_total = struct.unpack_from("<HHI", bruto, posicao)
        if tamanho_total < 8 or posicao + tamanho_total > len(bruto):
            break

        if tipo == TIPO_POOL_CADEIAS:
            try:
                cadeias = _ler_pool_de_cadeias(bruto, posicao)
            except (struct.error, IndexError, UnicodeDecodeError):
                cadeias = []

        elif tipo == TIPO_INICIO_ELEMENTO:
            algum_elemento_lido = True
            try:
                nome_indice = struct.unpack_from("<i", bruto, posicao + 20)[0]
                (
                    inicio_atributos,
                    _tamanho_atributo,
                    quantidade_atributos,
                    _id_indice,
                    _classe_indice,
                    _estilo_indice,
                ) = struct.unpack_from("<HHHHHH", bruto, posicao + 24)
                nome_marcador = _texto_seguro(cadeias, nome_indice) or ""

                if nome_marcador == "application":
                    dentro_aplicativo = True

                base_atributo = posicao + 16 + inicio_atributos
                for indice in range(quantidade_atributos):
                    deslocamento = base_atributo + indice * 20
                    if deslocamento + 20 > len(bruto):
                        break
                    _ns, nome_atributo_indice, valor_bruto_indice, _tamanho, _res0, tipo_dado, dado = (
                        struct.unpack_from("<iiiHBBI", bruto, deslocamento)
                    )
                    nome_atributo = _texto_seguro(cadeias, nome_atributo_indice) or ""

                    if nome_marcador == "uses-permission" and nome_atributo == "name":
                        valor = (
                            _texto_seguro(cadeias, valor_bruto_indice)
                            if valor_bruto_indice >= 0
                            else (_texto_seguro(cadeias, dado) if tipo_dado == 3 else None)
                        )
                        if valor:
                            permissoes.add(valor.rsplit(".", 1)[-1])

                    elif nome_marcador == "manifest" and nome_atributo == "package":
                        nome_pacote = (
                            _texto_seguro(cadeias, valor_bruto_indice)
                            if valor_bruto_indice >= 0
                            else None
                        )

                    elif dentro_aplicativo and nome_marcador == "application" and nome_atributo in (
                        "debuggable",
                        "allowBackup",
                        "usesCleartextTraffic",
                    ):
                        atributos_aplicativo[nome_atributo] = bool(dado)
            except (struct.error, IndexError):
                pass

        elif tipo == TIPO_FIM_ELEMENTO:
            try:
                nome_indice = struct.unpack_from("<i", bruto, posicao + 20)[0]
                if _texto_seguro(cadeias, nome_indice) == "application":
                    dentro_aplicativo = False
            except (struct.error, IndexError):
                pass

        posicao += tamanho_total

    return {
        "pacote": nome_pacote,
        "permissoes": sorted(permissoes),
        "atributos_aplicativo": atributos_aplicativo,
        "interpretado_com_sucesso": algum_elemento_lido and bool(cadeias),
    }
