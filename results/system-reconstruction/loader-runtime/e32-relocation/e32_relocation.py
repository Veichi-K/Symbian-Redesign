"""SR068 E32 relocation word trace for uncompressed ARM ELF-style E32V."""
import struct

def reloc32(data):
    if len(data)<156 or len(data)>32*1024**2 or data[16:20]!=b'EPOC':
        raise ValueError('E32 bounds or signature')
    h=struct.unpack_from('<30I',data)
    if h[7] or h[11]>>28!=1 or (h[11]>>24)&15!=2 or struct.unpack_from('<H',data,122)[0]!=0x2001:
        raise ValueError('expected uncompressed ARMv5 E32V ELF')
    if h[25]<156 or h[25]+h[12]>len(data):
        raise ValueError('code range')
    if h[13] and (h[26]<h[25]+h[12] or h[26]+h[13]>len(data)):
        raise ValueError('data range')
    declared=sorted((x,k) for k,x in enumerate(h[27:30]) if x)
    if len({x for x,_ in declared})!=len(declared):
        raise ValueError('duplicate section offset')
    data_end=max(h[25]+h[12],h[26]+h[13] if h[13] else 0)
    if any(x<data_end or x>len(data)-4 for x,_ in declared):
        raise ValueError('metadata overlaps load regions')
    limits={x:declared[i+1][0] if i+1<len(declared) else len(data) for i,(x,_) in enumerate(declared)}
    result=[]
    for label,off,start,length in [('code',h[28],h[25],h[12]),('data',h[29],h[26],h[13])]:
        if not off:continue
        if off+8>limits[off]:raise ValueError('relocation header truncated')
        size,count=struct.unpack_from('<II',data,off)
        pos=off+8;end=pos+size
        if size>2*1024**2 or count>65536 or end>limits[off]:
            raise ValueError('relocation section outside region')
        seen=set()
        while pos<end:
            if end-pos<8:raise ValueError('truncated relocation block')
            page,block=struct.unpack_from('<II',data,pos)
            if page%4096 or block<8 or block%4 or block>end-pos:
                raise ValueError('invalid relocation block')
            for i in range(pos+8,pos+block,2):
                value=struct.unpack_from('<H',data,i)[0]
                if not value:continue
                address=page+(value&4095);kind=value>>12
                if kind not in (1,2,3) or address+4>length or address%4 or address in seen:
                    raise ValueError('invalid relocation entry')
                seen.add(address)
                word=struct.unpack_from('<I',data,start+address)[0]
                result.append(dict(section=label,offset=address,type=kind,file_offset=start+address,word=word))
            pos+=block
        if len(seen)!=count:raise ValueError('relocation count mismatch')
    return result
