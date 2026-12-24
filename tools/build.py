"""Brazil vs Australia: builds index.html (Portuguese) and en/index.html (English)
from data/lances.json. Run: python tools/build.py

The match: every indicator is a play. The country with the better result scores.
Only proportional comparisons (rates, per person values, ranks, index scores) can score;
absolute totals never do. Brazil is the home team, so it is listed first.
"""
import json, math, pathlib, html
import seo

R = pathlib.Path(__file__).resolve().parent.parent
DATA = json.loads((R / 'data/lances.json').read_text(encoding='utf-8'))
ATUALIZADO = {'pt': 'dezembro de 2026', 'en': 'December 2026'}
DOMINIO = 'https://brasilvsaustralia.biblioverse.org/'
PRE = 'gente'  # warm up: numbers that introduce the teams, nobody scores

E = lambda s: html.escape(str(s), quote=True)

UI = {
 'pt': {
  'lang': 'pt-BR', 'title': 'Brasil ou Austrália: qual país é melhor? {n} números',
  'desc': 'Brasil x Austrália, quem ganha? {n} indicadores oficiais comparados como uma partida de futebol, de salário e segurança a meio ambiente. Placar: {b} × {a}.',
  'dsNome': 'Brasil x Austrália: comparação de indicadores oficiais',
  'dsDesc': 'Comparação entre Brasil e Austrália em {n} indicadores oficiais de instituições, economia, trabalho, educação, saúde, desigualdade, segurança, animais, meio ambiente e esporte, mais dois números de contexto (população e área por pessoa), com fonte e edição de cada número.',
  'kw': ['Brasil ou Austrália', 'qual país é melhor', 'comparação Brasil Austrália', 'morar no Brasil ou na Austrália', 'Brasil x Austrália'],
  'br': 'Canarinho', 'au': 'Socceroos', 'brS': 'BRA', 'auS': 'AUS', 'brP': 'Brasil', 'auP': 'Austrália',
  'h1': 'Nos números oficiais, a Austrália goleia o Brasil',
  'lede': lambda n, b, e: f'Brasil ou Austrália, qual país é melhor? São {n} indicadores oficiais em campo, de democracia a segurança. Em cada um, o país que se sai melhor marca um gol. O Canarinho marca {b}, {e} deles no meio ambiente e no trato com os animais.',
  'cta': 'Ver o jogo lance a lance',
  'pressao': 'Pressão da partida, minuto a minuto', 'ataca': lambda t: f'{t} ataca' if t == 'Canarinho' else f'{t} atacam',
  'regras': 'Regras do jogo',
  'r': [('Um lance, um gol', 'Em cada indicador, o país com o melhor resultado marca. Quando os números só descrevem uma diferença, sem lado melhor, a bola fica no meio-campo.'),
        ('Taxa vale mais que total', 'O Brasil tem 7,6 vezes mais habitantes. Só valem gol as comparações proporcionais: taxas, valores por pessoa, notas e posições em rankings. Totais aparecem para contexto, mas ninguém marca com eles.'),
        ('Quanto mais O, maior a vantagem', 'O grito de gol cresce com a distância entre os dois países. Um gol apertado é só “gol”. Vinte vezes menos homicídios é um “goooooool”.'),
        ('Camisa azul', 'Como as duas seleções jogam de amarelo, o Canarinho entra com a camisa azul, a mesma da final da Copa de 1958, na Suécia.')],
  'aquec': 'Aquecimento', 'aquecP': 'Antes do apito, os números que apresentam os dois times. Aqui ninguém marca: tamanho de população e de território não têm lado melhor.',
  't1': '1º tempo', 't2': '2º tempo',
  'interv': 'Intervalo', 'intervP': 'Hora da meat pie e do mate gelado. Ainda tem muito jogo pela frente.',
  'golDo': lambda w, t: f'{w} do {t}' if t == 'Canarinho' else f'{w} dos {t}', 'ate': 'a',
  'gol': 'GOL', 'neutro': 'Bola no meio-campo, ninguém marca', 'absN': 'Número absoluto, ninguém marca',
  'golsTema': lambda b, a: f'Gols no tema: Canarinho {b} × {a} Socceroos',
  'ref': 'Referência mundial: ', 'fonte': 'Fonte: ', 'links': 'Para conferir: ',
  'dot': 'cada ponto = ', 'item': 'Item', 'pre': 'pré',
  'campoAgora': 'Lance atual', 'campoIni': 'Role a página para a bola rolar.',
  'apito': 'Apito final',
  'res': {'big': 'Goleada dos Socceroos', 'au': 'Vitória dos Socceroos', 'br': 'Vitória do Canarinho', 'tie': 'Empate'},
  'ft': lambda d, c: f'Foram {d} lances disputados depois do aquecimento. Em {c} deles um país se saiu melhor e marcou. Nos outros {d - c}, ninguém marca: a diferença não tem lado melhor, o número é absoluto ou as medidas não permitem comparar.',
  'golsBr': 'Os gols do Canarinho',
  'golLinha': lambda r: f'{r["br"]} contra {r["au"]}.',
  'atual': lambda d: f'Números atualizados em {d}. Cada lance traz a fonte para conferir.',
  'rodape': 'Brazil vs Australia é um projeto da',
  'trocar': 'English', 'trocarHref': 'en/', 'temas': 'Temas',
  'shareAlt': lambda b, a: f'Placar de Brasil x Austrália nos números oficiais: Canarinho {b} × {a} Socceroos',
 },
 'en': {
  'lang': 'en-AU', 'title': 'Brazil vs Australia: which is better? {n} numbers compared',
  'desc': 'Brazil or Australia, who wins? {n} official indicators compared as a football match, from wages and safety to the environment. Final score: {b}–{a}.',
  'dsNome': 'Brazil vs Australia: official indicators compared',
  'dsDesc': 'A comparison of Brazil and Australia across {n} official indicators on institutions, the economy, work, education, health, inequality, safety, animals, the environment and sport, plus two context figures (population and land per person), with the source and edition of every figure.',
  'kw': ['Brazil vs Australia', 'which country is better', 'compare Brazil and Australia', 'living in Brazil or Australia', 'Brazil or Australia'],
  'br': 'Canarinho', 'au': 'Socceroos', 'brS': 'BRA', 'auS': 'AUS', 'brP': 'Brazil', 'auP': 'Australia',
  'h1': 'On the official numbers, Australia thrashes Brazil',
  'lede': lambda n, b, e: f'Brazil or Australia, which country is better? {n} official indicators take the field, from democracy to safety. In each one, the country that does better scores a goal. The Canarinho scores {b}, {e} of them on the environment and the treatment of animals.',
  'cta': 'Watch the match play by play',
  'pressao': 'Match momentum, minute by minute', 'ataca': lambda t: f'{t} attack',
  'regras': 'Rules of the game',
  'r': [('One play, one goal', 'In each indicator, the country with the better result scores. When the numbers only describe a difference, with no better side, the ball stays in midfield.'),
        ('Rates beat totals', 'Brazil has 7.6 times more people. Only proportional comparisons count as goals: rates, per person values, scores and ranking positions. Totals appear for context, but nobody scores with them.'),
        ('More Os, bigger lead', 'The goal call grows with the gap between the two countries. A tight win is just a “goal”. Twenty times fewer homicides is a “gooooooal”.'),
        ('Blue shirts', 'Since both teams play in yellow, the Canarinho wears blue, the same kit Brazil wore in the 1958 World Cup final in Sweden.')],
  'aquec': 'Warm up', 'aquecP': 'Before kick off, the numbers that introduce both teams. Nobody scores here: the size of a population or a country has no better side.',
  't1': 'First half', 't2': 'Second half',
  'interv': 'Half time', 'intervP': 'Time for a meat pie and a cold guaraná. Plenty of game left.',
  'golDo': lambda w, t: f'{t} goal', 'ate': 'to',
  'gol': 'GOAL', 'neutro': 'Ball in midfield, nobody scores', 'absN': 'Absolute number, nobody scores',
  'golsTema': lambda b, a: f'Goals in this topic: Canarinho {b} × {a} Socceroos',
  'ref': 'World reference: ', 'fonte': 'Source: ', 'links': 'Check it: ',
  'dot': 'each dot = ', 'item': 'Item', 'pre': 'pre',
  'campoAgora': 'Current play', 'campoIni': 'Scroll down to get the ball rolling.',
  'apito': 'Full time',
  'res': {'big': 'Socceroos thrashing', 'au': 'Socceroos win', 'br': 'Canarinho win', 'tie': 'Draw'},
  'ft': lambda d, c: f'There were {d} contested plays after the warm up. In {c} of them one country did better and scored. In the other {d - c}, nobody scores: the difference has no better side, the number is absolute or the measures cannot be compared.',
  'golsBr': 'The Canarinho goals',
  'golLinha': lambda r: f'{r["br"]} against {r["au"]}.',
  'atual': lambda d: f'Numbers updated in {d}. Every play links to its source.',
  'rodape': 'Brazil vs Australia is a project by',
  'trocar': 'Português', 'trocarHref': '../', 'temas': 'Topics',
  'shareAlt': lambda b, a: f'Brazil vs Australia on the official numbers: Canarinho {b}–{a} Socceroos',
 }}

