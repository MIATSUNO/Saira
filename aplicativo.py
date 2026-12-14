from pathlib import Path

from flask import Flask, render_template as renderizar_modelo, request as requisicao, jsonify as converter_para_json, Response as RespostaBruta
from werkzeug.utils import secure_filename

from nucleo.configuracoes import (
    PASTA_DADOS,
    TAMANHO_MAXIMO_ENVIO,
    NOME_PRODUTO,
    VERSAO_PRODUTO,
    ORGANIZACAO,
    LEMA_PRODUTO,
    ENDERECO_ESCUTA,
    PORTA_ESCUTA,
)
from nucleo.banco_dados import inicializar_banco, registrar_evento, eventos_recentes, contagem_por_gravidade, serie_eventos_por_dia
from nucleo.guardiao_web import auditar_endereco
from nucleo.guardiao_movel import analisar_pacote
from nucleo.integridade import criar_linha_base, verificar_linha_base
from nucleo.radar_rede import inspecionar_portas_locais
from nucleo.motor_risco import resumir_achados, calcular_indice_resiliencia, classificar_indice, descrever_situacao
from nucleo.indicadores import total_indicadores
from nucleo.catalogo_ameacas import filtrar, listar_categorias, total_catalogado, total_com_deteccao_ativa
from nucleo.seguranca_rede import EnderecoNaoAutorizado
from nucleo.validacao import executar_todos_os_autotestes
from nucleo.gerador_verificacao import gerar_pacote_de_verificacao

aplicativo = Flask(__name__, template_folder="templates", static_folder="estatico")
aplicativo.config["MAX_CONTENT_LENGTH"] = TAMANHO_MAXIMO_ENVIO

PASTA_ENVIOS = PASTA_DADOS / "envios"
PASTA_ENVIOS.mkdir(parents=True, exist_ok=True)

inicializar_banco()


@aplicativo.after_request
def aplicar_cabecalhos_protecao(resposta):
    resposta.headers["X-Content-Type-Options"] = "nosniff"
    resposta.headers["X-Frame-Options"] = "DENY"
    resposta.headers["Referrer-Policy"] = "no-referrer"
    resposta.headers["Content-Security-Policy"] = (
        "default-src 'self'; style-src 'self' 'unsafe-inline'; "
        "script-src 'self'; img-src 'self' data:; object-src 'none'; "
        "base-uri 'self'; frame-ancestors 'none'"
    )
    return resposta


def _montar_contexto_inicial():
    contagens = contagem_por_gravidade()
    indice = calcular_indice_resiliencia(contagens)
    return {
        "nome_produto": NOME_PRODUTO,
        "versao_produto": VERSAO_PRODUTO,
        "organizacao": ORGANIZACAO,
        "lema_produto": LEMA_PRODUTO,
        "contagens": contagens,
        "indice_resiliencia": indice,
        "classificacao_indice": classificar_indice(indice),
        "situacao_atual": descrever_situacao(contagens),
        "eventos": eventos_recentes(15),
        "total_indicadores": total_indicadores(),
        "total_catalogado": total_catalogado(),
        "total_deteccao_ativa": total_com_deteccao_ativa(),
    }


@aplicativo.get("/")
def painel():
    return renderizar_modelo("painel.html", **_montar_contexto_inicial())


@aplicativo.get("/api/estado")
def estado():
    return converter_para_json({
        "situacao": "ativo",
        "produto": NOME_PRODUTO,
        "versao": VERSAO_PRODUTO,
        "organizacao": ORGANIZACAO,
    })


@aplicativo.get("/api/resumo")
def resumo():
    contagens = contagem_por_gravidade()
    indice = calcular_indice_resiliencia(contagens)
    return converter_para_json({
        "contagens": contagens,
        "indice_resiliencia": indice,
        "classificacao_indice": classificar_indice(indice),
        "situacao_atual": descrever_situacao(contagens),
        "serie_eventos": serie_eventos_por_dia(14),
        "total_indicadores": total_indicadores(),
    })


@aplicativo.get("/api/eventos")
def eventos():
    return converter_para_json({"eventos": eventos_recentes(150)})


@aplicativo.get("/api/radar-rede")
def radar_rede():
    return converter_para_json(inspecionar_portas_locais())


@aplicativo.get("/api/catalogo")
def catalogo():
    categoria = requisicao.args.get("categoria") or None
    termo = requisicao.args.get("busca") or None
    cobertura = requisicao.args.get("cobertura") or None
    resultado = filtrar(categoria=categoria, termo=termo, cobertura=cobertura)
    return converter_para_json({
        "total": total_catalogado(),
        "total_deteccao_ativa": total_com_deteccao_ativa(),
        "categorias": listar_categorias(),
        "itens": resultado,
    })


