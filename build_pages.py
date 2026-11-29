# Usage: python build_pages.py [https://yourdomain.com/]   (re-run any time; also rewrites URLs in index.html)
import re,sys,os,base64,datetime
from collections import Counter
import seo_build
D=os.path.dirname(os.path.abspath(__file__));os.chdir(D)
B=sys.argv[1] if len(sys.argv)>1 else 'https://burrell001-max.github.io/LetterLoom/'
B=B if B.endswith('/') else B+'/'
idx=open('index.html',encoding='utf-8',newline='').read()
prev=open('base.txt').read().strip() if os.path.exists('base.txt') else 'https://burrell001-max.github.io/LetterLoom/'
idx=idx.replace(prev,B);open('index.html','w',encoding='utf-8',newline='').write(idx);open('base.txt','w').write(B)
# The common-word bitmap is indexed by position in the raw list, so it is read
# before duplicates are removed; the extras below repeat words already present.
W0=open('words.txt').read().split('\n')+['qi','za','ki','zo','fe','gi','ok','ew','da','po','te','qis','zas','kis','zos','gis'];bm=base64.b64decode(open('common.b64').read().strip())
com={w for i,w in enumerate(W0) if i>>3<len(bm) and bm[i>>3]>>(i&7)&1}
W=list(dict.fromkeys(w for w in W0 if w))
def mk(s):
    o={}
    for g in s.split():
        l,v=g.split(':')
        for c in l:o[c]=int(v)
    return o
SC=mk('aeilnorstu:1 dg:2 bcmp:3 fhvwy:4 k:5 jx:8 qz:10');WF=mk('aeiorst:1 dln:2 ghy:3 bcfmpw:4 kv:5 x:8 jqz:10 u:2');WD=mk('aeilnorst:1 du:2 gm:3 bcfhpvwy:4 k:5 x:8 jqz:10')
pt=lambda w,P=SC:sum(P[c] for c in w)
css=''.join(re.findall(r'<style>.*?</style>',idx,re.S));theme=re.search(r'<script>try\{var t=localStorage.*?</script>',idx,re.S).group(0);foot=re.search(r'<footer.*?</footer>',idx,re.S).group(0)
out=[];L='abcdefghijklmnopqrstuvwxyz'
gen=lambda f:f.startswith('unscramble-') or f.startswith('words-starting-with-') or bool(re.match(r'\d-letter-words-(starting-with|ending-in)-',f))
rb=lambda f:'noindex,follow' if gen(f) else 'index,follow'
def page(f,title,desc,h1,body):
    open(f,'w',encoding='utf-8',newline='').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">{seo_build.head_block(f[:-5])}<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} | LetterLoom</title><meta name="description" content="{desc}"><link rel="canonical" href="{B}{f}"><meta name="robots" content="{rb(f)}">{theme}{css}</head><body class="min-h-screen"><header class="max-w-3xl mx-auto px-4 pt-4 flex items-center gap-2"><a href="index.html" class="flex items-center gap-2 font-extrabold text-lg"><span class="tile w-8 h-8 grid place-items-center">L</span><span class="ll-brand">LetterLoom</span></a></header><main class="max-w-3xl mx-auto px-4 pb-20 pg"><h1 class="text-3xl font-extrabold mt-6 leading-tight">{h1}</h1>{body}{foot}</main></body></html>');seo_build.process(f);out.append((f,title))
ch=lambda ws:''.join(f'<span class="chip m-1">{w}<sub>{pt(w)}</sub></span>' for w in ws)
def grp(ws):
    h=''
    for k in sorted({len(w) for w in ws},reverse=True):
        x=[w for w in ws if len(w)==k];h+=f'<h2>{k}-letter words ({len(x):,})</h2><div>{ch(x)}</div>'
    return h
best=lambda ws,P:max(ws,key=lambda w:(pt(w,P),w))
def stats(ws):
    return f'Highest scoring: <b>{best(ws,SC).upper()}</b> in Scrabble ({pt(best(ws,SC))} points), <b>{best(ws,WF).upper()}</b> in Words With Friends ({pt(best(ws,WF),WF)}) and <b>{best(ws,WD).upper()}</b> in Wordfeud ({pt(best(ws,WD),WD)}). Points are tile values only, with no board bonuses. The number on each word is its Scrabble value.'
def rel(n):
    out=[]
    if n>2:out.append(f'<a href="{n-1}-letter-words.html">all {n-1}-letter words</a>')
    if n<5:out.append(f'<a href="{n+1}-letter-words.html">all {n+1}-letter words</a>')
    out.append('<a href="word-lists.html">every word list on LetterLoom</a>')
    out.append('<a href="two-letter-words.html">the two-letter words guide</a>')
    return '<p>Related lists: '+', '.join(out[:-1])+', and '+out[-1]+'.</p>'
