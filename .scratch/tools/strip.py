import sys,re,html
t=open(sys.argv[1],encoding='utf8',errors='replace').read()
a=t.find('itemprop="abstract"'); t=t[a if a>0 else 0:]
b=t.find('itemprop="cites'); 
t=re.sub(r'<(script|style).*?</\1>','',t,flags=re.S); t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t); t=re.sub(r'\s+',' ',t)
i=t.find('Patent Citations'); print(t[:i if i>0 else 26000][:26000])
