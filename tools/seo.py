"""SEO and GEO for Brazil vs Australia: the FAQ (questions people search for, answered with the
match's own numbers), JSON-LD (WebPage, Dataset, FAQPage), llms.txt, llms-full.txt, dados.json,
robots.txt and sitemap.xml. Imported by build.py."""
import json, re

HOJE = '2026-12-24'
ORG_FULL = {'@type': 'Organization', '@id': 'https://biblioverse.org/#org', 'name': 'BiblioVerse', 'url': 'https://biblioverse.org/',
            'logo': 'https://biblioverse.org/images/logo.png', 'sameAs': ['https://www.linkedin.com/company/biblioverse.org']}
ORG = {'@id': 'https://biblioverse.org/#org'}


def _v(rows, nome, lang, k):
    return rows[nome][lang][k]


def faq(lang, jogo, pre, B, A):
    rows = {r['pt']['nome']: r for r in jogo + pre}
    d, n0 = len(jogo), len(jogo) - A - B
    h = rows['Homicídios']['num']; kh = round(h['br'] / h['au'])
    golsBr = [r[lang]['nome'] for r in jogo if r['w'] == 'br']
    lista = ', '.join(golsBr[:-1]) + (' e ' if lang == 'pt' else ' and ') + golsBr[-1]
    V = lambda nome, k: _v(rows, nome, lang, k)
    if lang == 'pt':
        lista = lista.lower().replace('(ods)', '(ODS)').replace('co₂', 'CO₂').replace('fifa', 'FIFA')
        return [
         ('Qual país é melhor, Brasil ou Austrália?',
          f'Nos {d} indicadores oficiais comparados aqui, a Austrália se sai melhor em {A} e o Brasil em {B}. Nos outros {n0}, ninguém marca. A vantagem australiana é maior em segurança, renda, educação e instituições. O Brasil vence em parte do meio ambiente e do trato com os animais, e no futebol. Os números mostram onde cada país está, não quem é melhor como povo.'),
         ('Brasil x Austrália: quem ganha?',
          f'A Austrália, de goleada: Canarinho {B} × {A} Socceroos. Cada indicador é um lance, e o país com o melhor resultado marca o gol. Só valem comparações proporcionais, como taxas, valores por pessoa e posições em rankings.'),
         ('Em que o Brasil é melhor que a Austrália?',
          f'O Brasil marca {B} gols, um em cada um destes lances: {lista}.'),
         ('É melhor morar no Brasil ou na Austrália?',
          f'Nos números, a vida material é mais fácil na Austrália: o salário mínimo compra cerca de 4,9 vezes mais, na mesma jornada, e a taxa de homicídios é cerca de {kh} vezes menor ({V("Homicídios", "au")} contra {V("Homicídios", "br")}). Mas morar lá custa caro: quem aluga compromete 33,7% da renda. E nenhum índice mede família, idioma, clima ou a sensação de estar em casa.'),
         ('Qual é maior, o Brasil ou a Austrália?',
          f'O Brasil. Tem {V("População", "br")} de habitantes, cerca de 7,6 vezes a população australiana ({V("População", "au")}), e 8,51 milhões de km², um pouco mais que os 7,69 milhões da Austrália. A economia brasileira também é maior no total ({V("Tamanho da economia (PIB)", "br").split(" · ")[0]} contra {V("Tamanho da economia (PIB)", "au").split(" · ")[0]}), mas por pessoa a australiana produz cerca de seis vezes mais.'),
         ('Quem é melhor no futebol, Brasil ou Austrália?',
          f'O Brasil. Tem cinco Copas do Mundo, está em {V("Futebol", "br").split(" · ")[0]} no ranking da FIFA, contra {V("Futebol", "au").split(" · ")[0]} da Austrália, e venceu o único jogo entre os dois em Copas, 2 a 0 em 2006. É o último gol da partida.'),
         ('De onde vêm os números?',
          'De órgãos oficiais e índices internacionais, como FMI, Banco Mundial, ONU, OCDE, FAO, IBGE e o escritório de estatística australiano (ABS). Cada lance traz a fonte, a edição e links para conferir. Números atualizados em dezembro de 2026.'),
        ]
    lista = lista[0] + lista[1:].lower().replace('(sdgs)', '(SDGs)').replace('co₂', 'CO₂').replace('fifa', 'FIFA')
    return [
     ('Which country is better, Brazil or Australia?',
      f'Across the {d} official indicators compared here, Australia does better in {A} and Brazil in {B}. In the other {n0}, nobody scores. Australia\'s lead is biggest in safety, income, education and institutions. Brazil wins on parts of the environment and the treatment of animals, and in football. The numbers show where each country stands, not who is better as a people.'),
     ('Brazil vs Australia: who wins?',
      f'Australia, by a thrashing: Canarinho {B}–{A} Socceroos. Every indicator is a play, and the country with the better result scores the goal. Only proportional comparisons count, such as rates, per person values and ranking positions.'),
     ('What is Brazil better at than Australia?',
      f'Brazil scores {B} goals, one in each of these plays: {lista}.'),
     ('Is it better to live in Brazil or Australia?',
      f'On the numbers, material life is easier in Australia: the minimum wage buys about 4.9 times more for the same hours, and the homicide rate is about {kh} times lower ({V("Homicídios", "au")} against {V("Homicídios", "br")}). But living there is expensive: renters spend 33.7% of their income on rent. And no index measures family, language, weather or feeling at home.'),
     ('Which is bigger, Brazil or Australia?',
      f'Brazil. It has {V("População", "br")} people, about 7.6 times Australia\'s population ({V("População", "au")}), and 8.51 million km², slightly more than Australia\'s 7.69 million. Brazil\'s economy is also bigger in total ({V("Tamanho da economia (PIB)", "br").split(" · ")[0]} against {V("Tamanho da economia (PIB)", "au").split(" · ")[0]}), but per person Australia produces about six times more.'),
     ('Who is better at football, Brazil or Australia?',
      f'Brazil. It has five World Cups, sits {V("Futebol", "br").split(" · ")[0]} in the FIFA ranking against Australia\'s {V("Futebol", "au").split(" · ")[0]}, and won the only World Cup match between the two, 2–0 in 2006. It is the last goal of the match.'),
     ('Where do the numbers come from?',
      'From official bodies and international indices such as the IMF, the World Bank, the UN, the OECD, the FAO, Brazil\'s IBGE and the Australian Bureau of Statistics. Every play gives its source, edition and links to check it. Numbers updated in December 2026.'),
    ]


