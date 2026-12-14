import hashlib
import math
import zipfile
from pathlib import Path

from .configuracoes import TAMANHO_MAXIMO_ENVIO, LIMITE_ENTRADAS_PACOTE, LIMITE_DESCOMPACTADO
from .leitor_manifesto import interpretar_manifesto, ManifestoInvalido
from .indicadores import consultar_indicador

ROTULOS_PERMISSAO = {
    "SYSTEM_ALERT_WINDOW": "Exibir conteúdo sobre outros aplicativos",
    "BIND_ACCESSIBILITY_SERVICE": "Atuar como serviço de acessibilidade",
    "READ_SMS": "Ler mensagens de texto",
    "RECEIVE_SMS": "Receber mensagens de texto",
    "SEND_SMS": "Enviar mensagens de texto",
    "CAMERA": "Usar a câmera",
    "RECORD_AUDIO": "Gravar áudio",
    "ACCESS_FINE_LOCATION": "Acessar localização precisa",
    "ACCESS_BACKGROUND_LOCATION": "Acessar localização em segundo plano",
    "BIND_DEVICE_ADMIN": "Atuar como administrador do dispositivo",
    "RECEIVE_BOOT_COMPLETED": "Iniciar junto com o dispositivo",
    "REQUEST_IGNORE_BATTERY_OPTIMIZATIONS": "Ignorar otimização de bateria",
    "FOREGROUND_SERVICE": "Executar serviço em primeiro plano contínuo",
    "REQUEST_INSTALL_PACKAGES": "Instalar outros pacotes",
    "QUERY_ALL_PACKAGES": "Consultar todos os aplicativos instalados",
    "BIND_NOTIFICATION_LISTENER_SERVICE": "Ler notificações de outros aplicativos",
    "READ_CALL_LOG": "Ler o histórico de chamadas",
    "READ_CONTACTS": "Ler a lista de contatos",
    "MANAGE_EXTERNAL_STORAGE": "Gerenciar todo o armazenamento do aparelho",
}


def _calcular_entropia(bloco_bytes):
    if not bloco_bytes:
        return 0.0
    ocorrencias = [0] * 256
    for byte in bloco_bytes:
        ocorrencias[byte] += 1
    tamanho = len(bloco_bytes)
    entropia = 0.0
    for ocorrencia in ocorrencias:
        if ocorrencia:
            proporcao = ocorrencia / tamanho
            entropia -= proporcao * math.log2(proporcao)
    return round(entropia, 2)