TWO='''<p>Two-letter words are the most valuable thing a Scrabble player can memorise. They fit into gaps that nothing else can reach, they let you play parallel to a word already on the board, and they are the only way to hook a long word into a tight corner. There are far fewer of them than there are longer words, which is why learning the whole list is realistic.</p><p>Every word on this page is in the ENABLE list used by the rest of LetterLoom, with its Scrabble tile value beside it. Remember that words of two letters cannot contain an S at the end or a blank standing alone: a blank played as a single tile is not a legal two-letter word in Scrabble, although it may be accepted in some other games.</p><p>If a word here is rejected by the game you are playing, that is not necessarily an error in our list. Scrabble, Words With Friends, Wordfeud and Wordscapes each maintain their own dictionary, and they disagree with ENABLE and with each other. Check the disputed word in your game's official word list before you rely on it in a tournament.</p><p>Start with the two-letter words that use common letters, since those are the ones you can play most often, and work outwards towards the ones built on J, Q, X and Z. A two-letter word containing a heavy tile is a cheap way to get that tile onto the board without opening a premium square for your opponent.</p>'''
tool='<p>Have a rack? <a href="index.html">Use the LetterLoom word unscrambler</a> to find every playable word from your letters, with blanks, filters and points for Scrabble, Words With Friends, Wordfeud, Wordscapes and Word Cookies. The list is ENABLE, an open word list, so check disputed words in your own game.</p>'
def facts(ws):
    f1=Counter(w[0] for w in ws);l1=Counter(w[-1] for w in ws)
    common=sum(1 for w in ws if w in com)
    heav=[w for w in ws if set(w)&set('jqxz')];hb=best(heav,SC) if heav else ''
    qnu=list(dict.fromkeys(w for w in ws if 'q' in w and 'u' not in w))
    out=f'<p>{common:,} of these ({round(100*common/len(ws))}%) are in our everyday-words list; the rest are valid in Scrabble but rare in ordinary writing.</p>'
    out+=f'<p>The most common first letters are {", ".join(c.upper() for c,_ in f1.most_common(3))}, and the most common last letters are {", ".join(c.upper() for c,_ in l1.most_common(3))}. {len(heav):,} words contain at least one of J, Q, X or Z'+(f', and the best of them is <b>{hb.upper()}</b> at {pt(hb,SC)} points in Scrabble' if hb else '')+'.</p>'
    if qnu:out+=f'<p>{len(qnu):,} word'+(' contains' if len(qnu)==1 else 's contain')+' a Q with no U anywhere, for example '+', '.join(w.upper() for w in qnu[:3])+'.</p>'
    return out
for n in range(2,6):
    ws=[w for w in W if len(w)==n];f=f'{n}-letter-words.html'
    nav=''.join(f'<a href="{n}-letter-words-starting-with-{c}.html">{c.upper()}</a> ' for c in L if n in(4,5) and sum(1 for w in ws if w[0]==c)>=8)
    page(f,f'{n}-Letter Words: Full List with Scrabble Points',f'All {len(ws):,} valid {n}-letter words for Scrabble, Words With Friends and Wordle, with Scrabble points and a free unscrambler for your own letters.',f'{n}-Letter Words',f'<p>There are {len(ws):,} valid {n}-letter words in our list. {stats(ws)}</p>{facts(ws)}<p>'+(f'Narrow it down: {nav}' if nav else '')+(TWO if n==2 else '')+f'</p><div class="mt-4">{ch(ws)}</div>{rel(n)}{tool}')
for n in(4,5,6):
    for kind,sl,ok in(('starting-with','starting with',lambda w,c:w[0]==c),('ending-in','ending in',lambda w,c:w[-1]==c)):
        for c in L:
            ws=[w for w in W if len(w)==n and ok(w,c)]
            if len(ws)<8:continue
            e=sum(w in com for w in ws)
            page(f'{n}-letter-words-{kind}-{c}.html',f'{n}-Letter Words {sl.title()} {c.upper()}',f'{len(ws):,} {n}-letter words {sl} {c.upper()} with Scrabble points, for Wordle, Scrabble and Words With Friends. Free, instant, no sign-up.',f'{n}-Letter Words {sl.title()} {c.upper()}',f'<p>{len(ws):,} valid {n}-letter words {sl} {c.upper()}, of which about {e:,} are everyday words. {stats(ws)}</p><div class="mt-4">{ch(ws)}</div><p>Other lists: '+(f'<a href="{n}-letter-words.html">all {n}-letter words</a>, ' if n<=5 else '')+f'<a href="word-lists.html">browse every list</a>, <a href="word-checker.html">check a word for points and hooks</a>.</p>{tool}')
