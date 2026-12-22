"""VT100 H/J/K cursor rendering of captured guest bytes; no generated guest messages."""
import re
class Screen:
 def __init__(self):self.grid=[[' ']*100 for _ in range(40)];self.row=0;self.col=0;self.pending=b'';self.discard_csi=False
 def feed(self,data):
  b=self.pending+data;i=0
  while i<len(b):
   x=b[i]
   if self.discard_csi:
    if x==27:
     self.discard_csi=False
    else:
     if 0x40<=x<=0x7e:self.discard_csi=False
     i+=1;continue
   if x==27:
    if i+1>=len(b):break
    if b[i+1]!=91:i+=2;continue
    limit=min(len(b),i+64)
    end=next((j for j in range(i+2,limit) if 0x40<=b[j]<=0x7e),None)
    if end is None:
     if len(b)-i<64:break
     self.discard_csi=True;i+=2;continue
    m=re.fullmatch(rb'\x1b\[([0-9;?]*)([A-Za-z])',b[i:end+1])
    if not m:
     i=end+1;continue
    p=m[1].decode();op=m[2];v=[int(s) if s else 0 for s in p.split(';')] if '?' not in p else []
    if op in [b'H',b'f']:
     self.row=max(0,min(39,(v[0] if v else 1)-1));self.col=max(0,min(99,(v[1] if len(v)>1 else 1)-1))
    elif op==b'J' and (not v or v[0]==2):self.grid=[[' ']*100 for _ in range(40)]
    elif op==b'K':self.grid[self.row][self.col:]=[' ']*(100-self.col)
    i+=len(m[0]);continue
   if x==13:self.col=0
   elif x==10:self.row=min(39,self.row+1)
   elif x==8:self.col=max(0,self.col-1)
   elif x>=32:
    self.grid[self.row][self.col]=bytes([x]).decode('cp437');self.col=min(99,self.col+1)
   i+=1
  self.pending=b[i:]
  if len(self.pending)>=64:raise ValueError('CSI pending bound exceeded')
 def text(self):return '\n'.join(''.join(x).rstrip() for x in self.grid).rstrip()