@aplicativo.post("/api/auditoria-web")
def auditoria_web():
    corpo = requisicao.get_json(silent=True) or {}
    endereco = str(corpo.get("endereco", "")).strip()
    modo_laboratorio = bool(corpo.get("modo_laboratorio", False))
    if not endereco or len(endereco) > 2048:
        return converter_para_json({"erro": "Informe um endereço válido, com até 2048 caracteres."}), 400
    try:
        resultado = auditar_endereco(endereco, modo_laboratorio=modo_laboratorio)
    except EnderecoNaoAutorizado as excecao:
        return converter_para_json({"erro": str(excecao)}), 400
    except ValueError as excecao:
        return converter_para_json({"erro": str(excecao)}), 400

    for achado in resultado["achados"]:
        registrar_evento("rede_e_web", achado["gravidade"], achado["titulo"], achado["detalhe"], endereco)
    resultado["resumo"] = resumir_achados(resultado["achados"])
    return converter_para_json(resultado)


@aplicativo.post("/api/auditoria-movel")
def auditoria_movel():
    if "pacote" not in requisicao.files:
        return converter_para_json({"erro": "Envie um arquivo no campo pacote."}), 400
    enviado = requisicao.files["pacote"]
    nome_seguro = secure_filename(enviado.filename or "")
    if not nome_seguro.lower().endswith(".apk"):
        return converter_para_json({"erro": "Somente pacotes com extensão .apk são aceitos."}), 400

    destino = PASTA_ENVIOS / nome_seguro
    enviado.save(destino)
    try:
        resultado = analisar_pacote(destino)
    except ValueError as excecao:
        return converter_para_json({"erro": str(excecao)}), 400
    finally:
        try:
            destino.unlink(missing_ok=True)
        except OSError:
            pass

    for achado in resultado["achados"]:
        registrar_evento("dispositivos_moveis", achado["gravidade"], achado["titulo"], achado["detalhe"], nome_seguro)
    resultado["resumo"] = resumir_achados(resultado["achados"])
    return converter_para_json(resultado)


@aplicativo.post("/api/integridade/linha-base")
def integridade_linha_base():
    corpo = requisicao.get_json(silent=True) or {}
    caminho = str(corpo.get("caminho", "")).strip()
    grupo = corpo.get("grupo")
    if not caminho:
        return converter_para_json({"erro": "Informe um caminho válido."}), 400
    try:
        return converter_para_json(criar_linha_base(caminho, grupo=grupo))
    except (ValueError, OSError) as excecao:
        return converter_para_json({"erro": str(excecao)}), 400


@aplicativo.post("/api/integridade/verificar")
def integridade_verificar():
    corpo = requisicao.get_json(silent=True) or {}
    caminho = str(corpo.get("caminho", "")).strip()
    grupo = corpo.get("grupo")
    if not caminho:
        return converter_para_json({"erro": "Informe um caminho válido."}), 400
    try:
        resultado = verificar_linha_base(caminho, grupo=grupo)
    except (ValueError, OSError) as excecao:
        return converter_para_json({"erro": str(excecao)}), 400

    if resultado["situacao"] == "alterado":
        registrar_evento(
            "integridade",
            "alta",
            "Alteração detectada em relação à linha de base",
            "O conteúdo verificado diverge do valor de referência registrado anteriormente.",
            caminho,
        )
    return converter_para_json(resultado)


@aplicativo.get("/api/validacao/executar")
def validacao_executar():
    return converter_para_json(executar_todos_os_autotestes())


@aplicativo.get("/api/validacao/pacote-de-verificacao")
def validacao_pacote_de_verificacao():
    conteudo = gerar_pacote_de_verificacao()
    resposta = RespostaBruta(conteudo, mimetype="application/vnd.android.package-archive")
    resposta.headers["Content-Disposition"] = "attachment; filename=pacote-de-verificacao-saira.apk"
    return resposta


@aplicativo.errorhandler(413)
def tratar_envio_grande(_excecao):
    return converter_para_json({"erro": "O arquivo enviado excede o limite permitido."}), 413


@aplicativo.errorhandler(404)
def tratar_nao_encontrado(_excecao):
    return converter_para_json({"erro": "Recurso não encontrado."}), 404


if __name__ == "__main__":
    aplicativo.run(host=ENDERECO_ESCUTA, port=PORTA_ESCUTA, debug=False)
