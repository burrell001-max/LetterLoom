# Usage: python build_pages.py [https://yourdomain.com/]   (re-run any time; also rewrites URLs in index.html)
import re,sys,os,base64,datetime,json,subprocess
from collections import Counter
import seo_build
from i18n.pages import EN,T as PT
D=os.path.dirname(os.path.abspath(__file__));os.chdir(D)
B=sys.argv[1] if len(sys.argv)>1 else 'https://letterloom.work/'
B=B if B.endswith('/') else B+'/'
CODES=[c for c in seo_build.CONTENT_LANGS if c!='en']
ALL=['en']+CODES
idx=open('index.html',encoding='utf-8',newline='').read()
prev=open('base.txt').read().strip() if os.path.exists('base.txt') else 'https://letterloom.work/'
idx=idx.replace(prev,B);open('index.html','w',encoding='utf-8',newline='').write(idx);open('base.txt','w').write(B)
# The common-word bitmap is indexed by position in the raw list, so it is read
# before duplicates are removed; the extras below repeat words already present.
W0=open('words.txt').read().replace('\r','').split('\n')+['qi','za','ki','zo','fe','gi','ok','ew','da','po','te','qis','zas','kis','zos','gis'];bm=base64.b64decode(open('common.b64').read().strip())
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
rb=lambda f:'index, follow'

def V(v,lang):
    return v[lang] if isinstance(v,dict) else v

def tr(lang,key,**kw):
    return (EN if lang=='en' else PT[lang])[key].format(**{k:V(v,lang) for k,v in kw.items()})

def A(href,key,**kw):
    return {c:f'<a href="{href}">{tr(c,key,**kw)}</a>' for c in ALL}

def page(f,title,desc,h1,body,keys=()):
    """Write one page. keys is a list of (id, template key, kwargs); ids appear
    as data-t attributes in body, and every language's rendering of them is
    embedded as window.__llPT for lang.js to swap in."""
    pt_={c:{i:tr(c,k,**kw) for i,k,kw in keys} for c in CODES}
    blob=json.dumps(pt_,ensure_ascii=False).replace('</','<\\/')
    doc=(         f'<!DOCTYPE html><html lang="en"><head><script src="/gfc-consent.js"></script><meta charset="utf-8">{seo_build.head_block(f[:-5], True)}'
         f'<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} | LetterLoom</title>'
         f'<meta name="description" content="{desc}"><link rel="canonical" href="{B}{f}">'
         f'<meta name="robots" content="{rb(f)}">{theme}{css}</head><body class="min-h-screen">'
         f'<header class="max-w-3xl mx-auto px-4 pt-4 flex items-center gap-2"><a href="index.html" class="flex items-center gap-2 font-extrabold text-lg">'
         f'<span class="tile w-8 h-8 grid place-items-center">L</span><span class="ll-brand">LetterLoom</span></a></header>'
         f'<main class="max-w-3xl mx-auto px-4 pb-20 pg"><h1 class="text-3xl font-extrabold mt-6 leading-tight" data-t="h1">{h1}</h1>{body}{foot}</main>'
         f'<script>window.__llPT={blob};</script></body></html>')
    open(f,'w',encoding='utf-8',newline='').write(doc)
    seo_build.process(f)
    out.append((f,title))

ch=lambda ws:''.join(f'<span class="chip m-1">{w}<sub>{pt(w)}</sub></span>' for w in ws)
best=lambda ws,P:max(ws,key=lambda w:(pt(w,P),w))
def stat_kw(ws):
    return dict(sc=best(ws,SC).upper(),sp=pt(best(ws,SC)),wf=best(ws,WF).upper(),wp=pt(best(ws,WF),WF),
                wd=best(ws,WD).upper(),dp=pt(best(ws,WD),WD))