for c in L:
    ws=sorted((w for w in com if w[0]==c and 2<=len(w)<=9),key=lambda w:(len(w),w))
    pv=chr(ord(c)-1) if c!='a' else 'z';nx=chr(ord(c)+1) if c!='z' else 'a'
    page(f'words-starting-with-{c}.html',f'Words That Start With {c.upper()}',f'{len(ws):,} everyday words that start with {c.upper()}, grouped by length with Scrabble points for Scrabble, Words With Friends and Wordfeud.',f'Words That Start With {c.upper()}',f'<p>Everyday English words that start with {c.upper()}, from 2 to 9 letters. {stats(ws)}</p>{grp(ws)}<p>Related: <a href="words-starting-with-{pv}.html">words that start with {pv.upper()}</a>, <a href="words-starting-with-{nx}.html">words that start with {nx.upper()}</a>, and <a href="word-lists.html">the full list index</a>.</p>{tool}')
M=[(sum(1<<(ord(x)-97) for x in set(w)),len(w),w) for w in W]
pop=[w for w in open('popular.txt').read().split('\n') if w];seen=set();pw=[]
for w in pop:
    s=''.join(sorted(w))
    if s not in seen:seen.add(s);pw.append(w)
pw=pw[:300]
for i,w in enumerate(pw):
    m=sum(1<<(ord(x)-97) for x in set(w));h=Counter(w);n=len(w)
    s=sorted((x for mm,k,x in M if 2<=k<=n and not mm&~m and all(h[c]>=v for c,v in Counter(x).items())),key=lambda x:(-len(x),x))
    an=[x for x in s if len(x)==n];W_=w.upper()
    nb=''.join(f'<a href="unscramble-{pw[(i+j)%len(pw)]}.html" class="chip m-1">{pw[(i+j)%len(pw)]}</a>' for j in range(1,9))
    page(f'unscramble-{w}.html',f'Unscramble {W_}: Words You Can Make',f'Unscramble {W_}: {len(an)} anagram{"s" if len(an)!=1 else ""} and {len(s):,} words you can make from the letters {W_}, with Scrabble points and definitions.',f'Unscramble {W_}',f'<p>The letters {W_} can make {len(s):,} valid words. {"The anagram"+("s" if len(an)>1 else "")+" of "+W_+" that use every letter: <b>"+", ".join(a.upper() for a in an)+"</b>." if an else ""} {stats(s)}</p>{grp(s)}<h2>More unscrambles</h2><div>{nb}</div>{tool}')
cat={}
for f,t in out:cat.setdefault(('Unscramble' if f.startswith('unscr') else 'Words starting with' if f.startswith('words-') else 'Letter-length lists' if f[0].isdigit() else ''),[]).append((f,t))
nlen=sum(1 for f,t in out if f[0].isdigit());nstart=sum(1 for f,t in out if f.startswith('words-starting-with-'));nun=sum(1 for f,t in out if f.startswith('unscramble-'))
hub=''.join(f'<h2>{k}</h2><div>'+''.join(f'<a class="chip m-1" href="{f}">{t.split(":")[0].replace("Words That Start With","Starts with")}</a>' for f,t in v)+'</div>' for k,v in cat.items())
page('word-lists.html','Word Lists: Words by Length, Start and End','Browse word lists by length, first letter and last letter, plus unscramble pages for popular words, with Scrabble points.','Word Lists',f'<p>LetterLoom has {len(out)+1:,} word lists: {nlen} that group words by length and by first or last letter, {nstart} by first letter across all lengths, and {nun} that unscramble a single word. Every word is shown with its Scrabble value. You can also <a href="index.html">unscramble your own letters</a>.</p>{hub}')
ex={'404.html'};urls=[f for f in sorted(os.listdir('.')) if f.endswith('.html') and f not in ex and not f.startswith('google') and not gen(f)]
d=datetime.date.today().isoformat()
LC=seo_build.CONTENT_LANGS
ALTC=''.join(f'<xhtml:link rel="alternate" hreflang="{c}" href="{B}{"" if c=="en" else c+"/"}"/>' for c in LC)
HOME=f'<url><loc>{B}</loc><lastmod>{d}</lastmod>{ALTC}</url>'
rest=''.join(f'<url><loc>{B}{f}</loc><lastmod>{d}</lastmod></url>' for f in urls if f!='index.html')
VAR=''.join(f'<url><loc>{B}{c}/</loc><lastmod>{d}</lastmod>{ALTC}</url>' for c in LC if c!='en')
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'+HOME+rest+VAR+'</urlset>')
open('robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {B}sitemap.xml\n')
print(len(out),'pages generated;',sum(1 for f,t in out if gen(f)),'set to noindex;',len(urls),'in sitemap')
