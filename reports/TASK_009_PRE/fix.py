from pathlib import Path
s=Path('before.cjs').read_text().replace('e(3.58,5.08)','e(3.58,4.37)').replace('e(8.23,8.64)','e(9.06,9.41)').replace('t>8.48&&t<9.1','t>9.24&&t<9.76').replace('t<7.85','t<9.03').replace('height=','height=').replace('box(-53,-29,106,94','box(-53,-29,106,81').replace('group(side*30','c.save();c.beginPath();c.rect(-155,-118,310,230);c.clip();group(side*30').replace('if(!a&&!isR&&star>0)','c.restore();if(!a&&!isR&&star>0)').replace('271*run','261*run').replace('if(!a&&t>=2.24','if(!a&&t>=2.24')
Path('common.cjs').write_text(s)
Path('film.cjs').write_text(s)
