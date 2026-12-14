const CORES_GRAVIDADE = {
  critica: "#d9705f",
  alta: "#d99a52",
  media: "#cdb65e",
  baixa: "#7fa883",
  informativa: "#83858d",
};

const ROTULOS_COBERTURA = {
  deteccao_ativa: "Detecção ativa",
  indicador_parcial: "Indicador parcial",
  referencia: "Referência",
};

const RADIO_MEDIDOR = 80;
const PERIMETRO_MEDIDOR = 2 * Math.PI * RADIO_MEDIDOR;

function escaparTexto(valor) {
  return String(valor).replace(/[&<>"']/g, (caractere) => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#39;",
  }[caractere]));
}

function corDoIndice(indice) {
  if (indice >= 85) return "#c9a35e";
  if (indice >= 60) return "#cdb65e";
  return "#d9705f";
}

function desenharMedidor(indice) {
  const caminho = document.getElementById("tracado-progresso-medidor");
  const numero = document.getElementById("numero-medidor-svg");
  if (!caminho || !numero) return;
  const proporcao = Math.max(0, Math.min(100, indice)) / 100;
  const deslocamento = PERIMETRO_MEDIDOR * (1 - proporcao);
  caminho.style.strokeDasharray = `${PERIMETRO_MEDIDOR}`;
  caminho.style.strokeDashoffset = `${deslocamento}`;
  caminho.style.stroke = corDoIndice(indice);
  numero.textContent = `${indice}`;
}

function desenharGraficoEventos(serie) {
  const tela = document.getElementById("grafico-eventos");
  if (!tela) return;
  const contexto = tela.getContext("2d");
  const largura = tela.clientWidth || 600;
  const altura = 110;
  const proporcaoTela = window.devicePixelRatio || 1;
  tela.width = largura * proporcaoTela;
  tela.height = altura * proporcaoTela;
  contexto.scale(proporcaoTela, proporcaoTela);
  contexto.clearRect(0, 0, largura, altura);

  const valores = serie.map((ponto) => ponto.total);
  const maximo = Math.max(1, ...valores);
  const margem = 10;
  const passo = (largura - margem * 2) / Math.max(1, serie.length - 1);

  const coordenadas = serie.map((ponto, indice) => {
    const x = margem + passo * indice;
    const y = altura - margem - (ponto.total / maximo) * (altura - margem * 2);
    return [x, y];
  });

  const gradiente = contexto.createLinearGradient(0, 0, 0, altura);
  gradiente.addColorStop(0, "rgba(201, 163, 94, 0.28)");
  gradiente.addColorStop(1, "rgba(201, 163, 94, 0.02)");

  contexto.beginPath();
  contexto.moveTo(coordenadas[0][0], altura - margem);
  coordenadas.forEach(([x, y]) => contexto.lineTo(x, y));
  contexto.lineTo(coordenadas[coordenadas.length - 1][0], altura - margem);
  contexto.closePath();
  contexto.fillStyle = gradiente;
  contexto.fill();

  contexto.beginPath();
  coordenadas.forEach(([x, y], indice) => {
    if (indice === 0) contexto.moveTo(x, y);
    else contexto.lineTo(x, y);
  });
  contexto.strokeStyle = "#c9a35e";
  contexto.lineWidth = 2;
  contexto.stroke();
}

async function atualizarResumo() {
  const resposta = await fetch("/api/resumo");
  const dados = await resposta.json();
  for (const chave of ["critica", "alta", "media", "baixa"]) {
    const alvo = document.getElementById(`contagem-${chave}`);
    if (alvo) alvo.textContent = dados.contagens[chave] || 0;
  }
  const informativas = document.getElementById("contagem-informativa");
  if (informativas) informativas.textContent = dados.contagens.informativa || 0;
  desenharMedidor(dados.indice_resiliencia);
  const classificacao = document.getElementById("classificacao-indice");
  if (classificacao) classificacao.textContent = dados.classificacao_indice;
  const titulo = document.getElementById("titulo-situacao");
  if (titulo && dados.situacao_atual) titulo.textContent = dados.situacao_atual;
  desenharGraficoEventos(dados.serie_eventos);
}

