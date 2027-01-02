"""Shot Atlas | Offline review of a manually annotated sequence, Python 3.10+."""
import csv,json,pathlib,os,unittest,copy,sys
from graphlib import TopologicalSorter,CycleError
os.chdir(pathlib.Path(__file__).parent)
def read(name):return list(csv.reader(pathlib.Path(name+'.csv').read_text(encoding='utf-8-sig').splitlines()))[1:]
def assessment(rows):
 ids=[r['id'] for r in rows]
 if len(set(ids))!=len(rows):raise ValueError('duplicate')
 graph={r['id']:r['parents'] for r in rows}
 if any(p not in graph for ps in graph.values() for p in ps):raise ValueError('missing parent')
 order=list(TopologicalSorter(graph).static_order())
 status={}
 for n in order:
  r=next(x for x in rows if x['id']==n)
  if not r.get('observation') or r['verdict']=='unknown':status[n]='补证'
  elif r['verdict']=='fail':status[n]='重画'
  elif r['verdict']!='pass':raise ValueError('invalid verdict')
  elif any(status[p]!='保留' for p in graph[n]):status[n]='联查'
  else:status[n]='保留'
 return {i:status[i] for i in ids}
def load():
 rows=json.loads(pathlib.Path('annotations.json').read_text(encoding='utf8'))
 cams={r[0]:r for r in read('cameras')}
 shots=[r for r in read('edits') if r[0]=='E']
 if len(shots)!=len(rows):raise ValueError('count')
 for row,(_,i,c,p,goal) in zip(rows,shots):
  if int(i)!=row['id'] or cams[c][1]!=p or row['camera']!=c:raise ValueError('mismatch')
  row.update(pose=p,lens=cams[c][-1],intent=goal)
 return rows
class Checks(unittest.TestCase):
 def setUp(self):self.r=load()
 def test_pass(self):
  for r in self.r:r['verdict']='pass'
  self.assertEqual(set(assessment(self.r).values()),{'保留'})
 def test_actual(self):self.assertEqual(list(assessment(self.r).values()),['保留']*4+['重画','保留','保留','重画'])
 def test_ambiguity(self):
  self.r[0]['observation']='';self.assertEqual(assessment(self.r)[1],'补证')
 def test_cycle(self):
  self.r[0]['parents']=[8]
  with self.assertRaises(CycleError):assessment(self.r)
 def test_missing(self):
  self.r[0]['parents']=[22]
  with self.assertRaises(ValueError):assessment(self.r)
 def test_duplicate(self):
  with self.assertRaises(ValueError):assessment(self.r+self.r[:1])
 def test_local(self):
  self.r[7]['verdict']='pass';x=assessment(self.r)
  self.assertEqual([x[6],x[7],x[8]],['保留','保留','联查'])
if __name__=='__main__':
 if '--test' in sys.argv:unittest.main(argv=['review'])
 else:
  rows=load();s=assessment(rows)
  for r in rows:r['decision']=s[r['id']]
  print(json.dumps(rows,ensure_ascii=False,indent=2))