def faq_html(lang, perguntas, E):
    h = 'Perguntas frequentes: Brasil ou Austrália?' if lang == 'pt' else 'Questions people ask: Brazil or Australia?'
    itens = ''.join(f'<div class="faq-i"><h3>{E(q)}</h3><p>{E(a)}</p></div>' for q, a in perguntas)
    return f'<section class="faq" id="perguntas" aria-labelledby="h-faq"><div class="faq-in"><h2 id="h-faq">{E(h)}</h2><div class="faq-l">{itens}</div></div></section>'


def jsonld(lang, T, canon, DOMINIO, jogo, pre, perguntas):
    inl = 'pt-BR' if lang == 'pt' else 'en-AU'
    paises = [{'@type': 'Country', 'name': 'Brasil' if lang == 'pt' else 'Brazil'},
              {'@type': 'Country', 'name': 'Austrália' if lang == 'pt' else 'Australia'}]
    g = [
     {'@type': 'WebPage', '@id': canon + '#pagina', 'url': canon, 'name': T['title'], 'description': T['desc'], 'inLanguage': inl,
      'dateModified': HOJE, 'about': paises, 'publisher': ORG,
      'isPartOf': {'@id': DOMINIO + '#site'}, 'primaryImageOfPage': DOMINIO + ('share.png' if lang == 'pt' else 'share-en.png')},
     {'@type': 'WebSite', '@id': DOMINIO + '#site', 'name': 'Brazil vs Australia', 'alternateName': 'Brasil vs Austrália', 'url': DOMINIO,
      'inLanguage': ['pt-BR', 'en-AU'], 'publisher': ORG},
     ORG_FULL,
     {'@type': 'Dataset', 'name': T['dsNome'], 'description': T['dsDesc'], 'url': canon, 'inLanguage': inl,
      'creator': ORG, 'dateModified': HOJE, 'isAccessibleForFree': True, 'spatialCoverage': paises,
      'temporalCoverage': '2015/2026', 'keywords': T['kw'],
      'variableMeasured': [r[lang]['nome'] for r in pre + jogo],
      'distribution': [{'@type': 'DataDownload', 'encodingFormat': 'application/json', 'contentUrl': DOMINIO + 'dados.json'}]},
     {'@type': 'FAQPage', 'inLanguage': inl, 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in perguntas]},
    ]
    s = json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False)
    return '<script type="application/ld+json">' + s.replace('</', '<\\/') + '</script>'