RESUMO = json.loads((R / 'data/resumo.json').read_text(encoding='utf-8'))

FLAG = {
 'au': '<svg class="flag" viewBox="0 0 60 30" aria-hidden="true"><rect width="60" height="30" fill="#012169"/><svg viewBox="0 0 60 30" width="30" height="15"><clipPath id="fc{i}"><path d="M30,15h30v15zv15h-30zh-30v-15zv-15h30z"/></clipPath><path d="M0,0 60,30M60,0 0,30" stroke="#fff" stroke-width="6"/><path d="M0,0 60,30M60,0 0,30" clip-path="url(#fc{i})" stroke="#C8102E" stroke-width="4"/><path d="M30,0v30M0,15h60" stroke="#fff" stroke-width="10"/><path d="M30,0v30M0,15h60" stroke="#C8102E" stroke-width="6"/></svg><polygon points="15.00,18.00 15.88,20.68 18.52,19.69 16.97,22.05 19.39,23.50 16.58,23.76 16.95,26.55 15.00,24.52 13.05,26.55 13.42,23.76 10.61,23.50 13.03,22.05 11.48,19.69 14.12,20.68" fill="#fff"/><polygon points="45.00,22.20 45.45,23.57 46.80,23.07 46.01,24.27 47.24,25.01 45.81,25.15 46.00,26.57 45.00,25.54 44.00,26.57 44.19,25.15 42.76,25.01 43.99,24.27 43.20,23.07 44.55,23.57" fill="#fff"/><polygon points="37.50,10.70 37.95,12.07 39.30,11.57 38.51,12.77 39.74,13.51 38.31,13.65 38.50,15.07 37.50,14.04 36.50,15.07 36.69,13.65 35.26,13.51 36.49,12.77 35.70,11.57 37.05,12.07" fill="#fff"/><polygon points="45.00,2.70 45.45,4.07 46.80,3.57 46.01,4.77 47.24,5.51 45.81,5.65 46.00,7.07 45.00,6.04 44.00,7.07 44.19,5.65 42.76,5.51 43.99,4.77 43.20,3.57 44.55,4.07" fill="#fff"/><polygon points="52.00,9.20 52.45,10.57 53.80,10.07 53.01,11.27 54.24,12.01 52.81,12.15 53.00,13.57 52.00,12.54 51.00,13.57 51.19,12.15 49.76,12.01 50.99,11.27 50.20,10.07 51.55,10.57" fill="#fff"/><polygon points="48.50,14.70 48.84,15.53 49.74,15.60 49.06,16.18 49.26,17.05 48.50,16.59 47.74,17.05 47.94,16.18 47.26,15.60 48.16,15.53" fill="#fff"/></svg>',
 'br': '<svg class="flag" viewBox="0 0 60 42" aria-hidden="true"><rect width="60" height="42" fill="#009C3B"/><path d="M30,4 56,21 30,38 4,21z" fill="#FFDF00"/><circle cx="30" cy="21" r="10" fill="#002776"/><path d="M20.4,18.6 Q30,15.6 39.7,22.3" stroke="#fff" stroke-width="1.8" fill="none"/></svg>'}
