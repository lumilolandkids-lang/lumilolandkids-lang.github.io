import json, sys
SONG=157.97
LEN={1:8.0,2:8.0,3:7.29,4:7.29,5:7.29,6:7.29,7:7.29,8:7.29,9:7.29,11:7.29,12:7.29,13:7.29}
C=[]; T=[0.0]
def sec(end, pieces):
    """pieces: (shot,start,dur,opts); the LAST piece's dur is set so the section ends exactly at `end`."""
    t=T[0]
    for i,(s,st,d,o) in enumerate(pieces):
        sp=o.get('speed',1.0)
        if i==len(pieces)-1: d=round((end-t)*sp,3)
        assert d>0.3 and st+d<=LEN[s]+1e-6, (end,s,st,d)
        C.append(dict(shot=s,start=st,dur=round(d,3),**o)); t+=d/sp
    T[0]=end
sec(5.0,  [(1,0.4,1.1,dict(speed=0.85,push=[1.0,1.08])),(1,1.5,0,dict(push=[1.0,1.06]))])                     # hook
sec(22.89,[(2,0.3,3.0,{}),(3,0.2,3.0,{}),(2,3.5,3.0,dict(zoom=1.1)),(3,0.8,2.8,dict(zoom=1.12)),(2,5.5,2.4,{}),(1,4.3,0,dict(zoom=1.1))])  # chorus 1
sec(29.8, [(4,0.0,3.5,{}),(4,3.5,0,dict(zoom=1.1))])                                                          # BIG
sec(36.4, [(5,0.0,3.3,{}),(5,3.5,0,dict(zoom=1.08))])                                                         # LITTLE
sec(43.1, [(6,0.0,0.8,{}),(6,1.0,2.6,dict(speed=1.2,push=[1.0,1.28])),(6,2.8,0,dict(speed=1.2,push=[1.28,1.0]))])                                                       # HOT
sec(49.43,[(7,0.0,1.4,{}),(7,1.5,2.0,{}),(7,0.2,1.5,dict(zoom=1.15)),(7,4.8,0,{})])                           # COLD
sec(67.3, [(3,0.0,3.0,dict(zoom=1.1)),(2,1.0,3.0,dict(zoom=1.12)),(8,0.5,3.0,{}),(3,1.5,2.3,{}),(2,4.5,3.0,{}),(4,1.0,0,dict(zoom=1.12))])  # chorus 2
sec(75.3, [(8,0.0,3.2,dict(push=[1.0,1.12])),(8,3.2,2.5,dict(zoom=1.1)),(8,4.9,0,dict(push=[1.0,1.12]))])                                           # LOUD
sec(82.9, [(9,0.0,3.0,dict(speed=1.25,push=[1.0,1.18])),(9,3.0,3.0,dict(speed=1.25,push=[1.18,1.0])),(9,1.0,0,dict(speed=1.25,push=[1.05,1.25]))])                                                          # QUIET
sec(86.8, [(4,2.0,1.9,dict(zoom=1.12)),(5,1.0,0,dict(zoom=1.12))])                                            # recap big/little
sec(90.9, [(6,1.5,2.0,dict(speed=1.2,push=[1.0,1.2])),(7,1.6,0,dict(zoom=1.1))])                                              # recap hot/cold
sec(94.6, [(8,1.0,1.8,dict(zoom=1.12)),(9,0.5,0,dict(speed=1.25,push=[1.1,1.3]))])                                            # recap loud/quiet
sec(97.82,[(3,0.3,0,{})])                                                                                     # "I know them all"
sec(110.1,[(2,0.0,3.0,dict(zoom=1.08)),(8,2.0,3.0,dict(zoom=1.15)),(3,0.5,3.0,dict(zoom=1.15)),(2,3.0,0,dict(zoom=1.15))])  # clap break
sec(119.3,[(13,0.0,3.08,dict(speed=1.1,push=[1.0,1.22])),(13,4.3,2.95,dict(push=[1.2,1.0])),(13,0.2,0,dict(speed=0.82,push=[1.1,1.42]))])                # question + pause
sec(127.64,[(11,4.8,2.45,{}),(4,0.5,1.6,dict(zoom=1.15)),(11,2.0,2.0,{}),(11,5.0,0,dict(push=[1.1,1.28]))])         # answer
sec(145.51,[(2,0.5,3.0,dict(zoom=1.1)),(3,0.0,3.0,{}),(8,4.0,3.0,dict(zoom=1.1)),(2,4.0,3.0,dict(zoom=1.15)),(8,2.5,2.5,dict(zoom=1.15)),(1,3.2,0,dict(zoom=1.08))])  # final chorus
sec(SONG, [(12,0.0,2.7,{}),(1,4.6,3.4,dict(zoom=1.12)),(12,0.3,2.4,dict(push=[1.1,1.25])),(12,3.45,0,dict(speed=0.94,push=[1.0,1.32]))])  # outro / loop
t=0; starts=[]
for x in C: starts.append(t); t+=x['dur']/x.get('speed',1.0)
print('cuts',len(C),'total',round(t,3))
def cut_at(s):
    for i in range(len(starts)-1,-1,-1):
        if starts[i]<=s+1e-6: return i,round(s-starts[i],3)
sfx=[]
def fx(f,s,vol,mx):
    i,o=cut_at(s); sfx.append({"file":f,"cut":i,"offset":o,"vol":vol,"max":mx})
fx("sfx/sparkle_chime.mp3",0.08,0.5,1.0)
fx("sfx/sparkle_chime.mp3",29.85,0.35,0.9)
fx("sfx/question_boing.mp3",113.9,0.55,0.62)
fx("sfx/toddlers_cheer_clap.mp3",119.4,0.5,2.1)
edit={"workdir":"runs/2026-12-11-mv-opposites","out":"final.mp4","song":"song.mp3","song_start":0.0,"size":[1920,1080],
 "bounce":{"amp":0.03,"ranges":[[5.0,22.89],[49.43,67.3],[97.82,110.1],[127.64,145.51]]},
 "cuts":C,"sfx":sfx,
 "vfx":[
  {"type":"sparkle","t":0.1,"x":0.72,"y":0.58,"size":0.6,"arc":[-60,60],"flash":False},
  {"type":"sparkle","t":22.95,"x":0.72,"y":0.62,"size":0.7,"arc":[-60,60]},
  {"type":"sparkle","t":29.85,"x":0.6,"y":0.3,"size":0.5,"arc":[-80,40]},
  {"type":"sparkle","t":36.45,"x":0.72,"y":0.72,"size":0.6,"arc":[-60,60]},
  {"type":"sparkle","t":43.15,"x":0.78,"y":0.85,"size":0.6,"arc":[-90,30]},
  {"type":"confetti","t":98.0,"dur":2.4,"keep_out":[0.47,0.36,0.17,0.3]},
  {"type":"sparkle","t":119.4,"x":0.68,"y":0.66,"size":0.8,"arc":[-60,60]},
  {"type":"confetti","t":119.5,"dur":2.6,"keep_out":[0.38,0.36,0.17,0.3]},
  {"type":"hearts","t":145.8,"x":0.12,"y":0.9},
  {"type":"hearts","t":146.0,"x":0.9,"y":0.9}]}
json.dump(edit,open(sys.argv[1] if len(sys.argv)>1 else 'edit.json','w'),indent=1)