def grp(ws):
    """Length-grouped chips plus one translation id per heading."""
    h='';keys=[]
    for i,k in enumerate(sorted({len(w) for w in ws},reverse=True)):
        x=[w for w in ws if len(w)==k]
        h+=f'<h2 data-t="g{i}">{tr("en","group",k=k,n=f"{len(x):,}")}</h2><div>{ch(x)}</div>'
        keys.append((f'g{i}','group',dict(k=k,n=f'{len(x):,}')))
    return h,keys
def facts(ws):
    f1=Counter(w[0] for w in ws);l1=Counter(w[-1] for w in ws)
    common=sum(1 for w in ws if w in com)
    heav=[w for w in ws if set(w)&set('jqxz')];hb=best(heav,SC) if heav else ''
    qnu=list(dict.fromkeys(w for w in ws if 'q' in w and 'u' not in w))
    fk=('facts_letters' if hb else 'facts_letters0')
    kw=dict(a=f1.most_common(3)[0][0].upper(),b=f1.most_common(3)[1][0].upper(),c=f1.most_common(3)[2][0].upper(),
            d=l1.most_common(3)[0][0].upper(),e=l1.most_common(3)[1][0].upper(),f=l1.most_common(3)[2][0].upper(),
            h=f'{len(heav):,}',best=hb.upper(),bp=pt(hb,SC) if hb else 0)
    ck=dict(n=f'{common:,}',pct=round(100*common/len(ws)))
    body=(f'<p data-t="fcommon">{tr("en","facts_common",**ck)}</p>'
          f'<p data-t="fletters">{tr("en",fk,**kw)}</p>')
    keys=[('fcommon','facts_common',ck),('fletters',fk,kw)]
    if qnu:
        qk=dict(list=', '.join(w.upper() for w in qnu[:3]))
        qkey='facts_q1' if len(qnu)==1 else 'facts_q'
        body+=f'<p data-t="fq">{tr("en",qkey,n=f"{len(qnu):,}",**qk)}</p>'
        keys.append(('fq',qkey,dict(n=f'{len(qnu):,}',**qk)))
    return body,keys
def related_len(n):
    a=A(f'{n-1}-letter-words.html' if n>2 else f'{n+1}-letter-words.html','link_all_len',n=(n-1 if n>2 else n+1))
    b=A('word-lists.html','link_every_list')
    c=A('two-letter-words.html','link_two') if n>2 else A('word-checker.html','link_check')
    kw=dict(a=a,b=b,c=c)
    return f'<p data-t="related">{tr("en","related_len",**kw)}</p>',[('related','related_len',kw)]
tool='<p data-t="tool">'+tr('en','tool')+'</p>'
TWO='''<p lang="en">Two-letter words are the most valuable thing a Scrabble player can memorise. They fit into gaps that nothing else can reach, they let you play parallel to a word already on the board, and they are the only way to hook a long word into a tight corner. There are far fewer of them than there are longer words, which is why learning the whole list is realistic.</p><p lang="en">Every word on this page is in the ENABLE list used by the rest of LetterLoom, with its Scrabble tile value beside it. Remember that words of two letters cannot contain an S at the end or a blank standing alone: a blank played as a single tile is not a legal two-letter word in Scrabble, although it may be accepted in some other games.</p><p lang="en">If a word here is rejected by the game you are playing, that is not necessarily an error in our list. Scrabble, Words With Friends, Wordfeud and Wordscapes each maintain their own dictionary, and they disagree with ENABLE and with each other. Check the disputed word in your game's official word list before you rely on it in a tournament.</p><p lang="en">Start with the two-letter words that use common letters, since those are the ones you can play most often, and work outwards towards the ones built on J, Q, X and Z. A two-letter word containing a heavy tile is a cheap way to get that tile onto the board without opening a premium square for your opponent.</p>'''

