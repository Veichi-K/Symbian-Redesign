"""SR033 fixed 64 MiB FAT16 readback. Open the image with mode rb."""
import os
import struct

if not __debug__:
 raise RuntimeError('FAT16 validation requires assertions enabled')

class Fat16:
 def __init__(self,f):
  if f.writable():raise ValueError('read-only stream required')
  self.f=f;self.read_bytes=0;assert os.fstat(f.fileno()).st_size==67108864;b=self.read(0,512);assert b[510:512]==b'\x55\xaa';self.bps=struct.unpack_from('<H',b,11)[0];self.spc=b[13];self.res=struct.unpack_from('<H',b,14)[0];self.nfat=b[16];self.nroot=struct.unpack_from('<H',b,17)[0];self.total=struct.unpack_from('<H',b,19)[0] or struct.unpack_from('<I',b,32)[0];self.spf=struct.unpack_from('<H',b,22)[0]
  assert self.bps==512 and self.spc in [1,2,4,8,16,32,64] and 1<=self.nfat<=2 and 0<self.nroot<=4096 and self.spf>0 and self.total*512==67108864;self.root=(self.res+self.nfat*self.spf)*512;self.rootbytes=self.nroot*32;self.data=self.root+(self.rootbytes+511)//512*512;self.clusters=(self.total*512-self.data)//(512*self.spc);assert 4085<=self.clusters<65525 and self.spf*512>=2*(self.clusters+2);self.fat=bytearray(self.read(self.res*512,self.spf*512));self.clusterbytes=512*self.spc
  for i in range(1,self.nfat):assert self.read((self.res+i*self.spf)*512,self.spf*512)==self.fat
 def read(self,offset,n):
  assert 0<=offset<=67108864 and 0<=n<=1048576 and offset+n<=67108864 and self.read_bytes+n<=4194304;self.f.seek(offset);b=self.f.read(n);assert len(b)==n;self.read_bytes+=n;return b
 def chain(self,start):
  out=[];s=start
  while s<0xfff8:
   assert 2<=s<self.clusters+2 and s not in out and len(out)<512;out.append(s);s=struct.unpack_from('<H',self.fat,s*2)[0]
  return out
 def clusterpos(self,n):assert 2<=n<self.clusters+2;return self.data+(n-2)*self.clusterbytes
 def entries(self,directory=None):
  raw=self.read(self.root,self.rootbytes) if directory is None else b''.join(self.read(self.clusterpos(x),self.clusterbytes) for x in self.chain(directory))
  rows=[]
  for i in range(0,len(raw),32):
   r=raw[i:i+32]
   if r[0]==0:break
   if r[0]==0xe5 or r[11]==15 or r[11]&8:continue
   rows.append({'name':r[:11].decode('ascii'),'cluster':struct.unpack_from('<H',r,26)[0],'size':struct.unpack_from('<I',r,28)[0],'attr':r[11]})
  return rows
 def find(self,name,directory=None):
  rows=[r for r in self.entries(directory) if r['name']==name];assert len(rows)==1,(name,len(rows));return rows[0]
 def content(self,r):
  assert not r['attr']&16 and r['size']<=1048576
  if not r['size']:
   if r['cluster']!=0:raise ValueError('empty entry has a cluster chain')
   return b''
  blocks=self.chain(r['cluster']);assert len(blocks)*self.clusterbytes>=r['size'];return b''.join(self.read(self.clusterpos(n),self.clusterbytes) for n in blocks)[:r['size']]
 def geometry(self):return {'format':'FAT16','bytes_per_sector':512,'sectors_per_cluster':self.spc,'reserved_sectors':self.res,'FATs':self.nfat,'sectors_per_FAT':self.spf,'root_entries':self.nroot,'root_offset':self.root,'data_offset':self.data,'clusters':self.clusters}
