function plano(prazo, prioridade) {
  const q1 = Object.hasOwn(COPY.q1,prazo) ? prazo : 'Q1_SKIP';
  const q2 = Object.hasOwn(COPY.q2,prioridade) ? prioridade : 'Q2_SKIP';
  const item = COPY.q2[q2];
  let free = item.free;
  if (free === 'FREE_F1' && q1 === 'Q1_T7') free = 'FREE_F1_2D';
  if (q1 === 'Q1_TND' && q2 === 'Q2_SKIP') free = 'FREE_LISTA';
  const first = item.free === 'FREE_F3' ? 3 : item.free === 'FREE_F2' ? 2 : 1;
  return {q1,q2,free,scene:item.scene, prazo:COPY.q1[q1].action, prioridade:item.action,
    order:[first,...[1,2,3,4].filter(n => n !== first)],neutral:q1==='Q1_SKIP' && q2==='Q2_SKIP'};
}
function checkout(config, query) {
  // A URL aprovada pelo vendedor e os códigos de campanha são configurados em arquivo local.
  try {
    const u = new URL(config.url);
    if (u.origin !== 'https://pay.cakto.com.br' || u.username || u.password || !/^\/[A-Za-z0-9_-]+$/.test(u.pathname) || u.hash || u.search) return null;
    const input = new URLSearchParams(query);
    for (const [key, allowed] of Object.entries(config.campanhas)) {
      if (!['utm_source','utm_medium','utm_campaign','utm_term','utm_content','src','sck'].includes(key)) continue;
      const value=input.get(key);
      if (allowed.includes(value)) u.searchParams.set(key,value);
    }
    return u.href;
  } catch { return null; }
}