for n in range(2,6):
    ws=[w for w in W if len(w)==n];f=f'{n}-letter-words.html'
    sk=stat_kw(ws);fb,fk_=facts(ws);rb_,rk=related_len(n)
    nav=''.join(f'<a href="{n}-letter-words-starting-with-{c}.html">{c.upper()}</a> ' for c in L if n in(4,5) and sum(1 for w in ws if w[0]==c)>=8)
    intro=tr('en','intro_len',n=f'{len(ws):,}',k=n)
    body=(f'<p><span data-t="intro">{intro}</span><span data-t="stats">{tr("en","stats",**sk)}</span></p>{fb}'
          +(f'<p><span data-t="narrow">{tr("en","narrow")}</span>{nav}</p>' if nav else '')
          +(TWO if n==2 else '')+f'<div class="mt-4">{ch(ws)}</div>{rb_}{tool}')
    keys=[('h1','h1_len',dict(n=n)),('intro','intro_len',dict(n=f'{len(ws):,}',k=n)),('stats','stats',sk),
          ('narrow','narrow',{}),('tool','tool',{})]+fk_+rk
    page(f,f'{n}-Letter Words: Full List with Scrabble Points',
         f'All {len(ws):,} valid {n}-letter words for Scrabble, Words With Friends and Wordle, with Scrabble points and a free unscrambler for your own letters.',
         tr('en','h1_len',n=n),body,keys)

for n in(4,5,6):
    for kind,sl,ok in(('starting-with','starting with',lambda w,c:w[0]==c),('ending-in','ending in',lambda w,c:w[-1]==c)):
        for c in L:
            ws=[w for w in W if len(w)==n and ok(w,c)]
            if len(ws)<8:continue
            e=sum(w in com for w in ws);sk=stat_kw(ws)
            if kind=='starting-with':
                a=A(f'{n}-letter-words.html','link_all_len',n=n) if n<=5 else A('word-lists.html','link_every_list')
                intro=tr('en','intro_start',n=f'{len(ws):,}',k=n,x=c.upper(),e=f'{e:,}')
                h1=tr('en','h1_start',n=n,x=c.upper())
            else:
                a=A(f'{n}-letter-words.html','link_all_len',n=n) if n<=5 else A('word-lists.html','link_every_list')
                intro=tr('en','intro_end',n=f'{len(ws):,}',k=n,x=c.upper(),e=f'{e:,}')
                h1=tr('en','h1_end',n=n,x=c.upper())
            b=A('word-checker.html','link_check');cc=A('two-letter-words.html','link_two')
            okw=dict(a=a,b=b,c=cc)
            body=(f'<p><span data-t="intro">{intro}</span><span data-t="stats">{tr("en","stats",**sk)}</span></p>'
                  f'<div class="mt-4">{ch(ws)}</div><p data-t="other">{tr("en","other_lists",**okw)}</p>{tool}')
            page(f'{n}-letter-words-{kind}-{c}.html',
                 f'{n}-Letter Words {sl.title()} {c.upper()}',
                 f'{len(ws):,} {n}-letter words {sl} {c.upper()} with Scrabble points, for Wordle, Scrabble and Words With Friends. Free, instant, no sign-up.',
                 h1,body,[('h1','h1_start' if kind=='starting-with' else 'h1_end',dict(n=n,x=c.upper())),
                          ('intro','intro_start' if kind=='starting-with' else 'intro_end',dict(n=f'{len(ws):,}',k=n,x=c.upper(),e=f'{e:,}')),
                          ('stats','stats',sk),('other','other_lists',okw),('tool','tool',{})])

for c in L:
    ws=sorted((w for w in com if w[0]==c and 2<=len(w)<=9),key=lambda w:(len(w),w))
    pv=chr(ord(c)-1) if c!='a' else 'z';nx=chr(ord(c)+1) if c!='z' else 'a'
    sk=stat_kw(ws);gbody,gk=grp(ws)
    rkw=dict(a=A(f'words-starting-with-{pv}.html','link_start',x=pv.upper()),
             b=A(f'words-starting-with-{nx}.html','link_start',x=nx.upper()),
             c=A('word-lists.html','link_index'))
    intro=tr('en','intro_words',x=c.upper())
    body=(f'<p><span data-t="intro">{intro}</span><span data-t="stats">{tr("en","stats",**sk)}</span></p>'
          f'{gbody}<p data-t="related">{tr("en","related_words",**rkw)}</p>{tool}')
    page(f'words-starting-with-{c}.html',f'Words That Start With {c.upper()}',
         f'{len(ws):,} everyday words that start with {c.upper()}, grouped by length with Scrabble points for Scrabble, Words With Friends and Wordfeud.',
         tr('en','h1_words',x=c.upper()),body,
         [('h1','h1_words',dict(x=c.upper())),('intro','intro_words',dict(x=c.upper())),('stats','stats',sk),
          ('related','related_words',rkw),('tool','tool',{})]+gk)

