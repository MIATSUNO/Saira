# Manual de Validação — SAÍRA

Este documento explica como comprovar que as defesas do SAÍRA realmente funcionam, sem atacar nada nem ninguém, e mostra com honestidade o que hoje é detectado automaticamente, o que é um indicador parcial e o que é apenas referência de conhecimento.

## 1. Autoteste (painel "Validação de Defesas")

O painel inclui um botão único que roda três verificações inteiramente locais, análogas ao arquivo EICAR usado havia décadas para testar antivírus sem usar um vírus real:

- **Guardião Web** — o SAÍRA sobe por uma fração de segundo uma página de prova no próprio dispositivo, deliberadamente sem cabeçalhos de proteção, com um cookie mal configurado, origem cruzada liberada e os mesmos sinais de coleta indevida de dados usados por páginas de phishing (acesso a câmera/local/área de transferência, registro de notificação push, envio a um webhook). Em seguida audita essa página com o próprio Guardião Web e confere se as seis falhas esperadas foram todas identificadas.
- **Integridade** — cria um arquivo temporário, grava a linha de base, altera o conteúdo e confirma que a alteração foi percebida; depois apaga tudo.
- **Radar de Rede** — abre por um instante uma porta historicamente associada a canais de controle remoto neste próprio dispositivo e confirma que o radar a sinaliza como sensível.

Nenhuma dessas verificações envia uma única requisição para fora do dispositivo, nenhuma usa código de um aplicativo real e nenhuma depende de terceiros.

## 2. Pacote de verificação do Guardião Móvel

O painel também oferece o download de um "pacote de verificação" — um arquivo `.apk` que **não contém código executável, não tem assinatura e não pode ser instalado em um aparelho real**. Ele existe apenas para ser devolvido ao próprio Guardião Móvel: dentro dele há só um manifesto Android com uma combinação de permissões equivalente à de um cavalo de troia de acesso remoto (acessibilidade, sobreposição de tela e persistência na inicialização). Submetê-lo ao Guardião Móvel deve sempre resultar em um achado crítico — se isso parar de acontecer depois de uma mudança no código, é sinal de regressão no detector.

## 3. O que o catálogo de 200 vetores realmente cobre hoje

Cada item do catálogo tem um campo de cobertura:

- **Detecção ativa** (15 itens) — o SAÍRA identifica isso automaticamente hoje, em tempo real, com um dos seus módulos.
- **Indicador parcial** (6 itens) — o SAÍRA enxerga um sinal relacionado (por exemplo, ausência de assinatura como indício de pacote adulterado), mas não confirma o vetor por completo.
- **Referência e mitigação** (os demais 179) — o vetor está documentado, com a mitigação recomendada, para orientar decisões e para guiar o desenvolvimento de futuros módulos; o SAÍRA ainda não o testa sozinho.

Essa transparência é intencional: uma ferramenta de defesa que superestima sua própria cobertura é pior do que nenhuma ferramenta, porque gera falsa sensação de segurança.

## 4. Como validar o restante do catálogo com responsabilidade

Para os vetores marcados como referência, a validação real exige um teste de intrusão de verdade — algo que só deve ser feito dentro de um programa formal de segurança, nunca com este ou qualquer outro painel isolado. Em linhas gerais, por categoria:

- **Aplicações web** (injeção, controle de acesso, lógica de negócio): exige ferramentas de teste de intrusão dedicadas, em ambiente de homologação, com autorização por escrito do responsável pelo sistema. O SAÍRA ajuda na parte de postura de configuração (cabeçalhos, cookies, origem cruzada, TLS); não substitui esse teste.
- **Rede e infraestrutura** (negação de serviço, interceptação, spoofing): são testados por equipes especializadas em laboratório isolado, nunca contra produção, e normalmente com o fornecedor do serviço informado antes.
- **Autenticação e identidade**: validados por revisão de política (bloqueio de tentativas, MFA, rotação de sessão) mais do que por simulação do ataque em si.
- **Malware e código malicioso**: validados com amostras já conhecidas e neutralizadas, em sandbox isolada e sem conexão com a rede real — nunca com código escrito para a ocasião.
- **Dispositivos móveis**: o pacote de verificação do item 2 cobre o núcleo disso; o restante (lojas falsas, clonagem de aplicativo) é mais uma questão de processo e educação do usuário do que de teste técnico.
- **Engenharia social e phishing**: validados por simulações internas autorizadas pela própria organização, nunca direcionadas a terceiros sem consentimento.
- **Nuvem e cadeia de suprimentos**: validados por revisão de configuração e permissões, não por exploração.

Nenhuma dessas atividades deve ser conduzida sem autorização explícita do dono do sistema-alvo. O SAÍRA foi construído para medir e fortalecer a própria postura de defesa — não para atacar terceiros, mesmo "só para testar".

---

Uma solução MIATSUNO.
