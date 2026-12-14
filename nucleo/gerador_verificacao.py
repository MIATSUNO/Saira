import io
import struct
import zipfile

TIPO_ARQUIVO_XML = 0x0003
TIPO_POOL_CADEIAS = 0x0001
TIPO_INICIO_ELEMENTO = 0x0102
TIPO_FIM_ELEMENTO = 0x0103
MASCARA_SINALIZADOR_UTF8 = 0x00000100
TIPO_DADO_CADEIA = 3


def _codificar_tamanho_utf8(numero):
    if numero < 0x80:
        return bytes([numero])
    return bytes([0x80 | (numero >> 8), numero & 0xFF])


def _construir_pool_de_cadeias(textos):
    corpo_textos = bytearray()
    deslocamentos = []
    for texto in textos:
        deslocamentos.append(len(corpo_textos))
        bruto_utf8 = texto.encode("utf-8")
        corpo_textos += _codificar_tamanho_utf8(len(texto))
        corpo_textos += _codificar_tamanho_utf8(len(bruto_utf8))
        corpo_textos += bruto_utf8
        corpo_textos += b"\x00"

    cabecalho_fixo = 28
    tabela_deslocamentos = struct.pack(f"<{len(textos)}I", *deslocamentos)
    inicio_textos = cabecalho_fixo + len(tabela_deslocamentos)

    corpo = tabela_deslocamentos + bytes(corpo_textos)
    enchimento = (-len(corpo)) % 4
    corpo += b"\x00" * enchimento

    tamanho_total = 8 + 20 + len(corpo)
    cabecalho = struct.pack("<HHI", TIPO_POOL_CADEIAS, cabecalho_fixo, tamanho_total)
    cabecalho += struct.pack(
        "<IIIII",
        len(textos),
        0,
        MASCARA_SINALIZADOR_UTF8,
        inicio_textos,
        0,
    )
    return cabecalho + corpo


def _construir_elemento_inicio(indice_nome, atributos, numero_linha=1):
    quantidade = len(atributos)
    corpo_atributos = bytearray()
    for indice_nome_atributo, indice_valor in atributos:
        corpo_atributos += struct.pack(
            "<iiiHBBI",
            -1,
            indice_nome_atributo,
            indice_valor,
            8,
            0,
            TIPO_DADO_CADEIA,
            indice_valor,
        )
    tamanho_total = 16 + 20 + len(corpo_atributos)
    cabecalho = struct.pack("<HHI", TIPO_INICIO_ELEMENTO, 16, tamanho_total)
    cabecalho += struct.pack("<II", numero_linha, 0xFFFFFFFF)
    cabecalho += struct.pack("<ii", -1, indice_nome)
    cabecalho += struct.pack("<HHHHHH", 20, 20, quantidade, 0xFFFF, 0xFFFF, 0xFFFF)
    return cabecalho + bytes(corpo_atributos)


def _construir_elemento_fim(indice_nome, numero_linha=1):
    tamanho_total = 24
    cabecalho = struct.pack("<HHI", TIPO_FIM_ELEMENTO, 16, tamanho_total)
    cabecalho += struct.pack("<II", numero_linha, 0xFFFFFFFF)
    cabecalho += struct.pack("<ii", -1, indice_nome)
    return cabecalho


def gerar_manifesto_de_verificacao(nome_pacote, permissoes):
    textos = ["manifest", "package", nome_pacote, "uses-permission", "name"]
    indice_manifest, indice_package, indice_nome_pacote, indice_uses_permission, indice_name = range(5)
    indices_permissoes = []
    for permissao in permissoes:
        textos.append(permissao)
        indices_permissoes.append(len(textos) - 1)

    pool = _construir_pool_de_cadeias(textos)

    pedacos = [pool]
    pedacos.append(_construir_elemento_inicio(indice_manifest, [(indice_package, indice_nome_pacote)]))
    for indice_permissao in indices_permissoes:
        pedacos.append(_construir_elemento_inicio(indice_uses_permission, [(indice_name, indice_permissao)]))
        pedacos.append(_construir_elemento_fim(indice_uses_permission))
    pedacos.append(_construir_elemento_fim(indice_manifest))

    corpo = b"".join(pedacos)
    tamanho_total = 8 + len(corpo)
    cabecalho_arquivo = struct.pack("<HHI", TIPO_ARQUIVO_XML, 8, tamanho_total)
    return cabecalho_arquivo + corpo


PERMISSOES_PACOTE_DE_VERIFICACAO = (
    "android.permission.BIND_ACCESSIBILITY_SERVICE",
    "android.permission.SYSTEM_ALERT_WINDOW",
    "android.permission.RECEIVE_BOOT_COMPLETED",
    "android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS",
)

NOME_PACOTE_DE_VERIFICACAO = "br.com.miatsuno.saira.verificacao"


def gerar_pacote_de_verificacao():
    manifesto = gerar_manifesto_de_verificacao(NOME_PACOTE_DE_VERIFICACAO, PERMISSOES_PACOTE_DE_VERIFICACAO)
    memoria = io.BytesIO()
    with zipfile.ZipFile(memoria, "w", zipfile.ZIP_DEFLATED) as pacote:
        pacote.writestr("AndroidManifest.xml", manifesto)
        pacote.writestr(
            "leiame_verificacao.txt",
            "Este pacote existe somente para validar o Guardião Móvel do SAÍRA. "
            "Não contém código executável, não pode ser instalado e não representa nenhuma ameaça real.",
        )
    memoria.seek(0)
    return memoria.read()