M=[(sum(1<<(ord(x)-97) for x in set(w)),len(w),w) for w in W]
pop=[w for w in open('popular.txt').read().replace('\r','').split('\n') if w];seen=set();pw=[]
for w in pop:
    s=''.join(sorted(w))
    if s not in seen:seen.add(s);pw.append(w)
pw=pw[:300]
for i,w in enumerate(pw):
    m=sum(1<<(ord(x)-97) for x in set(w));h=Counter(w);n=len(w)
    s=sorted((x for mm,k,x in M if 2<=k<=n and not mm&~m and all(h[c]>=v for c,v in Counter(x).items())),key=lambda x:(-len(x),x))
    an=[x for x in s if len(x)==n];W_=w.upper()
    nb=''.join(f'<a href="unscramble-{pw[(i+j)%len(pw)]}.html" class="chip m-1">{pw[(i+j)%len(pw)]}</a>' for j in range(1,9))
    sk=stat_kw(s);gbody,gk=grp(s)
    ak=dict(w=W_,a=', '.join(a.upper() for a in an))
    intro=tr('en','intro_un',w=W_,n=f'{len(s):,}')
    ana=tr('en','ana_many' if len(an)>1 else 'ana_one',**ak) if an else ''
    body=(f'<p><span data-t="intro">{intro}</span><span data-t="ana">{ana}</span><span data-t="stats">{tr("en","stats",**sk)}</span></p>'
          f'{gbody}<h2 data-t="more">{tr("en","more_un")}</h2><div>{nb}</div>{tool}')
    page(f'unscramble-{w}.html',f'Unscramble {W_}: Words You Can Make',
         f'Unscramble {W_}: {len(an)} anagram{"s" if len(an)!=1 else ""} and {len(s):,} words you can make from the letters {W_}, with Scrabble points and definitions.',
         tr('en','h1_un',w=W_),body,
         [('h1','h1_un',dict(w=W_)),('intro','intro_un',dict(w=W_,n=f'{len(s):,}')),
          ('ana','ana_many' if len(an)>1 else 'ana_one',ak),('stats','stats',sk),('more','more_un',{}),('tool','tool',{})]+gk)

cat={}
for f,t in out:cat.setdefault(('Unscramble' if f.startswith('unscr') else 'Words starting with' if f.startswith('words-') else 'Letter-length lists' if f[0].isdigit() else ''),[]).append((f,t))
nlen=sum(1 for f,t in out if f[0].isdigit());nstart=sum(1 for f,t in out if f.startswith('words-starting-with-'));nun=sum(1 for f,t in out if f.startswith('unscramble-'))
CATK={'Unscramble':'cat_un','Words starting with':'cat_start','Letter-length lists':'cat_len'}
hub=''.join(f'<h2 data-t="c{i}">{tr("en",CATK[k])}</h2><div>'+''.join(f'<a class="chip m-1" href="{f}">{t.split(":")[0].replace("Words That Start With","Starts with")}</a>' for f,t in v)+'</div>' for i,(k,v) in enumerate(cat.items()))
lkw=dict(n=f'{len(out)+1:,}',a=len(out) and nlen,b=nstart,c=nun)
body=(f'<p><span data-t="intro">{tr("en","lists_intro",n=f"{len(out)+1:,}",a=nlen,b=nstart,c=nun)}</span></p>{hub}')
page('word-lists.html','Word Lists: Words by Length, Start and End',
     'Browse word lists by length, first letter and last letter, plus unscramble pages for popular words, with Scrabble points.',
     tr('en','h1_lists'),body,
     [('h1','h1_lists',{}),('intro','lists_intro',lkw)]+[(f'c{i}',CATK[k],{}) for i,(k,v) in enumerate(cat.items())])

