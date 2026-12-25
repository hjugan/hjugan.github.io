from PIL import Image
import sys
src=Image.open(sys.argv[1]).convert('RGB')
maps=[(10,200),(234,425),(459,649),(683,873),(908,1098),(1132,1322)]
d3=[(20,270),(300,548),(580,829),(860,1109),(1142,1390),(1422,1673)]
centers=[(a+b)//2 for a,b in maps]
cb=src.crop((1395,104,1480,323))
for i,((m0,m1),(t0,t1),c) in enumerate(zip(maps,d3,centers)):
    title=src.crop((c-110,94,c+110,113))
    mp=src.crop((m0-2,114,m1+2,307))
    p3=src.crop((t0,410,t1,622))
    W=20+mp.width+24+p3.width+16+cb.width+16
    H=10+title.width*0+title.height+10+max(mp.height,p3.height,cb.height)+14
    f=Image.new('RGB',(W,H),'white')
    f.paste(title,((W-title.width)//2,8))
    y=8+title.height+10
    f.paste(mp,(20,y+(212-mp.height)//2))
    f.paste(p3,(20+mp.width+24,y))
    f.paste(cb,(20+mp.width+24+p3.width+16,y+(212-cb.height)//2))
    f=f.resize((f.width*2,f.height*2),Image.LANCZOS)
    if f.width%2: f=f.crop((0,0,f.width-1,f.height))
    if f.height%2: f=f.crop((0,0,f.width,f.height-1))
    f.save(f'frames/f{i}.png')
    print(f.size)
