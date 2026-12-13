from pathlib import Path
import re
p=Path(__file__).parent
h=p/'index.html'; m=p/'models.js'
code=re.sub(r'const experiments = .*?;\nfunction model',lambda _: 'const experiments = '+(p/'experiments.json').read_text()+';\nfunction model',m.read_text(),count=1,flags=re.S)
m.write_text(code)
s=h.read_text(); start=s.index('<script>')+len('<script>'); end=s.index("if(typeof document",start);h.write_text(s[:start]+'\n'+code.strip()+'\n'+s[end:])
