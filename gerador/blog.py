"""Blog do site da Manu Corretora.

Para publicar um artigo novo: acrescente um dicionário em POSTS (o mais novo primeiro),
com o texto em HTML no campo "corpo". O gerador cria /blog/ (lista) e /blog/<slug>/
(uma página por artigo) e inclui tudo no sitemap.

- "capa": imagem do topo do artigo (foto horizontal)
- "og": imagem de compartilhamento (WhatsApp, Facebook), 1200x630
"""

AUTORA = {"@type": "Person", "name": "Manu", "jobTitle": "Corretora de imóveis (CRECI/SC 54977 F)",
          "url": "https://manucorretora.com.br/sobre/"}

CSS = """
.post-wrap{max-width:780px}
.post-head{padding-block:28px 6px}
.post-kicker{display:inline-block;font-size:.76rem;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:var(--accent-ink)}
.post-head h1{font-size:clamp(1.85rem,4.2vw,2.75rem);line-height:1.12;margin:10px 0 14px;letter-spacing:-.01em}
.post-lead{font-size:1.14rem;line-height:1.6;color:var(--muted);margin:0 0 18px;max-width:62ch}
.post-meta{display:flex;align-items:center;gap:12px;color:var(--muted);font-size:.9rem;line-height:1.45}
.post-meta span{min-width:0}
.post-meta img{flex:none;width:44px;height:44px;border-radius:50%;object-fit:cover;object-position:50% 15%}
.post-meta strong a{color:var(--ink)}
.post-cover{margin:26px 0 8px}
.post-cover img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:20px;background:var(--surface)}
.post-cover figcaption{font-size:.74rem;color:var(--muted);margin-top:6px}
.post-cover figcaption a{color:inherit}
.post{font-size:1.07rem;line-height:1.75;color:var(--ink)}
.post>p,.post li{color:var(--ink)}
.post h2{font-size:clamp(1.35rem,2.8vw,1.7rem);line-height:1.25;margin:44px 0 12px;letter-spacing:-.01em}
.post ul,.post ol{padding-left:22px}
.post li{margin:7px 0}
.post a{color:var(--accent-ink);text-decoration:underline;text-underline-offset:3px}
.post a.btn{text-decoration:none}
.post a.btn-accent{color:var(--on-accent)}
.tldr{background:var(--surface);border-radius:16px;padding:20px 22px;margin:26px 0 8px;border-left:4px solid var(--accent)}
.tldr strong{display:block;font-family:var(--display);font-size:1.05rem;margin-bottom:6px}
.tldr p{margin:0}
/* gráfico de barras */
.chart{border:1px solid var(--line);border-radius:18px;padding:22px 22px 16px;margin:22px 0;background:var(--bg)}
.chart h3{font-size:1rem;margin:0 0 4px}
.chart .sub{font-size:.86rem;color:var(--muted);margin:0 0 18px}
.bar{display:grid;grid-template-columns:92px 1fr 64px;align-items:center;gap:12px;margin:12px 0}
.bar span{font-size:.92rem;color:var(--muted)}
.bar i{display:block;height:14px;border-radius:999px;background:linear-gradient(90deg,var(--brand),#2E5A36)}
.bar.hl i{background:linear-gradient(90deg,var(--accent-ink),var(--accent))}
.bar b{font-family:var(--display);font-size:1.05rem;text-align:right;font-variant-numeric:tabular-nums}
.chart small{display:block;font-size:.78rem;color:var(--muted);margin-top:12px}
/* tabela */
.tbl{border:1px solid var(--line);border-radius:18px;overflow-x:auto;margin:22px 0}
.tbl table{width:100%;border-collapse:collapse;font-size:1rem}
.tbl th,.tbl td{padding:13px 16px;text-align:left;border-bottom:1px solid var(--line)}
.tbl tr:last-child td{border-bottom:0}
.tbl th{background:var(--surface);font-size:.78rem;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.tbl .n{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
.tbl .up{color:#A2552F;font-weight:600}
.post .note{font-size:.86rem;color:var(--muted);margin-top:-8px}
/* destaque */
.callout{display:flex;gap:16px;align-items:flex-start;background:var(--brand);color:#EEE7D8;border-radius:18px;padding:22px 24px;margin:26px 0}
.callout b{font-family:var(--display);font-size:2rem;line-height:1;color:var(--accent-hi);white-space:nowrap}
.callout p{margin:0;color:#EEE7D8}
/* cartões */
.post .cards2,.post .steps2{padding:0}
.cards2{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:20px 0;padding:0;list-style:none}
.cards2 li{background:var(--surface);border-radius:16px;padding:18px 18px 16px;margin:0}
.cards2 strong{display:block;font-family:var(--display);font-size:1.02rem;margin-bottom:4px}
.cards2 span{font-size:.95rem;color:var(--muted);line-height:1.55;display:block}
.steps2{counter-reset:s;list-style:none;padding:0;margin:20px 0;display:grid;gap:12px}
.steps2 li{counter-increment:s;position:relative;border:1px solid var(--line);border-radius:16px;padding:18px 18px 16px 70px;margin:0;background:var(--bg)}
.steps2 li::before{content:counter(s);position:absolute;left:18px;top:16px;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;background:var(--brand);color:var(--accent-hi);font-family:var(--display);font-weight:700}
.steps2 strong{display:block;font-family:var(--display);margin-bottom:2px}
.steps2 span{color:var(--muted);font-size:.97rem;line-height:1.55;display:block}
@media (max-width:620px){.tbl th,.tbl td{padding:11px 10px;font-size:.9rem}.tbl th{font-size:.7rem}.cards2{grid-template-columns:1fr}.bar{grid-template-columns:78px 1fr 56px;gap:10px}.callout{flex-direction:column;gap:8px}.post{font-size:1.03rem}}
.post-cta{margin:44px 0 10px}
.post-src{font-size:.86rem;color:var(--muted);border-top:1px solid var(--line);margin-top:34px;padding-top:16px}
.post-src ul{padding-left:18px}
.post-src a{color:var(--muted)}
/* lista */
.blog-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:22px;padding-block:20px 10px}
.blog-card{display:flex;flex-direction:column;background:var(--bg);border:1px solid var(--line);border-radius:18px;overflow:hidden;color:inherit;text-decoration:none;box-shadow:var(--shadow)}
.blog-card img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover}
.blog-card div{padding:16px 18px 20px}
.blog-card h2{font-size:1.15rem;line-height:1.3;margin:6px 0 8px}
.blog-card p{color:var(--muted);font-size:.94rem;margin:0}
.leia{margin:40px 0 10px;border-top:1px solid var(--line);padding-top:26px}
.leia h2{font-size:1.4rem;margin:0}
.leia .blog-grid{grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:16px;padding-top:16px}
.blog-card h3{font-size:1.02rem;line-height:1.3;margin:6px 0 0}
/* motivos numerados, citação, checklist, quadro do simulador e perguntas frequentes */
.motivo{display:grid;grid-template-columns:56px minmax(0,1fr);gap:4px 16px;border:1px solid var(--line);border-radius:18px;padding:20px 22px 6px;margin:16px 0;background:var(--bg)}
.motivo .mn{display:grid;place-items:center;width:44px;height:44px;border-radius:50%;background:var(--brand);color:var(--accent-hi);font-family:var(--display);font-weight:700;font-size:1.2rem}
.motivo h3{font-size:1.12rem;margin:8px 0 6px}
.motivo p{margin:0 0 12px}
.motivo .pr{color:var(--muted);font-size:.98rem}
.post blockquote{margin:28px 0;padding:4px 0 4px 22px;border-left:4px solid var(--accent);font-family:var(--display);font-size:1.3rem;line-height:1.4;color:var(--ink)}
.post .check{list-style:none;padding:0}
.post .check li{position:relative;padding-left:32px}
.post .check li::before{content:"";position:absolute;left:0;top:5px;width:22px;height:22px;border-radius:50%;background:var(--accent-soft) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%238A6A2E' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m5 12 5 5 9-10'/%3E%3C/svg%3E") center/14px no-repeat}
.simu{display:flex;gap:18px;align-items:center;justify-content:space-between;flex-wrap:wrap;background:var(--surface);border-radius:18px;padding:20px 22px;margin:22px 0}
.simu div{flex:1;min-width:240px}
.simu strong{display:block;font-family:var(--display);font-size:1.1rem;margin-bottom:4px}
.simu p{margin:0;color:var(--muted);font-size:.98rem;line-height:1.6}
.faq details{border:1px solid var(--line);border-radius:14px;padding:16px 18px;margin:10px 0;background:var(--bg)}
.faq summary{cursor:pointer;font-weight:700;list-style:none;display:flex;justify-content:space-between;gap:12px}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";color:var(--accent-ink);font-size:1.3rem;line-height:1}
.faq details[open] summary::after{content:"–"}
.faq details p{margin:10px 0 0;color:var(--muted)}
@media (max-width:620px){.motivo{grid-template-columns:1fr;padding:18px 18px 4px}.post blockquote{font-size:1.15rem}}
"""

CREDITO_JBA = 'Joaçaba (SC). Foto: Suhaibharraka, <a href="https://creativecommons.org/licenses/by-sa/3.0/" target="_blank" rel="noopener">CC BY-SA 3.0</a>, via <a href="https://commons.wikimedia.org/w/index.php?curid=133214067" target="_blank" rel="noopener">Wikimedia Commons</a>'

