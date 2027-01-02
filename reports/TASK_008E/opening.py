import subprocess,hashlib
from pathlib import Path
s=Path('film.cjs').read_text().replace('i<24*dur','i<72')
def initial(k):return hashlib.sha256(subprocess.check_output(['node','-',k],input=s.encode())).hexdigest()
r=[initial(k) for k in 'ABC']
print(r)
assert len(set(r))==1
