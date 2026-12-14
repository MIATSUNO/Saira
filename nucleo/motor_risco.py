ORDEM_GRAVIDADE = {"critica": 4, "alta": 3, "media": 2, "baixa": 1, "informativa": 0}
PESO_GRAVIDADE = {"critica": 28, "alta": 14, "media": 6, "baixa": 2, "informativa": 0}


def normalizar_gravidade(valor):
    return valor if valor in ORDEM_GRAVIDADE else "informativa"


def resumir_achados(achados):
    contagens = {chave: 0 for chave in ORDEM_GRAVIDADE}
    for achado in achados:
        contagens[normalizar_gravidade(achado.get("gravidade"))] += 1
    maior = max(achados, key=lambda item: ORDEM_GRAVIDADE.get(normalizar_gravidade(item.get("gravidade")), 0), default=None)
    return {
        "contagens": contagens,
        "gravidade_mais_alta": normalizar_gravidade(maior.get("gravidade")) if maior else "informativa",
        "total_achados": len(achados),
    }


def calcular_indice_resiliencia(contagens):
    penalidade = sum(PESO_GRAVIDADE.get(gravidade, 0) * quantidade for gravidade, quantidade in contagens.items())
    indice = max(0, 100 - min(100, penalidade))
    return indice


def classificar_indice(indice):
    if indice >= 85:
        return "sólido"
    if indice >= 60:
        return "em atenção"
    return "crítico"


def descrever_situacao(contagens):
    criticos = contagens.get("critica", 0)
    altos = contagens.get("alta", 0)
    medios = contagens.get("media", 0)
    baixos = contagens.get("baixa", 0)

    if criticos == 1:
        return "1 ponto crítico pede atenção agora."
    if criticos > 1:
        return f"{criticos} pontos críticos pedem atenção agora."
    if altos == 1:
        return "1 ponto de atenção foi identificado."
    if altos > 1:
        return f"{altos} pontos de atenção foram identificados."
    if medios or baixos:
        return "Nenhum risco crítico — alguns itens merecem revisão."
    return "Tudo protegido por enquanto."
