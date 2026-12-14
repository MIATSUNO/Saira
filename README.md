# Saíra

Saíra é uma plataforma de defesa digital criada para proteger sites, aplicativos móveis e o próprio dispositivo contra os tipos mais diversos de ataque. Ela audita a exposição de um site, analisa pacotes Android antes que você confie neles, acompanha a integridade de arquivos e pastas, vigia as portas abertas da sua própria máquina e mantém um catálogo de 200 vetores de ataque conhecidos, com a mitigação recomendada para cada um.

Tudo isso roda localmente, sem depender de serviços externos para funcionar, e sem nunca executar ou instalar os arquivos que você manda analisar.

Um projeto que fiz com o acompanhamento e correções minuciosas de IA para evitar falhas.

## O que ela faz

- **Guardião Web** — audita cabeçalhos de segurança, configuração de cookies, TLS, origem cruzada e sinais de páginas de phishing ou coleta indevida de dados.
- **Guardião Móvel** — decodifica o manifesto de um `.apk`, identifica permissões sensíveis e combinações compatíveis com trojans de acesso remoto, interceptação de SMS ou persistência indevida, e confere o pacote contra uma base própria de indicadores de comprometimento. O arquivo nunca é instalado nem executado.
- **Integridade** — cria uma linha de base (hash SHA-256) de um arquivo ou pasta inteira e avisa se algo mudou, foi criado ou foi apagado.
- **Radar de Rede** — lista as portas que o próprio dispositivo mantém abertas e sinaliza as que costumam ser usadas por malware.
- **Validação de Defesas** — roda autotestes contra alvos sintéticos criados na hora, no próprio dispositivo, pra provar que os detectores continuam funcionando sem precisar atacar nada de verdade.
- **Catálogo de Ameaças** — 200 vetores de ataque catalogados por categoria. Quinze deles são detectados de forma ativa pelos módulos acima, seis têm cobertura parcial, e o resto funciona como referência de mitigação — essa divisão aparece de forma honesta na própria interface, sem fingir cobrir mais do que cobre.

## Instalação

Requisitos: Python 3.10 ou superior.

```bash
git clone https://github.com/MIATSUNO/saira.git
cd saira
python3 -m venv .venv
source .venv/bin/activate
pip install -r requisitos.txt
python aplicativo.py
```

Abra `http://127.0.0.1:8787` no navegador.

### Termux (Android)

```bash
pkg update
pkg install python
python -m venv .venv
source .venv/bin/activate
pip install -r requisitos.txt
python aplicativo.py
```

## Como usar

**Visão geral** mostra o estado atual em tempo real: índice de resiliência, contagem de achados por gravidade e o histórico de eventos dos últimos 14 dias. Esse índice cai conforme a Saíra encontra problemas nos outros módulos — não é algo que você configura, é um reflexo do que foi detectado.

**Guardião Web**: cole a URL do site que você quer checar e clique em analisar. Para endereços internos (`localhost`, IPs privados, redes locais) marque "ambiente local ou laboratório" — sem isso, a Saíra bloqueia por padrão, justamente para que ninguém use a própria ferramenta como ponte de ataque contra a sua rede.

**Guardião Móvel**: arraste um `.apk` para a área indicada ou clique para escolher o arquivo. A análise é inteiramente estática — o pacote é lido, nunca executado — e o resultado mostra as permissões, os padrões de risco encontrados e se o hash bate com algum indicador conhecido de comprometimento.

**Integridade**: informe o caminho de um arquivo ou pasta e clique em "criar linha de base" uma vez. Depois disso, use "verificar agora" sempre que quiser confirmar que nada mudou.

**Radar de Rede**: um clique em "inspecionar este dispositivo" já mostra todas as portas em escuta e destaca as sensíveis (as mesmas usadas historicamente por backdoors e C2).

**Validação de Defesas**: clique em "executar autoteste" para rodar as três verificações internas (Guardião Web, Integridade e Radar de Rede) contra alvos criados na hora. O botão "baixar pacote de verificação" gera um `.apk` de teste sem nenhum código executável, só pra você confirmar que o Guardião Móvel está funcionando. Os detalhes de como cada teste funciona estão em `MANUAL-DE-VALIDACAO.md`.

**Catálogo de Ameaças**: use a busca ou os filtros por categoria para encontrar um vetor específico. O filtro "apenas detecção ativa" mostra só os 15 itens que a Saíra verifica automaticamente.

## Limites de segurança (por design, não por falta de recurso)

- O servidor escuta apenas em `127.0.0.1`. Se você quiser expor isso em rede, o projeto de autenticação, HTTPS e controle de acesso é seu.
- O Guardião Web recusa por padrão qualquer alvo que resolva para rede privada, loopback ou para o endereço de metadados de nuvem (`169.254.169.254`), evitando que a ferramenta vire um atalho de SSRF contra a sua própria infraestrutura.
- Nenhum arquivo enviado para análise é executado, instalado ou tem seu conteúdo processado além da leitura estática necessária.
- A Saíra não substitui antivírus, firewall ou uma auditoria de segurança profissional. É uma camada a mais de visibilidade, não a última linha de defesa.

## Sobre o catálogo de 200 ameaças

Vale ser direto sobre isso: catalogar 200 vetores de ataque não significa detectar automaticamente os 200.

Use a Saíra em sites, aplicativos e dispositivos seus ou com autorização explícita do responsável. Ela foi construída para medir e fortalecer a própria defesa — não para testar ou atacar sistemas de terceiros sem permissão.

## Sobre o nome

Saíra é o nome de um grupo de pássaros brasileiros.