_fl = [0]
def flag(k):
    _fl[0] += 1
    return FLAG[k].replace('{i}', str(_fl[0]))


def vencedor(r):
    """'au', 'br' or '' (nobody scores). Absolute numbers never score."""
    if r.get('abs') and not r.get('num'):
        return ''
    if r.get('rank'):
        a, b = r['rank']['au'], r['rank']['br']
        return 'au' if a < b else 'br' if b < a else ''
    n = r.get('num')
    if n and n.get('better') in ('high', 'low'):
        if n['au'] == n['br']:
            return ''
        au_melhor = n['au'] > n['br'] if n['better'] == 'high' else n['au'] < n['br']
        return 'au' if au_melhor else 'br'
    return ''


def forca(r):
    """How big the lead is, 0.25 (tight) to 1 (huge). Drives bar height and the number of Os."""
    if r.get('rank'):
        k = r['rank']
        return min(1.0, 0.25 + abs(k['au'] - k['br']) / k['total'] * 2.2)
    n = r['num']
    a, b = abs(n['au']), abs(n['br'])
    if min(a, b) == 0:
        return 1.0
    return min(1.0, 0.25 + math.log(max(a, b) / min(a, b)) / math.log(20) * 0.75)


def grito(lang, s):
    os_ = 1 + round(s * 5)
    return ('G' + 'O' * os_ + 'L') if lang == 'pt' else ('G' + 'O' * os_ + 'AL')