async function atualizarEventos() {
  const resposta = await fetch("/api/eventos");
  const dados = await resposta.json();
  const lista = document.getElementById("lista-eventos");
  if (!lista) return;
  if (!dados.eventos.length) {
    lista.innerHTML = '<div class="mensagem-vazia">Nenhum evento registrado ainda. Execute uma auditoria para começar.</div>';
    return;
  }
  lista.innerHTML = dados.eventos.map((evento) => `
    <div class="evento">
      <div class="evento-marcador"><span class="evento-ponto ${evento.gravidade}"></span><span class="evento-linha"></span></div>
      <div class="evento-corpo">
        <div class="linha-cabecalho-evento"><b>${escaparTexto(evento.titulo)}</b><time>${escaparTexto(evento.criado_em)}</time></div>
        <p>${escaparTexto(evento.detalhe)}</p>
        <span class="etiqueta-categoria">${escaparTexto(evento.categoria)}</span>
      </div>
    </div>
  `).join("");
}

function renderizarAchados(elementoId, achados) {
  const alvo = document.getElementById(elementoId);
  if (!achados.length) {
    alvo.innerHTML = '<div class="mensagem-vazia">Nenhuma observação registrada para este resultado.</div>';
    return;
  }
  alvo.innerHTML = achados.map((achado) => `
    <div class="item-achado">
      <span class="pastilha-gravidade ${achado.gravidade}">${achado.gravidade}</span>
      <div>
        <b>${escaparTexto(achado.titulo)}</b>
        <p>${escaparTexto(achado.detalhe)}</p>
      </div>
    </div>
  `).join("");
}

function renderizarResumoRisco(elementoId, resumo) {
  const alvo = document.getElementById(elementoId);
  if (!resumo) { alvo.innerHTML = ""; return; }
  const ordem = ["critica", "alta", "media", "baixa", "informativa"];
  alvo.innerHTML = ordem
    .filter((chave) => resumo.contagens[chave] > 0)
    .map((chave) => `<span class="badge-gravidade ${chave}">${chave}: ${resumo.contagens[chave]}</span>`)
    .join("") || '<span class="badge-gravidade baixa">sem observações relevantes</span>';
}

function alternarBlocoTecnico(botao, dados) {
  const bloco = botao.nextElementSibling;
  const aberto = bloco.style.display === "block";
  bloco.style.display = aberto ? "none" : "block";
  bloco.textContent = JSON.stringify(dados, null, 2);
  botao.textContent = aberto ? "Ver dados técnicos completos" : "Ocultar dados técnicos";
}

async function executarAuditoriaWeb() {
  const campoEndereco = document.getElementById("campo-endereco-web");
  const modoLaboratorio = document.getElementById("alternador-laboratorio").checked;
  const botao = document.getElementById("botao-auditoria-web");
  const endereco = campoEndereco.value.trim();
  if (!endereco) return;

  botao.disabled = true;
  botao.textContent = "Analisando…";
  const area = document.getElementById("resultado-auditoria-web");
  area.innerHTML = "";

  try {
    const resposta = await fetch("/api/auditoria-web", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ endereco, modo_laboratorio: modoLaboratorio }),
    });
    const dados = await resposta.json();
    if (!resposta.ok) throw new Error(dados.erro || "Não foi possível concluir a análise.");

    area.innerHTML = `
      <div class="resumo-risco" id="resumo-risco-web"></div>
      <div class="lista-achados" id="achados-web"></div>
      <div class="alternar-tecnico" id="alternar-tecnico-web">Ver dados técnicos completos</div>
      <pre class="bloco-tecnico"></pre>
    `;
    renderizarResumoRisco("resumo-risco-web", dados.resumo);
    renderizarAchados("achados-web", dados.achados);
    document.getElementById("alternar-tecnico-web").addEventListener("click", function () {
      alternarBlocoTecnico(this, dados);
    });
    atualizarResumo();
    atualizarEventos();
  } catch (erro) {
    area.innerHTML = `<div class="mensagem-erro">${escaparTexto(erro.message)}</div>`;
  } finally {
    botao.disabled = false;
    botao.textContent = "Analisar endereço";
  }
}

let arquivoSelecionado = null;

function configurarZonaDeEnvio() {
  const zona = document.getElementById("zona-envio-apk");
  const campoArquivo = document.getElementById("campo-arquivo-apk");
  if (!zona) return;

  zona.addEventListener("click", () => campoArquivo.click());
  campoArquivo.addEventListener("change", () => {
    if (campoArquivo.files.length) {
      arquivoSelecionado = campoArquivo.files[0];
      zona.querySelector("strong").textContent = arquivoSelecionado.name;
    }
  });
  ["dragover", "dragenter"].forEach((evento) => {
    zona.addEventListener(evento, (e) => { e.preventDefault(); zona.classList.add("sobre-area"); });
  });
  ["dragleave", "drop"].forEach((evento) => {
    zona.addEventListener(evento, (e) => { e.preventDefault(); zona.classList.remove("sobre-area"); });
  });
  zona.addEventListener("drop", (e) => {
    if (e.dataTransfer.files.length) {
      arquivoSelecionado = e.dataTransfer.files[0];
      zona.querySelector("strong").textContent = arquivoSelecionado.name;
    }
  });
}

