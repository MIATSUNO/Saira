import hashlib
from pathlib import Path

from .configuracoes import LIMITE_ARQUIVOS_DIRETORIO
from .banco_dados import (
    salvar_linha_base,
    obter_linha_base,
    listar_linha_base_do_grupo,
    remover_linha_base_do_grupo,
)
from .indicadores import consultar_indicador

TAMANHO_BLOCO = 1024 * 1024


def calcular_sha256(caminho):
    digestor = hashlib.sha256()
    with open(caminho, "rb") as leitura:
        for bloco in iter(lambda: leitura.read(TAMANHO_BLOCO), b""):
            digestor.update(bloco)
    return digestor.hexdigest()


def _resolver_grupo(caminho_resolvido, grupo_informado):
    return grupo_informado or str(caminho_resolvido)


def criar_linha_base(caminho, grupo=None):
    resolvido = Path(caminho).expanduser().resolve(strict=True)

    if resolvido.is_file():
        chave_grupo = _resolver_grupo(resolvido, grupo)
        digest = calcular_sha256(resolvido)
        salvar_linha_base(chave_grupo, str(resolvido), digest)
        return {"tipo": "arquivo", "caminho": str(resolvido), "sha256": digest, "situacao": "linha_base_criada"}

    if resolvido.is_dir():
        chave_grupo = _resolver_grupo(resolvido, grupo)
        remover_linha_base_do_grupo(chave_grupo)
        total = 0
        for item in resolvido.rglob("*"):
            if item.is_file():
                total += 1
                if total > LIMITE_ARQUIVOS_DIRETORIO:
                    raise ValueError("A pasta excede o número de arquivos permitido para uma linha de base.")
                digest = calcular_sha256(item)
                salvar_linha_base(chave_grupo, str(item), digest)
        return {"tipo": "pasta", "caminho": str(resolvido), "arquivos_registrados": total, "situacao": "linha_base_criada"}

    raise ValueError("O caminho informado não é um arquivo ou pasta válida.")


def verificar_linha_base(caminho, grupo=None):
    resolvido = Path(caminho).expanduser().resolve(strict=True)

    if resolvido.is_file():
        chave_grupo = _resolver_grupo(resolvido, grupo)
        digest = calcular_sha256(resolvido)
        referencia = obter_linha_base(chave_grupo, str(resolvido))
        indicador = consultar_indicador(digest)
        resultado = {
            "tipo": "arquivo",
            "caminho": str(resolvido),
            "sha256": digest,
            "indicador_conhecido": indicador,
        }
        if referencia is None:
            resultado["situacao"] = "sem_linha_base"
        elif digest == referencia:
            resultado["situacao"] = "inalterado"
        else:
            resultado["situacao"] = "alterado"
            resultado["sha256_esperado"] = referencia
        return resultado

    if resolvido.is_dir():
        chave_grupo = _resolver_grupo(resolvido, grupo)
        referencia_mapa = listar_linha_base_do_grupo(chave_grupo)
        if not referencia_mapa:
            return {"tipo": "pasta", "caminho": str(resolvido), "situacao": "sem_linha_base"}

        caminhos_atuais = {}
        total = 0
        alterados = []
        indicadores_encontrados = []
        for item in resolvido.rglob("*"):
            if item.is_file():
                total += 1
                if total > LIMITE_ARQUIVOS_DIRETORIO:
                    raise ValueError("A pasta excede o número de arquivos permitido para verificação.")
                digest = calcular_sha256(item)
                caminhos_atuais[str(item)] = digest
                indicador = consultar_indicador(digest)
                if indicador:
                    indicadores_encontrados.append({"caminho": str(item), "indicador": indicador})

        adicionados = sorted(set(caminhos_atuais) - set(referencia_mapa))
        removidos = sorted(set(referencia_mapa) - set(caminhos_atuais))
        for caminho_comum in set(caminhos_atuais) & set(referencia_mapa):
            if caminhos_atuais[caminho_comum] != referencia_mapa[caminho_comum]:
                alterados.append(caminho_comum)

        situacao = "inalterado" if not (adicionados or removidos or alterados) else "alterado"
        return {
            "tipo": "pasta",
            "caminho": str(resolvido),
            "situacao": situacao,
            "arquivos_adicionados": adicionados,
            "arquivos_removidos": removidos,
            "arquivos_alterados": sorted(alterados),
            "indicadores_conhecidos_encontrados": indicadores_encontrados,
        }

    raise ValueError("O caminho informado não é um arquivo ou pasta válida.")
