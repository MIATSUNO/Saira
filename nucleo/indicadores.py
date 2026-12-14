INDICADORES_CONHECIDOS = {
    "8d0861f9f5b311991ab032bebb57f7ae7d55398e001d66fe0d7dc5330f4748e9": {
        "rotulo": "Agente móvel de controle remoto não autorizado",
        "categoria": "Cavalo de troia de acesso remoto para Android",
        "gravidade": "critica",
    },
    "306cc84be77f81c23634af246bd245991ed508998a5e977f1aaaeea2ac633a85": {
        "rotulo": "Variante de atualização de agente de controle remoto não autorizado",
        "categoria": "Cavalo de troia de acesso remoto para Android",
        "gravidade": "critica",
    },
    "b5feaac806565aea78db46f4f4e69fc6dc2ae9ec1e82870567521656859d6fba": {
        "rotulo": "Binário de orquestração de comando e controle para campanhas móveis",
        "categoria": "Infraestrutura de comando e controle",
        "gravidade": "critica",
    },
}


def consultar_indicador(sha256_texto):
    return INDICADORES_CONHECIDOS.get(sha256_texto.lower())


def total_indicadores():
    return len(INDICADORES_CONHECIDOS)