POSTS = [
    {
        "slug": "itbi-joacaba",
        "titulo": "ITBI em Joaçaba: quanto custa, quem paga e como pagar menos no financiamento",
        "titulo_seo": "ITBI em Joaçaba (SC): alíquota, cálculo e como pagar | Manu Corretora",
        "resumo": "Em Joaçaba, o ITBI é de 2% do valor do imóvel e cai para 1% na parte financiada pelo Sistema Financeiro da Habitação. Veja quem paga, quando pagar, um exemplo em reais e o passo a passo na Prefeitura e no cartório.",
        "lead": "O ITBI é o imposto que você paga à Prefeitura para passar o imóvel para o seu nome, e costuma ser o maior custo da compra depois da entrada. Veja quanto ele custa em Joaçaba, como ele fica mais barato no financiamento e o que fazer para não atrasar a escritura.",
        "kicker": "Custos da compra",
        "data": "2026-12-18",
        "data_br": "18 de dezembro de 2026",
        "capa": "/blog/img/itbi-joacaba.jpg",
        "capa_alt": "ITBI em Joaçaba: 2% do valor do imóvel na compra à vista e 1% na parte financiada pelo SFH. Artigo da Manu, corretora de imóveis em Joaçaba",
        "og": "/blog/img/itbi-joacaba-og.jpg",
        "leitura": "6 min de leitura",
        "keywords": ["ITBI Joaçaba", "ITBI", "imposto de transmissão", "custos para comprar imóvel", "escritura", "registro de imóvel", "financiamento imobiliário", "SFH", "comprar casa em Joaçaba", "comprar apartamento em Joaçaba"],
        "cta_titulo": "Quer saber quanto vai gastar, do ITBI ao registro?",
        "cta_texto": "Me chame. Monto com você a conta completa da compra, com entrada, financiamento, ITBI e cartório, antes de você fechar negócio.",
        "corpo": """
<div class="tldr"><strong>Resposta curta</strong><p>Em Joaçaba, o ITBI é de <strong>2%</strong> do valor do imóvel. Quando a compra é financiada pelo Sistema Financeiro da Habitação (SFH), a parte financiada paga só <strong>1%</strong>, e a entrada, o FGTS e os recursos próprios pagam 2%. Quem paga é o comprador, e a guia precisa estar quitada antes da escritura.</p></div>

<h2>O que é o ITBI</h2>
<p>ITBI é o Imposto sobre a Transmissão de Bens Imóveis. É um imposto municipal, cobrado toda vez que um imóvel muda de dono por compra e venda, permuta ou cessão de direitos. Sem ele pago, o cartório não lavra a escritura e o Registro de Imóveis não passa o imóvel para o seu nome.</p>
<p>Em Joaçaba, as regras estão no Código Tributário do Município (Lei Complementar nº 31/1997), nos artigos 93 a 107, com as mudanças feitas depois por outras leis complementares.</p>

<h2>Qual é a alíquota do ITBI em Joaçaba</h2>
<div class="tbl"><table>
<thead><tr><th>Tipo de compra</th><th class="n">Alíquota</th></tr></thead>
<tbody>
<tr><td>Compra à vista ou com recursos próprios</td><td class="n">2%</td></tr>
<tr><td>Financiamento pelo SFH: parte financiada pelo banco</td><td class="n">1%</td></tr>
<tr><td>Financiamento pelo SFH: entrada, poupança, FGTS e recursos próprios</td><td class="n">2%</td></tr>
<tr><td>Primeiro comprador de imóvel do Sistema Municipal de Habitação</td><td class="n">0,5%</td></tr>
</tbody></table></div>
<p>As alíquotas estão no art. 97 do Código Tributário de Joaçaba. A regra dos recursos próprios a 2% veio com a Lei Complementar nº 377/2018, e a alíquota de 0,5% do programa habitacional do Município, com a Lei Complementar nº 281/2014.</p>
<p class="note">Herval d'Oeste e Luzerna têm leis próprias, com alíquotas e regras que podem ser diferentes. Se o imóvel fica nessas cidades, a conta é feita com a lei de lá.</p>

<h2>Exemplo: quanto custa o ITBI de um imóvel de R$ 400 mil</h2>
<ul class="cards2">
<li><strong>À vista</strong><span>2% de R$ 400.000 = <b>R$ 8.000</b> de ITBI.</span></li>
<li><strong>Financiado pelo SFH</strong><span>R$ 80.000 de entrada e FGTS × 2% = R$ 1.600<br>R$ 320.000 financiados × 1% = R$ 3.200<br>Total: <b>R$ 4.800</b> de ITBI.</span></li>
</ul>
<p>No exemplo, o financiamento pelo SFH reduz o imposto em <strong>R$ 3.200</strong>. É um valor que vale colocar na conta quando você compara pagar à vista com financiar. Para ver a parcela no seu caso, use o <a href="/simulador-financiamento/">simulador de financiamento</a>.</p>
<p>O cálculo usa o valor do imóvel na transmissão, que a Prefeitura confere. Por isso, o valor da guia pode ser um pouco diferente do preço anunciado.</p>

<h2>Sobre qual valor o ITBI é calculado</h2>
<p>A base de cálculo é o valor venal do imóvel no momento da transmissão, segundo a estimativa da Prefeitura. Se o comprador não concordar com o valor, a lei prevê uma avaliação contraditória.</p>
<p>Em 2022, o Superior Tribunal de Justiça decidiu, no Tema 1113, que a base do ITBI é o valor do imóvel em condições normais de mercado, que o valor declarado pelo comprador presume-se verdadeiro e que o Município não pode fixar a base de cálculo de antemão com um valor de referência definido só por ele. Se a avaliação da Prefeitura ficar muito acima do valor real da compra, vale conversar com o setor de tributos e, se for o caso, com um advogado.</p>

<h2>Quem paga o ITBI: comprador ou vendedor?</h2>
<p>Pela lei de Joaçaba, quem paga é o <strong>comprador</strong>. Na cessão de direitos de um compromisso de compra e venda, paga quem cede os direitos, e na permuta cada parte paga sobre o imóvel que recebe. Nada impede que comprador e vendedor combinem outra divisão no contrato, mas, para a Prefeitura, o responsável continua sendo o comprador.</p>

<h2>Quando pagar o ITBI</h2>
<p>Quando a compra é feita por escritura pública, o imposto deve ser pago <strong>antes</strong> da escritura. Quando é feita por instrumento particular, o prazo é de 30 dias da data do contrato.</p>
<p>No financiamento bancário, o contrato do banco tem força de escritura pública e vai direto para o Registro de Imóveis. Mesmo assim, o banco e o cartório pedem a guia do ITBI paga antes do registro.</p>

<h2>Passo a passo do ITBI em Joaçaba</h2>
<ol class="steps2">
<li><strong>Confira o cadastro do imóvel na Prefeitura</strong><span>A Prefeitura pede que o cadastro de IPTU esteja certo antes do ITBI. Se a área construída ou outro dado estiver errado, procure o setor de IPTU primeiro.</span></li>
<li><strong>Peça a matrícula atualizada</strong><span>A certidão de matrícula é pedida no Registro de Imóveis e mostra quem é o dono e se há dívidas ou ônus sobre o imóvel.</span></li>
<li><strong>Faça o pedido do ITBI</strong><span>Na compra à vista, o próprio Tabelionato de Notas faz o cadastro no sistema ITBI Web da Prefeitura. Em imóvel financiado, com obra em andamento, rural ou em área de preservação, o pedido é feito por processo protocolado na Prefeitura.</span></li>
<li><strong>Envie os documentos</strong><span>A matrícula atualizada e os demais documentos vão em formato digital para o e-mail itbi@joacaba.sc.gov.br, depois que a solicitação é gravada.</span></li>
<li><strong>Pague a guia</strong><span>Com a avaliação feita, a Prefeitura emite a guia. Pago o imposto, o cartório lavra a escritura ou o banco segue para o registro.</span></li>
<li><strong>Registre o imóvel</strong><span>O imóvel só é seu de fato depois do registro na matrícula, no Registro de Imóveis.</span></li>
</ol>
<p>Dúvidas sobre o cálculo ou o andamento podem ser tiradas com a Fiscalização de Tributos da Prefeitura de Joaçaba, pelo telefone (49) 3527-8864.</p>

<h2>Outros custos da compra, além do ITBI</h2>
<ul class="check">
<li>Escritura pública no Tabelionato de Notas, na compra à vista;</li>
<li>Registro no Registro de Imóveis, que é o que passa o imóvel para o seu nome;</li>
<li>Certidões do imóvel e do vendedor;</li>
<li>No financiamento: tarifa de avaliação do imóvel e despesas do contrato, que variam de banco para banco.</li>
</ul>
<p>Os valores de cartório seguem tabelas do Estado e crescem conforme o valor do imóvel. Alguns bancos permitem incluir parte dessas despesas no financiamento, por isso vale perguntar na hora da simulação. Um bom costume é reservar algo em torno de 3% a 5% do valor do imóvel para os custos da compra, além da entrada.</p>
<p>Se você quer ter uma ideia dos preços na cidade, veja também <a href="/blog/preco-de-imoveis-em-joacaba/">quanto custa uma casa ou um apartamento em Joaçaba</a>.</p>

<h2>Como eu te ajudo nessa etapa</h2>
<p>A burocracia do ITBI, da escritura e do registro é a parte que mais assusta quem está comprando o primeiro imóvel. No meu atendimento, eu acompanho cada etapa com você: confiro a matrícula, organizo os documentos, faço a ponte com o cartório e com o correspondente bancário e te aviso de cada custo antes, para não ter surpresa no fim.</p>
<p class="note">Este artigo é informativo e não substitui a orientação de um advogado ou do setor de tributos da Prefeitura. As regras citadas são as do Código Tributário de Joaçaba em dezembro de 2026.</p>
""",
        "faq": [
            ("Qual é a alíquota do ITBI em Joaçaba?", "É de 2% do valor do imóvel. Na compra financiada pelo Sistema Financeiro da Habitação, a parte financiada paga 1% e a entrada, o FGTS e os recursos próprios pagam 2%. O primeiro comprador de imóvel do Sistema Municipal de Habitação paga 0,5%."),
            ("Quem paga o ITBI, o comprador ou o vendedor?", "Pela lei de Joaçaba, o comprador. Na cessão de direitos, paga quem cede, e na permuta cada parte paga sobre o imóvel que recebe."),
            ("Quando o ITBI deve ser pago?", "Antes da escritura pública. Em compra por instrumento particular, o prazo é de 30 dias da data do contrato. No financiamento, o banco e o cartório pedem a guia paga antes do registro."),
            ("Quanto custa o ITBI de um imóvel de R$ 400 mil em Joaçaba?", "À vista, R$ 8 mil. Financiado pelo SFH com R$ 80 mil de entrada e R$ 320 mil financiados, R$ 4.800: R$ 1.600 sobre a entrada e R$ 3.200 sobre a parte financiada."),
            ("Como emitir a guia do ITBI em Joaçaba?", "Na compra à vista, o Tabelionato de Notas faz o pedido no sistema ITBI Web da Prefeitura. Em imóvel financiado, com obra em andamento, rural ou em área de preservação, o pedido é feito por processo protocolado na Prefeitura. Os documentos vão para o e-mail itbi@joacaba.sc.gov.br."),
            ("O ITBI pode ser calculado sobre um valor maior que o da compra?", "A Prefeitura avalia o imóvel, mas o STJ decidiu, no Tema 1113, que a base é o valor de mercado, que o valor declarado presume-se verdadeiro e que o Município não pode usar um valor de referência fixado só por ele. Se discordar da avaliação, peça a revisão no setor de tributos."),
        ],
        "fontes": [
            ("Código Tributário de Joaçaba (Lei Complementar nº 31/1997), arts. 93 a 107, versão compilada (Leis.org)", "https://leis.org/municipais/sc/joacaba/lei/lei-complementar/1997/31/lei-complementar-n-31-1997-dispoe-sobre-o-sistema-tributario-municipal-e-institui-normas-gerais-de-direito-tributario-aplicavel-ao-municipio-revogando-a-lei-n-1287"),
            ("Prefeitura de Joaçaba: ITBI Web, carta de serviços", "https://joacaba.sc.gov.br/cartaservicos/detalhe-itbi-web2/"),
            ("IRIB: STJ define base de cálculo para cobrança de ITBI (Tema 1113)", "https://www.irib.org.br/stj-define-base-de-calculo-para-cobranca-de-itbi/"),
            ("Colégio Notarial do Brasil (SP): base de cálculo do ITBI é o valor do imóvel em condições normais de mercado", "https://cnbsp.org.br/2022/03/10/stj-base-de-calculo-do-itbi-e-o-valor-do-imovel-transmitido-em-condicoes-normais-de-mercado-define-primeira-secao/"),
        ],
    },
    {
        "slug": "juntar-entrada-maior-ou-comprar-imovel-agora",
        "titulo": "Juntar uma entrada maior ou comprar o imóvel agora? Faça as contas antes de esperar",
        "titulo_seo": "Juntar entrada maior ou comprar imóvel agora? | Manu Corretora Joaçaba",
        "resumo": "Esperar para juntar uma entrada maior parece uma boa ideia, mas quase sempre o imóvel valoriza mais do que se consegue guardar. Veja a conta em reais, quando vale esperar e como comprar casa, apartamento ou terreno em Joaçaba com a entrada que você já tem.",
        "lead": "Guardar dinheiro por mais um ano para dar uma entrada maior parece prudente. Mas, enquanto a poupança cresce, o preço do imóvel e o aluguel também sobem. Veja a conta em reais, quando faz sentido esperar e como começar com a entrada que você já tem, em Joaçaba e região.",
        "kicker": "Financiamento",
        "data": "2026-12-18",
        "data_br": "18 de dezembro de 2026",
        "atualizado": "2026-12-18",
        "capa": "/blog/img/juntar-entrada-maior-ou-comprar-imovel-agora.jpg",
        "capa_alt": "Juntar uma entrada maior ou comprar o imóvel agora? Em um ano você guarda cerca de R$ 12 mil e o imóvel sobe cerca de R$ 23 mil. Artigo da Manu, corretora de imóveis em Joaçaba",
        "og": "/blog/img/juntar-entrada-maior-ou-comprar-imovel-agora-og.jpg",
        "leitura": "7 min de leitura",
        "keywords": ["entrada do imóvel", "juntar entrada", "financiamento imobiliário", "primeiro imóvel", "casa própria", "comprar apartamento em Joaçaba", "comprar casa em Joaçaba", "terreno", "investimento imobiliário", "FGTS"],
        "cta_titulo": "Posso fazer uma simulação e entender o seu momento. Que tal?",
        "cta_texto": "Me chame: com a sua renda, a entrada e o FGTS, eu te mostro o que já cabe no seu bolso em Joaçaba, Herval d'Oeste e Luzerna.",
        "corpo": """
<div class="tldr"><strong>Resposta curta</strong><p>Na maioria dos casos, esperar para juntar uma entrada maior sai mais caro do que comprar antes. Quem guarda R$ 1.000 por mês junta cerca de R$ 12,5 mil em um ano, enquanto um imóvel de R$ 350 mil, valorizando no ritmo de 2025, sobe cerca de R$ 23 mil, e o aluguel continua sendo pago. Vale esperar quando você ainda não tem reserva de emergência ou quando a parcela não cabe na renda. Nos outros casos, a entrada que você já tem, somada ao FGTS, pode ser suficiente para começar.</p></div>

<p>Esperar para juntar uma entrada maior parece ser uma boa ideia. A lógica é simples: com mais dinheiro na entrada, você financia menos, paga menos juros e tem uma parcela menor. O problema é que essa conta costuma esquecer que o preço do imóvel não fica parado enquanto você guarda. Quase sempre, o imóvel irá valorizar mais do que se pode guardar.</p>

<h2>Por que juntar uma entrada maior parece a melhor escolha</h2>
<p>Não é um raciocínio errado. Uma entrada maior traz vantagens reais no financiamento imobiliário:</p>
<ul class="check">
<li><strong>Parcela menor</strong>, porque o valor financiado é menor.</li>
<li><strong>Menos juros no total</strong>, já que os juros incidem sobre o saldo devedor.</li>
<li><strong>Aprovação de crédito mais fácil</strong>, porque a parcela compromete uma fatia menor da renda.</li>
</ul>
<p>O que muda o resultado é o tempo. Cada mês de espera tem um custo, e ele aparece em três lugares ao mesmo tempo: no preço do imóvel, no valor da entrada exigida e no aluguel.</p>

<h2>A conta em reais: quanto você guarda e quanto o imóvel sobe</h2>
<p>Comparar a taxa da poupança com a valorização dos imóveis engana, porque as duas incidem sobre valores muito diferentes. A poupança rende sobre o que você já guardou; a valorização incide sobre o preço inteiro do imóvel. Veja um exemplo de um ano de espera:</p>
<div class="tbl"><table>
<thead><tr><th>Em 12 meses de espera</th><th class="n">Valor</th></tr></thead>
<tbody>
<tr><td>Você guarda R$ 1.000 por mês, com rendimento da poupança</td><td class="n">+ R$ 12,5 mil</td></tr>
<tr><td>Um imóvel de R$ 350 mil sobe 6,52%, o ritmo de 2025 no FipeZap</td><td class="n up">+ R$ 22,8 mil</td></tr>
<tr><td>A entrada de 20% desse imóvel aumenta</td><td class="n up">+ R$ 4,6 mil</td></tr>
<tr><td>Aluguel de R$ 1.500 por mês, que não volta</td><td class="n up">− R$ 18 mil</td></tr>
</tbody></table></div>
<p class="note">Exemplo ilustrativo. A poupança rende 0,5% ao mês mais a TR quando a Selic está acima de 8,5% ao ano. A valorização real varia por cidade, bairro e tipo de imóvel.</p>
<div class="callout"><b>R$ 12,5 mil</b><p>é o que a pessoa do exemplo juntou em um ano. No mesmo período, o imóvel ficou R$ 22,8 mil mais caro e o aluguel levou R$ 18 mil. A entrada maior chegou, mas o imóvel ficou mais longe.</p></div>
<p>E o aluguel não para de subir: o índice de aluguel residencial do FipeZap acumulou alta de 8,64% em 12 meses até novembro de 2026. Quem espera paga, todo mês, para morar em um imóvel que é de outra pessoa.</p>

<h2>Quanto de entrada você precisa para comprar um imóvel?</h2>
<p>Muita gente acha que precisa de 30% ou 40% do valor do imóvel para começar. Em geral, os bancos financiam de 70% a 80% do valor no financiamento imobiliário tradicional, conforme o banco e a linha de crédito. Em um imóvel de R$ 350 mil, isso significa uma entrada de R$ 70 mil a R$ 105 mil, que pode vir de mais de um lugar:</p>
<ul class="cards2">
<li><strong>Dinheiro guardado</strong><span>O que você já juntou, sem mexer na reserva de emergência.</span></li>
<li><strong>FGTS</strong><span>O saldo do FGTS pode compor a entrada de um imóvel residencial, dentro das regras do fundo.</span></li>
<li><strong>Minha Casa Minha Vida</strong><span>Para famílias com renda de até R$ 13 mil, com juros menores e, nas faixas mais baixas, subsídio que reduz a entrada.</span></li>
<li><strong>Renda somada</strong><span>Casal ou familiares podem compor renda e aumentar o valor que o banco aprova.</span></li>
</ul>
<p>Somando tudo, muita gente descobre que a entrada que já tem é suficiente para um imóvel menor ou em outro bairro, que pode ser o primeiro imóvel e virar a entrada do próximo. Falo mais disso em <a href="/blog/primeiro-imovel-esperar-momento-perfeito/">primeiro imóvel: esperar o momento perfeito custa caro</a>.</p>

<h2>Faça a sua simulação</h2>
<p>A melhor forma de sair da dúvida é colocar os seus números na conta. No simulador do site você informa a renda, a entrada e o FGTS e vê o valor do imóvel que cabe no seu bolso e a parcela estimada.</p>
<div class="simu"><div><strong>Quanto você pode financiar com a entrada que já tem?</strong><p>O <a href="/simulador-financiamento/">simulador de financiamento imobiliário</a> é gratuito e mostra a parcela nos sistemas SAC e Price, comparando Caixa, Banco do Brasil, Santander, Bradesco, Itaú e cooperativas.</p></div><a class="btn btn-accent" href="/simulador-financiamento/">Simular financiamento</a></div>

<h2>Quando vale a pena esperar para juntar mais</h2>
<p>Esperar nem sempre é um erro. Faz sentido adiar a compra do imóvel quando:</p>
<ul>
<li><strong>Você ainda não tem reserva de emergência.</strong> A entrada não deve sair do dinheiro que segura imprevistos.</li>
<li><strong>A parcela não cabe na renda.</strong> Os bancos costumam limitar a parcela a cerca de 30% da renda familiar, e é bom ficar com folga.</li>
<li><strong>Você tem dívidas caras</strong>, como cartão de crédito ou cheque especial, que custam mais do que qualquer valorização.</li>
<li><strong>Os custos da compra não estão cobertos.</strong> ITBI, escritura e registro em cartório quase nunca entram no financiamento. Veja <a href="/blog/itbi-joacaba/">quanto custa o ITBI em Joaçaba</a>.</li>
<li><strong>Você pode mudar de cidade em breve.</strong></li>
</ul>
<p>Fora dessas situações, a pergunta deixa de ser “quanto mais eu preciso juntar?” e passa a ser “qual imóvel já cabe no meu momento?”. Veja também <a href="/blog/vale-a-pena-comprar-imovel-agora/">vale a pena comprar imóvel agora ou esperar?</a></p>

<blockquote>Esperar para juntar uma entrada maior parece uma boa ideia. Mas, quase sempre, o imóvel irá valorizar mais do que se pode guardar.</blockquote>

<h2>Casa, apartamento ou terreno: o que a sua entrada já compra em Joaçaba</h2>
<p>Os preços em Joaçaba, Herval d'Oeste e Luzerna variam muito de um bairro para outro, e é justamente aí que a entrada que você já tem pode render mais:</p>
<ul class="cards2">
<li><strong>Apartamento</strong><span>Costuma ter preço de entrada mais baixo nos bairros centrais e boa procura para aluguel, o que também serve a quem pensa em investimento imobiliário. Veja os <a href="/apartamentos-a-venda/">apartamentos à venda</a>.</span></li>
<li><strong>Casa</strong><span>Mais espaço e quintal, muitas vezes com preço menor em bairros em desenvolvimento. Veja as <a href="/casas-a-venda/">casas à venda</a>.</span></li>
<li><strong>Terreno</strong><span>Exige menos entrada hoje e permite construir por etapas. Veja os <a href="/terrenos-a-venda/">terrenos à venda</a>.</span></li>
<li><strong>Cidades vizinhas</strong><span>Preços diferentes e acesso rápido a Joaçaba: <a href="/imoveis-em-herval-doeste/">imóveis em Herval d'Oeste</a> e <a href="/imoveis-em-luzerna/">em Luzerna</a>.</span></li>
</ul>
<p>Para comparar valores, veja <a href="/blog/preco-de-imoveis-em-joacaba/">quanto custa uma casa ou um apartamento em Joaçaba</a>, com faixas de preço atualizadas.</p>

<h2>Uma simulação com a corretora antes de decidir</h2>
<p>Posso fazer uma simulação e entender melhor o seu momento atual. Como corretora de imóveis em Joaçaba, eu olho a sua renda, a entrada, o FGTS e os seus planos, mostro os imóveis que já cabem nesse orçamento e acompanho a negociação, o financiamento e a documentação até a entrega das chaves, em Joaçaba, Herval d'Oeste, Luzerna e região.</p>
<p>Quer ver o que está disponível agora? Confira os <a href="/imoveis-em-joacaba/">imóveis à venda em Joaçaba</a>.</p>
""",
        "faq": [
            ('Comprar imóvel na planta exige uma entrada menor?', 'Em geral, sim: na compra na planta, a construtora costuma parcelar a entrada durante a obra, e o financiamento começa na entrega das chaves. Antes de assinar, confira na matrícula o registro da incorporação e o prazo de entrega no contrato. A Manu, corretora de imóveis em Joaçaba, ajuda a comparar imóveis na planta e prontos.'),
            ("Vale a pena esperar para juntar uma entrada maior?", "Na maioria dos casos, não. Em um ano, quem guarda R$ 1.000 por mês junta cerca de R$ 12,5 mil, enquanto um imóvel de R$ 350 mil, valorizando 6,52% como em 2025 no Índice FipeZap, sobe cerca de R$ 22,8 mil. Vale esperar se você não tem reserva de emergência, tem dívidas caras ou a parcela não cabe na renda."),
            ("Quanto de entrada preciso para financiar um imóvel?", "Em geral, os bancos financiam de 70% a 80% do valor do imóvel no financiamento tradicional, então a entrada fica entre 20% e 30%. Dinheiro guardado, FGTS e, no Minha Casa Minha Vida, o subsídio podem compor esse valor."),
            ("Posso usar o FGTS na entrada do imóvel?", "Sim, dentro das regras do fundo: em geral, é preciso somar três anos de trabalho com carteira assinada, não ter outro imóvel residencial na cidade onde mora ou trabalha e não ter financiamento ativo pelo Sistema Financeiro da Habitação."),
            ("Uma entrada maior diminui a parcela do financiamento?", "Sim. Com uma entrada maior, o valor financiado e os juros diminuem. Mas, enquanto você junta, o preço do imóvel e o aluguel também sobem, por isso é importante simular as duas situações antes de decidir."),
            ("Como saber quanto posso financiar em Joaçaba?", "Use o simulador de financiamento do site da Manu, informando a renda, a entrada e o FGTS. Para uma análise completa, a Manu, corretora de imóveis em Joaçaba (CRECI/SC 54977 F), faz a simulação com você e mostra os imóveis que cabem no seu orçamento."),
        ],
        "fontes": [
            ("Preços de imóveis sobem 6,52% em 2025, mostra FipeZAP (InfoMoney)", "https://www.infomoney.com.br/?p=3162261"),
            ("Aluguel residencial sobe 8,64% em 12 meses e perde força em novembro (BP Money)", "https://bpmoney.com.br/economia/aluguel-residencial-sobe-864-12-meses-perde-forca-novembro/"),
            ("Preço de imóveis residenciais volta a desacelerar em novembro, diz FipeZap (Portas)", "https://portas.com.br/noticias/preco-de-imoveis-residenciais-volta-a-desacelerar-em-novembro-e-indica-alta-anual-menor-do-que-em-2025-diz-fipezap/"),
            ("Regra de rendimento da poupança (calculacentro, dados do Banco Central)", "https://calculacentro.com/indices/poupanca"),
            ("Caixa: perguntas frequentes sobre novos financiamentos habitacionais", "https://www.caixa.gov.br/voce/habitacao/perguntas-frequentes-novos-financiamentos/Paginas/default.aspx"),
            ("Faixa 4 do Minha Casa Minha Vida (MySide)", "https://myside.com.br/guia-imoveis/faixa-4-minha-casa-minha-vida"),
        ],
    },
    {
        "slug": "casa-propria-promessa-de-ano-novo",
        "titulo": "Prometeu comprar a casa própria este ano? Ainda há tempo de começar",
        "titulo_seo": "Casa própria: ainda dá tempo de começar a comprar este ano | Manu Corretora Joaçaba",
        "resumo": "A promessa do Réveillon foi comprar a casa própria? Veja o que dá para fazer ainda em dezembro: simular o financiamento, organizar FGTS e documentos e escolher entre casa, apartamento ou terreno em Joaçaba e região.",
        "lead": "O ano está terminando, mas a promessa de comprar a casa própria não precisa ir para a lista de 2027. Veja um plano simples, em cinco passos, para começar agora a busca pelo seu primeiro imóvel em Joaçaba, Herval d'Oeste e Luzerna, sem agir por impulso.",
        "kicker": "Primeiro imóvel",
        "data": "2026-12-11",
        "data_br": "11 de dezembro de 2026",
        "atualizado": "2026-12-18",
        "capa": "/blog/img/casa-propria-promessa-de-ano-novo.jpg",
        "capa_alt": "Casa própria: ainda há tempo de começar. Artigo da Manu, corretora de imóveis em Joaçaba",
        "og": "/blog/img/casa-propria-promessa-de-ano-novo-og.jpg",
        "leitura": "6 min de leitura",
        "keywords": ["casa própria", "primeiro imóvel", "comprar casa em Joaçaba", "financiamento imobiliário", "FGTS", "Minha Casa Minha Vida", "apartamento", "terreno", "investimento imobiliário"],
        "cta_titulo": "Não se desconcentre: ainda há tempo.",
        "cta_texto": "Me chame. Será um prazer entender o seu momento e te ajudar a começar o quanto antes a busca pela sua casa própria.",
        "corpo": """
<div class="tldr"><strong>Resposta curta</strong><p>Ainda dá tempo. Em dezembro você pode simular o financiamento, organizar documentos e FGTS, definir o tipo de imóvel e começar as visitas. Como a compra financiada costuma levar de algumas semanas a dois ou três meses entre a escolha e a assinatura, quem começa agora pode entrar em 2027 com a casa própria encaminhada, e não só com a mesma promessa.</p></div>

<p>No último Réveillon, você prometeu que este ano compraria a casa própria. Talvez o ano tenha passado rápido, os planos tenham mudado ou a decisão tenha ficado para “depois que as coisas se acalmarem”. É normal. Mas não se desconcentre: ainda há tempo, e o primeiro passo é mais simples do que parece.</p>
<p>Comprar um imóvel não acontece em um dia. É uma sequência de decisões pequenas: saber quanto você pode pagar, escolher entre casa, apartamento ou terreno, visitar, negociar e financiar. Começar qualquer uma delas ainda este mês já tira a promessa do papel.</p>

<h2>Por que a compra da casa própria fica sempre para o ano que vem</h2>
<p>Quase ninguém deixa de comprar o primeiro imóvel por falta de vontade. Os motivos mais comuns são outros:</p>
<ul>
<li><strong>Não saber por onde começar.</strong> Sem saber quanto pode financiar, a pessoa não sabe nem que imóveis procurar.</li>
<li><strong>Esperar o momento perfeito.</strong> Juros menores, preço menor, mais dinheiro guardado. Enquanto isso, os imóveis valorizaram 19,4% no Brasil desde 2024, segundo o FipeZap. Explico em <a href="/blog/primeiro-imovel-esperar-momento-perfeito/">primeiro imóvel: esperar o momento perfeito custa caro</a>.</li>
<li><strong>Achar que precisa do imóvel dos sonhos.</strong> O primeiro imóvel pode ser um degrau: o que cabe no orçamento agora e vira entrada para o próximo.</li>
<li><strong>Medo da burocracia.</strong> Documentos, banco, cartório. Com acompanhamento, cada etapa tem prazo e responsável.</li>
</ul>

<h2>O que dá para fazer ainda em dezembro: plano em 5 passos</h2>
<ol class="steps2">
<li><strong>Descubra quanto você pode financiar</strong><span>Com a renda familiar, a entrada e o FGTS, você já tem uma faixa de preço realista. Os bancos costumam limitar a parcela a cerca de 30% da renda.</span></li>
<li><strong>Organize documentos e FGTS</strong><span>Documento com foto, comprovantes de renda e de estado civil e o extrato do FGTS. Com isso em mãos, a análise de crédito anda mais rápido.</span></li>
<li><strong>Escolha o tipo de imóvel e os bairros</strong><span>Casa, apartamento ou terreno? Pense na rotina de trabalho e escola, na garagem e no espaço que a família vai precisar nos próximos anos.</span></li>
<li><strong>Visite e compare imóveis parecidos</strong><span>Compare imóveis do mesmo tipo e no mesmo bairro, confira a matrícula e o estado de conservação. Imóvel sem escritura, com construção não averbada ou de herança ainda em inventário exige cuidado: o banco só financia com a documentação regularizada.</span></li>
<li><strong>Peça a aprovação de crédito</strong><span>Com o imóvel escolhido, o banco faz a análise e a avaliação. Depois vêm o contrato, a assinatura e o registro em cartório.</span></li>
</ol>
<p>Nem todo mundo vai fazer os cinco passos em dezembro, e tudo bem. Fazer os dois primeiros já muda o ponto de partida de 2027.</p>

<h2>Simule o financiamento da casa própria em poucos minutos</h2>
<p>O passo 1 dá para fazer agora, do celular. No simulador do site você informa a renda, a entrada e o FGTS e vê uma estimativa do valor do imóvel e da parcela.</p>
<div class="simu"><div><strong>Quanto você pode financiar?</strong><p>O <a href="/simulador-financiamento/">simulador de financiamento imobiliário</a> é gratuito e mostra a parcela nos sistemas SAC e Price, comparando Caixa, Banco do Brasil, Santander, Bradesco, Itaú e cooperativas.</p></div><a class="btn btn-accent" href="/simulador-financiamento/">Simular financiamento</a></div>

<h2>Casa, apartamento ou terreno: qual é o primeiro imóvel certo?</h2>
<ul class="cards2">
<li><strong>Casa</strong><span>Mais espaço, quintal e liberdade para ampliar. Veja as <a href="/casas-a-venda/">casas à venda em Joaçaba e região</a>.</span></li>
<li><strong>Apartamento</strong><span>Mais segurança, menos manutenção e, muitas vezes, localização mais central. Veja os <a href="/apartamentos-a-venda/">apartamentos à venda</a>.</span></li>
<li><strong>Terreno</strong><span>Entrada menor e a chance de construir no seu ritmo. Veja os <a href="/terrenos-a-venda/">terrenos à venda</a> e lembre de incluir a obra na conta.</span></li>
<li><strong>Cidades vizinhas</strong><span>Preços diferentes e acesso rápido a Joaçaba: veja <a href="/imoveis-em-herval-doeste/">imóveis em Herval d'Oeste</a> e <a href="/imoveis-em-luzerna/">em Luzerna</a>.</span></li>
</ul>
<p>Para ter uma referência de valores antes de visitar, veja <a href="/blog/preco-de-imoveis-em-joacaba/">quanto custa uma casa ou um apartamento em Joaçaba</a>, com faixas de preço por bairro atualizadas.</p>

<h2>FGTS e Minha Casa Minha Vida: ajudas que muita gente não usa</h2>
<p>Muita gente adia a compra do primeiro imóvel sem saber que já tem parte da entrada guardada:</p>
<ul class="check">
<li><strong>FGTS na entrada.</strong> O saldo do FGTS pode ajudar na entrada ou amortizar o financiamento de um imóvel residencial, dentro das regras do fundo (tempo de trabalho com carteira assinada e não ter outro imóvel na cidade, entre outras).</li>
<li><strong>Minha Casa Minha Vida.</strong> Em 2026 o programa atende famílias com renda de até R$ 13 mil por mês. As faixas mais baixas têm subsídio, e a faixa 4 financia imóveis de até R$ 600 mil com juros abaixo dos de mercado.</li>
<li><strong>Renda somada.</strong> Casais e familiares podem compor renda para aumentar o valor financiado.</li>
</ul>
<p class="note">As regras do FGTS e do Minha Casa Minha Vida mudam com frequência. Confirme as condições do seu caso no banco antes de fechar negócio.</p>

<h2>Quanto tempo leva para comprar um imóvel financiado?</h2>
<p>Depende da documentação, do imóvel e da fila do banco. Em geral, entre a escolha do imóvel e a assinatura do contrato, o processo leva de algumas semanas a dois ou três meses: análise de crédito, avaliação do imóvel pelo engenheiro do banco, análise jurídica, assinatura e registro em cartório. A assinatura do contrato na Caixa, por exemplo, é feita na agência. Antes do registro, é preciso pagar o ITBI: veja <a href="/blog/itbi-joacaba/">quanto custa o ITBI em Joaçaba</a>.</p>
<p>Por isso começar em dezembro faz diferença: quem deixa para pensar no assunto depois das festas só começa a visitar em fevereiro. Quem começa agora pode estar com as chaves na mão no início de 2027.</p>

<blockquote>Não se desconcentre. Ainda há tempo.</blockquote>

<h2>E se o objetivo for investir em imóveis?</h2>
<p>A promessa também vale para quem quer começar a investir em imóveis. Um apartamento perto do Centro, da Unoesc ou de serviços costuma ter boa procura para aluguel em Joaçaba, e um terreno bem localizado pode valorizar com o crescimento do bairro. O cuidado é o mesmo: fazer as contas do custo total, do aluguel esperado e da liquidez antes da proposta.</p>

<h2>Comece com uma corretora de imóveis em Joaçaba ao seu lado</h2>
<p>Eu te ajudo a começar o quanto antes. Como corretora de imóveis em Joaçaba, faço o diagnóstico do seu momento, mostro imóveis da minha carteira e de imobiliárias parceiras e acompanho a negociação, o financiamento e a documentação até a entrega das chaves, em Joaçaba, Herval d'Oeste, Luzerna e região.</p>
<p>Quer ver o que está disponível agora? Confira os <a href="/imoveis-em-joacaba/">imóveis à venda em Joaçaba</a>.</p>
""",
        "faq": [
            ('Posso financiar um imóvel sem escritura ou de herança em Joaçaba?', 'Só depois de regularizado. O banco exige a matrícula em ordem no Registro de Imóveis: imóvel sem escritura pode precisar de usucapião, e imóvel de herança depende do inventário concluído (ou de alvará judicial) e da concordância dos herdeiros. A Manu, corretora de imóveis em Joaçaba, confere a documentação antes da proposta.'),
            ("Ainda dá tempo de comprar a casa própria este ano?", "Dá para começar. Em dezembro você pode simular o financiamento, organizar documentos e FGTS e visitar imóveis. Como a compra financiada leva de algumas semanas a dois ou três meses até a assinatura, quem começa agora pode receber as chaves no início do ano seguinte."),
            ("Qual é o primeiro passo para comprar o primeiro imóvel?", "Descobrir quanto você pode financiar. Com a renda familiar, a entrada e o saldo do FGTS, o simulador de financiamento do site da Manu mostra uma estimativa do valor do imóvel e da parcela."),
            ("Posso usar o FGTS para comprar a casa própria?", "Sim, dentro das regras do fundo. Em geral, é preciso somar três anos de trabalho com carteira assinada, não ter outro imóvel residencial na cidade onde mora ou trabalha e não ter financiamento ativo pelo Sistema Financeiro da Habitação. Confirme as condições do seu caso no banco."),
            ("Quem pode financiar pelo Minha Casa Minha Vida em 2026?", "Famílias com renda mensal de até R$ 13 mil, divididas em quatro faixas. As faixas mais baixas têm subsídio, e a faixa 4 financia imóveis de até R$ 600 mil com juros abaixo dos de mercado."),
            ("É melhor comprar casa, apartamento ou terreno como primeiro imóvel?", "Depende da rotina e do orçamento. A casa oferece mais espaço, o apartamento costuma ter mais segurança e menos manutenção, e o terreno tem entrada menor, mas exige planejar a obra. A Manu ajuda a comparar as opções em Joaçaba, Herval d'Oeste e Luzerna."),
        ],
        "fontes": [
            ("Caixa: perguntas frequentes sobre novos financiamentos habitacionais", "https://www.caixa.gov.br/voce/habitacao/perguntas-frequentes-novos-financiamentos/Paginas/default.aspx"),
            ("Faixa 4 do Minha Casa Minha Vida: renda até R$ 13 mil e imóveis até R$ 600 mil (MySide, abril de 2026)", "https://myside.com.br/guia-imoveis/faixa-4-minha-casa-minha-vida"),
            ("Guia Minha Casa Minha Vida 2026: regras, valores e quem pode participar (Itatiaia)", "https://www.itatiaia.com.br/economia/negocios/guia-minha-casa-minha-vida-2026-regras-valores-e-quem-pode-participar/"),
            ("Prazo de liberação do financiamento imobiliário (MySide)", "https://myside.com.br/guia-imoveis/tempo-liberacao-dinheiro-financiamento-imobiliario"),
            ("Fipe: Índice FipeZap residencial de venda, informe de setembro de 2026 (PDF)", "https://downloads.fipe.org.br/indices/fipezap/fipezap-202609-residencial-venda.pdf"),
        ],
    },
    {
        "slug": "primeiro-imovel-esperar-momento-perfeito",
        "titulo": "Primeiro imóvel: esperar o momento perfeito pode ter custado mais de 19% do seu dinheiro",
        "titulo_seo": "Primeiro imóvel: esperar o momento perfeito custa caro | Manu Corretora Joaçaba",
        "resumo": "Os imóveis valorizaram 19,4% no Brasil desde 2024, segundo o FipeZap. Entenda por que o primeiro imóvel não precisa ser o dos sonhos, como comprar por etapas e como começar a buscar imóveis em Joaçaba, Herval d'Oeste e Luzerna, para morar ou investir.",
        "lead": "De janeiro de 2024 a setembro de 2026, o preço médio dos imóveis subiu 19,4% no Brasil. Veja o que isso significa para quem está indeciso, por que o primeiro imóvel pode ser um degrau e como planejar a compra em Joaçaba e região sem agir por impulso.",
        "kicker": "Comprar imóvel",
        "data": "2026-11-27",
        "data_br": "27 de novembro de 2026",
        "atualizado": "2026-12-18",
        "capa": "/blog/img/primeiro-imovel-esperar-momento-perfeito.jpg",
        "capa_alt": "Primeiro imóvel: esperar o momento perfeito custou mais de 19% desde 2024. Artigo da Manu, corretora de imóveis em Joaçaba",
        "og": "/blog/img/primeiro-imovel-esperar-momento-perfeito-og.jpg",
        "leitura": "7 min de leitura",
        "cta_titulo": "O momento perfeito é você quem faz.",
        "cta_texto": "Para morar ou para investir, me chame: será um prazer entender o seu momento e te ajudar a começar o quanto antes.",
        "corpo": """
<div class="tldr"><strong>Resposta curta</strong><p>Quem adiou a compra de um imóvel desde 2024 viu os preços subirem 19,4% em média no Brasil, segundo o Índice FipeZap. O primeiro imóvel não precisa ser o dos sonhos: pode ser o que cabe no seu orçamento agora e funcionar como um degrau para o próximo. Com planejamento, sem agir por impulso, comprar antes costuma custar menos do que esperar.</p></div>

<p>Você possivelmente perdeu mais de 19% do seu dinheiro desde 2024. Não porque fez um mau negócio, mas porque não fez nenhum. Se você está indeciso sobre comprar um imóvel, este foi o acumulado da valorização imobiliária média no período: o mesmo imóvel que você olhou no começo de 2024 hoje custa, em média, quase um quinto a mais.</p>

<h2>Valorização imobiliária desde 2024: os números</h2>
<p>O Índice FipeZap acompanha o preço de venda de imóveis residenciais em 56 cidades brasileiras e é a principal referência de preços do mercado imobiliário no país. Nos últimos três períodos, todos fecharam em alta:</p>
<div class="chart" role="img" aria-label="Valorização dos imóveis residenciais no Brasil: 7,73% em 2024, 6,52% em 2025 e 4,04% de janeiro a setembro de 2026">
  <h3>Alta do preço médio dos imóveis residenciais</h3>
  <p class="sub">Brasil, Índice FipeZap de venda</p>
  <div class="bar"><span>2024</span><i style="width:100%"></i><b>7,73%</b></div>
  <div class="bar"><span>2025</span><i style="width:84%"></i><b>6,52%</b></div>
  <div class="bar hl"><span>2026*</span><i style="width:52%"></i><b>4,04%</b></div>
  <small>*De janeiro a setembro de 2026. Fonte: Fipe, Índice FipeZap.</small>
</div>
<div class="callout"><b>19,4%</b><p>é a valorização acumulada de janeiro de 2024 a setembro de 2026. Os percentuais não se somam simplesmente (7,73 + 6,52 + 4,04 = 18,29): cada alta incide sobre um preço que já tinha subido, por isso o acumulado é maior.</p></div>
<p>Na prática, um imóvel de <strong>R$ 350 mil</strong> no início de 2024 passaria a valer cerca de R$ 377 mil no fim de 2024, R$ 401,6 mil no fim de 2025 e <strong>R$ 417,9 mil</strong> em setembro de 2026. São quase <strong>R$ 68 mil a mais</strong> para comprar o mesmo imóvel, um valor que, em muitos casos, supera a entrada que a pessoa estava juntando.</p>
<p class="note">Simulação ilustrativa com a média nacional do FipeZap. A valorização real varia por cidade, bairro e tipo de imóvel.</p>

<h2>E em Joaçaba, Herval d'Oeste e Luzerna?</h2>
<p>Joaçaba e as cidades vizinhas do Meio-Oeste catarinense não entram no FipeZap, que acompanha capitais e cidades maiores. Os números nacionais mostram a tendência, mas o preço de um imóvel aqui depende do bairro, do tipo, da garagem e do estado de conservação. Para ter uma referência local, veja <a href="/blog/preco-de-imoveis-em-joacaba/">quanto custa uma casa ou um apartamento em Joaçaba</a>, com faixas de preço atualizadas pelos imóveis à venda.</p>
<p>O que se vê no dia a dia é uma procura firme por imóveis bem localizados, prontos para morar e com documentação em dia, tanto de famílias da região quanto de quem chega para trabalhar ou estudar em Joaçaba, sede da Unoesc e polo de comércio e serviços do Meio-Oeste.</p>

<h2>O primeiro imóvel não precisa ser o imóvel dos seus sonhos</h2>
<p>Um dos motivos mais comuns para adiar a compra é esperar juntar dinheiro para o imóvel ideal: a casa com quintal, o apartamento com duas suítes, o bairro preferido. O problema é que, enquanto a poupança cresce, o preço do imóvel dos sonhos também cresce.</p>
<p>O primeiro imóvel deve ser o que está <strong>ao seu alcance agora</strong>. Um apartamento menor, uma casa em um bairro em desenvolvimento ou um imóvel que precisa de pequenos ajustes podem ser o ponto de partida. Ele para de pagar aluguel para os outros, começa a construir patrimônio e acompanha a valorização do mercado.</p>
<ul class="cards2">
<li><strong>Para de pagar aluguel</strong><span>A parcela do financiamento vai para um patrimônio seu, e não para o de outra pessoa.</span></li>
<li><strong>Entra na valorização</strong><span>Quem já tem um imóvel acompanha a alta dos preços em vez de correr atrás dela.</span></li>
<li><strong>Vira a próxima entrada</strong><span>Ao vender ou dar o imóvel como parte do pagamento, você chega ao próximo com mais capital.</span></li>
<li><strong>Ganha histórico de crédito</strong><span>Um financiamento em dia melhora o relacionamento com o banco para a próxima compra.</span></li>
</ul>

<h2>Não é sobre agir por impulso</h2>
<p>Comprar antes não significa comprar sem planejamento financeiro. Você vai conquistar o imóvel dos sonhos, sim, mesmo sem agir por impulso. O ponto de partida é saber com clareza quanto você pode pagar:</p>
<ul class="check">
<li><strong>Reserva de emergência separada da entrada.</strong> O dinheiro da entrada não deve ser o mesmo que segura imprevistos.</li>
<li><strong>Parcela que cabe no mês.</strong> Os bancos costumam limitar a parcela do financiamento imobiliário a cerca de 30% da renda familiar.</li>
<li><strong>Entrada, FGTS e Minha Casa Minha Vida.</strong> Em geral, o financiamento cobre até 80% do valor do imóvel, e o FGTS pode ajudar na entrada, dentro das regras do fundo. Para renda familiar de até R$ 13 mil, o Minha Casa Minha Vida tem juros menores.</li>
<li><strong>Custos além do preço.</strong> ITBI, escritura e registro precisam entrar na conta desde o começo. Em Joaçaba, o ITBI é de 2%, e cai para 1% na parte financiada pelo SFH: veja <a href="/blog/itbi-joacaba/">como calcular o ITBI</a>.</li>
</ul>
<p>Para ter uma ideia rápida do valor do imóvel e da parcela, use o <a href="/simulador-financiamento/">simulador de financiamento imobiliário</a> do site. Se a promessa de comprar a casa própria ficou para trás este ano, veja <a href="/blog/casa-propria-promessa-de-ano-novo/">o que ainda dá para fazer em dezembro</a>.</p>

<h2>Conquistar por etapas: como funciona na prática</h2>
<p>A maioria das pessoas não compra o imóvel definitivo de primeira. Conquista por etapas, e isso é uma estratégia, não um fracasso.</p>
<ol class="steps2">
<li><strong>Organize a base</strong><span>Reserva de emergência, entrada, FGTS disponível e uma parcela que caiba no orçamento sem apertar.</span></li>
<li><strong>Compre o imóvel possível</strong><span>Escolha o melhor imóvel dentro desse limite, priorizando localização e documentação em dia, que são o que mais protege a revenda.</span></li>
<li><strong>Deixe o tempo trabalhar</strong><span>Enquanto você paga as parcelas, o saldo devedor cai e o imóvel tende a valorizar.</span></li>
<li><strong>Dê o próximo passo</strong><span>Com mais capital acumulado, o imóvel atual vira parte da entrada do próximo, mais perto do imóvel dos sonhos.</span></li>
</ol>

<h2>Esperar o momento perfeito significa perder dinheiro</h2>
<p>No mercado imobiliário, o momento perfeito raramente chega avisando. Quem espera os juros caírem, os preços baixarem ou a vida “se organizar” costuma enfrentar três custos ao mesmo tempo:</p>
<ul>
<li><strong>A valorização:</strong> o imóvel que você quer fica mais caro a cada ano, como mostram os números do FipeZap.</li>
<li><strong>O aluguel:</strong> quem aluga segue pagando todo mês, e o aluguel também sobe. O índice de aluguel residencial do FipeZap acumulou alta de 7,11% de janeiro a setembro de 2026.</li>
<li><strong>A oportunidade:</strong> os imóveis com melhor relação entre preço e localização são vendidos primeiro, muitas vezes antes de serem anunciados.</li>
</ul>
<p>Isso não quer dizer que ninguém deve esperar. Se você não tem reserva, está com dívidas caras ou pode mudar de cidade em breve, adiar é sensato. Veja quando faz sentido em <a href="/blog/vale-a-pena-comprar-imovel-agora/">vale a pena comprar imóvel agora ou esperar?</a> O erro é esperar sem um plano e sem saber pelo quê.</p>

<blockquote>Para morar ou para investir, o momento perfeito é você quem faz.</blockquote>

<h2>Para morar ou para investir em imóveis em Joaçaba e região</h2>
<ul class="cards2">
<li><strong>Para morar</strong><span>Defina os bairros que fazem sentido para a sua rotina de trabalho e escola. Veja as <a href="/casas-a-venda/">casas à venda em Joaçaba</a>, os <a href="/apartamentos-a-venda/">apartamentos à venda</a> e os <a href="/terrenos-a-venda/">terrenos</a> para construir.</span></li>
<li><strong>Para investir</strong><span>Imóveis bem localizados, perto do Centro, de universidades e de serviços, costumam ter boa procura para aluguel. Considere também <a href="/imoveis-em-herval-doeste/">imóveis em Herval d'Oeste</a> e <a href="/imoveis-em-luzerna/">imóveis em Luzerna</a>, com preços diferentes e acesso rápido a Joaçaba.</span></li>
</ul>
<p>Em qualquer caso, compare imóveis parecidos no mesmo bairro, confira a matrícula e as certidões e faça as contas do custo total antes da proposta.</p>

<h2>Comprar imóvel em Joaçaba com uma corretora ao seu lado</h2>
<p>Eu estou aqui para te ajudar a começar o quanto antes. Como corretora de imóveis em Joaçaba, faço o diagnóstico do seu momento, apresento imóveis da minha carteira e de imobiliárias parceiras e acompanho a negociação, o financiamento e a documentação até a entrega das chaves, em Joaçaba, Herval d'Oeste, Luzerna e região.</p>
<p>Quer ver o que está disponível agora? Confira os <a href="/imoveis-em-joacaba/">imóveis à venda em Joaçaba</a>.</p>
""",
        "faq": [
            ("Quanto os imóveis valorizaram desde 2024?", "Segundo o Índice FipeZap, o preço médio de venda dos imóveis residenciais no Brasil subiu 7,73% em 2024, 6,52% em 2025 e 4,04% de janeiro a setembro de 2026. No acumulado do período, a alta foi de 19,4%."),
            ("O primeiro imóvel precisa ser o imóvel dos sonhos?", "Não. O primeiro imóvel pode ser o que cabe no seu orçamento agora. Ele para o gasto com aluguel, acompanha a valorização e pode servir de entrada para o próximo imóvel, mais perto do que você sonha."),
            ("Vale a pena esperar os preços dos imóveis caírem?", "Nos últimos anos, os preços subiram acima da inflação. Esperar faz sentido se você não tem reserva de emergência, tem dívidas caras ou pode mudar de cidade. Sem esses motivos, esperar costuma significar pagar mais pelo mesmo imóvel e seguir pagando aluguel."),
            ("Quanto da renda posso comprometer com o financiamento imobiliário?", "Os bancos costumam limitar a parcela a cerca de 30% da renda familiar. O simulador de financiamento do site da Manu ajuda a estimar a parcela e o valor do imóvel com a sua renda, a entrada e o FGTS."),
            ("A Manu atende imóveis em Herval d'Oeste e Luzerna?", "Sim. A Manu é corretora de imóveis (CRECI/SC 54977 F) e atende compra e venda de casas, apartamentos e terrenos em Joaçaba, Herval d'Oeste, Luzerna e região, para morar ou investir."),
        ],
        "fontes": [
            ("Fipe: Índice FipeZap residencial de venda, informe de setembro de 2026 (PDF)", "https://downloads.fipe.org.br/indices/fipezap/fipezap-202609-residencial-venda.pdf"),
            ("Índice FipeZAP: preços de imóveis sobem 6,52% em 2025 (InfoMoney)", "https://www.infomoney.com.br/?p=3162261"),
            ("Aluguel residencial acumula alta de 7,11% em 2026, diz FipeZap (Portas)", "https://portas.com.br/noticias/aluguel-residencial-alta-711-2026-fipezap/"),
            ("Índice FipeZAP (Fipe)", "https://www.fipe.org.br/pt-br/indices/fipezap/"),
        ],
    },
    {
        # "dinamico": as marcas {{...}} são trocadas pelos preços atuais dos imóveis a cada geração (ver post_dinamico em gerar.py)
        "dinamico": True,
        "slug": "preco-de-imoveis-em-joacaba",
        "titulo": "Quanto custa uma casa ou um apartamento em Joaçaba em 2026?",
        "titulo_seo": "Preço de casas e apartamentos em Joaçaba (SC) em 2026 | Manu Corretora",
        "resumo": "Quanto custa uma casa ou um apartamento em Joaçaba (SC): faixas de preço por tipo e por bairro, atualizadas com os imóveis à venda, o que mais pesa no valor e os custos além do preço.",
        "lead": "Faixas de preço por tipo de imóvel e por bairro, atualizadas automaticamente com os imóveis à venda, e o que mais pesa no valor de uma casa ou de um apartamento em Joaçaba.",
        "kicker": "Mercado em Joaçaba",
        "data": "2026-11-24",
        "data_br": "24 de novembro de 2026",
        "atualizado": "2026-12-18",
        "capa": "/blog/img/preco-de-imoveis-em-joacaba.jpg",
        "capa_alt": "Quanto custa uma casa ou um apartamento em Joaçaba em 2026? Artigo da Manu, corretora de imóveis em Joaçaba",
        "og": "/blog/img/preco-de-imoveis-em-joacaba-og.jpg",
        "leitura": "6 min de leitura",
        "cta_titulo": "Quer saber o preço justo do imóvel que você quer comprar ou vender?",
        "cta_texto": "Me chame: eu comparo com imóveis parecidos no mesmo bairro e te explico o porquê de cada valor.",
        "corpo": """
<div class="tldr"><strong>Resposta curta</strong><p>{{RESUMO_PRECOS}} O preço muda muito de um bairro para outro e com o tamanho, a garagem e o estado do imóvel. As tabelas abaixo são atualizadas automaticamente com os imóveis à venda no site.</p></div>

<h2>Preços de imóveis em Joaçaba hoje</h2>
<p>Os números abaixo vêm dos imóveis de Joaçaba anunciados no site da Manu e mudam sempre que um imóvel é vendido ou um novo chega. São preços pedidos, ou seja, o ponto de partida da negociação.</p>
{{TABELAS_PRECOS}}
<p class="note">Atualizado em {{DATA}}. Imóveis anunciados pela Manu Corretora em Joaçaba (SC).</p>

<h2>Por que Joaçaba não aparece nos índices de preço</h2>
<p>O Índice FipeZAP, o mais usado no Brasil para acompanhar o preço dos imóveis, cobre 56 cidades, quase todas capitais e cidades grandes. Joaçaba, Herval d'Oeste e Luzerna ficam de fora. No país, o preço médio de venda dos imóveis residenciais subiu <strong>5,44% nos 12 meses até outubro de 2026</strong>, acima da inflação, mas isso mostra só a tendência geral.</p>
<p>Em cidades do porte de Joaçaba, o retrato do mercado vem dos imóveis à venda e das vendas que de fato acontecem. Por isso a melhor referência é comparar imóveis parecidos no mesmo bairro, e não uma média da cidade inteira.</p>

<h2>O que mais pesa no preço de um imóvel em Joaçaba</h2>
<ul class="cards2">
<li><strong>Bairro e acesso</strong><span>Proximidade do Centro, de escolas, do comércio e das vias principais faz diferença no valor, assim como a vizinhança e a vista.</span></li>
<li><strong>Tipo e tamanho</strong><span>Área construída, número de quartos e suítes, e se é casa ou apartamento. Em casas, o tamanho do terreno também conta.</span></li>
<li><strong>Garagem</strong><span>Em bairros com pouca vaga na rua, como o Centro, cada vaga de garagem pesa no preço e na procura.</span></li>
<li><strong>Estado e documentação</strong><span>Imóvel reformado e com documentação em dia (matrícula, habite-se e área averbada) vende mais rápido e pode ser financiado.</span></li>
</ul>

<h2>Casa ou apartamento: o que cabe no seu orçamento</h2>
<p>Antes de comparar preços, vale saber quanto você consegue pagar. Com renda, entrada e FGTS, dá para estimar o valor máximo do imóvel e a parcela do financiamento.</p>
<div class="simu"><div><strong>Descubra quanto você pode financiar</strong><p>O <a href="/simulador-financiamento/">simulador de financiamento imobiliário</a> é gratuito e mostra a parcela nos sistemas SAC e Price, comparando Caixa, Banco do Brasil, Santander, Bradesco, Itaú e cooperativas.</p></div><a class="btn btn-accent" href="/simulador-financiamento/">Simular financiamento</a></div>

<h2>Quanto separar além do preço</h2>
<p>Quem compra imóvel precisa reservar dinheiro para o ITBI (imposto municipal, com alíquota definida pela prefeitura de cada cidade), as taxas de escritura e registro em cartório e, no financiamento, a avaliação e as tarifas do banco. Esses custos quase nunca entram no financiamento. Em Joaçaba, o ITBI é de 2% do valor do imóvel (1% na parte financiada pelo SFH): veja <a href="/blog/itbi-joacaba/">ITBI em Joaçaba: quanto custa e como pagar</a>.</p>

<h2>Como saber se o preço é justo</h2>
<ol class="steps2">
<li><strong>Compare no mesmo bairro</strong><span>Veja imóveis parecidos na mesma região: {{LINKS_BAIRROS}}.</span></li>
<li><strong>Olhe o metro quadrado</strong><span>Divida o preço pela área construída para comparar imóveis de tamanhos diferentes.</span></li>
<li><strong>Confira a documentação</strong><span>Um preço baixo pode esconder pendências na matrícula ou área construída sem averbação.</span></li>
<li><strong>Peça uma avaliação</strong><span>Se você vai vender, a <a href="/avaliar-imovel/">avaliação do imóvel</a> considera vendas reais da região e o estado do seu imóvel.</span></li>
</ol>

<h2>Comprar imóvel em Joaçaba com acompanhamento</h2>
<p>Do primeiro cálculo à entrega das chaves, eu acompanho cada etapa com você em Joaçaba, Herval d'Oeste, Luzerna e região, e trabalho em parceria com outras imobiliárias para mostrar também imóveis que não estão no site.</p>
<p>Veja as <a href="/casas-a-venda/">casas à venda em Joaçaba</a>, os <a href="/apartamentos-a-venda/">apartamentos à venda</a> e os <a href="/terrenos-a-venda/">terrenos</a>.</p>
""",
        "faq": [
            ("Quanto custa uma casa em Joaçaba?", "{{FAQ_CASA}} O valor depende do bairro, do tamanho, da garagem e do estado do imóvel."),
            ("Quanto custa um apartamento em Joaçaba?", "{{FAQ_APTO}} Apartamentos no Centro, perto de comércio e serviços, costumam ser os mais procurados."),
            ("Joaçaba faz parte do Índice FipeZAP?", "Não. O FipeZAP acompanha 56 cidades brasileiras, e Joaçaba não está entre elas. A melhor referência local é comparar imóveis parecidos no mesmo bairro."),
            ("Como saber quanto vale o meu imóvel em Joaçaba?", "Peça uma avaliação a um corretor com CRECI que conheça a região. A Manu avalia com base em imóveis parecidos e vendas reais no mesmo bairro, sem compromisso, pela página Avaliar imóvel do site."),
            ("Quais custos existem além do preço do imóvel?", "ITBI, cobrado pela prefeitura, taxas de escritura e registro em cartório e, no financiamento, a avaliação e as tarifas do banco. Na maioria dos casos esses custos não entram no financiamento."),
        ],
        "fontes": [
            ("FipeZAP: preço dos imóveis sobe 0,48% em outubro de 2026 (BP Money)", "https://bpmoney.com.br/educacao-financeira/preco-imoveis-sobe-048-outubro-cidades-mais-caras-fipezap/"),
            ("Índice FipeZAP (Fipe)", "https://www.fipe.org.br/pt-br/indices/fipezap/"),
            ("Imóveis anunciados pela Manu Corretora em Joaçaba (SC)", "https://manucorretora.com.br/imoveis-em-joacaba/"),
        ],
    },
    {
        "slug": "visitou-imoveis-com-varios-corretores",
        "titulo": "Visitou imóveis com vários corretores e ainda não encontrou o que busca? Veja por quê",
        "titulo_seo": "Visitou imóveis com vários corretores e não encontrou? Veja por quê | Manu Corretora",
        "resumo": "Visitar imóveis com vários corretores nem sempre ajuda. Entenda exclusividade, parceria entre imobiliárias, a documentação do imóvel e como escolher um corretor de imóveis de confiança em Joaçaba e região.",
        "lead": "Três motivos comuns que levam a esse cansaço, o que a lei diz sobre exclusividade e parceria entre imobiliárias, e como escolher um corretor de imóveis de confiança em Joaçaba e região.",
        "kicker": "Comprar imóvel",
        "data": "2026-11-19",
        "data_br": "19 de novembro de 2026",
        "atualizado": "2026-12-18",
        "capa": "/blog/img/visitou-imoveis-com-varios-corretores.jpg",
        "capa_alt": "Visitou imóveis com vários corretores e ainda não encontrou o que busca? Artigo da Manu, corretora de imóveis em Joaçaba",
        "og": "/blog/img/visitou-imoveis-com-varios-corretores-og.jpg",
        "leitura": "8 min de leitura",
        "cta_titulo": "Deseja uma assessoria imobiliária com seriedade e compromisso?",
        "cta_texto": "É só me chamar. Começamos pelo diagnóstico do que você quer e precisa.",
        "corpo": """
<div class="tldr"><strong>Resposta curta</strong><p>Na maioria das vezes, o problema não é a falta de imóveis à venda, e sim a falta de direção na busca. Falar com vários corretores ao mesmo tempo costuma repetir os mesmos imóveis e enfraquecer a negociação. Um corretor de confiança, que trabalha em parceria com outras imobiliárias, dá acesso ao mercado com uma estratégia só.</p></div>

<p>Você separou um sábado, visitou três casas com um corretor, dois apartamentos com outro, recebeu uma lista no WhatsApp de um terceiro… e voltou para casa com a sensação de que o imóvel ideal não existe. Se isso soa familiar, você não está sozinho.</p>

<h2>Por que tanta gente procura imóvel com vários corretores</h2>
<p>Comprar um imóvel é, para a maioria das famílias, a maior decisão financeira da vida. É natural querer ver tudo e não deixar nenhuma oportunidade escapar. E a internet facilita: hoje dá para olhar dezenas de anúncios de casas e apartamentos à venda antes mesmo de marcar a primeira visita.</p>
<p>O interesse pela casa própria continua alto. Uma pesquisa da Brain Inteligência Estratégica apontou, no início de 2026, que <strong>49% das famílias pretendem comprar um imóvel</strong>, o maior patamar em um ano. Muita gente procurando ao mesmo tempo significa mais concorrência pelos bons imóveis e mais pressa na hora de decidir.</p>

<div class="callout"><b>88%</b><p>dos compradores de imóveis nos Estados Unidos fecharam negócio por meio de um corretor ou imobiliária, segundo a National Association of Realtors (2025). Mesmo com todos os anúncios na internet, quase todo comprador ainda recorre a um profissional para filtrar, negociar e conferir a documentação.</p></div>

<h2>Os três motivos mais comuns</h2>
<p>No dia a dia como corretora de imóveis em Joaçaba, escuto quase sempre as mesmas três razões de quem já visitou imóveis com vários corretores.</p>

<div class="motivo"><span class="mn">1</span><div>
  <h3>Medo de perder o imóvel que acha ser o ideal</h3>
  <p>O comprador acredita que o corretor tem uma “carteira exclusiva” e que falar com mais gente aumenta as chances de achar algo bom.</p>
  <p class="pr"><strong>Na prática:</strong> os mesmos imóveis aparecem várias vezes, por corretores diferentes, às vezes com preços e condições diferentes. Isso confunde o comprador e passa insegurança ao proprietário.</p>
</div></div>

<div class="motivo"><span class="mn">2</span><div>
  <h3>Desejo de comparar condições</h3>
  <p>Existe a ideia de que corretores diferentes podem oferecer valores, prazos ou poder de barganha distintos para o mesmo imóvel.</p>
  <p class="pr"><strong>Na prática:</strong> quem define o preço e as condições é o proprietário. Quando vários corretores levam propostas diferentes para o mesmo vendedor, o comprador perde força na negociação em vez de ganhar.</p>
</div></div>

<div class="motivo"><span class="mn">3</span><div>
  <h3>Uma péssima experiência com um corretor ruim</h3>
  <p>Demora na resposta, atendimento “genérico”, falta de condução clara. Quem já passou por isso tende a não confiar em ninguém e a falar com todo mundo.</p>
  <p class="pr"><strong>Na prática:</strong> a solução não é ter mais corretores, e sim o corretor certo: alguém que escuta, responde e conduz o processo do começo ao fim.</p>
</div></div>

<h2>Exclusividade e parceria entre imobiliárias: o que muda para você</h2>
<p>Um corretor pode, sim, trabalhar com <strong>imóveis em exclusividade</strong>: o proprietário autoriza por escrito um único profissional ou imobiliária a vender o imóvel. O Código Civil trata do contrato de corretagem nos artigos 722 a 729 e, no art. 726, garante ao corretor com exclusividade a remuneração integral mesmo que o negócio seja fechado sem a sua mediação, salvo se for comprovada a sua inércia ou ociosidade.</p>
<p>Isso é bom para o proprietário, porque o corretor investe de verdade na venda. E é bom para o comprador, porque há um responsável claro pelas informações do imóvel.</p>
<p>Mas exclusividade não significa que só aquele corretor pode mostrar o imóvel. É aí que entra a <strong>parceria entre imobiliárias sérias</strong>: corretores fazem acordos entre si e dividem a comissão. Assim, o seu corretor apresenta imóveis captados por outros profissionais, e você não precisa falar com todo mundo para ter acesso ao mercado imobiliário da região.</p>

<div class="tbl"><table>
<thead><tr><th></th><th>Vários corretores ao mesmo tempo</th><th>Um corretor de confiança com parcerias</th></tr></thead>
<tbody>
<tr><td><strong>Imóveis</strong></td><td>Os mesmos, repetidos</td><td>A carteira própria e a dos parceiros</td></tr>
<tr><td><strong>Negociação</strong></td><td>Propostas soltas, sem estratégia</td><td>Uma proposta bem fundamentada</td></tr>
<tr><td><strong>Seu tempo</strong></td><td>Muitas visitas que não fazem sentido</td><td>Poucas visitas, mais certeiras</td></tr>
<tr><td><strong>Documentação</strong></td><td>Ninguém assume por inteiro</td><td>Um responsável do começo ao fim</td></tr>
</tbody></table></div>

<blockquote>A parceria entre imobiliárias sérias viabiliza condições e flexibiliza a negociação. Você ganha alcance sem perder o comando da busca.</blockquote>

<h2>O diagnóstico que vem antes da visita</h2>
<p>Diagnosticar o que você quer e precisa é primordial. É isso que direciona as melhores oportunidades, antes de qualquer visita.</p>
<ol class="steps2">
<li><strong>Momento de vida</strong><span>Casal, família crescendo, filhos saindo de casa ou investimento? Cada momento pede um tipo de imóvel.</span></li>
<li><strong>Localização</strong><span>Quais bairros de Joaçaba, Herval d'Oeste ou Luzerna fazem sentido para a sua rotina de trabalho, escola e deslocamento.</span></li>
<li><strong>Orçamento real</strong><span>Quanto de entrada você tem, se vai usar financiamento imobiliário ou FGTS e qual parcela cabe no mês sem apertar.</span></li>
<li><strong>Inegociável e desejável</strong><span>Garagem para dois carros é obrigatória ou seria bom ter? Separar as duas listas evita visitas perdidas.</span></li>
</ol>

<div class="simu"><div><strong>Descubra quanto você pode financiar</strong><p>Antes de visitar, use o <a href="/simulador-financiamento/">simulador de financiamento imobiliário</a> gratuito: informe renda, entrada e FGTS e veja a parcela nos sistemas SAC e Price, comparando Caixa, Banco do Brasil, Santander, Bradesco, Itaú e cooperativas.</p></div><a class="btn btn-accent" href="/simulador-financiamento/">Simular financiamento</a></div>

<p>Com isso claro, a busca deixa de ser “ver tudo o que aparece” e passa a ser ver só o que tem chance real de virar o seu imóvel.</p>

<h2>Como escolher um corretor de imóveis de confiança</h2>
<ul class="check">
<li><strong>Tem CRECI ativo.</strong> Pela Lei 6.530/1978, só pode exercer a corretagem quem é inscrito no Conselho Regional de Corretores de Imóveis. Peça o número e confira no site do CRECI do estado.</li>
<li><strong>Conhece a região.</strong> Saber o histórico dos bairros e a valorização de cada região faz diferença no preço e na escolha.</li>
<li><strong>Escuta antes de oferecer.</strong> Se o primeiro contato já é uma lista de imóveis, sem nenhuma pergunta sobre você, desconfie.</li>
<li><strong>Responde com clareza e no tempo combinado.</strong> O atendimento é o primeiro sinal de como será a negociação.</li>
<li><strong>Trabalha em parceria.</strong> Pergunte se ele apresenta imóveis de outras imobiliárias. Um profissional sério vai dizer que sim.</li>
<li><strong>Explica a documentação.</strong> Matrícula, certidões, financiamento, ITBI e escritura não podem ser um mistério para você.</li>
</ul>

<h2>Documentação: o que conferir antes de comprar imóvel</h2>
<p>Encontrar o imóvel é só metade do caminho. O documento mais importante é a <strong>certidão de matrícula atualizada</strong>, emitida pelo Registro de Imóveis. Pela Lei 13.097/2015 (arts. 54 a 58), ônus e ações judiciais que possam afetar o imóvel devem constar da matrícula para ter efeito contra o comprador de boa-fé.</p>
<p>Mesmo assim, uma boa assessoria imobiliária confere também:</p>
<ul>
<li>Certidões pessoais do vendedor (cíveis, trabalhistas e fiscais);</li>
<li>Débitos de IPTU e, se houver, de condomínio;</li>
<li>Regularidade da construção (habite-se e averbação da área construída);</li>
<li>Se o imóvel é de herança, o andamento do inventário; se é na planta, o registro da incorporação;</li>
<li>Custos da compra, como ITBI, escritura e registro. Veja <a href="/blog/itbi-joacaba/">quanto custa o ITBI em Joaçaba</a>.</li>
</ul>

<h2>Comprar imóvel em Joaçaba com assessoria</h2>
<p>Encontre o corretor confiável. O imóvel ideal será consequência. Do diagnóstico à entrega das chaves, eu acompanho cada etapa com você em Joaçaba, Herval d'Oeste, Luzerna e região.</p>
<p>Quer ver o que está disponível agora? Confira os <a href="/#imoveis">imóveis à venda</a>.</p>
""",
        "faq": [
            ("É ruim visitar imóveis com vários corretores ao mesmo tempo?", "Não é proibido, mas costuma gerar visitas repetidas, informações desencontradas e pouca força na negociação. Com um corretor de confiança que trabalha em parceria com outras imobiliárias, você tem acesso às mesmas opções com uma estratégia única de busca e negociação."),
            ("Se eu falar com um corretor só, vou perder opções de imóveis?", "Não necessariamente. Corretores e imobiliárias sérios fazem parcerias e dividem a comissão entre si, de modo que o seu corretor consegue apresentar imóveis captados por outros profissionais."),
            ("O que é exclusividade na venda de imóveis?", "É quando o proprietário autoriza por escrito um único corretor ou imobiliária a intermediar a venda. O art. 726 do Código Civil garante a remuneração integral do corretor com exclusividade, mesmo que o negócio seja fechado sem a sua mediação, salvo se for comprovada a sua inércia ou ociosidade."),
            ("Como saber se um corretor de imóveis é regularizado?", "Peça o número do CRECI e confira a inscrição no site do Conselho Regional de Corretores de Imóveis do estado. Pela Lei 6.530/1978, só pode exercer a corretagem quem é inscrito no CRECI."),
            ("Como saber quanto posso financiar antes de visitar imóveis?", "Use o simulador de financiamento imobiliário do site com a sua renda, a entrada e o FGTS. Ele calcula a parcela nos sistemas SAC e Price e compara Caixa, Banco do Brasil, Santander, Bradesco, Itaú e cooperativas."),
        ],
        "fontes": [
            ("National Association of Realtors: 2025 Profile of Home Buyers and Sellers", "https://www.nar.realtor/news/economists-outlook/top-10-takeaways-from-nars-2025-profile-of-home-buyers-and-sellers"),
            ("Intenção de compra de imóveis atinge maior nível em um ano (Exame)", "https://exame.com/mercado-imobiliario/intencao-de-compra-de-imoveis-atinge-maior-nivel-em-um-ano/"),
            ("Código Civil, Lei 10.406/2002, arts. 722 a 729 (corretagem)", "https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm"),
            ("Lei 6.530/1978: profissão de corretor de imóveis", "https://www.planalto.gov.br/ccivil_03/leis/l6530.htm"),
            ("Lei 13.097/2015, arts. 54 a 58 (concentração dos atos na matrícula)", "https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13097.htm"),
        ],
    },
    {
        "slug": "vale-a-pena-comprar-imovel-agora",
        "titulo": "Vale a pena comprar imóvel agora ou esperar? O que os números mostram em 2026",
        "titulo_seo": "Vale a pena comprar imóvel agora ou esperar? Números de 2026 | Manu Corretora",
        "resumo": "Os imóveis valorizaram entre 5% e 8% ao ano no Brasil desde 2024. Veja quanto custa esperar, quando faz sentido adiar a compra e como se preparar para comprar imóvel em Joaçaba e região.",
        "lead": "Desde 2024, os imóveis subiram entre 5% e 8% ao ano no Brasil. Entenda o que isso significa no seu bolso, quando esperar faz sentido e como se preparar para comprar com segurança em Joaçaba e região.",
        "kicker": "Comprar imóvel",
        "data": "2026-11-15",
        "data_br": "15 de novembro de 2026",
        "atualizado": "2026-12-18",
        "capa": "/joacaba-2.jpg",
        "capa_alt": "Vista da cidade de Joaçaba, em Santa Catarina, com prédios residenciais e morros ao fundo",
        "capa_credito": CREDITO_JBA,
        "og": "/blog/img/vale-a-pena-comprar-imovel-agora.jpg",
        "leitura": "7 min de leitura",
        "corpo": """
<div class="tldr"><strong>Resposta curta</strong><p>Esperar sem um plano costuma sair caro, porque o preço médio dos imóveis tem subido acima da inflação. Mas comprar por impulso também é um erro. Vale a pena comprar imóvel agora quando você sabe quanto pode pagar, o que procura e quanto vai gastar além do preço.</p></div>

<h2>Valorização dos imóveis: o que os dados mostram</h2>
<p>O Índice FipeZAP acompanha o preço de venda de imóveis residenciais em 56 cidades brasileiras. Nos últimos três períodos, a alta ficou acima da inflação em todos eles:</p>
<div class="chart" role="img" aria-label="Valorização dos imóveis residenciais no Brasil: 7,73% em 2024, 6,52% em 2025 e 5,44% nos 12 meses até outubro de 2026">
  <h3>Alta do preço médio dos imóveis residenciais</h3>
  <p class="sub">Brasil, Índice FipeZAP de venda</p>
  <div class="bar"><span>2024</span><i style="width:100%"></i><b>7,73%</b></div>
  <div class="bar"><span>2025</span><i style="width:84%"></i><b>6,52%</b></div>
  <div class="bar hl"><span>12 meses*</span><i style="width:70%"></i><b>5,44%</b></div>
  <small>*Acumulado até outubro de 2026. Fonte: FipeZAP.</small>
</div>
<p>Joaçaba, Herval d'Oeste e Luzerna não fazem parte do índice. Os números mostram a tendência do país, mas o preço de um imóvel aqui depende muito do bairro, do tipo e do estado de conservação. Para saber quanto vale um imóvel específico, o caminho é uma <a href="/avaliar-imovel/">avaliação</a> com base em vendas reais da região.</p>

<h2>E a renda, acompanhou?</h2>
<p>É comum ouvir que “o salário nunca acompanha o preço dos imóveis”. Os dados recentes mostram um quadro mais equilibrado: segundo o IBGE, o rendimento médio real do brasileiro <strong>cresceu 5,4% em 2025</strong>, já descontada a inflação.</p>
<p>A pergunta mais útil, então, não é se a renda sobe. É se você está se preparando no mesmo ritmo em que o imóvel que você quer fica mais caro: juntando a entrada, organizando o crédito e acompanhando o mercado.</p>

<h2>Quanto custa esperar para comprar</h2>
<p>Veja o efeito da valorização em um imóvel de R$ 400 mil, considerando 6% ao ano, próximo da média recente:</p>
<div class="tbl"><table>
<thead><tr><th>Se você esperar</th><th class="n">Valor do imóvel</th><th class="n">A mais</th></tr></thead>
<tbody>
<tr><td>Hoje</td><td class="n">R$ 400.000</td><td class="n">–</td></tr>
<tr><td>1 ano</td><td class="n">R$ 424.000</td><td class="n up">R$ 24.000</td></tr>
<tr><td>2 anos</td><td class="n">R$ 449.440</td><td class="n up">R$ 49.440</td></tr>
<tr><td>3 anos</td><td class="n">R$ 476.406</td><td class="n up">R$ 76.406</td></tr>
</tbody></table></div>
<p class="note">Simulação ilustrativa. A valorização real varia por cidade, bairro e tipo de imóvel.</p>
<div class="callout"><b>≈ R$ 50 mil</b><p>é quanto o mesmo imóvel pode custar a mais em dois anos. Muitas vezes, é justamente o valor da entrada que a pessoa estava juntando. E quem paga aluguel enquanto espera ainda tem esse gasto todo mês.</p></div>

<h2>Por que os imóveis tendem a ficar mais caros</h2>
<ul class="cards2">
<li><strong>Terreno bem localizado é limitado</strong><span>As melhores regiões não aumentam de tamanho, e a procura por elas continua.</span></li>
<li><strong>Construir fica mais caro</strong><span>Material e mão de obra sobem todo ano, e isso chega ao preço de imóveis novos e usados.</span></li>
<li><strong>O aluguel também é reajustado</strong><span>Enquanto espera, quem aluga segue pagando por um patrimônio que não é seu.</span></li>
<li><strong>A demanda segue firme</strong><span>Com a renda em alta, mais famílias buscam a casa própria, o que sustenta os preços.</span></li>
</ul>

<h2>Quando vale a pena esperar</h2>
<p>Esperar nem sempre é um erro. Em algumas situações, adiar a compra é a decisão mais sensata:</p>
<ul>
<li>Você ainda não tem uma reserva de emergência separada do dinheiro da entrada.</li>
<li>Sua renda está instável ou deve mudar em breve.</li>
<li>Existe chance real de você mudar de cidade nos próximos anos.</li>
<li>Você tem dívidas com juros altos, como cartão de crédito ou cheque especial. Quitar essas dívidas antes costuma render mais do que qualquer valorização.</li>
</ul>
<p>O problema não é esperar. É esperar sem saber pelo quê.</p>

<h2>Custos além do preço: ITBI, escritura e registro</h2>
<p>Quem vai comprar imóvel precisa reservar dinheiro para os custos da compra, que não entram no financiamento na maioria dos casos:</p>
<ul>
<li><strong>ITBI:</strong> imposto municipal sobre a transmissão do imóvel. A alíquota e a base de cálculo são definidas por cada prefeitura, então o ITBI em Joaçaba pode ser diferente do de Herval d'Oeste ou Luzerna. Em Joaçaba, é de 2% (1% na parte financiada pelo SFH): veja <a href="/blog/itbi-joacaba/">ITBI em Joaçaba</a>.</li>
<li><strong>Escritura e registro:</strong> taxas de cartório que variam com o valor do imóvel. No financiamento bancário, o contrato do banco costuma substituir a escritura, mas o registro continua obrigatório.</li>
<li><strong>Avaliação e taxas do banco:</strong> no financiamento, o banco cobra a avaliação do imóvel e pode ter tarifas de contratação.</li>
</ul>
<p>Antes de fazer uma proposta, peça uma estimativa desses custos para o imóvel e a cidade que você escolheu.</p>

<h2>Como se preparar para comprar: financiamento, FGTS e entrada</h2>
<ol class="steps2">
<li><strong>Conheça seu poder de compra</strong><span>Some renda, FGTS e entrada, e veja quanto o banco aprova. Comece pelo <a href="/simulador-financiamento/">simulador de financiamento imobiliário</a>, que compara SAC e Price entre os principais bancos.</span></li>
<li><strong>Defina suas prioridades</strong><span>Bairro, tamanho, número de quartos e prazo. Saber o que é essencial evita visitas que não fazem sentido.</span></li>
<li><strong>Compare parcela e aluguel</strong><span>Em muitos casos, a parcela do financiamento fica próxima do aluguel, com a diferença de que você está construindo patrimônio.</span></li>
<li><strong>Negocie com informação</strong><span>Preço de mercado, histórico da região e documentação em dia dão segurança para fazer uma proposta justa.</span></li>
</ol>

<h2>Comprar imóvel em Joaçaba com acompanhamento</h2>
<p>Comprar um imóvel é uma das maiores decisões financeiras da vida. Um acompanhamento próximo ajuda a evitar os dois extremos: esperar demais ou comprar sem planejamento. Do primeiro cálculo à entrega das chaves, eu acompanho cada etapa com você em Joaçaba, Herval d'Oeste, Luzerna e região.</p>
<p>Quer ver o que está disponível agora? Confira os <a href="/#imoveis">imóveis à venda</a>.</p>
""",
        "faq": [
            ("Vale a pena comprar imóvel agora em Joaçaba ou esperar?", "Para quem tem reserva de emergência, entrada e uma parcela que cabe em cerca de 30% da renda, comprar costuma valer mais do que esperar, porque os preços dos imóveis subiram acima da inflação nos últimos anos. Esperar faz sentido com dívidas caras, sem reserva ou com mudança de cidade à vista."),
            ("Quais custos existem além do preço do imóvel?", "ITBI, escritura e registro em cartório e, no financiamento, a avaliação e as tarifas do banco. Em Joaçaba, o ITBI é de 2% do valor do imóvel e cai para 1% na parte financiada pelo Sistema Financeiro da Habitação."),
            ("Como me preparar para comprar o primeiro imóvel?", "Separe a reserva de emergência, junte a entrada, confira o saldo do FGTS e simule o financiamento com a sua renda. O simulador do site da Manu, corretora de imóveis em Joaçaba (CRECI/SC 54977 F), mostra a parcela e o valor do imóvel que cabe no seu orçamento."),
        ],
        "fontes": [
            ("Índice FipeZAP: preços de imóveis sobem 6,52% em 2025 (InfoMoney)", "https://www.infomoney.com.br/?p=3162261"),
            ("FipeZAP: preço dos imóveis sobe 0,48% em outubro de 2026 (BP Money)", "https://bpmoney.com.br/educacao-financeira/preco-imoveis-sobe-048-outubro-cidades-mais-caras-fipezap/"),
            ("IBGE: rendimento médio da população atinge R$ 3.367 em 2025", "https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa/2012-agencia-de-noticias/noticias/46579-rendimento-medio-da-populacao-brasileira-atinge-r-3-367-em-2025.html"),
        ],
    },
]


