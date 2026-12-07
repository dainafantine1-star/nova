from pathlib import Path
import shutil
root=Path(__file__).resolve().parent.parent;dist=root/'dist';dist.mkdir(exist_ok=True)
for name in ['index.html','globals.css','app.js','favicon.svg']:
 shutil.copy2(root/name,dist/name)
for name in ['assets','content']:
 
 if (dist/name).exists():shutil.rmtree(dist/name)
 shutil.copytree(root/name,dist/name)
print('Static site built in dist/')
