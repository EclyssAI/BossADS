// Teste de ponta a ponta da landing. Uso: BASE=http://localhost:8765 SHOTS=<pasta> node tests/e2e.js
const { chromium } = require('playwright');
const BASE = process.env.BASE || 'http://localhost:8765';
const SHOTS = process.env.SHOTS || '/tmp/shots';
const results = []; let fail = 0;
const ok = (name, cond, info = '') => { results.push(`${cond ? 'PASSA' : 'FALHA'} · ${name}${info ? ' · ' + info : ''}`); if (!cond) fail++; };

const PAID = ['kit-completo', 'kit-A4', '.docx', 'kit-editavel', 'exemplo-ficticio-preenchido', '00-comece-aqui', '-celular.pdf', '.zip'];

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } });
  const p = await ctx.newPage();
  const errors = []; p.on('pageerror', e => errors.push(e.message)); p.on('console', m => m.type() === 'error' && errors.push(m.text()));
  const requests = []; p.on('request', r => requests.push(r.url()));
  await p.goto(BASE + '/');
  const COPY = await p.evaluate(() => COPY);
  const q1s = Object.keys(COPY.q1), q2s = Object.keys(COPY.q2);

  // 20 combinações
  let combos = 0;
  for (const q1 of q1s) for (const q2 of q2s) {
    await p.goto(BASE + '/');
    await p.click('#start');
    await p.click('#' + q1);
    await p.waitForSelector('#C_Q2:not([hidden])');
    const resp = await p.textContent('#response');
    await p.click('#' + q2);
    await p.waitForSelector('#D_MINIPLANO:not([hidden])');
    const exp = await p.evaluate(([a, c]) => plano(a, c), [q1, q2]);
    const got = await p.evaluate(() => ({
      combo: document.getElementById('D_MINIPLANO').dataset.combo,
      free: document.getElementById('D_MINIPLANO').dataset.free,
      story: document.getElementById('story').textContent,
      actions: document.getElementById('actions').innerText,
      title: document.getElementById('sampleTitle').textContent,
      first: document.querySelector('#items details').dataset.n,
      firstOpen: document.querySelector('#items details').open,
      url: location.href,
    }));
    const sceneOk = got.story.includes(COPY.scenes[exp.scene]);
    const actOk = exp.neutral ? got.actions.includes('LACUNA') : got.actions.includes(COPY.actions[exp.prazo]) && got.actions.includes(COPY.actions[exp.prioridade]);
    const titleOk = got.title === COPY.samples[exp.free][0];
    const firstOk = String(exp.order[0]) === got.first && got.firstOpen;
    const respOk = resp === COPY.q1[q1].response;
    const urlClean = !got.url.includes(q1) && !got.url.includes(q2) && !got.url.includes('?');
    const all = sceneOk && actOk && titleOk && firstOk && respOk && urlClean && got.combo === exp.q1 + '+' + exp.q2;
    if (all) combos++;
    else ok(`combinação ${q1}+${q2}`, false, JSON.stringify({ sceneOk, actOk, titleOk, firstOk, respOk, urlClean, free: got.free }));
  }
  ok('20 combinações: cena, duas ações, ficha grátis, ordem do kit e URL sem respostas', combos === 20, `${combos}/20`);

  // Rotas contrastantes com capturas
  await p.goto(BASE + '/');
  await p.click('#start'); await p.click('#Q1_T7'); await p.click('#Q2_QUEM');
  await p.screenshot({ path: SHOTS + '/rota-T7-QUEM-390.png' });
  ok('Rota T7+QUEM mostra ficha de 2 dias', (await p.textContent('#sampleTitle')) === COPY.samples.FREE_F1_2D[0]);
  await p.goto(BASE + '/');
  await p.click('#start'); await p.click('#Q1_TND'); await p.click('#Q2_SKIP');
  await p.screenshot({ path: SHOTS + '/rota-TND-SKIP-390.png' });
  ok('Rota TND+pular mostra lista de pendências', (await p.textContent('#sampleTitle')) === COPY.samples.FREE_LISTA[0]);
  await p.goto(BASE + '/');
  await p.click('#start'); await p.click('#Q1_SKIP'); await p.click('#Q2_SKIP');
  ok('Pular as duas: passo neutro', (await p.innerText('#actions')).startsWith('Escolha um dia'));

  // Editar respostas, Voltar e mudar resposta
  await p.goto(BASE + '/');
  await p.click('#start'); await p.click('#Q1_T30'); await p.click('#Q2_CUSTO');
  ok('Custo abre Ficha 2 primeiro no kit', await p.evaluate(() => document.querySelector('#items details').dataset.n === '2'));
  await p.click('#D_MINIPLANO .back');
  ok('Voltar do mini plano reabre a pergunta 2 e esconde o resultado', await p.isHidden('#D_MINIPLANO') && await p.isVisible('#C_Q2'));
  await p.click('#Q2_IMPREV');
  ok('Mudar a prioridade troca a cena para imprevistos', (await p.textContent('#story')).includes('6h50'));
  await p.click('#D_MINIPLANO .edit');
  ok('Editar respostas volta para a pergunta 1 e limpa escolhas', await p.isHidden('#C_Q2') && await p.isHidden('#D_MINIPLANO') && (await p.$$('[aria-pressed="true"]')).length === 0);
  ok('Editar restaura a ordem original do kit', await p.evaluate(() => [...document.querySelectorAll('#items details')].map(d => d.dataset.n).join('') === '1234'));
  await p.click('#C_Q2 .back').catch(() => {});
  await p.click('#B_Q1 .back'); await p.waitForTimeout(1200);
  ok('Voltar na pergunta 1 leva à cena', await p.evaluate(() => { const r = document.getElementById('cena').getBoundingClientRect(); return r.top < innerHeight && r.bottom > 0; }));

  // Compra direta sem quiz
  await p.goto(BASE + '/');
  await p.click('.ctas a[data-direct]');
  await p.waitForTimeout(1500);
  ok('“Ver o kit e o preço” leva ao card de compra sem quiz', await p.evaluate(() => { const r = document.getElementById('E_OFERTA').getBoundingClientRect(); return r.top < 120 && r.top > -50; }));
  const price = await p.textContent('.price'); const cta = await p.textContent('#buy');
  ok('Preço e CTA coerentes', price.trim() === 'R$ 29,90' && cta.includes('R$ 29,90'), `${price.trim()} | ${cta.trim()}`);
  ok('Sem preço riscado, cronômetro ou parcelamento', await p.evaluate(() => !/De R\$|parcel|\d+x de|restam|últimas|cronômetro/i.test(document.body.innerText)));
  ok('Botão de compra desligado sem URL oficial', await p.isDisabled('#buy'));
  ok('Nenhum campo de cartão, CPF ou Pix na landing', (await p.$$('input, form')).length === 0);
  await p.screenshot({ path: SHOTS + '/oferta-390.png' });

  // Amostra e links legais
  for (const href of ['amostra.pdf', 'termos.html', 'licenca.html', 'privacidade.html', 'suporte-reembolso.html']) {
    const r = await p.request.get(BASE + '/' + href);
    ok(`Link ${href} responde 200`, r.status() === 200);
  }
  ok('Links legais no rodapé e junto à oferta', await p.evaluate(() => ['termos', 'licenca', 'privacidade', 'suporte-reembolso'].every(s => document.querySelector(`.foot a[href="${s}.html"]`)) && !!document.querySelector('.buy-card a[href="termos.html"]')));

  // Vazamento de material pago
  const html = await (await p.request.get(BASE + '/')).text();
  ok('Landing não referencia arquivos pagos', !PAID.some(x => html.includes(x)));
  for (const f of ['kit-completo-celular.pdf', 'kit-A4-imprimir.pdf', 'kit-editavel.docx', 'kit-completo.zip', 'exemplo-ficticio-preenchido.pdf', '00-comece-aqui.pdf']) {
    const r = await p.request.get(BASE + '/' + f);
    ok(`Arquivo pago ${f} não está publicado`, r.status() === 404);
  }
  ok('Nenhuma requisição a terceiros', requests.every(u => u.startsWith(BASE)), requests.filter(u => !u.startsWith(BASE)).join(','));

  // Larguras, transbordamento e primeira dobra
  for (const w of [360, 390, 1280]) {
    const q = await ctx.browser().newPage({ viewport: { width: w, height: w > 800 ? 800 : 740 } });
    await q.goto(BASE + '/'); await q.waitForTimeout(800);
    const fold = await q.evaluate(() => {
      const vis = s => { const e = document.querySelector(s); if (!e) return false; const r = e.getBoundingClientRect(); return r.top < innerHeight && r.bottom > 0 && r.width > 0; };
      return { overflow: document.documentElement.scrollWidth - innerWidth, h1: vis('h1'), lead: vis('.lead'), start: vis('#start'), price: vis('.ctas [data-direct]'), kit: vis('.kit-stack'), note: vis('.note') };
    });
    ok(`${w}px sem rolagem horizontal`, fold.overflow <= 0, String(fold.overflow));
    ok(`${w}px primeira dobra: título, subtítulo, dois botões, apoio e kit visíveis`, fold.h1 && fold.lead && fold.start && fold.price && fold.note && fold.kit, JSON.stringify(fold));
    await q.screenshot({ path: `${SHOTS}/dobra-${w}.png` });
    const targets = await q.evaluate(() => [...document.querySelectorAll('a, button, summary')].filter(e => { const r = e.getBoundingClientRect(); return r.width && r.height && getComputedStyle(e).display !== 'none'; }).filter(e => { const r = e.getBoundingClientRect(); return r.height < 40 && !e.closest('p, li, dd, td'); }).map(e => e.textContent.trim().slice(0, 30)));
    ok(`${w}px alvos de toque fora de texto com ao menos 40px`, targets.length === 0, targets.join(' | '));
    await q.close();
  }

  // Teclado
  const k = await ctx.browser().newPage({ viewport: { width: 390, height: 844 } });
  await k.goto(BASE + '/');
  await k.keyboard.press('Tab');
  ok('Primeiro Tab mostra “Pular para o conteúdo”', await k.evaluate(() => document.activeElement.className === 'skip'));
  await k.focus('#start'); await k.keyboard.press('Enter');
  ok('Enter em “Montar meu mini plano” foca a pergunta 1', await k.evaluate(() => document.activeElement.id === 'q1-t'));
  await k.keyboard.press('Tab'); await k.keyboard.press('Enter');
  ok('Teclado responde a pergunta 1 e foca a pergunta 2', await k.evaluate(() => document.activeElement.id === 'q2-t'));
  await k.keyboard.press('Tab'); await k.keyboard.press('Enter');
  ok('Teclado chega ao mini plano', await k.evaluate(() => document.activeElement.id === 'mp-t'));
  await k.focus('#items .zoom'); await k.keyboard.press('Enter');
  ok('Ampliar recorte abre diálogo com foco em Fechar', await k.evaluate(() => document.querySelector('dialog[open]') && document.activeElement.textContent === 'Fechar'));
  await k.keyboard.press('Escape');
  ok('Esc fecha o diálogo e devolve o foco', await k.evaluate(() => !document.querySelector('dialog[open]') && document.activeElement.classList.contains('zoom')));
  await k.close();

  // Movimento reduzido
  const r = await b.newPage({ viewport: { width: 390, height: 844 }, reducedMotion: 'reduce' });
  await r.goto(BASE + '/'); await r.waitForTimeout(300);
  ok('Movimento reduzido: nenhuma entrada animada aplicada', await r.evaluate(() => !document.documentElement.classList.contains('js-motion') && document.querySelectorAll('.will').length === 0));
  await r.close();
  // Sem JS: conteúdo legível
  const nj = await b.newPage({ viewport: { width: 390, height: 844 }, javaScriptEnabled: false });
  await nj.goto(BASE + '/');
  ok('Sem JavaScript, pergunta 1, kit e oferta continuam visíveis', await nj.isVisible('#B_Q1') && await nj.isVisible('#kit') && await nj.isVisible('#E_OFERTA'));
  await nj.close();

  // Contraste (WCAG AA) dos textos visíveis com fundo sólido
  const cp = await b.newPage({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce' });
  await cp.goto(BASE + '/');
  const low = await cp.evaluate(() => {
    const parse = c => { const m = c.match(/[\d.]+/g); return m ? m.map(Number) : null; };
    const lum = ([r, g, b]) => { const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }; return .2126 * f(r) + .7152 * f(g) + .0722 * f(b); };
    const bg = e => { while (e) { const c = parse(getComputedStyle(e).backgroundColor); if (c && (c.length < 4 || c[3] > .9)) return c; e = e.parentElement; } return [255, 255, 255]; };
    const out = [];
    for (const e of document.querySelectorAll('p, li, dd, dt, h1, h2, h3, h4, a, button, summary, figcaption, span, strong, blockquote')) {
      if (!e.childNodes.length || ![...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) continue;
      const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden' || e.closest('[hidden]') || e.closest('.kit-stack') || e.closest('.photo') || e.closest('[aria-hidden="true"]')) continue;
      const fg = parse(s.color), b2 = bg(e); const L1 = lum(fg), L2 = lum(b2);
      const ratio = (Math.max(L1, L2) + .05) / (Math.min(L1, L2) + .05);
      const large = parseFloat(s.fontSize) >= 24 || (parseFloat(s.fontSize) >= 18.66 && +s.fontWeight >= 700);
      if (ratio < (large ? 3 : 4.5)) out.push(`${e.tagName}.${e.className}: ${ratio.toFixed(2)} "${e.textContent.trim().slice(0, 25)}"`);
    }
    return out;
  });
  ok('Contraste AA nos textos', low.length === 0, low.slice(0, 8).join(' | '));
  await cp.close();

  // Páginas legais
  const lp = await b.newPage({ viewport: { width: 360, height: 740 } });
  for (const s of ['termos', 'licenca', 'privacidade', 'suporte-reembolso']) {
    await lp.goto(`${BASE}/${s}.html`);
    const t = await lp.evaluate(() => ({ ov: document.documentElement.scrollWidth - innerWidth, txt: document.body.innerText }));
    ok(`${s}: abre em 360px sem transbordar`, t.ov <= 0, String(t.ov));
    ok(`${s}: identifica o vendedor e o e-mail de suporte`, t.txt.includes('Elias David Sousa Martins') && t.txt.includes('eclyssai@gmail.com'));
  }
  await lp.goto(`${BASE}/privacidade.html`);
  await lp.screenshot({ path: SHOTS + '/privacidade-360.png', fullPage: true });
  await lp.close();

  ok('Sem erros de console', errors.length === 0, errors.join(' | '));
  await b.close();
  console.log(results.join('\n'));
  console.log(`\n${results.length - fail} de ${results.length} verificações passaram.`);
  process.exit(fail ? 1 : 0);
})();