def montar():
    """Flatten the sections into plays with minute, winner, cumulative score."""
    pre, jogo = [], []
    for sec in DATA:
        for r in sec['rows']:
            item = dict(r, sec=sec['id'])
            (pre if sec['id'] == PRE else jogo).append(item)
    n = len(jogo)
    b = a = 0
    for i, r in enumerate(jogo):
        r['min'] = max(1, round((i + 1) * 90 / n))
        r['w'] = vencedor(r)
        r['s'] = forca(r) if r['w'] else 0
        if r['w'] == 'br': b += 1
        if r['w'] == 'au': a += 1
        r['B'], r['A'] = b, a
    for r in pre:
        r['min'] = None; r['w'] = ''; r['s'] = 0; r['B'] = r['A'] = 0
    return pre, jogo


def br_num(v, lang):
    s = f'{v:,}'
    return s.replace(',', '.') if lang == 'pt' else s


def dur(m, lang):
    m = round(m)
    if m < 60:
        return f'{m} min'
    h, mm = divmod(m, 60)
    if h < 100:
        return f'{h} h {mm:02d} min' if mm else f'{h} h'
    return f'{br_num(round(m / 60), lang)} h'


def barras(r, w):
    """Mirrored match-stats bar: Brazil grows left from the centre, Australia right."""
    if r.get('rank'):
        k = r['rank']
        vb, va = (k['total'] - k['br'] + 1) / k['total'], (k['total'] - k['au'] + 1) / k['total']
    elif r.get('num'):
        n = r['num']
        top = max(abs(n['au']), abs(n['br']), abs(n.get('ld') or 0)) or 1
        vb, va = abs(n['br']) / top, abs(n['au']) / top
    else:
        return ''
    def lado(k, v):
        c = 'on' if w == k else 'off' if w else 'nt'
        return f'<span class="sb-{k} {c}"><i style="--v:{max(v, .02):.3f}"></i></span>'
    return f'<div class="sbar" aria-hidden="true">{lado("br", vb)}{lado("au", va)}</div>'


def picto(r, lang):
    p = r.get('picto')
    if not p:
        return ''
    n = r['num']
    def fila(k):
        c = max(1, min(80, round(n[k] / p['unit'])))
        return f'<div class="pt-row pt-{k}"><span class="pt-l">{E(UI[lang][k + "P"])}</span><span class="pt-d">' + '<i></i>' * c + '</span></div>'
    return f'<div class="picto">{fila("br")}{fila("au")}<p class="pt-leg">{E(UI[lang]["dot"] + p[lang])}</p></div>'


