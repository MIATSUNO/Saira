NOMES_CATEGORIAS = {
    "aplicacoes_web": "Aplicações Web",
    "rede_e_infraestrutura": "Rede e Infraestrutura",
    "autenticacao_e_identidade": "Autenticação e Identidade",
    "malware_e_codigo_malicioso": "Malware e Código Malicioso",
    "dispositivos_moveis": "Dispositivos Móveis",
    "engenharia_social_e_phishing": "Engenharia Social e Phishing",
    "nuvem_e_cadeia_de_suprimentos": "Nuvem e Cadeia de Suprimentos",
    "dispositivos_conectados": "Dispositivos Conectados",
    "dados_e_integridade": "Dados e Integridade",
    "protocolos_e_tecnicas_diversas": "Protocolos e Técnicas Diversas",
}

ROTULOS_COBERTURA = {
    "deteccao_ativa": "Detecção ativa pelo SAÍRA",
    "indicador_parcial": "Indicador parcial",
    "referencia": "Referência e mitigação",
}

CATALOGO_AMEACAS = [
    {
        "identificador": "SA-001",
        "nome": "Injeção de SQL",
        "categoria": "aplicacoes_web",
        "vetor": "Comandos SQL inseridos em campos de entrada para manipular um banco de dados",
        "mitigacao": "Validação de entrada, consultas parametrizadas e monitoramento de padrões suspeitos",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-002",
        "nome": "Scripting entre sites refletido",
        "categoria": "aplicacoes_web",
        "vetor": "Código malicioso devolvido imediatamente pela resposta do servidor e executado no navegador da vítima",
        "mitigacao": "Sanitização de saída, política de conteúdo restritiva",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-003",
        "nome": "Scripting entre sites armazenado",
        "categoria": "aplicacoes_web",
        "vetor": "Código malicioso persistido no servidor e entregue a outros visitantes",
        "mitigacao": "Filtragem de entrada, isolamento de conteúdo gerado por usuário",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-004",
        "nome": "Scripting entre sites baseado em DOM",
        "categoria": "aplicacoes_web",
        "vetor": "Manipulação do DOM no navegador sem passar pelo servidor",
        "mitigacao": "Revisão de manipulação insegura do DOM, política de conteúdo restritiva",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-005",
        "nome": "Falsificação de requisição entre sites",
        "categoria": "aplicacoes_web",
        "vetor": "Ação executada em nome de um usuário autenticado sem seu consentimento",
        "mitigacao": "Tokens de validação por formulário, cookies com SameSite",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-006",
        "nome": "Falsificação de requisição do lado do servidor",
        "categoria": "aplicacoes_web",
        "vetor": "Servidor induzido a fazer requisições para destinos não autorizados",
        "mitigacao": "Lista de destinos permitidos, bloqueio de endereços internos",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-007",
        "nome": "Injeção de entidade externa em XML",
        "categoria": "aplicacoes_web",
        "vetor": "Processamento inseguro de XML expõe arquivos ou rede interna",
        "mitigacao": "Desativar entidades externas no interpretador de XML",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-008",
        "nome": "Inclusão de arquivo local",
        "categoria": "aplicacoes_web",
        "vetor": "Leitura indevida de arquivos do próprio servidor via caminho manipulado",
        "mitigacao": "Validação rígida de caminhos, lista de permissões",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-009",
        "nome": "Inclusão de arquivo remoto",
        "categoria": "aplicacoes_web",
        "vetor": "Execução de código hospedado em servidor externo pelo alvo",
        "mitigacao": "Bloqueio de inclusão remota, validação de origem",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-010",
        "nome": "Travessia de diretórios",
        "categoria": "aplicacoes_web",
        "vetor": "Acesso a arquivos fora da pasta autorizada por manipulação de caminho",
        "mitigacao": "Normalização e validação de caminhos de arquivo",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-011",
        "nome": "Injeção de comandos no sistema operacional",
        "categoria": "aplicacoes_web",
        "vetor": "Execução de comandos do sistema através de entrada não validada",
        "mitigacao": "Evitar chamadas diretas ao sistema, sanitização estrita",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-012",
        "nome": "Injeção em motor de modelos",
        "categoria": "aplicacoes_web",
        "vetor": "Execução de código através de um motor de templates mal configurado",
        "mitigacao": "Sandboxing de templates, entrada tratada como dado",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-013",
        "nome": "Desserialização insegura",
        "categoria": "aplicacoes_web",
        "vetor": "Objetos manipulados para executar código durante a desserialização",
        "mitigacao": "Validação de formato e origem antes de desserializar",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-014",
        "nome": "Referência insegura direta a objeto",
        "categoria": "aplicacoes_web",
        "vetor": "Acesso a recursos de outros usuários trocando identificadores previsíveis",
        "mitigacao": "Verificação de posse do recurso a cada requisição",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-015",
        "nome": "Quebra de controle de acesso",
        "categoria": "aplicacoes_web",
        "vetor": "Usuário executa ações além do que seu perfil permite",
        "mitigacao": "Checagem de autorização centralizada e consistente",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-016",
        "nome": "Upload de arquivo malicioso",
        "categoria": "aplicacoes_web",
        "vetor": "Arquivo enviado passa a ser executado pelo servidor",
        "mitigacao": "Validação de tipo real, isolamento de pasta de uploads",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-017",
        "nome": "Sequestro de clique",
        "categoria": "aplicacoes_web",
        "vetor": "Camada invisível induz o usuário a clicar em ação não desejada",
        "mitigacao": "Cabeçalho que impede carregamento em quadros externos",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-018",
        "nome": "Redirecionamento aberto",
        "categoria": "aplicacoes_web",
        "vetor": "Link do próprio site usado para redirecionar a destino malicioso",
        "mitigacao": "Lista de destinos permitidos para redirecionamento",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-019",
        "nome": "Poluição de protótipo",
        "categoria": "aplicacoes_web",
        "vetor": "Manipulação de objetos JavaScript compartilhados para alterar comportamento",
        "mitigacao": "Congelamento de protótipos, validação de entrada",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-020",
        "nome": "Envenenamento de cache",
        "categoria": "aplicacoes_web",
        "vetor": "Resposta maliciosa armazenada em cache e servida a outros usuários",
        "mitigacao": "Normalização de cabeçalhos antes do cache",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-021",
        "nome": "Contrabando de requisições HTTP",
        "categoria": "aplicacoes_web",
        "vetor": "Divergência de interpretação entre servidores permite burlar controles",
        "mitigacao": "Padronização de servidores intermediários e de origem",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-022",
        "nome": "Divisão de resposta HTTP",
        "categoria": "aplicacoes_web",
        "vetor": "Injeção de quebras de linha manipula a resposta entregue",
        "mitigacao": "Sanitização de cabeçalhos de saída",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-023",
        "nome": "Injeção de cabeçalho Host",
        "categoria": "aplicacoes_web",
        "vetor": "Cabeçalho Host manipulado engana lógica de aplicação",
        "mitigacao": "Validação de Host contra lista conhecida",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-024",
        "nome": "Sequestro de subdomínio",
        "categoria": "aplicacoes_web",
        "vetor": "Subdomínio abandonado é reivindicado por terceiro malicioso",
        "mitigacao": "Remoção de registros DNS órfãos",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-025",
        "nome": "Configuração insegura de CORS",
        "categoria": "aplicacoes_web",
        "vetor": "Origem cruzada liberada de forma excessiva expõe dados privados",
        "mitigacao": "Restrição de origem e de credenciais compartilhadas",
        "gravidade_base": "alta",
        "cobertura": "deteccao_ativa"
    },
    {
        "identificador": "SA-026",
        "nome": "Cookies sem atributos de segurança",
        "categoria": "aplicacoes_web",
        "vetor": "Cookies sem Secure, HttpOnly ou SameSite facilitam roubo de sessão",
        "mitigacao": "Definição correta dos atributos de cookie",
        "gravidade_base": "media",
        "cobertura": "deteccao_ativa"
    },
    {
        "identificador": "SA-027",
        "nome": "Fixação de sessão",
        "categoria": "aplicacoes_web",
        "vetor": "Identificador de sessão imposto à vítima antes da autenticação",
        "mitigacao": "Renovação de identificador após login",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-028",
        "nome": "Sequestro de sessão",
        "categoria": "aplicacoes_web",
        "vetor": "Identificador de sessão válido é roubado e reutilizado",
        "mitigacao": "Rotação de sessão, vínculo com características do dispositivo",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-029",
        "nome": "Enumeração de usuários",
        "categoria": "aplicacoes_web",
        "vetor": "Diferenças de resposta revelam quais contas existem",
        "mitigacao": "Respostas padronizadas independente da existência da conta",
        "gravidade_base": "baixa",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-030",
        "nome": "Exposição de dados sensíveis em resposta",
        "categoria": "aplicacoes_web",
        "vetor": "API devolve mais campos do que o necessário",
        "mitigacao": "Filtragem de campos por contrato de resposta",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-031",
        "nome": "Ausência de limitação de taxa em API",
        "categoria": "aplicacoes_web",
        "vetor": "Requisições ilimitadas permitem abuso automatizado",
        "mitigacao": "Limitação de taxa por identidade e origem",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-032",
        "nome": "Introspecção exposta em API de grafo",
        "categoria": "aplicacoes_web",
        "vetor": "Esquema completo da API revelado a qualquer consulente",
        "mitigacao": "Desativação de introspecção em produção",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-033",
        "nome": "Token assinado sem verificação de algoritmo",
        "categoria": "aplicacoes_web",
        "vetor": "Token de acesso aceito com algoritmo de assinatura fraco ou nulo",
        "mitigacao": "Fixar algoritmo esperado e validar assinatura",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-034",
        "nome": "Atribuição em massa de campos",
        "categoria": "aplicacoes_web",
        "vetor": "Campos internos alterados por envio de parâmetros não previstos",
        "mitigacao": "Lista de campos permitidos por operação",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-035",
        "nome": "Condição de corrida em transação",
        "categoria": "aplicacoes_web",
        "vetor": "Execução simultânea de uma operação sensível mais de uma vez",
        "mitigacao": "Controle de concorrência e idempotência",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-036",
        "nome": "Varredura de portas",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Mapeamento de serviços abertos em um alvo",
        "mitigacao": "Exposição mínima de portas, alerta de varredura",
        "gravidade_base": "baixa",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-037",
        "nome": "Negação de serviço",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Sobrecarga de um serviço até torná-lo indisponível",
        "mitigacao": "Limitação de taxa, filtragem de tráfego anômalo",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-038",
        "nome": "Negação de serviço distribuída",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Sobrecarga coordenada a partir de múltiplas origens",
        "mitigacao": "Mitigação em borda de rede, absorção de tráfego",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-039",
        "nome": "Amplificação via DNS",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Resposta DNS ampliada usada para inundar a vítima",
        "mitigacao": "Restrição de resposta recursiva aberta",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-040",
        "nome": "Amplificação via NTP",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Serviço de tempo de rede usado para ampliar tráfego malicioso",
        "mitigacao": "Desativação de comandos de monitoramento abertos",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-041",
        "nome": "Inundação SYN",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Excesso de conexões incompletas esgota recursos do servidor",
        "mitigacao": "Filtros de conexão, cookies SYN",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-042",
        "nome": "Inundação UDP",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Volume de pacotes UDP satura a capacidade do alvo",
        "mitigacao": "Limitação de taxa por protocolo",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-043",
        "nome": "Inundação ICMP",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Excesso de pacotes de eco satura a rede do alvo",
        "mitigacao": "Limitação de ICMP na borda",
        "gravidade_base": "baixa",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-044",
        "nome": "Esgotamento lento de conexões",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Conexões mantidas abertas lentamente esgotam o servidor",
        "mitigacao": "Tempo limite agressivo de conexão",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-045",
        "nome": "Falsificação de endereço físico de rede",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Tráfego de rede local desviado por identidade falsa",
        "mitigacao": "Inspeção dinâmica e fixação de tabela",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-046",
        "nome": "Envenenamento de cache DNS",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Resolução de nomes adulterada para redirecionar tráfego",
        "mitigacao": "Validação de origem de resposta DNS",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-047",
        "nome": "Sequestro de rota de borda",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Anúncio de rota ilegítimo desvia tráfego de internet",
        "mitigacao": "Validação de origem de anúncios de rota",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-048",
        "nome": "Interceptação no meio do caminho",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Tráfego interceptado entre duas partes sem seu conhecimento",
        "mitigacao": "Cifragem ponta a ponta, verificação de certificado",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-049",
        "nome": "Rebaixamento de criptografia de transporte",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Conexão forçada a usar uma versão fraca de criptografia",
        "mitigacao": "Exigência de versão mínima de protocolo seguro",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-050",
        "nome": "Captura de tráfego de rede",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Observação passiva de dados trafegando sem criptografia",
        "mitigacao": "Cifragem de toda comunicação sensível",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-051",
        "nome": "Ponto de acesso não autorizado",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Equipamento de rede sem fio implantado sem autorização",
        "mitigacao": "Inventário e detecção de pontos de acesso estranhos",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-052",
        "nome": "Rede sem fio falsa",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Rede com nome idêntico à legítima engana dispositivos próximos",
        "mitigacao": "Verificação de certificado de rede corporativa",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-053",
        "nome": "Desautenticação forçada em rede sem fio",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Dispositivos derrubados da rede para forçar reconexão vulnerável",
        "mitigacao": "Proteção de quadros de gerenciamento",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-054",
        "nome": "Quebra de chave de rede sem fio",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Captura e quebra de senha de rede protegida",
        "mitigacao": "Senhas longas, autenticação corporativa",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-055",
        "nome": "Salto entre redes virtuais",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Isolamento entre segmentos de rede contornado",
        "mitigacao": "Segmentação rígida e listas de acesso",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-056",
        "nome": "Exploração de serviço de gerência exposto",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Serviço de monitoramento com credenciais padrão acessível externamente",
        "mitigacao": "Restrição de acesso e troca de credenciais padrão",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-057",
        "nome": "Exploração de serviço de acesso remoto exposto",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Serviço de terminal remoto sem criptografia acessível pela internet",
        "mitigacao": "Substituição por protocolo cifrado e autenticado",
        "gravidade_base": "alta",
        "cobertura": "deteccao_ativa"
    },
    {
        "identificador": "SA-058",
        "nome": "Área de trabalho remota exposta à internet",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Acesso remoto gráfico acessível diretamente pela internet pública",
        "mitigacao": "Acesso somente por rede privada ou autenticação reforçada",
        "gravidade_base": "alta",
        "cobertura": "deteccao_ativa"
    },
    {
        "identificador": "SA-059",
        "nome": "Banco de dados exposto à internet",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Porta de banco de dados acessível sem necessidade pela rede pública",
        "mitigacao": "Isolamento de rede e autenticação obrigatória",
        "gravidade_base": "critica",
        "cobertura": "deteccao_ativa"
    },
    {
        "identificador": "SA-060",
        "nome": "Amplificação via serviço de cache em memória",
        "categoria": "rede_e_infraestrutura",
        "vetor": "Serviço de cache mal configurado usado para ampliar ataques",
        "mitigacao": "Restrição de acesso externo ao serviço",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-061",
        "nome": "Força bruta de senha",
        "categoria": "autenticacao_e_identidade",
        "vetor": "Tentativas repetidas e automatizadas de adivinhar uma senha",
        "mitigacao": "Bloqueio progressivo e autenticação em duas etapas",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-062",
        "nome": "Reutilização de credenciais vazadas",
        "categoria": "autenticacao_e_identidade",
        "vetor": "Login automatizado com pares de credenciais roubados em outro serviço",
        "mitigacao": "Verificação contra listas de vazamento conhecidas",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-063",
        "nome": "Pulverização de senha",
        "categoria": "autenticacao_e_identidade",
        "vetor": "Poucas senhas comuns testadas contra muitas contas",
        "mitigacao": "Detecção de padrão distribuído de tentativas",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-064",
        "nome": "Ataque de dicionário",
        "categoria": "autenticacao_e_identidade",
        "vetor": "Lista de palavras comuns usada para adivinhar senha",
        "mitigacao": "Política de senha forte e limitação de tentativas",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-065",
        "nome": "Quebra de hash de senha",
        "categoria": "autenticacao_e_identidade",
        "vetor": "Hash de senha vazado é quebrado por força computacional",
        "mitigacao": "Funções de hash lentas e com sal",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-066",
        "nome": "Reutilização de hash de credencial",
        "categoria": "autenticacao_e_identidade",
        "vetor": "Hash de credencial reaproveitado para autenticação sem a senha original",
        "mitigacao": "Rotação de credenciais e segmentação de rede",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-067",
        "nome": "Reutilização de bilhete de autenticação",
        "categoria": "autenticacao_e_identidade",
        "vetor": "Bilhete de autenticação roubado reutilizado para se passar pelo usuário",
        "mitigacao": "Tempo de vida curto e vinculação de contexto",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-068",
        "nome": "Falsificação de bilhete mestre de domínio",
        "categoria": "autenticacao_e_identidade",
        "vetor": "Bilhete de autenticação forjado concede acesso amplo indevido",
        "mitigacao": "Monitoramento de emissão de bilhetes e rotação de chaves",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-069",
        "nome": "Exaustão por aprovações repetidas de autenticação",
        "categoria": "autenticacao_e_identidade",
        "vetor": "Usuário bombardeado com pedidos de aprovação até aceitar por engano",
        "mitigacao": "Aprovação com correspondência de número, limite de tentativas",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-070",
        "nome": "Troca fraudulenta de chip telefônico",
        "categoria": "autenticacao_e_identidade",
        "vetor": "Linha telefônica transferida sem autorização do titular",
        "mitigacao": "Autenticação adicional além do SMS",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-071",
        "nome": "Sequestro de número telefônico",
        "categoria": "autenticacao_e_identidade",
        "vetor": "Controle do número é assumido para interceptar verificações",
        "mitigacao": "Uso de aplicativo autenticador em vez de SMS",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-072",
        "nome": "Roubo de cookie de sessão autenticada",
        "categoria": "autenticacao_e_identidade",
        "vetor": "Cookie de sessão copiado permite acesso sem senha",
        "mitigacao": "Vínculo de sessão a características do dispositivo",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-073",
        "nome": "Captura de teclas digitadas",
        "categoria": "autenticacao_e_identidade",
        "vetor": "Registro das teclas pressionadas pelo usuário sem seu conhecimento",
        "mitigacao": "Teclado seguro e verificação de integridade do dispositivo",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-074",
        "nome": "Interceptação via proxy transparente",
        "categoria": "autenticacao_e_identidade",
        "vetor": "Tráfego de login desviado por um intermediário não percebido",
        "mitigacao": "Verificação de certificado fim a fim",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-075",
        "nome": "Coleta de credenciais por página falsa",
        "categoria": "autenticacao_e_identidade",
        "vetor": "Página idêntica à original captura usuário e senha digitados",
        "mitigacao": "Autenticação resistente a phishing e educação do usuário",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-076",
        "nome": "Força bruta contra autenticação de API",
        "categoria": "autenticacao_e_identidade",
        "vetor": "Tentativas automatizadas de autenticação diretamente na API",
        "mitigacao": "Limitação de taxa e bloqueio por padrão de origem",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-077",
        "nome": "Sequestro de dados por resgate",
        "categoria": "malware_e_codigo_malicioso",
        "vetor": "Arquivos cifrados até que um pagamento seja feito",
        "mitigacao": "Backups isolados e plano de resposta a incidentes",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-078",
        "nome": "Programa espião",
        "categoria": "malware_e_codigo_malicioso",
        "vetor": "Coleta silenciosa de informações do dispositivo da vítima",
        "mitigacao": "Controle de permissões e monitoramento comportamental",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-079",
        "nome": "Cavalo de troia de acesso remoto",
        "categoria": "malware_e_codigo_malicioso",
        "vetor": "Controle remoto não autorizado de um dispositivo infectado",
        "mitigacao": "Detecção de persistência e tráfego de comando e controle",
        "gravidade_base": "critica",
        "cobertura": "deteccao_ativa"
    },
    {
        "identificador": "SA-080",
        "nome": "Verme de propagação automática",
        "categoria": "malware_e_codigo_malicioso",
        "vetor": "Código que se espalha sozinho entre sistemas vulneráveis",
        "mitigacao": "Isolamento de rede e correção rápida de vulnerabilidades",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-081",
        "nome": "Programa de ocultação em nível de núcleo",
        "categoria": "malware_e_codigo_malicioso",
        "vetor": "Código que se esconde profundamente no sistema operacional",
        "mitigacao": "Verificação de integridade em baixo nível",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-082",
        "nome": "Infecção na inicialização do sistema",
        "categoria": "malware_e_codigo_malicioso",
        "vetor": "Código malicioso executado antes do sistema operacional carregar",
        "mitigacao": "Inicialização segura verificada por hardware",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-083",
        "nome": "Publicidade maliciosa integrada a programas",
        "categoria": "malware_e_codigo_malicioso",
        "vetor": "Software legítimo acompanhado de anúncios ou coletores ocultos",
        "mitigacao": "Origem confiável de instalação e revisão de permissões",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-084",
        "nome": "Mineração oculta de criptomoeda",
        "categoria": "malware_e_codigo_malicioso",
        "vetor": "Recursos do dispositivo usados sem consentimento para minerar moeda digital",
        "mitigacao": "Monitoramento de uso anômalo de processamento",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-085",
        "nome": "Código malicioso sem arquivo em disco",
        "categoria": "malware_e_codigo_malicioso",
        "vetor": "Execução inteira na memória sem deixar arquivo rastreável",
        "mitigacao": "Monitoramento de comportamento de processos na memória",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-086",
        "nome": "Porta dos fundos persistente",
        "categoria": "malware_e_codigo_malicioso",
        "vetor": "Acesso oculto mantido mesmo após remoção aparente da ameaça",
        "mitigacao": "Reinstalação completa e verificação de integridade",
        "gravidade_base": "critica",
        "cobertura": "deteccao_ativa"
    },
    {
        "identificador": "SA-087",
        "nome": "Programa de entrega inicial de infecção",
        "categoria": "malware_e_codigo_malicioso",
        "vetor": "Pequeno componente usado apenas para baixar a carga real",
        "mitigacao": "Bloqueio de downloads não solicitados e sandbox",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-088",
        "nome": "Injeção de código em processo legítimo",
        "categoria": "malware_e_codigo_malicioso",
        "vetor": "Código malicioso executado dentro de um processo confiável",
        "mitigacao": "Monitoramento de integridade de processos em execução",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-089",
        "nome": "Abuso de ferramentas legítimas do sistema",
        "categoria": "malware_e_codigo_malicioso",
        "vetor": "Utilitários nativos do sistema usados para fins maliciosos",
        "mitigacao": "Monitoramento de uso incomum de ferramentas administrativas",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-090",
        "nome": "Macro maliciosa em documento de escritório",
        "categoria": "malware_e_codigo_malicioso",
        "vetor": "Automação de documento usada para executar código ao abrir o arquivo",
        "mitigacao": "Desativação de macros por padrão",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-091",
        "nome": "Código que muda de forma a cada infecção",
        "categoria": "malware_e_codigo_malicioso",
        "vetor": "Assinatura do malware alterada para evitar detecção tradicional",
        "mitigacao": "Detecção comportamental em vez de assinatura fixa",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-092",
        "nome": "Autodestruição para dificultar perícia",
        "categoria": "malware_e_codigo_malicioso",
        "vetor": "Malware apaga vestígios após cumprir seu objetivo",
        "mitigacao": "Monitoramento contínuo em vez de verificação pontual",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-093",
        "nome": "Persistência via tarefa agendada",
        "categoria": "malware_e_codigo_malicioso",
        "vetor": "Reexecução automática programada para manter a infecção ativa",
        "mitigacao": "Auditoria periódica de tarefas agendadas",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-094",
        "nome": "Persistência via serviço do sistema",
        "categoria": "malware_e_codigo_malicioso",
        "vetor": "Serviço instalado garante reinício automático do código malicioso",
        "mitigacao": "Auditoria de serviços instalados e seus binários",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-095",
        "nome": "Exploração de vulnerabilidade sem correção disponível",
        "categoria": "malware_e_codigo_malicioso",
        "vetor": "Falha de segurança usada antes de existir correção oficial",
        "mitigacao": "Mitigação em camadas e monitoramento de anomalias",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-096",
        "nome": "Carregador modular de módulos maliciosos adicionais",
        "categoria": "malware_e_codigo_malicioso",
        "vetor": "Componente inicial que expande capacidades após a infecção",
        "mitigacao": "Bloqueio de comunicação com infraestrutura de distribuição",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-097",
        "nome": "Abuso de serviço de acessibilidade",
        "categoria": "dispositivos_moveis",
        "vetor": "Serviço de acessibilidade usado para ler tela e simular toques",
        "mitigacao": "Revisão de aplicativos com esse serviço ativo",
        "gravidade_base": "critica",
        "cobertura": "deteccao_ativa"
    },
    {
        "identificador": "SA-098",
        "nome": "Sobreposição de tela maliciosa",
        "categoria": "dispositivos_moveis",
        "vetor": "Camada falsa exibida sobre um aplicativo legítimo captura dados",
        "mitigacao": "Bloqueio de sobreposição não autorizada",
        "gravidade_base": "alta",
        "cobertura": "deteccao_ativa"
    },
    {
        "identificador": "SA-099",
        "nome": "Programa espião por permissão excessiva",
        "categoria": "dispositivos_moveis",
        "vetor": "Conjunto de permissões concedidas usado para vigilância contínua",
        "mitigacao": "Revisão periódica de permissões concedidas",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-100",
        "nome": "Pacote de aplicativo reempacotado",
        "categoria": "dispositivos_moveis",
        "vetor": "Aplicativo legítimo modificado com código malicioso adicional",
        "mitigacao": "Verificação de assinatura e origem oficial",
        "gravidade_base": "alta",
        "cobertura": "indicador_parcial"
    },
    {
        "identificador": "SA-101",
        "nome": "Certificado de assinatura adulterado",
        "categoria": "dispositivos_moveis",
        "vetor": "Pacote assinado por identidade diferente da esperada",
        "mitigacao": "Comparação de assinatura com a versão oficial",
        "gravidade_base": "alta",
        "cobertura": "indicador_parcial"
    },
    {
        "identificador": "SA-102",
        "nome": "Interceptação de código de verificação por SMS",
        "categoria": "dispositivos_moveis",
        "vetor": "Mensagens de verificação lidas automaticamente pelo malware",
        "mitigacao": "Uso de autenticador dedicado em vez de SMS",
        "gravidade_base": "critica",
        "cobertura": "deteccao_ativa"
    },
    {
        "identificador": "SA-103",
        "nome": "Clonagem de aplicativo bancário",
        "categoria": "dispositivos_moveis",
        "vetor": "Aplicativo falso imita banco legítimo para roubar credenciais",
        "mitigacao": "Instalação somente de lojas oficiais verificadas",
        "gravidade_base": "critica",
        "cobertura": "indicador_parcial"
    },
    {
        "identificador": "SA-104",
        "nome": "Captura de teclas em dispositivo móvel",
        "categoria": "dispositivos_moveis",
        "vetor": "Registro de toques na tela sem conhecimento do usuário",
        "mitigacao": "Verificação de integridade do sistema operacional",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-105",
        "nome": "Monitoramento oculto de parceiro ou familiar",
        "categoria": "dispositivos_moveis",
        "vetor": "Aplicativo instalado fisicamente para vigiar outra pessoa",
        "mitigacao": "Verificação de aplicativos ocultos instalados",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-106",
        "nome": "Exploração de janela de navegação embutida insegura",
        "categoria": "dispositivos_moveis",
        "vetor": "Componente de navegação interno do aplicativo mal configurado",
        "mitigacao": "Restrição de origem e desativação de recursos desnecessários",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-107",
        "nome": "Instalação de pacote fora de loja oficial",
        "categoria": "dispositivos_moveis",
        "vetor": "Aplicativo instalado por fora dos canais verificados",
        "mitigacao": "Restrição de instalação de origens desconhecidas",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-108",
        "nome": "Abuso de notificação push como canal de comando",
        "categoria": "dispositivos_moveis",
        "vetor": "Canal de notificações usado para controlar o dispositivo remotamente",
        "mitigacao": "Monitoramento de assinaturas de notificação incomuns",
        "gravidade_base": "alta",
        "cobertura": "indicador_parcial"
    },
    {
        "identificador": "SA-109",
        "nome": "Exfiltração de dados via serviço de acessibilidade",
        "categoria": "dispositivos_moveis",
        "vetor": "Conteúdo de tela extraído continuamente através da acessibilidade",
        "mitigacao": "Restrição e auditoria de serviços de acessibilidade",
        "gravidade_base": "critica",
        "cobertura": "deteccao_ativa"
    },
    {
        "identificador": "SA-110",
        "nome": "Abuso de privilégio de administrador do dispositivo",
        "categoria": "dispositivos_moveis",
        "vetor": "Privilégio administrativo usado para impedir desinstalação",
        "mitigacao": "Revisão de aplicativos com privilégio administrativo",
        "gravidade_base": "alta",
        "cobertura": "deteccao_ativa"
    },
    {
        "identificador": "SA-111",
        "nome": "Aplicativo falso distribuído fora da loja oficial",
        "categoria": "dispositivos_moveis",
        "vetor": "Réplica de aplicativo popular distribuída por canal não confiável",
        "mitigacao": "Verificação de autenticidade antes da instalação",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-112",
        "nome": "Phishing por mensagem de texto",
        "categoria": "dispositivos_moveis",
        "vetor": "Link malicioso enviado por mensagem curta simulando uma entidade confiável",
        "mitigacao": "Verificação da origem antes de clicar em links recebidos",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-113",
        "nome": "Phishing por chamada de voz",
        "categoria": "dispositivos_moveis",
        "vetor": "Ligação telefônica usada para induzir a vítima a revelar dados",
        "mitigacao": "Validação independente do número e do motivo da chamada",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-114",
        "nome": "Código malicioso distribuído por código de barras bidimensional",
        "categoria": "dispositivos_moveis",
        "vetor": "Código escaneado redireciona para site ou ação maliciosa",
        "mitigacao": "Verificação do destino antes de prosseguir",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-115",
        "nome": "Phishing por e-mail",
        "categoria": "engenharia_social_e_phishing",
        "vetor": "Mensagem fraudulenta induz a vítima a agir ou revelar dados",
        "mitigacao": "Filtragem de e-mail e treinamento de usuários",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-116",
        "nome": "Phishing direcionado",
        "categoria": "engenharia_social_e_phishing",
        "vetor": "Mensagem fraudulenta personalizada para uma vítima específica",
        "mitigacao": "Verificação de remetente e processos de dupla checagem",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-117",
        "nome": "Phishing direcionado a executivos",
        "categoria": "engenharia_social_e_phishing",
        "vetor": "Ataque direcionado especificamente a lideranças da organização",
        "mitigacao": "Processos reforçados de verificação para transações sensíveis",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-118",
        "nome": "Fraude de comprometimento de e-mail corporativo",
        "categoria": "engenharia_social_e_phishing",
        "vetor": "Identidade de e-mail corporativo usada para solicitar pagamentos falsos",
        "mitigacao": "Verificação fora de banda para mudanças financeiras",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-119",
        "nome": "Página clonada de autenticação",
        "categoria": "engenharia_social_e_phishing",
        "vetor": "Cópia visual de uma página real usada para capturar credenciais",
        "mitigacao": "Autenticação resistente a phishing e verificação de domínio",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-120",
        "nome": "Registro de domínio com grafia semelhante",
        "categoria": "engenharia_social_e_phishing",
        "vetor": "Domínio parecido com o legítimo usado para enganar visitantes",
        "mitigacao": "Monitoramento de domínios semelhantes ao próprio",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-121",
        "nome": "Pretexto fabricado para obter informação",
        "categoria": "engenharia_social_e_phishing",
        "vetor": "História falsa construída para convencer a vítima a colaborar",
        "mitigacao": "Verificação de identidade antes de compartilhar dados",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-122",
        "nome": "Isca física ou dispositivo abandonado propositalmente",
        "categoria": "engenharia_social_e_phishing",
        "vetor": "Dispositivo de armazenamento infectado deixado para ser encontrado",
        "mitigacao": "Política de não conectar dispositivos desconhecidos",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-123",
        "nome": "Acesso físico seguindo pessoa autorizada",
        "categoria": "engenharia_social_e_phishing",
        "vetor": "Entrada em área restrita aproveitando a passagem de outra pessoa",
        "mitigacao": "Controle de acesso físico individualizado",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-124",
        "nome": "Observação não autorizada de tela ou teclado",
        "categoria": "engenharia_social_e_phishing",
        "vetor": "Informação sensível capturada visualmente por terceiro próximo",
        "mitigacao": "Filtros de privacidade e consciência situacional",
        "gravidade_base": "baixa",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-125",
        "nome": "Publicidade maliciosa em rede de anúncios legítima",
        "categoria": "engenharia_social_e_phishing",
        "vetor": "Anúncio comprometido redireciona para conteúdo malicioso",
        "mitigacao": "Bloqueadores de conteúdo e curadoria de anúncios",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-126",
        "nome": "Página de autenticação com exfiltração oculta",
        "categoria": "engenharia_social_e_phishing",
        "vetor": "Formulário de login programado para enviar dados a terceiro",
        "mitigacao": "Inspeção de destino de envio de formulários",
        "gravidade_base": "alta",
        "cobertura": "deteccao_ativa"
    },
    {
        "identificador": "SA-127",
        "nome": "Solicitação de permissões excessivas por página web",
        "categoria": "engenharia_social_e_phishing",
        "vetor": "Site pede acesso a câmera, local ou área de transferência sem necessidade",
        "mitigacao": "Revisão de permissões concedidas a sites visitados",
        "gravidade_base": "media",
        "cobertura": "deteccao_ativa"
    },
    {
        "identificador": "SA-128",
        "nome": "Suporte técnico falso",
        "categoria": "engenharia_social_e_phishing",
        "vetor": "Contato fraudulento se passa por suporte oficial para obter acesso",
        "mitigacao": "Verificação do canal oficial antes de conceder acesso",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-129",
        "nome": "Armazenamento em nuvem mal configurado",
        "categoria": "nuvem_e_cadeia_de_suprimentos",
        "vetor": "Repositório de arquivos acessível publicamente sem necessidade",
        "mitigacao": "Revisão periódica de permissões de armazenamento",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-130",
        "nome": "Credenciais publicadas em repositório de código",
        "categoria": "nuvem_e_cadeia_de_suprimentos",
        "vetor": "Chave de acesso exposta acidentalmente em código público",
        "mitigacao": "Varredura automática de segredos antes da publicação",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-131",
        "nome": "Dependência de software comprometida",
        "categoria": "nuvem_e_cadeia_de_suprimentos",
        "vetor": "Biblioteca de terceiros alterada maliciosamente antes do uso",
        "mitigacao": "Verificação de integridade e origem de dependências",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-132",
        "nome": "Pacote com nome semelhante a um legítimo",
        "categoria": "nuvem_e_cadeia_de_suprimentos",
        "vetor": "Pacote malicioso publicado com nome parecido ao popular",
        "mitigacao": "Conferência cuidadosa do nome antes da instalação",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-133",
        "nome": "Comprometimento de esteira de integração contínua",
        "categoria": "nuvem_e_cadeia_de_suprimentos",
        "vetor": "Processo automatizado de build manipulado para inserir código malicioso",
        "mitigacao": "Isolamento e assinatura de cada etapa do processo",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-134",
        "nome": "Chave de API exposta publicamente",
        "categoria": "nuvem_e_cadeia_de_suprimentos",
        "vetor": "Credencial de serviço encontrada em código ou configuração pública",
        "mitigacao": "Rotação imediata e varredura contínua",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-135",
        "nome": "Permissão excessiva concedida a identidade de nuvem",
        "categoria": "nuvem_e_cadeia_de_suprimentos",
        "vetor": "Conta de serviço com privilégios além do necessário",
        "mitigacao": "Princípio do menor privilégio revisado periodicamente",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-136",
        "nome": "Contêiner com configuração insegura",
        "categoria": "nuvem_e_cadeia_de_suprimentos",
        "vetor": "Ambiente isolado exposto além do necessário",
        "mitigacao": "Hardening de imagem e revisão de configuração",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-137",
        "nome": "Imagem de contêiner com código malicioso embutido",
        "categoria": "nuvem_e_cadeia_de_suprimentos",
        "vetor": "Imagem publicada contém componente malicioso oculto",
        "mitigacao": "Verificação de origem e assinatura de imagens",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-138",
        "nome": "Escalonamento de privilégio em ambiente de nuvem",
        "categoria": "nuvem_e_cadeia_de_suprimentos",
        "vetor": "Permissão limitada explorada para obter controle amplo",
        "mitigacao": "Segregação de funções e auditoria de permissões",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-139",
        "nome": "Requisição forjada direcionada a metadado de nuvem",
        "categoria": "nuvem_e_cadeia_de_suprimentos",
        "vetor": "Serviço interno de metadados usado para obter credenciais temporárias",
        "mitigacao": "Bloqueio de acesso ao endereço de metadados pela aplicação",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-140",
        "nome": "Painel administrativo exposto sem necessidade",
        "categoria": "nuvem_e_cadeia_de_suprimentos",
        "vetor": "Interface de gestão acessível publicamente sem restrição",
        "mitigacao": "Acesso restrito por rede e autenticação reforçada",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-141",
        "nome": "Atualização de software comprometida na origem",
        "categoria": "nuvem_e_cadeia_de_suprimentos",
        "vetor": "Canal oficial de atualização distribui versão adulterada",
        "mitigacao": "Assinatura e verificação de integridade de atualizações",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-142",
        "nome": "Senha padrão de fábrica mantida",
        "categoria": "dispositivos_conectados",
        "vetor": "Dispositivo conectado nunca teve a senha original alterada",
        "mitigacao": "Troca obrigatória de senha na primeira configuração",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-143",
        "nome": "Firmware desatualizado em dispositivo conectado",
        "categoria": "dispositivos_conectados",
        "vetor": "Versão de sistema interno sem correções de segurança conhecidas",
        "mitigacao": "Atualização regular de firmware",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-144",
        "nome": "Dispositivo conectado integrado a rede de controle remoto",
        "categoria": "dispositivos_conectados",
        "vetor": "Equipamento comprometido usado em ataques coordenados",
        "mitigacao": "Isolamento de rede para dispositivos conectados",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-145",
        "nome": "Câmera conectada exposta publicamente",
        "categoria": "dispositivos_conectados",
        "vetor": "Transmissão de vídeo acessível sem autenticação adequada",
        "mitigacao": "Restrição de acesso e autenticação forte",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-146",
        "nome": "Serviço de descoberta automática exposto",
        "categoria": "dispositivos_conectados",
        "vetor": "Protocolo de descoberta de rede acessível pela internet",
        "mitigacao": "Desativação de exposição externa do serviço",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-147",
        "nome": "Protocolo de mensagens sem autenticação",
        "categoria": "dispositivos_conectados",
        "vetor": "Canal de comunicação entre dispositivos sem controle de acesso",
        "mitigacao": "Autenticação e cifragem obrigatórias no protocolo",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-148",
        "nome": "Extração não autorizada de dados",
        "categoria": "dados_e_integridade",
        "vetor": "Informação sensível retirada do ambiente sem permissão",
        "mitigacao": "Monitoramento de volume e destino de transferências",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-149",
        "nome": "Adulteração não autorizada de arquivo",
        "categoria": "dados_e_integridade",
        "vetor": "Conteúdo de um arquivo alterado sem registro ou permissão",
        "mitigacao": "Verificação de integridade com valores de referência",
        "gravidade_base": "alta",
        "cobertura": "deteccao_ativa"
    },
    {
        "identificador": "SA-150",
        "nome": "Comprometimento da integridade de cópias de segurança",
        "categoria": "dados_e_integridade",
        "vetor": "Backup corrompido ou cifrado impede a recuperação",
        "mitigacao": "Backups isolados e testados periodicamente",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-151",
        "nome": "Remoção maliciosa de registros de auditoria",
        "categoria": "dados_e_integridade",
        "vetor": "Evidências de atividade apagadas para dificultar investigação",
        "mitigacao": "Armazenamento de registros em local separado e protegido",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-152",
        "nome": "Ocultação de dados dentro de outro arquivo",
        "categoria": "dados_e_integridade",
        "vetor": "Informação escondida dentro de uma imagem ou mídia aparentemente comum",
        "mitigacao": "Análise de anomalias estruturais em arquivos",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-153",
        "nome": "Injeção em protocolo de diretório",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Consulta maliciosa manipula um serviço de diretório corporativo",
        "mitigacao": "Validação de entrada antes da consulta",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-154",
        "nome": "Injeção em banco de dados não relacional",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Estrutura de consulta manipulada em banco não relacional",
        "mitigacao": "Validação de esquema de entrada",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-155",
        "nome": "Injeção em consulta de documento estruturado",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Expressão de busca manipulada em documento XML ou similar",
        "mitigacao": "Validação e escape de expressão de consulta",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-156",
        "nome": "Injeção de cabeçalho em envio de e-mail",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Campos de e-mail manipulados para enviar mensagens não autorizadas",
        "mitigacao": "Validação rígida de campos de cabeçalho",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-157",
        "nome": "Sequestro de conexão persistente em tempo real",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Canal de comunicação contínua interceptado ou assumido",
        "mitigacao": "Autenticação contínua do canal de comunicação",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-158",
        "nome": "Repetição de mensagem capturada anteriormente",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Mensagem legítima reaproveitada para repetir uma ação indevida",
        "mitigacao": "Identificador único e validade temporal por mensagem",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-159",
        "nome": "Falsificação de certificado digital",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Identidade digital forjada para se passar por uma entidade confiável",
        "mitigacao": "Validação de cadeia de certificação e lista de confiança",
        "gravidade_base": "critica",
        "cobertura": "indicador_parcial"
    },
    {
        "identificador": "SA-160",
        "nome": "Rebaixamento forçado de versão de protocolo",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Comunicação forçada a usar versão mais antiga e vulnerável",
        "mitigacao": "Exigência de versão mínima aceitável",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-161",
        "nome": "Validação ausente do tipo real de arquivo enviado",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Arquivo aceito apenas pela extensão informada pelo remetente",
        "mitigacao": "Verificação do conteúdo real do arquivo",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-162",
        "nome": "Arquivo compactado projetado para exaustão de recursos",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Arquivo pequeno se expande a um tamanho capaz de esgotar o sistema",
        "mitigacao": "Limite de expansão e de profundidade de descompactação",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-163",
        "nome": "Expressão de busca de texto projetada para travar o sistema",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Padrão de busca malicioso consome todo o processamento disponível",
        "mitigacao": "Limite de tempo de execução para expressões de busca",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-164",
        "nome": "Varredura sistemática de diretórios e arquivos ocultos",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Busca automatizada por caminhos e arquivos não divulgados",
        "mitigacao": "Remoção de arquivos sensíveis do alcance público",
        "gravidade_base": "baixa",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-165",
        "nome": "Exposição de arquivo de controle de versão",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Pasta de controle de versão acessível publicamente no servidor",
        "mitigacao": "Bloqueio de acesso a pastas de controle de versão",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-166",
        "nome": "Exposição de arquivo de variáveis de ambiente",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Arquivo com segredos de configuração acessível publicamente",
        "mitigacao": "Remoção do arquivo do diretório público",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-167",
        "nome": "Painel administrativo descoberto por força bruta de caminho",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Caminho de administração não divulgado encontrado por tentativa",
        "mitigacao": "Autenticação reforçada independente do caminho",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-168",
        "nome": "Serviço de depuração exposto em ambiente de produção",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Ferramenta de diagnóstico interna acessível externamente",
        "mitigacao": "Desativação de depuração em ambiente de produção",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-169",
        "nome": "Canal de gancho de integração usado para desvio de dados",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Mecanismo de notificação automática reaproveitado para extrair dados",
        "mitigacao": "Validação de destino e conteúdo de notificações automáticas",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-170",
        "nome": "Sequestro de extensão de navegador legítima",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Extensão popular comprometida passa a coletar dados do usuário",
        "mitigacao": "Revisão periódica de extensões instaladas",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-171",
        "nome": "Manipulação da comunicação dentro do próprio navegador",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Conteúdo interceptado entre o navegador e o site mesmo com conexão cifrada",
        "mitigacao": "Verificação de integridade do navegador e extensões",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-172",
        "nome": "Sequestro do conteúdo copiado pelo usuário",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Área de transferência monitorada ou substituída sem permissão",
        "mitigacao": "Aviso e controle de acesso à área de transferência",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-173",
        "nome": "Captura não autorizada de tela do dispositivo",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Conteúdo exibido na tela registrado sem conhecimento do usuário",
        "mitigacao": "Indicadores visíveis de gravação ativa",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-174",
        "nome": "Gravação oculta de áudio ou vídeo pelo dispositivo",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Microfone ou câmera ativados sem indicação ao usuário",
        "mitigacao": "Indicadores físicos ou visuais obrigatórios de uso",
        "gravidade_base": "critica",
        "cobertura": "indicador_parcial"
    },
    {
        "identificador": "SA-175",
        "nome": "Rastreamento por elemento invisível em página ou mensagem",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Elemento imperceptível usado para confirmar abertura e coletar dados",
        "mitigacao": "Bloqueio de conteúdo remoto não essencial",
        "gravidade_base": "baixa",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-176",
        "nome": "Identificação não autorizada de características do dispositivo",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Conjunto de características combinado para identificar o usuário sem consentimento",
        "mitigacao": "Minimização de dados técnicos expostos ao site",
        "gravidade_base": "baixa",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-177",
        "nome": "Acesso indevido a local do dispositivo via aplicativo",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Permissão de localização usada além do que foi informado ao usuário",
        "mitigacao": "Revisão de permissões concedidas e sua necessidade",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-178",
        "nome": "Captura de dados por proximidade sem fio de curto alcance",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Troca de dados por proximidade interceptada sem autorização",
        "mitigacao": "Desativação do recurso quando não utilizado",
        "gravidade_base": "baixa",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-179",
        "nome": "Leitura não autorizada de etiqueta de comunicação por aproximação",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Informação de uma etiqueta de proximidade lida sem consentimento",
        "mitigacao": "Uso de etiquetas com proteção contra leitura não autorizada",
        "gravidade_base": "baixa",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-180",
        "nome": "Interceptação de comunicação interna por agente já presente",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Pessoa ou sistema com acesso legítimo observa tráfego interno indevidamente",
        "mitigacao": "Segmentação de rede e monitoramento interno",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-181",
        "nome": "Movimentação lateral após comprometimento inicial",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Acesso inicial limitado é expandido para outros sistemas da rede",
        "mitigacao": "Segmentação e monitoramento de movimentação interna",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-182",
        "nome": "Extração de dados por canal de nomes de domínio",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Pequenos fragmentos de dados enviados disfarçados de consultas de nome",
        "mitigacao": "Monitoramento de padrões incomuns de consulta de nomes",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-183",
        "nome": "Extração de dados por canal de controle de rede",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Dados enviados disfarçados de mensagens de controle de rede",
        "mitigacao": "Monitoramento de tráfego de controle fora do padrão",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-184",
        "nome": "Amplificação de requisições através de API pública",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Serviço público usado como intermediário para ampliar um ataque",
        "mitigacao": "Limitação de encadeamento de requisições",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-185",
        "nome": "Previsibilidade do identificador de sessão",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Identificador gerado de forma previsível permite adivinhação",
        "mitigacao": "Geração aleatória e de alta entropia",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-186",
        "nome": "Falsificação do cabeçalho de origem do cliente",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Cabeçalho de endereço de origem manipulado para enganar filtros",
        "mitigacao": "Validação na borda e desconsideração de cabeçalhos não confiáveis",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-187",
        "nome": "Poluição de parâmetro em requisição HTTP",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Parâmetro duplicado interpretado de forma inconsistente pela aplicação",
        "mitigacao": "Tratamento único e consistente de cada parâmetro",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-188",
        "nome": "Injeção de conteúdo forjado em registro de eventos",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Entrada de registro manipulada para enganar quem analisa os eventos",
        "mitigacao": "Sanitização de dados antes de registrar eventos",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-189",
        "nome": "Desvio de autenticação por identificador previsível em API",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Objeto de outro usuário acessado por identificador sequencial na API",
        "mitigacao": "Verificação de posse em cada chamada de API",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-190",
        "nome": "Exploração de componente desatualizado com falha pública conhecida",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Biblioteca ou sistema com vulnerabilidade já divulgada publicamente",
        "mitigacao": "Atualização contínua de dependências",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-191",
        "nome": "Substituição de dependência por confusão de origem interna e pública",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Nome de pacote interno reproduzido publicamente para ser instalado por engano",
        "mitigacao": "Reserva de nomes internos também nos repositórios públicos",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-192",
        "nome": "Inserção de etapa maliciosa em processo de construção de software",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Etapa adicional insere código indevido durante a geração do produto final",
        "mitigacao": "Revisão e assinatura de cada etapa do processo",
        "gravidade_base": "critica",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-193",
        "nome": "Domínio de e-mail corporativo imitado com pequena variação",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Domínio de e-mail quase idêntico ao verdadeiro usado para enganar",
        "mitigacao": "Monitoramento de registros semelhantes ao domínio próprio",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-194",
        "nome": "Imitação da identidade visual de uma marca conhecida",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Elementos visuais de uma marca reproduzidos para transmitir falsa confiança",
        "mitigacao": "Verificação de autenticidade além da aparência visual",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-195",
        "nome": "Tomada de conta por fraude no processo de recuperação de senha",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Processo de redefinição de senha explorado para assumir uma conta",
        "mitigacao": "Verificação reforçada antes de redefinir credenciais",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-196",
        "nome": "Confiança excessiva em dado retornado por serviço externo",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Informação de terceiro aceita sem validação adicional",
        "mitigacao": "Validação independente de dados de origem externa",
        "gravidade_base": "media",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-197",
        "nome": "Ambiente de desenvolvimento acessível a partir da internet pública",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Versão não finalizada de um sistema exposta publicamente por engano",
        "mitigacao": "Isolamento de ambientes de desenvolvimento e teste",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-198",
        "nome": "Força bruta direcionada a painel administrativo",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Tentativas repetidas de acesso concentradas na interface de gestão",
        "mitigacao": "Autenticação reforçada e bloqueio progressivo",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-199",
        "nome": "Impressora de rede exposta sem necessidade",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Equipamento de impressão acessível e configurável pela internet",
        "mitigacao": "Isolamento de equipamentos de escritório na rede interna",
        "gravidade_base": "baixa",
        "cobertura": "referencia"
    },
    {
        "identificador": "SA-200",
        "nome": "Instrução maliciosa embutida em conteúdo processado por assistente automatizado",
        "categoria": "protocolos_e_tecnicas_diversas",
        "vetor": "Texto ou arquivo criado para induzir um sistema automatizado a agir fora do esperado",
        "mitigacao": "Tratamento de conteúdo externo como dado e nunca como comando",
        "gravidade_base": "alta",
        "cobertura": "referencia"
    }
]


def listar_categorias():
    presentes = []
    for item in CATALOGO_AMEACAS:
        if item["categoria"] not in presentes:
            presentes.append(item["categoria"])
    return [{"chave": c, "rotulo": NOMES_CATEGORIAS.get(c, c)} for c in presentes]


def total_catalogado():
    return len(CATALOGO_AMEACAS)


def total_com_deteccao_ativa():
    return len([item for item in CATALOGO_AMEACAS if item["cobertura"] == "deteccao_ativa"])


def filtrar(categoria=None, termo=None, cobertura=None):
    resultado = CATALOGO_AMEACAS
    if categoria:
        resultado = [item for item in resultado if item["categoria"] == categoria]
    if cobertura:
        resultado = [item for item in resultado if item["cobertura"] == cobertura]
    if termo:
        termo_normalizado = termo.strip().lower()
        resultado = [
            item for item in resultado
            if termo_normalizado in item["nome"].lower()
            or termo_normalizado in item["vetor"].lower()
        ]
    return resultado
