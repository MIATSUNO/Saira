import re
import socket
import ssl
from datetime import datetime, timezone

import requests

from .configuracoes import TEMPO_LIMITE_REDE, TAMANHO_MAXIMO_LEITURA_PAGINA
from .seguranca_rede import validar_alvo_web

CABECALHOS_RECOMENDADOS = {
    "content-security-policy": ("alta", "Defina uma política de segurança de conteúdo restritiva para o site."),
    "strict-transport-security": ("alta", "Ative o cabeçalho de transporte estrito após validar HTTPS em todo o domínio."),
    "x-content-type-options": ("baixa", "Adicione nosniff para impedir que o navegador reinterprete o tipo de conteúdo."),
    "x-frame-options": ("media", "Defina uma política contra carregamento em quadros de outros sites."),
    "referrer-policy": ("baixa", "Defina uma política de encaminhamento de referência adequada."),
    "permissions-policy": ("baixa", "Restrinja recursos do navegador que o site não utiliza."),
    "cross-origin-opener-policy": ("baixa", "Isole o contexto de navegação do site de janelas de outras origens."),
    "cross-origin-resource-policy": ("baixa", "Restrinja quem pode incorporar os recursos deste site."),
}

PADROES_SUSPEITOS_PAGINA = [
    (re.compile(r"discord(?:app)?\.com/api/webhooks", re.IGNORECASE), "Envio de dados para canal de automação de mensagens identificado no conteúdo da página."),
    (re.compile(r"api\.telegram\.org/bot", re.IGNORECASE), "Envio de dados para canal de mensagens automatizado identificado no conteúdo da página."),
    (re.compile(r"navigator\.clipboard", re.IGNORECASE), "A página acessa programaticamente a área de transferência do visitante."),
    (re.compile(r"navigator\.geolocation", re.IGNORECASE), "A página solicita a localização geográfica do visitante."),
    (re.compile(r"navigator\.mediaDevices", re.IGNORECASE), "A página solicita acesso a câmera ou microfone do visitante."),
    (re.compile(r"serviceWorker\.register", re.IGNORECASE), "A página registra um trabalhador de serviço em segundo plano."),
    (re.compile(r"pushManager\.subscribe", re.IGNORECASE), "A página solicita inscrição em notificações push imediatamente."),
    (re.compile(r"eval\(\s*atob\(", re.IGNORECASE), "A página executa código decodificado dinamicamente, um padrão comum de ofuscação."),
    (re.compile(r"display:\s*none[^>]*iframe|iframe[^>]*display:\s*none", re.IGNORECASE), "A página contém um quadro incorporado oculto da visualização normal."),
    (re.compile(r"navigator\.bluetooth", re.IGNORECASE), "A página solicita acesso a dispositivos Bluetooth próximos do visitante."),
    (re.compile(r"navigator\.usb", re.IGNORECASE), "A página solicita acesso direto a dispositivos USB conectados."),
    (re.compile(r"navigator\.sendBeacon", re.IGNORECASE), "A página envia dados em segundo plano por um canal que persiste mesmo ao fechar a aba."),
    (re.compile(r"RTCPeerConnection", re.IGNORECASE), "A página inicia uma conexão direta que pode revelar o endereço de rede real do visitante."),
    (re.compile(r"document\.execCommand\(\s*['\"]copy['\"]", re.IGNORECASE), "A página força uma cópia para a área de transferência sem ação explícita do visitante."),
]