async function executarAuditoriaMovel() {
  const area = document.getElementById("resultado-auditoria-movel");
  const botao = document.getElementById("botao-auditoria-movel");
  if (!arquivoSelecionado) {
    area.innerHTML = '<div class="mensagem-erro">Selecione um pacote .apk antes de inspecionar.</div>';
    return;
  }
  botao.disabled = true;
  botao.textContent = "Inspecionando sem executar…";
  area.innerHTML = "";

  const formulario = new FormData();
  formulario.append("pacote", arquivoSelecionado);

  try {
    const resposta = await fetch("/api/auditoria-movel", { method: "POST", body: formulario });
    const dados = await resposta.json();
    if (!resposta.ok) throw new Error(dados.erro || "Não foi possível concluir a análise.");

    const permissoesHtml = (dados.permissoes || [])
      .map((permissao) => `<span class="marcador-permissao">${escaparTexto(permissao)}</span>`)
      .join("") || '<span class="marcador-permissao">nenhuma permissão sensível identificada</span>';

    area.innerHTML = `
      <div class="resumo-risco" id="resumo-risco-movel"></div>
      <p class="texto-apoio">Pacote: <b>${escaparTexto(dados.pacote || "não identificado")}</b> · SHA-256: ${escaparTexto(dados.sha256.slice(0, 24))}…</p>
      <div class="grade-permissoes">${permissoesHtml}</div>
      <div class="lista-achados" id="achados-movel" style="margin-top:14px"></div>
      <div class="alternar-tecnico" id="alternar-tecnico-movel">Ver dados técnicos completos</div>
      <pre class="bloco-tecnico"></pre>
    `;
    renderizarResumoRisco("resumo-risco-movel", dados.resumo);
    renderizarAchados("achados-movel", dados.achados);
    document.getElementById("alternar-tecnico-movel").addEventListener("click", function () {
      alternarBlocoTecnico(this, dados);
    });
    atualizarResumo();
    atualizarEventos();
  } catch (erro) {
    area.innerHTML = `<div class="mensagem-erro">${escaparTexto(erro.message)}</div>`;
  } finally {
    botao.disabled = false;
    botao.textContent = "Inspecionar pacote";
  }
}

async function criarLinhaBase() {
  const caminho = document.getElementById("campo-caminho-integridade").value.trim();
  const area = document.getElementById("resultado-integridade");
  if (!caminho) return;
  area.innerHTML = '<div class="mensagem-vazia">Criando linha de base…</div>';
  try {
    const resposta = await fetch("/api/integridade/linha-base", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ caminho }),
    });
    const dados = await resposta.json();
    if (!resposta.ok) throw new Error(dados.erro || "Falha ao criar a linha de base.");
    area.innerHTML = `<div class="mensagem-vazia">Linha de base registrada com sucesso para <b>${escaparTexto(dados.caminho)}</b>${dados.arquivos_registrados ? ` (${dados.arquivos_registrados} arquivos)` : ""}.</div>`;
  } catch (erro) {
    area.innerHTML = `<div class="mensagem-erro">${escaparTexto(erro.message)}</div>`;
  }
}

async function verificarLinhaBase() {
  const caminho = document.getElementById("campo-caminho-integridade").value.trim();
  const area = document.getElementById("resultado-integridade");
  if (!caminho) return;
  area.innerHTML = '<div class="mensagem-vazia">Verificando…</div>';
  try {
    const resposta = await fetch("/api/integridade/verificar", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ caminho }),
    });
    const dados = await resposta.json();
    if (!resposta.ok) throw new Error(dados.erro || "Falha ao verificar.");

    let detalhe = "";
    if (dados.situacao === "sem_linha_base") detalhe = "Nenhuma linha de base registrada para este caminho.";
    else if (dados.situacao === "inalterado") detalhe = "Nenhuma alteração detectada em relação à linha de base.";
    else detalhe = "Alterações detectadas em relação à linha de base registrada.";

    area.innerHTML = `
      <div class="item-achado">
        <span class="pastilha-gravidade ${dados.situacao === 'alterado' ? 'alta' : 'baixa'}">${escaparTexto(dados.situacao)}</span>
        <div><b>${escaparTexto(detalhe)}</b><p>${escaparTexto(dados.caminho)}</p></div>
      </div>
      <div class="alternar-tecnico" id="alternar-tecnico-integridade">Ver dados técnicos completos</div>
      <pre class="bloco-tecnico"></pre>
    `;
    document.getElementById("alternar-tecnico-integridade").addEventListener("click", function () {
      alternarBlocoTecnico(this, dados);
    });
    atualizarEventos();
  } catch (erro) {
    area.innerHTML = `<div class="mensagem-erro">${escaparTexto(erro.message)}</div>`;
  }
}