def itens(r, lang):
    if not r.get('itens'):
        return ''
    T = UI[lang]
    rows = ''.join(f'<tr><td class="it">{E(i[lang])}</td><td class="v-br">{E(dur(i["br"], lang))}</td><td class="v-au">{E(dur(i["au"], lang))}</td></tr>' for i in r['itens'])
    return f'<div class="itens"><table><thead><tr><th>{E(T["item"])}</th><th class="v-br">{E(T["brP"])}</th><th class="v-au">{E(T["auP"])}</th></tr></thead><tbody>{rows}</tbody></table></div>'


def lance(r, lang, idx):
    T, t = UI[lang], r[lang]
    w = r['w']
    if w:
        quem = T['br'] if w == 'br' else T['au']
        chamada = f'<p class="call c-{w}"><span class="grito" style="--s:{r["s"]:.2f}">{grito(lang, r["s"])}</span> <span class="quem">{E("do " + quem if lang == "pt" and w == "br" else "dos " + quem if lang == "pt" else quem)}</span></p>'
    elif r['min'] is None:
        chamada = ''
    else:
        chamada = f'<p class="call c-nt">{E(T["absN"] if r.get("abs") and not r.get("num") else T["neutro"])}</p>'
    def val(k):
        cls = 'win' if w == k else ''
        return f'<div class="v v-{k} {cls}"><span class="v-p">{flag(k)}{E(T[k + "P"])}</span><b>{E(t[k])}</b></div>'
    fator = ''
    if r.get('fator'):
        f = r['fator']
        fator = f'<p class="fator"><b>{E(f["n"] if lang == "pt" else f["n"].replace(",", "."))}</b><span>{E(f[lang])}</span></p>'
    rel = f'<p class="rel">{E(t["rel"])}</p>' if t.get('rel') else ''
    lider = f'<p class="lider">{E(T["ref"] + t["lider"])}</p>' if t.get('lider') and not t['lider'].startswith(('sem ', 'no ')) else ''
    links = ', '.join(f'<a href="{E(l["u"])}" rel="noopener" target="_blank">{E(l[lang])}</a>' for l in r['links'])
    minuto = f'{r["min"]}’' if r['min'] else T['pre']
    aria = E(f'{minuto} {t["nome"]}')
    return (f'<article class="lance w-{w or "nt"}" id="l{idx}" data-w="{w}" data-b="{r["B"]}" data-a="{r["A"]}" data-min="{r["min"] or 0}" data-s="{r["s"]:.2f}" aria-label="{aria}">'
            f'<div class="min" aria-hidden="true">{E(minuto)}</div><div class="corpo">'
            f'<h3>{E(t["nome"])}</h3>{chamada}'
            f'<div class="vals">{val("br")}{val("au")}</div>{barras(r, w)}'
            f'{fator}{picto(r, lang)}{itens(r, lang)}{rel}'
            f'<p class="nota">{E(t["nota"])}</p>{lider}'
            f'<p class="src">{E(T["fonte"] + t["fonte"] + ", " + t["ed"])}. {E(T["links"])}{links}.</p>'
            f'</div></article>')


def pressao(jogo, secs, lang):
    """Hero chart: one column per play, Brazil up, Australia down, height = size of the lead."""
    T = UI[lang]
    cols = []
    for i, r in enumerate(jogo):
        w = r['w']
        lab = f'{r["min"]}’ {r[lang]["nome"]}: ' + (T['golDo'](T['gol'].capitalize() if lang == 'pt' else 'Goal', T['br'] if w == 'br' else T['au']) if w else T['neutro'])
        h = r['s'] if w else 0
        cols.append(f'<span class="pc w-{w or "nt"}" data-to="l{i + len(PREV)}" style="--h:{h:.3f}" title="{E(lab)}"><i></i></span>')
    # topic labels under the columns
    spans, last, k = [], None, 0
    for r in jogo:
        if r['sec'] != last:
            if last: spans.append((last, k))
            last, k = r['sec'], 0
        k += 1
    spans.append((last, k))
    nomes = CURTO[lang]
    labs = ''.join(f'<a href="#t-{sid}" style="grid-column:span {n}">{E(nomes[sid])}</a>' for sid, n in spans)
    half = next(i for i, r in enumerate(jogo) if r['min'] > 45)
    return (f'<figure class="pressao" aria-label="{E(T["pressao"])}" style="--n:{len(jogo)};--ht:{half}">'
            f'<figcaption><span class="lg lg-br">{E(T["ataca"](T["br"]))}</span><span class="lg lg-au">{E(T["ataca"](T["au"]))}</span></figcaption>'
            f'<div class="pc-wrap"><div class="pc-cols" aria-hidden="true">{"".join(cols)}</div><span class="pc-ht" aria-hidden="true">45’</span></div>'
            f'<div class="pc-axis" aria-hidden="true"><span>0’</span><span>90’</span></div>'
            f'<nav class="pc-labs">{labs}</nav></figure>')