def auditar_endereco(endereco, modo_laboratorio=False):
    analisado = validar_alvo_web(endereco, modo_laboratorio=modo_laboratorio)

    sessao = requests.Session()
    sessao.max_redirects = 0
    cabecalho_requisicao = {"User-Agent": "Saira-Auditoria/1.0 (+MIATSUNO)"}

    historico_redirecionamento = []
    endereco_atual = endereco
    resposta = None
    for _ in range(5):
        try:
            resposta = sessao.get(
                endereco_atual,
                headers=cabecalho_requisicao,
                timeout=TEMPO_LIMITE_REDE,
                allow_redirects=False,
                stream=True,
            )
        except requests.exceptions.RequestException as excecao:
            raise ValueError(f"Falha de conexão: {excecao.__class__.__name__}")

        if resposta.is_redirect or resposta.status_code in (301, 302, 303, 307, 308):
            proximo = resposta.headers.get("Location")
            if not proximo:
                break
            historico_redirecionamento.append({"de": endereco_atual, "para": proximo, "status": resposta.status_code})
            if not modo_laboratorio:
                validar_alvo_web(proximo, modo_laboratorio=False)
            else:
                validar_alvo_web(proximo, modo_laboratorio=True)
            endereco_atual = proximo
            continue
        break

    if resposta is None:
        raise ValueError("Não foi possível obter resposta do destino informado.")

    cabecalhos = {chave.lower(): valor for chave, valor in resposta.headers.items()}
    achados = []

    for cabecalho, (gravidade, recomendacao) in CABECALHOS_RECOMENDADOS.items():
        if cabecalho not in cabecalhos:
            achados.append({
                "gravidade": gravidade,
                "titulo": f"Cabeçalho de proteção ausente: {cabecalho}",
                "detalhe": recomendacao,
            })

    if analisado.scheme != "https":
        achados.append({
            "gravidade": "alta",
            "titulo": "Conexão sem criptografia de transporte",
            "detalhe": "O endereço avaliado utiliza HTTP simples. Prefira HTTPS em qualquer ambiente de produção.",
        })

    origem_cors = cabecalhos.get("access-control-allow-origin")
    credenciais_cors = cabecalhos.get("access-control-allow-credentials")
    if origem_cors == "*" and credenciais_cors and credenciais_cors.lower() == "true":
        achados.append({
            "gravidade": "critica",
            "titulo": "Configuração de origem cruzada insegura",
            "detalhe": "O site aceita qualquer origem e ainda compartilha credenciais, o que permite roubo de dados por sites de terceiros.",
        })
    elif origem_cors == "*":
        achados.append({
            "gravidade": "media",
            "titulo": "Origem cruzada liberada de forma ampla",
            "detalhe": "Qualquer site pode consumir recursos desta aplicação sem restrição de origem.",
        })

    servidor = cabecalhos.get("server")
    if servidor:
        achados.append({
            "gravidade": "informativa",
            "titulo": "Identificação de servidor divulgada",
            "detalhe": f"O servidor expõe o identificador: {servidor[:160]}.",
        })

    tecnologia = cabecalhos.get("x-powered-by")
    if tecnologia:
        achados.append({
            "gravidade": "informativa",
            "titulo": "Tecnologia de backend divulgada",
            "detalhe": f"Cabeçalho x-powered-by expõe: {tecnologia[:160]}.",
        })

    cabecalhos_brutos = getattr(resposta.raw, "headers", None)
    cookies_brutos = []
    if cabecalhos_brutos is not None:
        if hasattr(cabecalhos_brutos, "getlist"):
            cookies_brutos = cabecalhos_brutos.getlist("Set-Cookie")
        elif hasattr(cabecalhos_brutos, "get_all"):
            cookies_brutos = cabecalhos_brutos.get_all("Set-Cookie") or []

    cookies_sem_protecao = []
    for cookie_bruto in cookies_brutos:
        partes = cookie_bruto.lower()
        nome_cookie = cookie_bruto.split("=")[0]
        problemas = []
        if "secure" not in partes:
            problemas.append("sem Secure")
        if "httponly" not in partes:
            problemas.append("sem HttpOnly")
        if "samesite" not in partes:
            problemas.append("sem SameSite")
        if problemas:
            cookies_sem_protecao.append(f"{nome_cookie} ({', '.join(problemas)})")
    if cookies_sem_protecao:
        achados.append({
            "gravidade": "alta",
            "titulo": "Cookies sem atributos completos de segurança",
            "detalhe": "Cookies identificados sem proteção completa: " + "; ".join(cookies_sem_protecao[:5]),
        })

    tipo_conteudo = cabecalhos.get("content-type", "")
    corpo_amostra = b""
    try:
        for pedaco in resposta.iter_content(chunk_size=65536):
            corpo_amostra += pedaco
            if len(corpo_amostra) >= TAMANHO_MAXIMO_LEITURA_PAGINA:
                break
    except requests.exceptions.RequestException:
        corpo_amostra = b""

    indicadores_pagina = []
    if "text/html" in tipo_conteudo.lower():
        texto_pagina = corpo_amostra.decode("utf-8", errors="ignore")
        for padrao, descricao in PADROES_SUSPEITOS_PAGINA:
            if padrao.search(texto_pagina):
                indicadores_pagina.append(descricao)
    if indicadores_pagina:
        achados.append({
            "gravidade": "critica",
            "titulo": "Indícios de página de coleta de dados ou phishing",
            "detalhe": " / ".join(indicadores_pagina),
        })

    informacao_tls = None
    if analisado.scheme == "https":
        try:
            informacao_tls = inspecionar_certificado(analisado.hostname, analisado.port or 443)
            dias_restantes = informacao_tls.get("dias_para_vencer")
            if dias_restantes is not None and dias_restantes < 15:
                achados.append({
                    "gravidade": "alta",
                    "titulo": "Certificado digital próximo do vencimento",
                    "detalhe": f"Restam aproximadamente {dias_restantes} dias para o vencimento do certificado.",
                })
        except (socket.error, ssl.SSLError, OSError):
            informacao_tls = None

    return {
        "endereco": endereco,
        "status": resposta.status_code,
        "cabecalhos": dict(resposta.headers),
        "redirecionamentos": historico_redirecionamento,
        "tls": informacao_tls,
        "achados": achados,
    }


def inspecionar_certificado(servidor, porta=443):
    contexto = ssl.create_default_context()
    with socket.create_connection((servidor, porta), timeout=TEMPO_LIMITE_REDE) as soquete:
        with contexto.wrap_socket(soquete, server_hostname=servidor) as envolto:
            certificado = envolto.getpeercert()
            validade_texto = certificado.get("notAfter")
            dias_restantes = None
            if validade_texto:
                try:
                    data_validade = datetime.strptime(validade_texto, "%b %d %H:%M:%S %Y %Z")
                    dias_restantes = (data_validade - datetime.now(timezone.utc).replace(tzinfo=None)).days
                except ValueError:
                    dias_restantes = None
            return {
                "versao_protocolo": envolto.version(),
                "cifra": envolto.cipher()[0] if envolto.cipher() else None,
                "emitido_para": certificado.get("subject"),
                "emitido_por": certificado.get("issuer"),
                "vencimento": validade_texto,
                "dias_para_vencer": dias_restantes,
            }
