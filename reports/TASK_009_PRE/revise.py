from pathlib import Path
s=Path('common.cjs').read_text().replace('let headX=x+13,headY=260+bob*26','''let headX=x+13,headY=260+bob*26
if(d){
 const aim=e(3.75,4.42)
 headX+=aim*(75+20*bob);headY=260+aim*11+30*bob
 spotX=x+197-bob*73
 lift=max(lift,e(6.59,6.99)-e(7.54,7.86))
}''').replace("l(x,324,headX,headY,10,ink)","if(d){l(x,324,x,257,10,ink);l(x,257,headX,headY,10,ink)}else l(x,324,headX,headY,10,ink)").replace("2,'#ff394774'","d?3:2,d?'#ff3947b5':'#ff394774'").replace("if(a&&t<1.65)","if(d&&t>=4.49)lens(524,220,1.86,scene)\nelse if(a&&t<1.65)").replace("lens(674,318,1.96,scene)","lens(d?546:674,d?290:318,d?1.49:1.96,scene)")
Path('film.cjs').write_text(s)