def artigo(p, e, wa_link, site):
    fontes = "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a></li>' for t, u in p["fontes"])
    return f'''
<div class="wrap post-wrap">
  <nav class="crumbs" aria-label="Você está em"><a href="/">Início</a> › <a href="/blog/">Blog</a> › {e(p["kicker"])}</nav>
  <header class="post-head">
    <span class="post-kicker">{e(p["kicker"])}</span>
    <h1>{e(p["titulo"])}</h1>
    <p class="post-lead">{e(p["lead"])}</p>
    <div class="post-meta"><img src="/manu.jpg" alt="Manu, corretora de imóveis" width="44" height="44"><span>Por <strong><a href="/sobre/">Manu</a></strong> · CRECI/SC&nbsp;54977&nbsp;F<br>{e(p["data_br"])} · {e(p["leitura"])}</span></div>
  </header>
  <figure class="post-cover"><img src="{e(p["capa"])}" alt="{e(p["capa_alt"])}" width="1920" height="1080" fetchpriority="high">{f'<figcaption>{p["capa_credito"]}</figcaption>' if p.get("capa_credito") else ""}</figure>
  <article class="post">
    {p["corpo"]}
    {faq_html(p, e)}
    <div class="post-cta cta-band"><div><strong>{e(p.get("cta_titulo", "Quer montar seu plano de compra?"))}</strong>{e(p.get("cta_texto", "Acompanhamento imobiliário exclusivo, do primeiro cálculo à entrega das chaves."))}</div>
      <div class="acts"><a class="btn btn-accent" href="{e(wa_link)}" target="_blank" rel="noopener">Falar com a Manu</a><a class="btn btn-line" href="/simulador-financiamento/" style="color:#fff;border-color:rgba(255,255,255,.5)">Simular financiamento</a></div></div>
    <div class="post-src"><strong>Fontes</strong><ul>{fontes}</ul></div>
  </article>
  {leia_tambem(p, e)}
</div>'''


