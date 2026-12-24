import sys,re,html
for p in sys.argv[1:]:
    t=open(p,errors='replace').read()
    t=re.sub(r'(?s)<(script|style).*?</\1>','',t); t=re.sub(r'</t[dh]>',' | ',t); t=re.sub(r'</(p|tr|h\d|li|div)>','\n',t)
    t=html.unescape(re.sub(r'<[^>]+>','',t)); t=re.sub(r'\n\s*\n+','\n',t); open(p+'.txt','w').write(t); print(p,len(t))
