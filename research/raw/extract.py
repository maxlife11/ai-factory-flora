import re,html,sys
def clean(f):
    t=open(f).read()
    t=re.sub(r'<script.*?</script>|<style.*?</style>',' ',t,flags=re.S)
    t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t); t=re.sub(r'\s+',' ',t)
    return t
for f in sys.argv[1:]:
    t=clean(f)
    print('FILE:', f)
    for kw in ['MCP','integrat','initiat','deployment']:
        i=0
        for m in re.finditer(kw, t, re.I):
            s=max(0,m.start()-120); e=min(len(t),m.end()+180)
            print(' ...', t[s:e].replace(chr(10),' '))
            i+=1
            if i>8: break
    print()
