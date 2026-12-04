import json
SONG=162.08
C=[]  # (label, shot, start, dur, opts)
def c(shot,start,dur,**o): C.append(dict(shot=shot,start=start,dur=dur,**o))
# A hook 0-4.4
c(1,0.15,1.4,speed=0.85,push=[1.0,1.08])          # 1.647
c(1,1.55,2.753,push=[1.0,1.06])                    # ->4.4
# B chorus 1 4.4-22.4 (no new animals; box closed shots + duck)
c(2,1.2,3.0); c(3,0.3,3.0); c(2,4.0,2.9); c(3,3.3,3.3,zoom=1.1); c(1,4.95,2.95,zoom=1.15); c(3,1.0,2.85,zoom=1.12)
# C duck verse 22.4-37.7
c(1,4.1,3.0,zoom=1.08); c(9,3.0,2.95,zoom=1.12); c(1,5.3,2.6,zoom=1.2); c(9,0.0,2.6,push=[1.0,1.14]); c(1,3.85,4.1,zoom=1.12)
# D lamb verse 37.7-52.5
c(4,0.0,3.0); c(4,5.0,2.8,zoom=1.12); c(4,3.0,2.5,push=[1.0,1.1]); c(4,6.3,2.7); c(4,0.0,3.8,zoom=1.15)
# E chorus 2 52.5-70.5
c(3,0.2,3.0,zoom=1.1); c(4,0.0,2.8,zoom=1.2); c(2,4.0,3.0,zoom=1.1); c(3,3.6,3.0); c(1,4.9,3.0,zoom=1.2); c(2,0.8,3.2,zoom=1.1)
# F pig verse 70.5-85.5
c(5,4.0,3.0); c(5,1.5,2.5,zoom=1.1); c(5,5.8,3.2,zoom=1.15); c(5,4.2,2.6,zoom=1.25); c(5,5.3,3.7,push=[1.0,1.15])
# G cow verse 85.5-100.62 (crop the stray toy on the right: zoom>=1.3, x=0)
c(6,0.0,3.0,zoom=1.3,x=0.0); c(6,3.0,3.0,zoom=1.3,x=0.0); c(6,6.0,2.8,zoom=1.4,x=0.0); c(6,1.0,2.7,zoom=1.5,x=0.1); c(6,4.5,3.62,zoom=1.3,x=0.0)
# H clap break 100.62-113.6
c(3,0.0,3.5); c(2,4.0,3.0); c(4,0.2,2.8,zoom=1.15); c(3,3.2,3.68,zoom=1.1)
# I review 113.6-123.1
c(7,0.0,3.5,push=[1.0,1.08]); c(7,3.5,3.4,zoom=1.12,push=[1.0,1.1]); c(7,1.0,2.6,zoom=1.25,push=[1.0,1.08])
# J answer 123.1-130.7
c(8,0.0,4.0); c(8,3.4,3.6,zoom=1.12)
# K final chorus 130.7-148.7
c(3,0.0,3.0,zoom=1.12); c(8,0.5,3.0,zoom=1.2); c(2,4.0,3.0); c(4,5.5,3.0); c(3,3.5,3.0); c(8,3.5,3.0,zoom=1.15)
# L outro 148.7-162.08 (loop ending)
c(9,0.0,3.4); c(4,6.0,3.0,zoom=1.1); c(9,2.0,3.0,zoom=1.12); c(9,1.9,4.0,push=[1.0,1.12])
t=0; starts=[]
for i,x in enumerate(C):
    starts.append(t); t+=x['dur']/x.get('speed',1.0)
print('total',round(t,3),'song',SONG)
def cut_at(sec):
    for i in range(len(starts)-1,-1,-1):
        if starts[i]<=sec+1e-6: return i,round(sec-starts[i],3)
for s in [0,4.4,22.4,37.7,52.5,70.5,85.5,100.62,113.6,123.1,130.7,148.7]:
    print(s, cut_at(s))
sfx=[]
def fx(f,sec,vol,mx):
    i,o=cut_at(sec); sfx.append({"file":f,"cut":i,"offset":o,"vol":vol,"max":mx})
fx("sfx/sparkle_chime.mp3",0.08,0.5,1.0)
fx("sfx/box_lid_pop.mp3",37.75,0.45,0.8)
fx("sfx/box_lid_pop.mp3",70.55,0.45,0.8)
fx("sfx/box_lid_pop.mp3",85.55,0.45,0.8)
fx("sfx/question_boing.mp3",118.3,0.55,0.62)
fx("sfx/toddlers_cheer_clap.mp3",123.3,0.5,2.1)
edit={"workdir":"runs/2026-12-04-mv-toybox-animals","out":"final.mp4","song":"song.mp3","song_start":0.0,"size":[1920,1080],
 "bounce":{"amp":0.03,"ranges":[[4.4,22.4],[52.5,70.5],[100.62,113.6],[130.7,148.7]]},
 "cuts":C,"sfx":sfx,
 "vfx":[
  {"type":"sparkle","t":0.1,"x":0.82,"y":0.2,"size":0.6,"arc":[-60,60],"flash":False},
  {"type":"sparkle","t":37.8,"x":0.94,"y":0.22,"size":0.7,"arc":[-60,60]},
  {"type":"sparkle","t":70.6,"x":0.82,"y":0.36,"size":0.7,"arc":[-60,60]},
  {"type":"sparkle","t":85.6,"x":0.95,"y":0.15,"size":0.7,"arc":[-40,60]},
  {"type":"confetti","t":101.0,"dur":2.4,"keep_out":[0.4,0.4,0.25,0.42]},
  {"type":"sparkle","t":123.2,"x":0.86,"y":0.5,"size":0.8,"arc":[-60,60]},
  {"type":"confetti","t":123.3,"dur":2.6,"keep_out":[0.2,0.35,0.22,0.4]},
  {"type":"confetti","t":130.8,"dur":2.4,"keep_out":[0.4,0.4,0.25,0.42]},
  {"type":"hearts","t":149.0,"x":0.12,"y":0.9},
  {"type":"hearts","t":149.2,"x":0.9,"y":0.9}]}
json.dump(edit,open('edit.json','w'),indent=1)
