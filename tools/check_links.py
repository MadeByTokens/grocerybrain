"""Check every link and anchor in the documentation.  Run from the repository root: python3 tools/check_links.py"""
import re,glob,os,subprocess
from concurrent.futures import ThreadPoolExecutor
F=['README.md','research/README.md','research/agents/README.md']+glob.glob('docs/*.md')+glob.glob('data/*.md')+glob.glob('research/analysis/*.md');ext={};bad=[]
slug=lambda h:re.sub(r'[^\w\- ]','',h.strip().lower()).replace(' ','-')
for f in F:
    t=open(f).read()
    for l in re.findall(r'\]\(([^)\s]+)\)',t)+re.findall(r'`(https?://[^`\s]+)`',t):
        if l.startswith('http'): ext.setdefault(l,f);continue
        a,_,h=l.partition('#');q=os.path.normpath(os.path.join(os.path.dirname(f),a)) if a else f
        if not os.path.exists(q): bad.append((f,l,'missing'))
        elif h and h not in [slug(x) for x in re.findall(r'^#+ (.*)$',open(q).read(),re.M)]: bad.append((f,l,'anchor'))
def c(u): return u,subprocess.run(['curl','-sL','-o','/dev/null','-m','20','-A','Mozilla/5.0','-w','%{http_code}',u],capture_output=True,text=True).stdout
print('internal problems',bad)
with ThreadPoolExecutor(8) as e: R=list(e.map(c,ext))
print(len(R),'external;', 'not 200:',[(u,s,ext[u]) for u,s in R if s!='200'])
