"use strict";
/* Frame-buster (baseline A7): o GitHub Pages não permite header
   X-Frame-Options; se a página for embutida em iframe de outra origem,
   ela se recusa a renderizar dentro do quadro. */
if (window.top !== window.self) {
  document.documentElement.textContent = "";
  throw new Error("embutido em iframe");
}

var D = window.DADOS;
if (!D || !D.agregados) {
  var erroEl = document.getElementById("estado-erro");
  if (erroEl) {
    erroEl.hidden = false;
    erroEl.textContent = "Erro: os dados do IPVA 2027 não carregaram. Nenhum calendário é afirmado sem a base oficial — recarregue a página para tentar de novo.";
  }
  var carregandoEl = document.querySelector("[data-estado='carregando']");
  if (carregandoEl) carregandoEl.remove();
  // erro já exibido na UI; sem exceção não tratada (console-zero)
} else {
var A = D.agregados;

function esc(valor) {
  return String(valor == null ? "" : valor)
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
}
function brl(valor) {
  if (valor == null) return "—";
  return Number(valor).toLocaleString("pt-BR",
    { style: "currency", currency: "BRL" });
}
function pct(valor) {
  return Number(valor).toLocaleString("pt-BR",
    { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + "%";
}
function dataBr(iso) {
  var p = String(iso).split("-");
  return p.length === 3 ? p[2] + "/" + p[1] + "/" + p[0] : iso;
}
function el(id) { return document.getElementById(id); }

el("versao").textContent = "dataset v" + D.versao;
el("gerado").textContent = "gerado em " + dataBr(D.gerado_em);
el("kpi-confirmadas").textContent = A.ufs_confirmadas;
el("kpi-averificar").textContent = A.ufs_a_verificar;
el("kpi-desconto").textContent = pct(A.desconto_maximo_pct);
el("kpi-parcelas").textContent = A.parcelas_maximo + "x";

/* Gráfico de barras SVG (sem biblioteca, sem requisição externa) */
function barras(itens) {
  var largura = 920, alturaLinha = 34, margemL = 150, margemR = 130;
  var altura = itens.length * alturaLinha + 16;
  var maximo = Math.max.apply(null, itens.map(function (i) {
    return i.valor;
  }).concat([1]));
  var area = largura - margemL - margemR;
  var svg = '<svg viewBox="0 0 ' + largura + " " + altura +
    '" width="100%" role="img" aria-label="Custo efetivo anual de parcelar por cenário">';
  itens.forEach(function (item, idx) {
    var y = 8 + idx * alturaLinha;
    var w = Math.max(2, area * item.valor / maximo);
    svg += '<text x="' + (margemL - 10) + '" y="' + (y + 17) +
      '" text-anchor="end" font-size="13" font-family="Helvetica,Arial,sans-serif">' +
      esc(item.rotulo) + "</text>";
    svg += '<rect x="' + margemL + '" y="' + y + '" width="' + w +
      '" height="22" fill="' + (idx === 0 ? "#111111" : "#d9a404") + '"></rect>';
    svg += '<text x="' + (margemL + w + 8) + '" y="' + (y + 17) +
      '" font-size="13" font-weight="bold" font-family="Helvetica,Arial,sans-serif">' +
      esc(pct(item.valor)) + " a.a.</text>";
  });
  return svg + "</svg>";
}
el("grafico-custo").innerHTML = barras(D.simulacoes.map(function (s) {
  return { rotulo: s.uf + " · " + s.desconto_pct + "%", valor: s.custo_efetivo_anual_pct };
}));

/* Tabela de simulação com filtro e valor do veículo */
var aliquotas = {};
D.estados.forEach(function (e) {
  aliquotas[e.uf] = e.aliquota_passeio_pct === "" ? null
    : Number(e.aliquota_passeio_pct);
});
var filtro = el("filtro-uf");
Object.keys(aliquotas).sort().forEach(function (uf) {
  var op = document.createElement("option");
  op.value = uf; op.textContent = uf;
  filtro.appendChild(op);
});

function renderSimulacao() {
  var uf = filtro.value;
  var valorVeiculo = Number(el("valor-veiculo").value) || 0;
  var erroEl2 = el("estado-erro");
  if (valorVeiculo < 0) {
    erroEl2.hidden = false;
    erroEl2.textContent = "Erro: o valor do veículo não pode ser negativo. Corrija o valor para ver a simulação.";
    return;
  }
  if (erroEl2 && !erroEl2.dataset.dados) erroEl2.hidden = true;
  var linhas = D.simulacoes.filter(function (s) {
    return !uf || s.uf === uf;
  }).map(function (s) {
    var aliq = aliquotas[s.uf];
    var imposto = aliq == null ? null : valorVeiculo * aliq / 100;
    var economia = imposto == null ? null : imposto * s.desconto_pct / 100;
    return "<tr><td>" + esc(s.uf) + "</td><td>" + esc(s.cenario) +
      "</td><td>" + esc(pct(s.desconto_pct)) + "</td><td>" +
      esc(s.n_parcelas) + "x</td><td>" + esc(brl(s.cota_unica)) +
      "</td><td><strong>" + esc(pct(s.custo_efetivo_anual_pct)) +
      " a.a.</strong></td><td>" + esc(brl(imposto)) + "</td><td>" +
      esc(brl(economia)) + "</td></tr>";
  }).join("");
  el("tabela-simulacao").querySelector("tbody").innerHTML = linhas;
}
filtro.addEventListener("change", renderSimulacao);
el("valor-veiculo").addEventListener("input", renderSimulacao);
renderSimulacao();

/* Estados confirmados */
el("tabela-estados").querySelector("tbody").innerHTML =
  D.estados.map(function (e) {
    return "<tr><td>" + esc(e.uf) + "</td><td>" + esc(e.estado) +
      "</td><td>" + esc(e.aliquota_passeio_pct === "" ? "faixa (ver README)"
        : pct(Number(e.aliquota_passeio_pct))) +
      "</td><td>" + esc(pct(Number(e.desconto_avista_pct))) +
      "</td><td>" + esc(e.parcelas_max) + "x</td><td>" +
      esc(dataBr(e.primeiro_vencimento)) + "</td><td>" +
      esc(e.ato_oficial) + "</td></tr>";
  }).join("");

/* Calendário por UF */
var calUf = el("cal-uf");
var ufsCalendario = Object.keys(aliquotas);
(D.a_verificar || []).forEach(function (l) {
  if (l.uf && ufsCalendario.indexOf(l.uf) === -1) ufsCalendario.push(l.uf);
});
ufsCalendario.sort().forEach(function (uf) {
  var op = document.createElement("option");
  op.value = uf; op.textContent = uf;
  calUf.appendChild(op);
});
function renderCalendario() {
  var uf = calUf.value;
  var linhasCal = D.calendario.filter(function (c) { return c.uf === uf; });
  if (!linhasCal.length) {
    el("tabela-calendario").querySelector("tbody").innerHTML =
      '<tr><td colspan="4" data-estado="vazio">Nenhum calendário confirmado para ' + esc(uf) +
      ' ainda — sem data estimada. Escolha outra UF ou volte quando o ato oficial sair.</td></tr>';
    return;
  }
  el("tabela-calendario").querySelector("tbody").innerHTML =
    linhasCal
      .map(function (c) {
        return "<tr><td>" + esc(c.final_placa) + "</td><td>" +
          esc(c.modalidade.replace(/_/g, " ")) + "</td><td>" +
          esc(c.numero_parcela || "—") + "</td><td>" +
          esc(dataBr(c.data)) + "</td></tr>";
      }).join("");
}
calUf.addEventListener("change", renderCalendario);
renderCalendario();

/* A verificar */
el("tabela-averificar").querySelector("tbody").innerHTML =
  D.a_verificar.map(function (l) {
    return "<tr><td>" + esc(l.uf) + "</td><td>" + esc(l.estado) +
      "</td><td>" + esc(l.status.replace(/_/g, " ")) + "</td><td>" +
      esc(l.motivo) + "</td></tr>";
  }).join("");
} // fim do else (dados presentes)
