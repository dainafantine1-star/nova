from pathlib import Path
import json,subprocess,concurrent.futures
r=Path(__file__).resolve().parent.parent;d=json.loads((r/'content/events.json').read_text())
def convert(e):
 v=e['video'];src=r/v['src'];out=src.with_name(src.stem+'-web.mp4')
 subprocess.run(['ffmpeg','-v','error','-i',str(src),'-vf','fps=24,scale=720:1280:force_original_aspect_ratio=decrease:force_divisible_by=2','-c:v','libx264','-preset','fast','-crf','23','-c:a','aac','-b:a','96k','-movflags','+faststart','-threads','2','-y',str(out)],check=True)
 v['src']='assets/'+out.name;return e
with concurrent.futures.ThreadPoolExecutor(max_workers=4)as ex:list(ex.map(convert,[e for e in d['events']if e.get('video')]))
e=next(e for e in d['events']if e['name']=='A&R');src=r/e['video']['src'];hero=r/'assets/hero-verona.mp4'
subprocess.run(['ffmpeg','-v','error','-i',str(src),'-t','12','-an','-c:v','copy','-movflags','+faststart','-y',str(hero)],check=True)
poster=r/'assets/hero-verona-poster.webp';subprocess.run(['ffmpeg','-v','error','-ss','3.8','-i',str(hero),'-frames:v','1','-y',str(poster)],check=True)
d['heroVideo']={'src':'assets/'+hero.name,'poster':'assets/'+poster.name}
(r/'content/events.json').write_text(json.dumps(d,ensure_ascii=False,indent=2))
print('Hero MB',round(hero.stat().st_size/1e6,2),'Videos MB',round(sum((r/e['video']['src']).stat().st_size for e in d['events']if e.get('video'))/1e6,2))
