#!/usr/bin/env python3
# Uso: python3 src/build.py https://SEU-USUARIO.github.io
import sys,os,re,html,json,datetime
sys.path.insert(0,os.path.dirname(__file__))
from artigos2 import A
URL=(sys.argv[1] if len(sys.argv)>1 else "https://example.github.io").rstrip("/")
PUB="pub-1337848319192414"
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),".."))
D="2026-12-31"; DB="31 de dezembro de 2026"
CANAL="https://www.youtube.com/@Kaskratt"
LOGO=open(os.path.join(ROOT,"src/logo.svg")).read()
e=html.escape
def w(p,t):
    p=os.path.join(ROOT,p); os.makedirs(os.path.dirname(p),exist_ok=True); open(p,"w",encoding="utf-8").write(t)
def capa(a,big=False):
    n=sum(map(ord,a["slug"]))%4
    x=[0,-60,50,-20][n]; y=[0,40,-30,70][n]
    l1,l2=a["capa"]; fs=92 if max(len(l1),len(l2))>9 else 108
    return f'''<svg class="capa" viewBox="0 0 640 400" aria-hidden="true" preserveAspectRatio="xMinYMax slice"><rect width="640" height="400" fill="#09090F"/><g transform="translate({x} 0)"><path fill="#B30A00" d="M430 0H600L440 400H270Z"/><path fill="{a['cor']}" d="M622 0H668L508 400H462Z"/><path fill="#FFF8E6" d="M690 0H700L540 400H530Z"/></g><g fill="#09090F" transform="translate(0 {y})"><path d="M300 190L430 98L516 60L397 142Z"/><path d="M420 300L520 229L586 200L494 263Z"/><path d="M500 90L578 35L630 12L558 61Z"/></g><g font-family="Anton,Impact,sans-serif" font-size="{fs}" stroke="#170D10" stroke-width="14" stroke-linejoin="round" paint-order="stroke"><text x="36" y="252" fill="#FFF8E6">{e(l1.upper())}</text><text x="36" y="{252+fs+4}" fill="{a['cor']}">{e(l2.upper())}</text></g></svg>'''