def _linha(r, lang):
    t = r[lang]
    w = r['w']
    if lang == 'pt':
        quem = 'gol do Brasil' if w == 'br' else 'gol da Austrália' if w == 'au' else 'ninguém marca'
        m = f'{r["min"]}′' if r['min'] else 'aquecimento'
        return f'- {m} · {t["nome"]}: Brasil {t["br"]}; Austrália {t["au"]} → {quem}. Fonte: {t["fonte"]}, {t["ed"]}.'
    quem = 'Brazil goal' if w == 'br' else 'Australia goal' if w == 'au' else 'nobody scores'
    m = f'{r["min"]}′' if r['min'] else 'warm up'
    return f'- {m} · {t["nome"]}: Brazil {t["br"]}; Australia {t["au"]} → {quem}. Source: {t["fonte"]}, {t["ed"]}.'


def arquivos(R, DATA, DOMINIO, UI, montar):
    pre, jogo = montar()
    B, A = jogo[-1]['B'], jogo[-1]['A']
    fq = {l: faq(l, jogo, pre, B, A) for l in ('pt', 'en')}
    nomes = {s['id']: s for s in DATA}

    # dados.json: every play, both languages, machine readable
    dados = {'titulo': 'Brazil vs Australia', 'url': DOMINIO, 'atualizado': HOJE,
             'placar': {'brasil': B, 'australia': A}, 'regra': {'pt': UI['pt']['r'][1][1], 'en': UI['en']['r'][1][1]},
             'lances': [{'minuto': r['min'], 'tema': {l: nomes[r['sec']][l]['nome'] for l in ('pt', 'en')},
                         'indicador': {l: r[l]['nome'] for l in ('pt', 'en')},
                         'brasil': {l: r[l]['br'] for l in ('pt', 'en')}, 'australia': {l: r[l]['au'] for l in ('pt', 'en')},
                         'vencedor': {'br': 'brasil', 'au': 'australia'}.get(r['w']),
                         'fonte': r['en']['fonte'], 'edicao': {l: r[l]['ed'] for l in ('pt', 'en')},
                         'links': [l['u'] for l in r['links']]} for r in pre + jogo]}
    (R / 'dados.json').write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding='utf-8')

    def bloco(lang):
        T = UI[lang]
        out = []
        for sid in sorted([s['id'] for s in DATA], key=lambda s: s != 'gente'):
            rs = [r for r in pre + jogo if r['sec'] == sid]
            if rs:
                out.append(f'\n### {nomes[sid][lang]["nome"]}\n')
                out += [_linha(r, lang) for r in rs]
        return out

    pt, en = fq['pt'], fq['en']
    curto = [
     '# Brazil vs Australia', '',
     f'> Brasil e Austrália comparados como uma partida de futebol: cada indicador oficial é um lance, e quem se sai melhor marca o gol. Placar final: Brasil (Canarinho) {B} × {A} Austrália (Socceroos), em {len(jogo)} lances. Brazil and Australia compared as a football match: every official indicator is a play, and whoever does better scores. Final score: Brazil {B}, Australia {A}.', '',
     f'Atualizado em dezembro de 2026. Feito pela BiblioVerse (https://biblioverse.org/). Só valem gol comparações proporcionais (taxas, valores por pessoa, notas e posições em rankings); totais aparecem só como contexto.', '',
     '## Páginas / Pages', '',
     f'- [Brazil vs Australia, em português]({DOMINIO}): a partida completa, lance a lance, com fontes.',
     f'- [Brazil vs Australia, in English]({DOMINIO}en/): the full match, play by play, with sources.',
     f'- [Todos os lances em texto / Every play as text]({DOMINIO}llms-full.txt)',
     f'- [Dados em JSON / Data as JSON]({DOMINIO}dados.json)', '',
     '## Perguntas frequentes', '']
    for q, a in pt:
        curto += [f'**{q}**', a, '']
    curto += ['## Questions people ask', '']
    for q, a in en:
        curto += [f'**{q}**', a, '']
    (R / 'llms.txt').write_text('\n'.join(curto).rstrip() + '\n', encoding='utf-8')

    longo = curto[:6] + ['## Todos os lances (português)'] + bloco('pt') + ['', '## Every play (English)'] + bloco('en')
    (R / 'llms-full.txt').write_text('\n'.join(longo).rstrip() + '\n', encoding='utf-8')

    (R / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {DOMINIO}sitemap.xml\n', encoding='utf-8')
    urls = [(DOMINIO, 'pt-BR'), (DOMINIO + 'en/', 'en')]
    alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{u}"/>' for u, h in urls) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{DOMINIO}"/>'
    sm = ''.join(f'<url><loc>{u}</loc><lastmod>{HOJE}</lastmod>{alts}</url>' for u, _ in urls)
    sm += f"<url><loc>{DOMINIO}{PRIV['pt']['arq']}</loc></url><url><loc>{DOMINIO}en/{PRIV['en']['arq']}</loc></url>"  # privacidade, sem data
    (R / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'
                                   + sm + '</urlset>\n', encoding='utf-8')


PRIV = {
 'pt': {'arq': 'privacidade.html', 'h': 'Política de privacidade', 'volta': 'Voltar para a partida',
        'desc': 'Quais dados podem ser tratados ao visitar o Brazil vs Australia: sem cadastro, sem cookies, sem publicidade e sem rastrear quem visita.',
        'p': ['Em resumo: não há cadastro, não usamos cookies nem publicidade, e não guardamos nada sobre quem visita.',
              'Esta página explica quais dados podem ser tratados quando você visita o Brazil vs Australia, em linha com a Lei Geral de Proteção de Dados (LGPD, Lei 13.709/2018) e com a lei de privacidade da Austrália (Privacy Act 1988).',
              'O que não fazemos: não pedimos cadastro, login ou pagamento. Não há formulário que envie dados para nós. Não usamos cookies nem publicidade. Não vendemos nem compartilhamos dados pessoais.',
              'Serviços de terceiros: o site é hospedado no GitHub Pages, que registra dados técnicos de acesso, como o endereço IP, para manter o serviço no ar. As fontes vêm do Google Fonts, então o seu navegador pede os arquivos ao Google. A barra no topo vem da BiblioVerse. Se o site contar visitas, a contagem será feita pelo Cloudflare Web Analytics, que não grava cookies nem segue você por outros sites; só vemos os totais, nunca quem você é.',
              'Links externos: cada lance tem links para as fontes dos números. Ao abrir um deles, você passa a seguir a política de privacidade daquele site.',
              'Última atualização: 21 de dezembro de 2026.']},
 'en': {'arq': 'privacy.html', 'h': 'Privacy policy', 'volta': 'Back to the match',
        'desc': 'What data may be processed when you visit Brazil vs Australia: no sign up, no cookies, no advertising and no tracking of who visits.',
        'p': ['In short: no sign up, no cookies, no advertising, and nothing kept about who visits.',
              'This page explains what data may be processed when you visit Brazil vs Australia, in line with Australia\'s Privacy Act 1988 and Brazil\'s data protection law (LGPD, Law 13,709/2018).',
              'What we do not do: we ask for no sign up, login or payment. No form sends data to us. We use no cookies and no advertising. We do not sell or share personal data.',
              'Third party services: the site is hosted on GitHub Pages, which logs technical access data, such as IP addresses, to keep the service running. Fonts come from Google Fonts, so your browser requests the files from Google. The bar at the top comes from BiblioVerse. If the site counts visits, it will use Cloudflare Web Analytics, which sets no cookies and does not follow you across other sites; we only see totals, never who you are.',
              'External links: every play links to the sources of its numbers. When you open one, that site\'s privacy policy applies.',
              'Last updated: 21 December 2026.']},
}


# Barra dos projetos especiais da BiblioVerse; o espaço dela já fica reservado no site.css (--bv)
BARRA = '''<!-- BiblioVerse Superbar --><nav id="bvbar" class="bvbar" data-current="brasilvsaustralia" data-bar="specials" data-offset="none" data-bg="#121A33" data-fg="#ffffff" data-accent="#1F49C7" aria-label="BiblioVerse" style="position:fixed;top:0;left:0;right:0;height:36px;z-index:9000;background:#121A33"><a href="https://biblioverse.org" style="color:#fff;line-height:36px;padding:0 14px;font-weight:700;text-decoration:none;font-family:sans-serif">BiblioVerse</a></nav>'''


def paginas_extras(R, DOMINIO, E):
    for lang, P in PRIV.items():
        raiz = '' if lang == 'pt' else '../'
        url = DOMINIO + ('' if lang == 'pt' else 'en/') + P['arq']
        corpo = ''.join(f'<p>{E(x)}</p>' for x in P['p'])
        html = f'''<!DOCTYPE html>
<html lang="{'pt-BR' if lang == 'pt' else 'en-AU'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(P['h'])} · Brazil vs Australia</title>
<meta name="description" content="{E(P['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{E(P['h'])} · Brazil vs Australia">
<meta property="og:description" content="{E(P['desc'])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMINIO}share{'' if lang == 'pt' else '-en'}.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1F49C7">
<link rel="icon" href="{raiz}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{raiz}apple-touch-icon.png">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anybody:wdth,wght@50..150,500..900&family=Kumbh+Sans:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="{raiz}assets/site.css">
<script src="https://biblioverse.org/superbar_specials.js" defer></script>
</head>
<body>
{BARRA}
<a class="skip" href="#conteudo">{E('Pular para o conteúdo' if lang == 'pt' else 'Skip to content')}</a>
<main class="simples" id="conteudo"><p><a href="{raiz or './'}">{E(P['volta'])}</a></p><h1>{E(P['h'])}</h1>{corpo}</main>
<footer class="rodape"><p>© 2026 BiblioVerse · <a href="{P['arq']}">{E(P['h'])}</a></p></footer>
</body>
</html>
'''
        (R / ('' if lang == 'pt' else 'en') / P['arq']).write_text(html, encoding='utf-8')

    erro = '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Página não encontrada · Brazil vs Australia</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anybody:wdth,wght@50..150,500..900&family=Kumbh+Sans:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="/assets/site.css">
<script src="https://biblioverse.org/superbar_specials.js" defer></script>
</head>
<body>
''' + BARRA + '''
<main class="simples"><h1>Bola fora</h1><p>Esta página não existe. <a href="/">Voltar para a partida</a>.</p>
<h2>Ball out of play</h2><p>This page does not exist. <a href="/en/">Back to the match</a>.</p></main>
</body>
</html>
'''
    (R / '404.html').write_text(erro, encoding='utf-8')
    (R / 'site.webmanifest').write_text(json.dumps({
        'name': 'Brazil vs Australia', 'short_name': 'BRA x AUS', 'start_url': '/', 'display': 'browser',
        'background_color': '#FFFFFF', 'theme_color': '#1F49C7',
        'icons': [{'src': '/favicon.svg', 'sizes': 'any', 'type': 'image/svg+xml'},
                  {'src': '/apple-touch-icon.png', 'sizes': '180x180', 'type': 'image/png'},
                  {'src': '/icon-192.png', 'sizes': '192x192', 'type': 'image/png'},
                  {'src': '/icon-512.png', 'sizes': '512x512', 'type': 'image/png'},
                  {'src': '/icon-maskable.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}]}, ensure_ascii=False, indent=1), encoding='utf-8')