def leia_tambem(p, e, n=3):
    """Links para outros artigos no fim de cada post (ligação interna, boa para o Google e para o leitor)."""
    outros = [o for o in POSTS if o["slug"] != p["slug"]][:n]
    if not outros:
        return ""
    cards = "".join(f'''<a class="blog-card" href="/blog/{o["slug"]}/"><img src="{e(o["capa"])}" alt="" width="1920" height="1080" loading="lazy">
<div><span class="post-kicker">{e(o["kicker"])}</span><h3>{e(o["titulo"])}</h3></div></a>''' for o in outros)
    return f'<section class="leia" aria-label="Leia também"><h2>Leia também</h2><div class="blog-grid">{cards}</div></section>'


def lista(e):
    cards = "".join(f'''<a class="blog-card" href="/blog/{p["slug"]}/"><img src="{e(p["capa"])}" alt="" width="1920" height="1080" loading="lazy">
<div><span class="post-kicker">{e(p["kicker"])} · {e(p["data_br"])}</span><h2>{e(p["titulo"])}</h2><p>{e(p["resumo"])}</p></div></a>''' for p in POSTS)
    return f'''
<div class="wrap">
  <nav class="crumbs" aria-label="Você está em"><a href="/">Início</a> › Blog</nav>
  <header class="post-head" style="max-width:760px"><span class="post-kicker">Blog</span>
    <h1>Dicas e análises sobre o mercado imobiliário</h1>
    <p class="post-lead">Comprar, vender e financiar imóveis em Joaçaba, Herval d'Oeste, Luzerna e região, explicado de forma simples.</p></header>
  <div class="blog-grid">{cards}</div>
</div>'''


def jsonld(p, site):
    return {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["titulo"], "description": p["resumo"],
            "image": [site + p["og"], site + p["capa"]], "datePublished": p["data"], "dateModified": p.get("atualizado", p["data"]),
            "author": AUTORA, "publisher": {"@type": "Organization", "name": "Manu Corretora", "logo": {"@type": "ImageObject", "url": site + "/logo-manu-g.png"}},
            "mainEntityOfPage": f"{site}/blog/{p['slug']}/", "inLanguage": "pt-BR",
            "articleSection": p["kicker"], **({"keywords": ", ".join(p["keywords"])} if p.get("keywords") else {})}


def faq_ld(p):
    """Perguntas frequentes do artigo (campo opcional "faq": lista de (pergunta, resposta)) para o Google."""
    if not p.get("faq"):
        return []
    return [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]}]


def faq_html(p, e):
    """Bloco visível das perguntas frequentes, com o mesmo texto do faq_ld."""
    itens = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in p.get("faq", []))
    return f'<h2>Perguntas frequentes</h2>\n<div class="faq">{itens}</div>' if itens else ""
