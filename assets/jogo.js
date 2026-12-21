// Brazil vs Australia: the scoreboard, the clock and the ball follow the play you are reading.
{
  const J = window.JOGO || {};
  const plays = [...document.querySelectorAll('.lance')];
  const sb = document.getElementById('sb'), sa = document.getElementById('sa'), clk = document.getElementById('clk');
  const campo = document.getElementById('campo'), bola = document.getElementById('bola'), tb = document.getElementById('tb');
  const agMin = document.getElementById('agMin'), agTxt = document.getElementById('agTxt');
  const navLinks = [...document.querySelectorAll('.temas a')];
  const temas = [...document.querySelectorAll('.tema')];
  let cur = -2, lastB = 0, lastA = 0, temaAtual = '';

  const bump = el => { el.classList.remove('bump'); void el.offsetWidth; el.classList.add('bump'); };

  // Brazil attacks the top goal (Australia's), Australia the bottom one.
  function posicao(i, w) {
    const j = ((i * 37) % 23) - 11;          // a little sideways drift so the ball looks alive
    if (w === 'br') return [50 + j * .4, 5];
    if (w === 'au') return [50 + j * .4, 95];
    if (i < 0) return [50, 50];
    return [50 + j * 1.6, 42 + ((i * 53) % 17)];
  }

  function mostrar(i) {
    if (i === cur) return;
    cur = i;
    const p = plays[i];
    const w = p ? p.dataset.w : '';
    const B = p ? +p.dataset.b : 0, A = p ? +p.dataset.a : 0;
    if (B !== lastB) { sb.textContent = B; if (B > lastB) bump(sb); lastB = B; }
    if (A !== lastA) { sa.textContent = A; if (A > lastA) bump(sa); lastA = A; }
    const m = p ? +p.dataset.min : 0;
    clk.textContent = (m || 0) + '’';
    const [x, y] = posicao(p ? i : -1, w);
    if (bola) { bola.style.left = x + '%'; bola.style.top = y + '%'; }
    if (tb) tb.style.left = (w === 'br' ? 94 : w === 'au' ? 6 : 50 + (((i * 37) % 23) - 11) * 1.2) + '%';
    if (campo && w) { const c = w === 'br' ? 'gol-top' : 'gol-bot'; campo.classList.remove('gol-top', 'gol-bot'); void campo.offsetWidth; campo.classList.add(c); }
    if (agMin) agMin.textContent = m ? m + '’' : '';
    if (agTxt) {
      agTxt.textContent = '';
      if (!p) { agTxt.textContent = J.ini || ''; return; }
      const b = document.createElement('b'); b.textContent = p.querySelector('h3').textContent;
      const s = document.createElement('span');
      s.textContent = w ? J.gol[w] : (m ? J.neutro : '');
      if (w) s.className = 'c-' + w;
      agTxt.append(b, s);
    }
  }

  function tema(id) {
    if (id === temaAtual) return;
    temaAtual = id;
    navLinks.forEach(a => a.setAttribute('aria-current', a.hash === '#' + id ? 'true' : 'false'));
    const on = navLinks.find(a => a.hash === '#' + id);
    if (on) on.parentElement.scrollTo({ left: on.offsetLeft - 40, behavior: 'smooth' });
  }

  let pend = false;
  function ler() {
    pend = false;
    const linha = innerHeight * 0.45;
    let i = -1;
    for (let k = 0; k < plays.length; k++) { if (plays[k].getBoundingClientRect().top < linha) i = k; else break; }
    mostrar(i);
    let t = '';
    for (const s of temas) { if (s.getBoundingClientRect().top < linha) t = s.id; else break; }
    tema(t);
  }
  addEventListener('scroll', () => { if (!pend) { pend = true; requestAnimationFrame(ler); } }, { passive: true });
  addEventListener('resize', ler);
  ler();
}

// Chart columns: a click jumps to that play (keyboard users have the topic links)
document.querySelector('.pc-cols')?.addEventListener('click', e => {
  const c = e.target.closest('.pc');
  if (c) document.getElementById(c.dataset.to)?.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
});