async function executarRadarRede() {
  const area = document.getElementById("resultado-radar-rede");
  area.innerHTML = '<div class="mensagem-vazia">Inspecionando portas locais…</div>';
  try {
    const resposta = await fetch("/api/radar-rede");
    const dados = await resposta.json();
    if (!dados.disponivel) {
      area.innerHTML = `<div class="mensagem-vazia">${escaparTexto(dados.mensagem)}</div>`;
      return;
    }
    if (!dados.portas.length) {
      area.innerHTML = '<div class="mensagem-vazia">Nenhuma porta em escuta foi encontrada neste dispositivo.</div>';
      return;
    }
    area.innerHTML = `<div class="tabela-portas">${dados.portas.map((porta) => `
      <div class="linha-porta">
        <div>
          <b>${porta.porta}</b> · ${escaparTexto(porta.endereco)}
          <div class="processo">${escaparTexto(porta.processo || "processo não identificado")}${porta.observacao ? " · " + escaparTexto(porta.observacao) : ""}</div>
        </div>
        ${porta.sensivel ? '<span class="badge-gravidade media">sensível</span>' : '<span class="badge-gravidade baixa">comum</span>'}
      </div>
    `).join("")}</div>`;
  } catch (erro) {
    area.innerHTML = `<div class="mensagem-erro">Não foi possível concluir a inspeção local.</div>`;
  }
}

function rotuloAutoteste(identificador) {
  return {
    guardiao_web: "Guardião Web",
    integridade: "Integridade",
    radar_rede: "Radar de Rede",
  }[identificador] || identificador;
}

async function executarValidacao() {
  const area = document.getElementById("resultado-validacao");
  const botao = document.getElementById("botao-executar-validacao");
  botao.disabled = true;
  botao.textContent = "Executando autoteste…";
  area.innerHTML = '<div class="mensagem-vazia">Preparando alvos sintéticos e executando as verificações…</div>';
  try {
    const resposta = await fetch("/api/validacao/executar");
    const dados = await resposta.json();
    const cartoes = Object.values(dados).map((resultado) => {
      const selo = resultado.aprovado === true ? "aprovado" : resultado.aprovado === false ? "reprovado" : "indeterminado";
      const rotuloSelo = resultado.aprovado === true ? "Aprovado" : resultado.aprovado === false ? "Reprovado" : "Indisponível agora";
      const verificacoes = (resultado.verificacoes_confirmadas || [])
        .map((texto) => `<li>${escaparTexto(texto)}</li>`).join("");
      const pendentes = (resultado.verificacoes_nao_confirmadas || [])
        .map((texto) => `<li>${escaparTexto(texto)} — não confirmada</li>`).join("");
      return `
        <div class="cartao-autoteste">
          <header><h4>${escaparTexto(rotuloAutoteste(resultado.identificador))}</h4><span class="selo-resultado ${selo}">${rotuloSelo}</span></header>
          <p>${escaparTexto(resultado.descricao || "")}</p>
          <ul class="lista-verificacoes">${verificacoes}${pendentes}</ul>
        </div>
      `;
    }).join("");
    area.innerHTML = `<div class="grade-autoteste">${cartoes}</div>`;
  } catch (erro) {
    area.innerHTML = '<div class="mensagem-erro">Não foi possível executar o autoteste agora.</div>';
  } finally {
    botao.disabled = false;
    botao.textContent = "Executar autoteste";
  }
}

let categoriaSelecionadaCatalogo = null;
let coberturaSelecionadaCatalogo = null;
let termoBuscaCatalogo = "";
let temporizadorBusca = null;