def page(path,title,desc,body,ld=None,typ="website",cls="",noindex=False):
    u=URL+path
    nav=[("/artigos/","Artigos"),("/sobre/","Sobre"),("/contato/","Contato")]
    n="".join(f'<a href="{h}"{" aria-current=page" if path.startswith(h) else ""}>{t}</a>' for h,t in nav)
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{'<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{u}">'}
<meta name="google-adsense-account" content="ca-{PUB}">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-{PUB}" crossorigin="anonymous"></script>
<meta name="theme-color" content="#170D10">
<meta property="og:type" content="{typ}"><meta property="og:site_name" content="Kaskratt"><meta property="og:locale" content="pt_BR">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{u}"><meta property="og:image" content="{URL}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/anton.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
{'<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>' if ld else ''}
</head>
<body class="{cls}">
<a class="pular" href="#conteudo">Ir para o conteúdo</a>
<header class="topo"><a class="marca" href="/" aria-label="Kaskratt, página inicial">{LOGO}</a><nav aria-label="Principal">{n}<a class="yt" href="{CANAL}" rel="noopener">Canal no YouTube</a></nav></header>
<main id="conteudo">
{body}
</main>
<footer class="rodape"><div>
<p class="aviso">Site de fãs, com textos próprios de análise e comentário. Nomes de obras e personagens pertencem aos seus autores e editoras, sem vínculo com este site.</p>
<nav aria-label="Rodapé"><a href="/artigos/">Artigos</a><a href="/sobre/">Sobre</a><a href="/contato/">Contato</a><a href="/privacidade/">Privacidade</a><a href="/termos/">Termos de uso</a><a href="{CANAL}" rel="noopener">YouTube</a></nav>
<p>© 2026 Kaskratt</p></div></footer>
</body>
</html>
'''
def card(a,h="h3"):
    return f'<article class="card"><a href="/artigos/{a["slug"]}/">{capa(a)}<div><p class="obra">{e(a["obra"])}</p><{h}>{e(a["titulo"])}</{h}><p>{e(a["resumo"])}</p></div></a></article>'
def mins(a): return max(2,round(len(re.sub("<[^>]+>"," ",a["corpo"]).split())/200))
B={a["slug"]:a for a in A}
dest=B["infinito-do-gojo-como-sukuna-venceu"]
guias=[a for a in A if a["obra"]=="Guia"]; resto=[a for a in A if a is not dest and a not in guias]
home=f'''<section class="abre"><a href="/artigos/{dest['slug']}/">{capa(dest)}<div><h1>O detalhe que você perderia sozinho</h1><p>O Kaskratt pausa o episódio e explica: poderes, símbolos, nomes e cenas de anime que dizem mais do que parecem.</p><p class="cta"><strong>{e(dest['titulo'])}</strong><span>Ler agora</span></p></div></a></section>
<section class="bloco"><h2>Para ler depois do episódio</h2><div class="grade">{"".join(card(a) for a in resto[:6])}</div><p class="mais"><a href="/artigos/">Ver todos os artigos</a></p></section>
<section class="faixa"><div class="bloco"><h2>Está começando agora?</h2><div class="grade duas">{"".join(card(a) for a in guias)}</div></div></section>
<section class="bloco canal"><h2>Prefere em um minuto?</h2><p>O canal publica Shorts de anime com uma ideia por vídeo. Os artigos daqui são a versão com calma.</p><a class="bt" href="{CANAL}/shorts" rel="noopener">Assistir aos Shorts</a></section>'''
w("index.html",page("/","Kaskratt | Detalhes, teorias e curiosidades de anime","Artigos em português sobre poderes, símbolos e cenas de Jujutsu Kaisen, One Piece, JoJo, Chainsaw Man e outros animes.",home,{"@context":"https://schema.org","@type":"WebSite","name":"Kaskratt","url":URL+"/","inLanguage":"pt-BR","sameAs":[CANAL]}))
obras=[]
for a in A:
    if a["obra"] not in obras: obras.append(a["obra"])
lst='<section class="bloco"><h1>Artigos</h1><p class="intro">Todos os textos, separados por obra. Cada um avisa no começo até onde vão os spoilers.</p>'
for o in obras: lst+=f'<h2>{e(o if o!="Guia" else "Guias")}</h2><div class="grade">{"".join(card(a) for a in A if a["obra"]==o)}</div>'
w("artigos/index.html",page("/artigos/","Artigos de anime | Kaskratt","Lista completa de artigos do Kaskratt, separados por obra e com aviso de spoiler.",lst+"</section>"))
for i,a in enumerate(A):
    rel=[x for x in A if x is not a and x["obra"]==a["obra"]][:3]
    for x in A[i+1:]+A[:i]:
        if len(rel)<3 and x not in rel: rel.append(x)
    f="".join(f'<li>{f"<a href={chr(34)}{u}{chr(34)} rel={chr(34)}noopener{chr(34)}>{e(t)}</a>" if u else e(t)}</li>' for t,u in a["fontes"])
    b=f'''<article class="texto"><header><div class="col">{capa(a)}<p class="obra">{e(a["obra"])}</p><h1>{e(a["titulo"])}</h1><p class="resumo">{e(a["resumo"])}</p><p class="meta">Publicado em <time datetime="{D}">{DB}</time>, {mins(a)} min de leitura</p><p class="spoiler"><strong>Spoilers:</strong> {e(a["spoiler"])}</p></div></header>
