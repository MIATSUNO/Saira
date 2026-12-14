from pathlib import Path
import os

PASTA_BASE = Path(__file__).resolve().parent.parent
PASTA_DADOS = Path(os.environ.get("SAIRA_PASTA_DADOS", PASTA_BASE / "dados")).resolve()
CAMINHO_BANCO = PASTA_DADOS / "saira.sqlite3"

NOME_PRODUTO = "SAÍRA"
VERSAO_PRODUTO = "1.0.0"
ORGANIZACAO = "MIATSUNO"
LEMA_PRODUTO = "Núcleo de Defesa Digital"

TAMANHO_MAXIMO_ENVIO = 30 * 1024 * 1024
LIMITE_ENTRADAS_PACOTE = 4000
LIMITE_DESCOMPACTADO = 200 * 1024 * 1024
TEMPO_LIMITE_REDE = 6
TAMANHO_MAXIMO_LEITURA_PAGINA = 2 * 1024 * 1024
LIMITE_ARQUIVOS_DIRETORIO = 20000

ENDERECO_ESCUTA = "127.0.0.1"
PORTA_ESCUTA = int(os.environ.get("SAIRA_PORTA", "8787"))

PORTAS_SENSIVEIS = {
    21: "Transferência de arquivos sem cifragem",
    23: "Acesso remoto de terminal sem cifragem",
    445: "Compartilhamento de arquivos do sistema",
    1337: "Porta historicamente associada a canais clandestinos",
    3389: "Área de trabalho remota",
    4444: "Porta historicamente associada a shell reverso",
    5555: "Depuração remota de dispositivo Android",
    5900: "Acesso remoto gráfico",
    6666: "Porta historicamente associada a canais de controle remoto",
    6667: "Canal de bate-papo usado por redes de controle remoto antigas",
    8081: "Porta comumente usada em testes de shell reverso",
    31337: "Porta historicamente associada a ferramentas de invasão",
    1433: "Banco de dados relacional corporativo",
    1521: "Banco de dados relacional corporativo",
    2375: "Interface de controle de contêineres sem cifragem",
    2376: "Interface de controle de contêineres",
    3306: "Banco de dados relacional de código aberto",
    5432: "Banco de dados relacional de código aberto",
    6379: "Armazenamento em memória chave-valor",
    9200: "Motor de indexação e busca",
    11211: "Serviço de cache em memória",
    27017: "Banco de dados orientado a documentos",
}