def analisar_pacote(caminho):
    arquivo = Path(caminho)
    if not arquivo.is_file() or arquivo.stat().st_size > TAMANHO_MAXIMO_ENVIO:
        raise ValueError("Arquivo inexistente ou acima do limite permitido para análise.")
    if not zipfile.is_zipfile(arquivo):
        raise ValueError("O arquivo enviado não é um pacote de aplicativo reconhecível.")

    achados = []
    tamanho_total_descompactado = 0

    with zipfile.ZipFile(arquivo) as pacote:
        entradas = pacote.infolist()
        if len(entradas) > LIMITE_ENTRADAS_PACOTE:
            raise ValueError("O pacote excede o número de entradas permitido para análise.")

        for entrada in entradas:
            tamanho_total_descompactado += entrada.file_size
            if tamanho_total_descompactado > LIMITE_DESCOMPACTADO:
                raise ValueError("O conteúdo descompactado excede o limite permitido.")
            if entrada.file_size > 0 and entrada.compress_size == 0:
                raise ValueError("Entrada do pacote com tamanho inconsistente.")
            if entrada.file_size > 10_000_000 and entrada.compress_size and entrada.file_size / entrada.compress_size > 250:
                achados.append({
                    "gravidade": "media",
                    "titulo": "Taxa de compressão incomum detectada",
                    "detalhe": f"A entrada {entrada.filename} apresenta uma taxa de compressão fora do padrão usual.",
                })

        nomes = set(pacote.namelist())
        possui_assinatura = any(nome.startswith("META-INF/") and nome.upper().endswith((".RSA", ".DSA", ".EC")) for nome in nomes)
        if not possui_assinatura:
            achados.append({
                "gravidade": "alta",
                "titulo": "Pacote sem assinatura digital identificada",
                "detalhe": "Não foi localizado certificado de assinatura em META-INF, o que é incomum para um aplicativo distribuído legitimamente.",
            })

        permissoes = []
        pacote_nome = None
        atributos_aplicativo = {}

        if "AndroidManifest.xml" not in nomes:
            achados.append({
                "gravidade": "media",
                "titulo": "Manifesto não encontrado no caminho padrão",
                "detalhe": "O pacote não contém AndroidManifest.xml na raiz esperada.",
            })
        else:
            bruto_manifesto = pacote.read("AndroidManifest.xml")
            try:
                interpretado = interpretar_manifesto(bruto_manifesto)
                permissoes = interpretado["permissoes"]
                pacote_nome = interpretado["pacote"]
                atributos_aplicativo = interpretado["atributos_aplicativo"]
                if not interpretado["interpretado_com_sucesso"]:
                    raise ManifestoInvalido("leitura parcial")
            except ManifestoInvalido:
                achados.append({
                    "gravidade": "informativa",
                    "titulo": "Manifesto em formato não totalmente decodificável",
                    "detalhe": "Não foi possível interpretar o manifesto binário por completo; a análise prosseguiu pelos demais indicadores.",
                })

        if atributos_aplicativo.get("debuggable"):
            achados.append({
                "gravidade": "media",
                "titulo": "Aplicativo compilado em modo de depuração",
                "detalhe": "Um aplicativo de produção não deveria permanecer com a sinalização de depuração ativa.",
            })
        if atributos_aplicativo.get("usesCleartextTraffic"):
            achados.append({
                "gravidade": "media",
                "titulo": "Tráfego de rede sem cifragem permitido",
                "detalhe": "O aplicativo permite explicitamente comunicação de rede sem criptografia.",
            })

        permissoes_set = set(permissoes)
        combinacao_acessibilidade = permissoes_set.intersection({"BIND_ACCESSIBILITY_SERVICE", "SYSTEM_ALERT_WINDOW"})
        combinacao_interceptacao = permissoes_set.intersection({"READ_SMS", "RECEIVE_SMS"})
        combinacao_persistencia = permissoes_set.intersection({"RECEIVE_BOOT_COMPLETED", "FOREGROUND_SERVICE", "REQUEST_IGNORE_BATTERY_OPTIMIZATIONS"})
        combinacao_vigilancia = permissoes_set.intersection({"CAMERA", "RECORD_AUDIO", "ACCESS_FINE_LOCATION", "ACCESS_BACKGROUND_LOCATION"})

        if combinacao_acessibilidade and combinacao_persistencia:
            achados.append({
                "gravidade": "critica",
                "titulo": "Padrão compatível com cavalo de troia de acesso remoto",
                "detalhe": "A combinação de serviço de acessibilidade, sobreposição de tela e persistência na inicialização é característica de ferramentas de controle remoto não autorizado.",
            })
        if combinacao_interceptacao and combinacao_persistencia:
            achados.append({
                "gravidade": "critica",
                "titulo": "Padrão compatível com interceptação de autenticação por mensagem de texto",
                "detalhe": "A combinação de leitura de mensagens com persistência na inicialização é um padrão comum em fraudes bancárias móveis.",
            })
        if "QUERY_ALL_PACKAGES" in permissoes_set and "REQUEST_INSTALL_PACKAGES" in permissoes_set:
            achados.append({
                "gravidade": "alta",
                "titulo": "Capacidade de inventariar e instalar outros aplicativos",
                "detalhe": "O aplicativo pode enumerar todos os aplicativos do aparelho e instalar novos pacotes.",
            })
        if combinacao_vigilancia and (combinacao_acessibilidade or combinacao_persistencia):
            achados.append({
                "gravidade": "alta",
                "titulo": "Capacidade de vigilância combinada a persistência",
                "detalhe": "Permissões de câmera, áudio ou localização aparecem ao lado de mecanismos de persistência em segundo plano.",
            })
        if "BIND_DEVICE_ADMIN" in permissoes_set and (combinacao_acessibilidade or combinacao_interceptacao):
            achados.append({
                "gravidade": "critica",
                "titulo": "Padrão compatível com trojan bancário com resistência à remoção",
                "detalhe": "O privilégio de administrador do dispositivo ao lado de acessibilidade ou leitura de mensagens dificulta a desinstalação e é típico de fraudes bancárias móveis.",
            })

        for permissao in permissoes:
            if permissao in {
                "BIND_ACCESSIBILITY_SERVICE",
                "BIND_NOTIFICATION_LISTENER_SERVICE",
                "BIND_DEVICE_ADMIN",
                "SYSTEM_ALERT_WINDOW",
                "READ_SMS",
                "RECEIVE_SMS",
                "CAMERA",
                "RECORD_AUDIO",
                "ACCESS_FINE_LOCATION",
                "ACCESS_BACKGROUND_LOCATION",
                "MANAGE_EXTERNAL_STORAGE",
            }:
                achados.append({
                    "gravidade": "informativa",
                    "titulo": f"Permissão sensível declarada: {ROTULOS_PERMISSAO.get(permissao, permissao)}",
                    "detalhe": "Presença isolada desta permissão não comprova comportamento malicioso; avalie o contexto do aplicativo.",
                })

        entropia_dex = None
        if "classes.dex" in nomes:
            bloco = pacote.read("classes.dex")[:2_000_000]
            entropia_dex = _calcular_entropia(bloco)
            if entropia_dex >= 7.85:
                achados.append({
                    "gravidade": "media",
                    "titulo": "Código executável com entropia muito elevada",
                    "detalhe": "O código do aplicativo apresenta alta aleatoriedade binária, compatível com ofuscação ou empacotamento pesado.",
                })

    digestor = hashlib.sha256()
    with open(arquivo, "rb") as leitura:
        for bloco in iter(lambda: leitura.read(1024 * 1024), b""):
            digestor.update(bloco)
    sha256_texto = digestor.hexdigest()

    indicador = consultar_indicador(sha256_texto)
    if indicador:
        achados.insert(0, {
            "gravidade": indicador["gravidade"],
            "titulo": f"Correspondência com indicador de comprometimento conhecido: {indicador['rotulo']}",
            "detalhe": f"Categoria registrada na base interna de inteligência de ameaças: {indicador['categoria']}.",
        })

    return {
        "arquivo": arquivo.name,
        "tamanho_bytes": arquivo.stat().st_size,
        "sha256": sha256_texto,
        "pacote": pacote_nome,
        "permissoes": permissoes,
        "entropia_codigo": entropia_dex,
        "achados": achados,
        "limitacoes": [
            "Análise estática; o pacote não foi instalado nem executado em nenhum momento.",
            "Indicadores encontrados apontam probabilidade e não substituem investigação humana.",
            "A decodificação do manifesto cobre o formato binário padrão mais comum.",
        ],
    }