<div class="col corpo">{a["corpo"]}
{f'<p class="ver"><a class="bt" href="https://www.youtube.com/shorts/{a["short"]}" rel="noopener">Ver um Short do canal sobre o tema</a></p>' if a["short"] else ''}
{f'<h2>Fontes</h2><ul class="fontes">{f}</ul>' if f else ''}</div></article>
<section class="bloco"><h2>Continue lendo</h2><div class="grade">{"".join(card(x) for x in rel)}</div></section>'''
    p=f'/artigos/{a["slug"]}/'
    w(p[1:]+"index.html",page(p,a["titulo"]+" | Kaskratt",a["resumo"],b,{"@context":"https://schema.org","@type":"Article","headline":a["titulo"],"description":a["resumo"],"datePublished":D,"dateModified":D,"inLanguage":"pt-BR","image":URL+"/assets/og.png","mainEntityOfPage":URL+p,"author":{"@type":"Organization","name":"Kaskratt","url":URL+"/sobre/"},"publisher":{"@type":"Organization","name":"Kaskratt"}},"article"))
def simples(slug,t,desc,c): w(f"{slug}/index.html",page(f"/{slug}/",t+" | Kaskratt",desc,f'<article class="texto simples"><div class="col corpo"><h1>{t}</h1>{c}</div></article>'))
simples("sobre","Sobre o Kaskratt","Quem faz o Kaskratt, como os textos são escritos e como corrigimos erros.",f'''
<p>O Kaskratt nasceu como um canal de Shorts sobre anime no YouTube. Um vídeo de um minuto obriga a escolher uma ideia só. Este site existe para o que fica de fora: o contexto, as regras do poder, a cena anterior que explica a atual.</p>
<h2>O que você encontra aqui</h2><p>Análises de cenas, explicações de sistemas de poder, significados com origem verificável e guias para quem está começando. Tudo em português do Brasil.</p>
<h2>Como escrevemos</h2><ul><li>Dizemos no início até onde vão os spoilers.</li><li>Separamos o que está na obra do que é interpretação.</li><li>Indicamos capítulos, arcos ou links quando a informação vem de fora.</li><li>Usamos ferramentas de inteligência artificial como apoio na redação.</li><li>Não publicamos capítulos, episódios nem links para cópias não autorizadas.</li></ul>
<h2>Erros e correções</h2><p>Encontrou algo errado? Mande pela <a href="/contato/">página de contato</a> com o capítulo ou episódio. Corrigimos o texto e atualizamos a página.</p>
<h2>Como o site se mantém</h2><p>O site pode exibir anúncios do Google AdSense. Anunciantes não escolhem os temas nem leem os textos antes da publicação.</p>
<p><a class="bt" href="{CANAL}" rel="noopener">Conhecer o canal</a></p>''')
simples("contato","Contato","Como falar com o Kaskratt sobre correções, sugestões e direitos autorais.",f'''
<p>Escreva para <a href="mailto:jogosepodcastsinc961@gmail.com">jogosepodcastsinc961@gmail.com</a>. Se preferir, deixe um comentário no Short mais recente do canal.</p>
<p><a class="bt" href="{CANAL}" rel="noopener">Falar pelo canal</a></p>
<h2>O que incluir na mensagem</h2><ul><li><strong>Correção:</strong> o título do artigo, o trecho e o capítulo ou episódio que mostra o certo.</li><li><strong>Sugestão de tema:</strong> a obra e a cena que deixou você com dúvida.</li><li><strong>Direitos autorais:</strong> o endereço da página, o material em questão e como você representa o titular.</li><li><strong>Privacidade:</strong> o que você quer saber ou apagar. Use o e-mail, e não os comentários públicos.</li></ul>''')
simples("privacidade","Política de privacidade","Quais dados e cookies são usados no site do Kaskratt e como controlar os anúncios.",f'''
<p>Atualizada em {DB}.</p>
<p>Esta página explica quais dados são tratados quando você visita o site do Kaskratt, considerando a Lei Geral de Proteção de Dados (LGPD, Lei nº 13.709/2018).</p>
<h2>O que nós coletamos</h2><p>O site não tem cadastro, comentários nem formulário. Não pedimos nome, e-mail ou telefone, e não usamos ferramenta própria de estatística.</p>
<h2>Hospedagem</h2><p>As páginas ficam no GitHub Pages. O GitHub pode registrar o endereço IP dos visitantes por segurança. Veja a <a href="https://docs.github.com/pt/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">declaração de privacidade do GitHub</a>.</p>
<h2>Anúncios e cookies</h2><p>Usamos o Google AdSense. Isso significa que:</p><ul><li>Fornecedores terceirizados, incluindo o Google, usam cookies para veicular anúncios com base em visitas anteriores do usuário a este ou a outros sites.</li><li>Com os cookies de publicidade, o Google e seus parceiros podem mostrar anúncios com base nas suas visitas a este e a outros sites.</li><li>Você pode desativar a publicidade personalizada em <a href="https://adssettings.google.com/" rel="noopener">Configurações de anúncios</a> do Google.</li><li>Para cookies de outros fornecedores, visite <a href="https://www.aboutads.info/choices/" rel="noopener">aboutads.info</a>.</li></ul>
<p>Outras redes certificadas pelo Google também podem exibir anúncios aqui. Consulte a <a href="https://support.google.com/adsense/answer/9012903?hl=pt-BR" rel="noopener">lista de fornecedores de tecnologia de anúncios</a> e entenda <a href="https://policies.google.com/technologies/partner-sites?hl=pt-BR" rel="noopener">como o Google usa informações de sites parceiros</a>.</p>
<h2>Como bloquear cookies</h2><p>Você pode apagar ou bloquear cookies nas configurações do navegador. O site continua funcionando normalmente.</p>
<h2>Links externos</h2><p>Há links para o YouTube e para fontes dos artigos. Ao abri-los, vale a política de privacidade de cada site.</p>
<h2>Crianças e adolescentes</h2><p>O conteúdo é voltado a fãs de anime em geral. Não coletamos dados de menores de forma intencional.</p>
<h2>Seus direitos</h2><p>A LGPD garante acesso, correção e eliminação de dados pessoais, entre outros direitos. Para dados tratados pelo Google ou pelo GitHub, use os canais dessas empresas. Para falar conosco, escreva para <a href="mailto:jogosepodcastsinc961@gmail.com">jogosepodcastsinc961@gmail.com</a>.</p>
<h2>Mudanças</h2><p>Se esta política mudar, a data no topo será atualizada.</p>''')
simples("termos","Termos de uso","Regras de uso do site do Kaskratt, direitos sobre os textos e responsabilidade.",f'''
<p>Atualizados em {DB}.</p>
<h2>Uso do conteúdo</h2><p>Você pode ler, compartilhar links e citar trechos curtos com crédito e link para a página. Não copie artigos inteiros sem autorização.</p>
<h2>Obras de terceiros</h2><p>Animes, mangás, personagens e marcas citados pertencem aos respectivos titulares. São mencionados para comentário e análise. O site não é oficial nem tem vínculo com autores, editoras ou estúdios.</p>
<h2>Precisão</h2><p>Buscamos acertar, mas obras em andamento mudam e interpretações podem divergir. O conteúdo é informativo e de entretenimento.</p>
<h2>Links e anúncios</h2><p>Links externos e anúncios levam a sites que não controlamos. A presença deles não é recomendação nossa.</p>
<h2>Titulares de direitos</h2><p>Se algum material aqui for seu e você quiser tratar do uso, escreva pela <a href="/contato/">página de contato</a> informando o endereço da página.</p>
<h2>Lei aplicável</h2><p>Estes termos seguem a legislação brasileira.</p>''')
w("404.html",page("/404.html","Página não encontrada | Kaskratt","Página não encontrada.",'<article class="texto simples"><div class="col corpo"><h1>Este episódio não existe</h1><p>O endereço mudou ou foi digitado errado.</p><p><a class="bt" href="/artigos/">Ver os artigos</a></p></div></article>',noindex=True))
paths=["/","/artigos/","/sobre/","/contato/","/privacidade/","/termos/"]+[f'/artigos/{a["slug"]}/' for a in A]
w("sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{URL}{p}</loc><lastmod>{D}</lastmod></url>\n" for p in paths)+"</urlset>\n")
w("robots.txt",f"User-agent: *\nAllow: /\n\nSitemap: {URL}/sitemap.xml\n")
w("ads.txt",f"google.com, {PUB}, DIRECT, f08c47fec0942fa0\n")
w(".nojekyll","")
print(len(paths),"páginas;",[ (a["slug"][:18],len(re.sub("<[^>]+>"," ",a["corpo"]).split())) for a in A])
K=re.search(r'd="([^"]+)"',LOGO).group(1)
w("assets/favicon.svg",f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-65 -34 187 187"><rect x="-65" y="-34" width="187" height="187" fill="#170D10"/><path fill="#FF6800" d="{K}"/></svg>')
L2=LOGO.replace('<svg ','<svg x="60" y="240" width="720" height="144" ',1)
w("assets/og.svg",f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="#170D10"/><path fill="#B30A00" d="M860 0H1080L830 630H610Z"/><path fill="#FF6800" d="M1110 0H1180L930 630H860Z"/><path fill="#FFB500" d="M1200 20V200L1030 630H960Z"/>{L2}</svg>')