ex={'404.html'};urls=[f for f in sorted(os.listdir('.')) if f.endswith('.html') and f not in ex and not f.startswith('google')]

# Per-page <lastmod>: the date the page itself last changed, not the build date.
# One `git log` pass maps each path to the commit that last touched it (newest
# first), and `git diff HEAD` marks the pages this build changed or added.
def _g(*a):
    try:
        r=subprocess.run(('git',)+a,capture_output=True,text=True,encoding='utf-8',errors='replace')
    except OSError:
        return ''
    return r.stdout if r.returncode==0 else ''
TODAY=datetime.date.today().isoformat()
DATES={};_cur=TODAY
for _line in _g('log','--pretty=format:%cs','--name-only').splitlines():
    _line=_line.strip()
    if not _line:continue
    if re.fullmatch(r'\d{4}-\d{2}-\d{2}',_line):_cur=_line;continue
    DATES.setdefault(_line,_cur)
DIRTY={l.strip() for l in _g('diff','--name-only','HEAD').splitlines() if l.strip()}
def lastmod(p):
    """Today while the page is uncommitted, else the commit that changed it."""
    if p in DIRTY:return TODAY
    if p in DATES:return DATES[p]
    try:return datetime.date.fromtimestamp(os.path.getmtime(p)).isoformat()
    except OSError:return TODAY
LC=seo_build.CONTENT_LANGS
ALTC=''.join(f'<xhtml:link rel="alternate" hreflang="{c}" href="{B}{"" if c == "en" else c+"/"}"/>' for c in LC)
# Pages with static translations carry their own alternate cluster in the
# sitemap, so each language version is listed as an equivalent of the others.
LOC={}
if os.path.exists('i18n/localized.json'):
    LOC=json.load(open('i18n/localized.json',encoding='utf-8'))
ALT_PAGE={s:''.join(f'<xhtml:link rel="alternate" hreflang="{c}" href="{B}{c+"/" if c!="en" else ""}{s}.html"/>' for c in ['en']+codes)+f'<xhtml:link rel="alternate" hreflang="x-default" href="{B}{s}.html"/>' for s,codes in LOC.items()}
HOME=f'<url><loc>{B}</loc><lastmod>{lastmod("index.html")}</lastmod>{ALTC}</url>'
rest=''.join(f'<url><loc>{B}{f}</loc><lastmod>{lastmod(f)}</lastmod>{ALT_PAGE.get(f[:-5],"")}</url>' for f in urls if f!='index.html')
VAR=''.join(f'<url><loc>{B}{c}/</loc><lastmod>{lastmod(c+"/index.html")}</lastmod>{ALTC}</url>' for c in LC if c!='en')
LOCURLS=''.join(f'<url><loc>{B}{c}/{s}.html</loc><lastmod>{lastmod(c+"/"+s+".html")}</lastmod>{ALT_PAGE[s]}</url>' for s,codes in sorted(LOC.items()) for c in codes)
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'+HOME+rest+VAR+LOCURLS+'</urlset>')
open('robots.txt','w').write(
    'User-agent: *\nAllow: /\n\n'
    'User-agent: Bingbot\nAllow: /\n\n'
    'User-agent: msnbot\nAllow: /\n\n'
    'User-agent: AdsBot-Google\nAllow: /\n\n'
    'User-agent: Mediapartners-Google\nAllow: /\n\n'
    f'Sitemap: {B}sitemap.xml\n')
print(len(out),'pages generated; all index, follow;',len(urls),'in sitemap')
