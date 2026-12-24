import sys,pypdf
for p in sys.argv[1:]:
    r=pypdf.PdfReader(p)
    open(p+'.txt','w').write('\n'.join(f'\n=== p{i+1}\n'+(q.extract_text() or '') for i,q in enumerate(r.pages)))
    print(p,len(r.pages))
