import re,html,sys
def clean(f):
    t=open(f).read()
    t=re.sub(r'<script.*?</script>|<style.*?</style>',' ',t,flags=re.S)
    t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t); t=re.sub(r'\s+',' ',t)
    return t
for f,kw in [('hermes-docs/memory.html','memory'),('hermes-docs/skills.html','skill')]:
    t=clean(f)
    print('FILE:', f)
    i=0
    for m in re.finditer(kw, t, re.I):
        s=max(0,m.start()-120); e=min(len(t),m.end()+220)
        print(' ...', t[s:e])
        i+=1
        if i>12: break
    print()