async function carregarCatalogo() {
  const parametros = new URLSearchParams();
  if (categoriaSelecionadaCatalogo) parametros.set("categoria", categoriaSelecionadaCatalogo);
  if (termoBuscaCatalogo) parametros.set("busca", termoBuscaCatalogo);
  if (coberturaSelecionadaCatalogo) parametros.set("cobertura", coberturaSelecionadaCatalogo);

  const resposta = await fetch(`/api/catalogo?${parametros.toString()}`);
  const dados = await resposta.json();

  const contador = document.getElementById("contador-catalogo");
  if (contador) contador.textContent = `${dados.total} vetores catalogados`;

  const filtros = document.getElementById("filtros-categoria");
  if (filtros && !filtros.dataset.montado) {
    filtros.dataset.montado = "1";
    const categorias = [{ chave: "", rotulo: "Todas" }, ...dados.categorias.map((c) => ({ chave: c.chave, rotulo: c.rotulo }))];
    filtros.innerHTML = categorias
      .map((categoria) => `<button class="filtro-categoria ${categoria.chave === (categoriaSelecionadaCatalogo || "") ? "selecionado" : ""}" data-chave="${categoria.chave}">${escaparTexto(categoria.rotulo)}</button>`)
      .join("") + `<button class="filtro-categoria" data-cobertura="deteccao_ativa">Apenas detecção ativa</button>`;
    filtros.querySelectorAll(".filtro-categoria[data-chave]").forEach((botao) => {
      botao.addEventListener("click", () => {
        categoriaSelecionadaCatalogo = botao.dataset.chave || null;
        filtros.querySelectorAll(".filtro-categoria[data-chave]").forEach((b) => b.classList.remove("selecionado"));
        botao.classList.add("selecionado");
        carregarCatalogo();
      });
    });
    const botaoCobertura = filtros.querySelector("[data-cobertura]");
    botaoCobertura.addEventListener("click", () => {
      coberturaSelecionadaCatalogo = coberturaSelecionadaCatalogo ? null : "deteccao_ativa";
      botaoCobertura.classList.toggle("selecionado", Boolean(coberturaSelecionadaCatalogo));
      carregarCatalogo();
    });
  }

  const tabela = document.getElementById("linhas-catalogo");
  if (!dados.itens.length) {
    tabela.innerHTML = '<div class="mensagem-vazia">Nenhum vetor encontrado para esta busca.</div>';
    return;
  }
  tabela.innerHTML = dados.itens.map((item) => `
    <div class="linha-catalogo">
      <span class="identificador">${item.identificador}</span>
      <span class="nome-ameaca">${escaparTexto(item.nome)}</span>
      <span class="vetor-ameaca">${escaparTexto(item.vetor)}<br><span style="color:var(--texto-fraco)">Mitigação: ${escaparTexto(item.mitigacao)}</span></span>
      <span class="coluna-gravidade">
        <span class="badge-gravidade ${item.gravidade_base}">${item.gravidade_base}</span>
        ${item.cobertura !== "referencia" ? `<span class="rotulo-cobertura ${item.cobertura}">${escaparTexto(ROTULOS_COBERTURA[item.cobertura] || "")}</span>` : ""}
      </span>
    </div>
  `).join("");
}

function configurarBuscaCatalogo() {
  const campo = document.getElementById("campo-busca-catalogo");
  if (!campo) return;
  campo.addEventListener("input", () => {
    termoBuscaCatalogo = campo.value.trim();
    clearTimeout(temporizadorBusca);
    temporizadorBusca = setTimeout(carregarCatalogo, 250);
  });
}

document.addEventListener("DOMContentLoaded", () => {
  const indiceInicial = Number(document.getElementById("estado-inicial").dataset.indice || 0);
  desenharMedidor(indiceInicial);

  document.getElementById("botao-auditoria-web")?.addEventListener("click", executarAuditoriaWeb);
  document.getElementById("botao-auditoria-movel")?.addEventListener("click", executarAuditoriaMovel);
  document.getElementById("botao-criar-linha-base")?.addEventListener("click", criarLinhaBase);
  document.getElementById("botao-verificar-linha-base")?.addEventListener("click", verificarLinhaBase);
  document.getElementById("botao-radar-rede")?.addEventListener("click", executarRadarRede);
  document.getElementById("botao-executar-validacao")?.addEventListener("click", executarValidacao);
  document.getElementById("botao-atualizar-eventos")?.addEventListener("click", () => { atualizarResumo(); atualizarEventos(); });

  configurarZonaDeEnvio();
  configurarBuscaCatalogo();
  carregarCatalogo();
  atualizarResumo();
});
