from pathlib import Path
s=Path('locked4.cjs').read_text()
s=s.replace("const mode=process.argv[2]","const extra=process.argv[2]==='X',mode=extra?'C':process.argv[2]")
s=s.replace("table()\nlet cut","table()\nlet after=extra?e(10.27,11.62):0, reveal=extra?e(10.9,12.38):0\nlet cut")
s=s.replace("base+h*cut*74,246+cut*159,364,h*cut*.3,h","mix(base+h*cut*74,480-h*18,reveal),mix(246+cut*159,279,reveal),364+reveal*116,h*cut*.3,h")
s=s.replace("y=246+cut*22+arc*h*135+finish*3","y=246+cut*22+arc*h*135+finish*3-after*511")
s=s.replace("if(t>9.52)l(480,268-wSafe(),480,268+wSafe(),3,ink);if(t>10.46)","if(t>9.52)l(480,268-wSafe()-after*511,480,268+wSafe()-after*511,3,ink);if(extra&&t>10.98){for(let h of [-1,1])paws(480+h*mix(397,119,reveal),mix(620,488,e(10.98,11.58))-reveal*73,h>0);if(t>12.42)group(480,96,0,.74*e(12.42,12.89),()=>{path('M0 19 C-51 -11 -19 -40 0 -17 C19 -40 51 -11 0 19',paper)})}if(!extra&&t>10.46)")
s=s.replace("j<288","j<(extra?336:288)")
Path('film.cjs').write_text(s)