PREV = []
CURTO = {'pt': {'instituicoes': 'Direitos', 'economia': 'Economia', 'trabalho': 'Trabalho', 'educacao': 'Educação', 'saude': 'Saúde', 'desigualdade': 'Desigualdade', 'seguranca': 'Segurança', 'animais': 'Animais', 'ambiente': 'Ambiente', 'esporte': 'Esporte'},
         'en': {'instituicoes': 'Rights', 'economia': 'Economy', 'trabalho': 'Work', 'educacao': 'Education', 'saude': 'Health', 'desigualdade': 'Inequality', 'seguranca': 'Safety', 'animais': 'Animals', 'ambiente': 'Environment', 'esporte': 'Sport'}}


def pagina(lang):
    T = UI[lang]
    _fl[0] = 0
    pre, jogo = montar()
    PREV[:] = pre
    B, A = jogo[-1]['B'], jogo[-1]['A']
    env = sum(1 for r in jogo if r['w'] == 'br' and r['sec'] in ('ambiente', 'animais'))
    golsBr = [r for r in jogo if r['w'] == 'br']
    seg = sum(1 for r in golsBr if r['min'] > 45)
    disputados, marcados = len(jogo), A + B
    T = dict(T)
    for k in ('title', 'desc', 'dsDesc'):
        T[k] = T[k].format(n=len(jogo), b=B, a=A, t=len(jogo) + len(pre))
    res = T['res']['big'] if A - B >= 5 else T['res']['au'] if A > B else T['res']['br'] if B > A else T['res']['tie']

    # play by play
    feed, idx = [], 0
    feed.append(f'<section class="tema" id="t-{PRE}"><header class="tema-h"><h2>{E(T["aquec"])}</h2><p>{E(T["aquecP"])}</p></header>')
    for r in pre:
        feed.append(lance(r, lang, idx)); idx += 1
    feed.append('</section>')
    last, half_done = None, False
    for r in jogo:
        if r['sec'] != last:
            if last: feed.append('</section>')
            if r['min'] > 45 and not half_done:
                h = jogo[[j['min'] for j in jogo].index(r['min']) - 1]
                feed.append(f'<aside class="intervalo" id="intervalo"><p class="iv-t">{E(T["interv"])}</p>'
                            f'<p class="iv-s">{flag("br")}<span>{E(T["br"])}</span><b>{h["B"]}</b><i>×</i><b>{h["A"]}</b><span>{E(T["au"])}</span>{flag("au")}</p>'
                            f'<p class="iv-p">{E(T["intervP"])}</p></aside>')
                half_done = True
            sec = next(s for s in DATA if s['id'] == r['sec'])
            rows = [j for j in jogo if j['sec'] == r['sec']]
            gb, ga = sum(j['w'] == 'br' for j in rows), sum(j['w'] == 'au' for j in rows)
            tempo = T['t1'] if r['min'] <= 45 else T['t2']
            feed.append(f'<section class="tema" id="t-{r["sec"]}"><header class="tema-h"><p class="tempo">{E(tempo)}, {rows[0]["min"]}’ {T["ate"]} {rows[-1]["min"]}’</p>'
                        f'<h2>{E(sec[lang]["nome"])}</h2>' + (f'<p>{E(sec[lang]["abre"])}</p>' if sec[lang].get('abre') else '') +
                        f'<p class="gt">{E(T["golsTema"](gb, ga))}</p></header>')
            last = r['sec']
        feed.append(lance(r, lang, idx)); idx += 1
    feed.append('</section>')

    rz = RESUMO[lang]
    chave = ''.join(f'<li><b>{E(k["n"])}</b><span>{E(k["t"])}</span></li>' for k in rz['chave'])
    gols = ''.join(f'<li><b>{r["min"]}’</b><span><strong>{E(r[lang]["nome"])}.</strong> {E(T["golLinha"](r[lang]))}</span></li>' for r in golsBr)
    lead = rz['lead'].format(b=B, seg=seg, env=env)
    regras = ''.join(f'<li><h3>{E(h)}</h3><p>{E(p)}</p></li>' for h, p in T['r'])
    temas = ''.join(f'<a href="#t-{s["id"]}">{E(s[lang]["nome"])}</a>' for s in DATA if s['id'] != PRE)
    raiz = '' if lang == 'pt' else '../'
    canon = DOMINIO + ('' if lang == 'pt' else 'en/')
    perguntas = seo.faq(lang, jogo, pre, B, A)

    return f'''<!DOCTYPE html>
<html lang="{T['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(T['title'])}</title>
<meta name="description" content="{E(T['desc'])}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="pt-BR" href="{DOMINIO}">
<link rel="alternate" hreflang="en" href="{DOMINIO}en/">
<link rel="alternate" hreflang="x-default" href="{DOMINIO}">
<meta property="og:title" content="{E(T['title'])}">
<meta property="og:description" content="{E(T['desc'])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{DOMINIO}share{'' if lang == 'pt' else '-en'}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{E(T['shareAlt'](B, A))}">
<meta property="og:locale" content="{'pt_BR' if lang == 'pt' else 'en_AU'}">
<meta property="og:site_name" content="Brazil vs Australia">
<meta name="twitter:card" content="summary_large_image">
{seo.jsonld(lang, T, canon, DOMINIO, jogo, pre, perguntas)}
<meta name="theme-color" content="#1F49C7">
<link rel="icon" href="{raiz}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{raiz}apple-touch-icon.png">
<link rel="manifest" href="{raiz}site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anybody:wdth,wght@50..150,500..900&family=Kumbh+Sans:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="{raiz}assets/site.css">
<script src="https://biblioverse.org/superbar_specials.js" defer></script>
</head>
<body>
{seo.BARRA}
<a class="skip" href="#jogo">{E(T['cta'])}</a>
<header class="placar" aria-label="{E('Placar' if lang == 'pt' else 'Scoreboard')}">
  <div class="placar-in">
    <span class="tm tm-br">{flag('br')}<span class="nm"><span class="full">{E(T['br'])}</span><span class="short">{E(T['brS'])}</span></span></span>
    <span class="sc" aria-live="polite"><b id="sb">0</b><i>×</i><b id="sa">0</b></span>
    <span class="tm tm-au"><span class="nm"><span class="full">{E(T['au'])}</span><span class="short">{E(T['auS'])}</span></span>{flag('au')}</span>
    <span class="clk" aria-label="{E('Tempo de jogo' if lang == 'pt' else 'Match time')}"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="13" r="8.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M12 8.5V13l3 2" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M9.5 2.5h5M12 2.5v2" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg><span id="clk">0’</span></span>
    <a class="lng" href="{T['trocarHref']}" hreflang="{'en' if lang == 'pt' else 'pt-BR'}">{E(T['trocar'])}</a>
  </div>
  <div class="tira" aria-hidden="true"><span class="tira-bola" id="tb"></span></div>
</header>

<section class="hero">
  <div class="hero-in">
    <div class="hero-txt">
      <h1>{E(T['h1'])}</h1>
      <p class="lede">{E(T['lede'](disputados, B, env))}</p>
      <a class="btn" href="#jogo">{E(T['cta'])}</a>
    </div>
    <p class="final-big" aria-label="{E(f"{T['br']} {B}, {T['au']} {A}")}">
      <span class="fb fb-br">{flag('br')}<span>{E(T['br'])}</span></span>
      <b class="n n-br">{B}</b><i>×</i><b class="n n-au">{A}</b>
      <span class="fb fb-au">{flag('au')}<span>{E(T['au'])}</span></span>
    </p>
  </div>
  {pressao(jogo, DATA, lang)}
</section>

<section class="regras" aria-labelledby="h-regras">
  <h2 id="h-regras">{E(T['regras'])}</h2>
  <ol>{regras}</ol>
</section>

<nav class="temas" aria-label="{E(T['temas'])}"><div class="scroll">{temas}</div></nav>

<main class="partida" id="jogo">
  <div class="campo-col" aria-hidden="true">
    <div class="campo" id="campo">
      <span class="gol-net g-top"></span><span class="gol-net g-bot"></span>
      <svg class="linhas" viewBox="0 0 68 105" preserveAspectRatio="none"><g fill="none" stroke="currentColor" stroke-width=".5"><rect x="1" y="1" width="66" height="103"/><path d="M1 52.5h66"/><circle cx="34" cy="52.5" r="9.15"/><rect x="13.85" y="1" width="40.3" height="16.5"/><rect x="24.84" y="1" width="18.32" height="5.5"/><rect x="13.85" y="87.5" width="40.3" height="16.5"/><rect x="24.84" y="98.5" width="18.32" height="5.5"/><path d="M26.7 17.5a9.15 9.15 0 0 0 14.6 0M26.7 87.5a9.15 9.15 0 0 1 14.6 0"/></g><g fill="currentColor"><circle cx="34" cy="52.5" r=".6"/><circle cx="34" cy="12" r=".5"/><circle cx="34" cy="93" r=".5"/></g></svg>
      <span class="ponta p-top">{flag('au')}{E(T['au'])}</span><span class="ponta p-bot">{flag('br')}{E(T['br'])}</span>
      <span class="bola" id="bola"></span>
    </div>
    <p class="agora" id="agora"><span class="ag-min" id="agMin">0’</span><span class="ag-txt" id="agTxt">{E(T['campoIni'])}</span></p>
  </div>
  <div class="feed">
    {''.join(feed)}
  </div>
</main>

<section class="fim" id="fim">
  <div class="fim-in">
    <p class="apito">{E(T['apito'])}</p>
    <p class="fim-placar">{flag('br')}<b class="n-br">{B}</b><i>×</i><b class="n-au">{A}</b>{flag('au')}</p>
    <p class="fim-res">{E(res)}</p>
    <p class="fim-ft">{E(T['ft'](disputados, marcados))}</p>
    <div class="resumo">
      <h2>{E(rz['h'])}</h2>
      <p class="lead">{E(lead)}</p>
      <p>{E(rz['p'])}</p>
      <ul class="chave">{chave}</ul>
      <h3>{E(T['golsBr'])}</h3>
      <ol class="gols-br">{gols}</ol>
      <h3>{E(rz['naoh'])}</h3>
      <p>{E(rz['nao'])}</p>
    </div>
  </div>
</section>

{seo.faq_html(lang, perguntas, E)}

<footer class="rodape">
  <p>{E(T['atual'](ATUALIZADO[lang]))}</p>
  <p>{E(T['rodape'])} <a href="https://biblioverse.org/">BiblioVerse</a>. <a href="{T['trocarHref']}">{E(T['trocar'])}</a></p>
  <p>© 2026 BiblioVerse · <a href="{seo.PRIV[lang]['arq']}">{E(seo.PRIV[lang]['h'])}</a></p>
</footer>
<script>window.JOGO={json.dumps({'ini': T['campoIni'], 'neutro': T['neutro'], 'gol': {'br': T['golDo']('Gol' if lang == 'pt' else 'Goal', T['br']), 'au': T['golDo']('Gol' if lang == 'pt' else 'Goal', T['au'])}}, ensure_ascii=False)}</script>
<script src="{raiz}assets/jogo.js" defer></script>
</body>
</html>
'''


if __name__ == '__main__':
    (R / 'index.html').write_text(pagina('pt'), encoding='utf-8')
    (R / 'en').mkdir(exist_ok=True)
    (R / 'en/index.html').write_text(pagina('en'), encoding='utf-8')
    pre, jogo = montar()
    seo.arquivos(R, DATA, DOMINIO, UI, montar)
    seo.paginas_extras(R, DOMINIO, E)
    print(f'Canarinho {jogo[-1]["B"]} x {jogo[-1]["A"]} Socceroos, {len(jogo)} lances')
