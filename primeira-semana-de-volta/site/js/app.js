// Jornada: duas perguntas opcionais, mini plano e oferta.
// As respostas ficam só em memória: nada vai para URL, armazenamento, cookie ou rede.
(() => {
  const el = id => document.getElementById(id);
  const panels = ['B_Q1', 'C_Q2', 'D_MINIPLANO'];
  const offerEdit = document.querySelector('.offer .edit');
  let prazo = null, prioridade = null;

  function event(name) { document.dispatchEvent(new Event(name)); }
  function go(id, focusSel) {
    const target = el(id);
    const f = target.querySelector(focusSel || 'h3, h2') || target;
    f.focus({preventScroll: true});
    target.scrollIntoView({block: 'start'});
  }
  function show(id) {
    panels.forEach((key, i) => { el(key).hidden = i > panels.indexOf(id); });
    const p = el(id);
    p.classList.remove('swap'); void p.offsetWidth; p.classList.add('swap');
    go(id);
  }
  function order(numbers) {
    const box = el('items');
    for (const n of numbers) {
      const d = box.querySelector('[data-n="' + n + '"]');
      box.append(d);
      d.open = n === numbers[0];
    }
  }
  function markChoices() {
    for (const b of document.querySelectorAll('.options button')) {
      b.setAttribute('aria-pressed', String(b.id === prazo || b.id === prioridade));
    }
  }
  function reset() {
    prazo = prioridade = null;
    el('C_Q2').hidden = true; el('D_MINIPLANO').hidden = true;
    markChoices(); order([1, 2, 3, 4]); offerEdit.hidden = true;
  }
  function result() {
    const r = plano(prazo, prioridade);
    el('story').textContent = 'Cena fictícia · ' + COPY.scenes[r.scene];
    const actions = el('actions'); actions.replaceChildren();
    const lines = r.neutral
      ? ['Escolha um dia da sua primeira semana e anote quem leva, quem cuida e quem busca. Onde faltar alguém, escreva LACUNA.']
      : [[ 'Pelo prazo', COPY.actions[r.prazo] ], [ 'Pela prioridade', COPY.actions[r.prioridade] ]];
    for (const line of lines) {
      const p = document.createElement('p');
      if (Array.isArray(line)) {
        const b = document.createElement('strong'); b.textContent = line[0] + ': ';
        p.append(b, line[1]);
      } else p.textContent = line;
      actions.append(p);
    }
    const [title, fields, example] = COPY.samples[r.free];
    el('sampleTitle').textContent = title; el('sampleText').textContent = fields;
    el('sampleExample').textContent = (COPY.enfoques[r.q2] || '') + example;
    el('status').textContent = '';
    el('D_MINIPLANO').dataset.combo = r.q1 + '+' + r.q2;
    el('D_MINIPLANO').dataset.free = r.free;
    order(r.order); offerEdit.hidden = false;
    show('D_MINIPLANO'); event('jornada_concluida');
  }

  for (const [group, id] of [['q1', 'B_Q1'], ['q2', 'C_Q2']]) {
    for (const [key, opt] of Object.entries(COPY[group])) {
      const b = document.createElement('button');
      b.type = 'button'; b.id = key; b.textContent = opt.label;
      b.setAttribute('aria-pressed', 'false');
      b.onclick = () => {
        if (group === 'q1') {
          prazo = key; prioridade = null; markChoices();
          el('D_MINIPLANO').hidden = true; order([1, 2, 3, 4]); offerEdit.hidden = true;
          el('response').textContent = opt.response; show('C_Q2');
        } else { prioridade = key; markChoices(); result(); }
      };
      el(id).querySelector('.options').append(b);
    }
  }

  el('start').onclick = e => { e.preventDefault(); reset(); go('B_Q1'); };
  document.querySelectorAll('[data-direct]').forEach(a => a.onclick = e => { e.preventDefault(); go('E_OFERTA', 'h2'); });
  const editAll = () => { reset(); show('B_Q1'); };
  document.querySelectorAll('.edit').forEach(b => b.onclick = editAll);
  panels.forEach((id, i) => el(id).querySelector('.back').onclick = () => {
    if (!i) { go('cena'); return; }
    if (i === 2) { prioridade = null; markChoices(); order([1, 2, 3, 4]); offerEdit.hidden = true; }
    show(panels[i - 1]);
  });
  el('full').onclick = e => { e.preventDefault(); go('antes-depois', 'h2'); };
  el('copy').onclick = async () => {
    const node = el('sampleText');
    try { await navigator.clipboard.writeText(node.innerText); el('status').textContent = ' Ficha copiada.'; }
    catch {
      const sel = getSelection(); sel.removeAllRanges();
      const range = document.createRange(); range.selectNodeContents(node); sel.addRange(range);
      el('status').textContent = ' Texto selecionado. Use Copiar no seu aparelho.';
    }
  };

  // Checkout: só ativa com a URL oficial da Cakto configurada em js/config.js.
  const url = checkout(OFERTA, location.search);
  if (url) {
    const a = document.createElement('a');
    a.className = 'btn btn-buy'; a.id = 'buy'; a.href = url; a.rel = 'noopener';
    a.textContent = el('buy').textContent;
    a.onclick = () => event('clique_checkout');
    el('buy').replaceWith(a);
  } else {
    el('commercial').textContent = 'Compra ainda não liberada nesta versão. Quando estiver, o botão abrirá o checkout oficial da Cakto, onde aparecem as formas de pagamento e o valor total antes de você confirmar.';
  }

  // Ampliar recortes sem perder a posição na página.
  if (typeof HTMLDialogElement !== 'undefined') {
    const viewer = document.createElement('dialog');
    viewer.className = 'sheet-viewer';
    const bar = document.createElement('div'); bar.className = 'viewer-bar';
    const title = document.createElement('h2'); title.id = 'viewer-title';
    viewer.setAttribute('aria-labelledby', title.id);
    const close = document.createElement('button'); close.type = 'button'; close.textContent = 'Fechar';
    const viewport = document.createElement('div'); viewport.className = 'viewer-viewport';
    viewport.tabIndex = 0; viewport.setAttribute('role', 'region');
    viewport.setAttribute('aria-label', 'Imagem ampliada, role para ler');
    const big = document.createElement('img');
    viewport.append(big); bar.append(title, close); viewer.append(bar, viewport);
    document.body.append(viewer);
    let opener;
    close.onclick = () => viewer.close();
    viewer.addEventListener('click', ev => { if (ev.target === viewer) viewer.close(); });
    viewer.addEventListener('close', () => opener?.focus({preventScroll: true}));
    const zoomables = document.querySelectorAll('#items img, .stack-sheet img');
    for (const image of zoomables) {
      const d = image.closest('details');
      const name = d ? 'Ficha ' + d.dataset.n : 'Ficha 1';
      const isPhone = !!image.closest('.mini-phone');
      const button = document.createElement('button');
      button.type = 'button'; button.className = 'zoom' + (isPhone ? ' zoom-phone' : '');
      button.setAttribute('aria-haspopup', 'dialog');
      button.setAttribute('aria-label', 'Ampliar ' + (isPhone ? 'tela do celular' : 'recorte') + ' da ' + name);
      const cap = document.createElement('span'); cap.textContent = 'Ampliar';
      image.replaceWith(button); button.append(image, cap);
      button.onclick = () => {
        opener = button;
        title.textContent = name + (isPhone ? ' · tela do celular' : ' · recorte ampliado');
        big.src = image.currentSrc || image.src; big.alt = image.alt;
        viewer.classList.toggle('tall', isPhone);
        viewer.showModal(); viewport.scrollTo(0, 0); close.focus();
      };
    }
  }
  event('entrada');
})();
