"""Validate static links and package only the active project catalogue."""
from html.parser import HTMLParser
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import json,os
os.chdir(Path(__file__).resolve().parent.parent)
pages=['index.html','de.html']
for path in sorted(Path('projects').glob('*.json')):
 key=json.loads(path.read_text())['id']
 pages.extend([key+'.html',key+'-de.html'])
assets='site.js style.css mark.svg lantern.png robin-miah.png importance.png shap.png matrix.png results.csv Robin-Miah-CV.pdf Robin-Miah-Lebenslauf.pdf BHT-en.pdf BHT-de.pdf'.split()
targets={page:set() for page in pages}
refs=[]
class Check(HTMLParser):
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:
   assert a['id'] not in targets[page],(page,a['id'])
   targets[page].add(a['id'])
  for k in ('href','src'):
   if k in a and not a[k].startswith(('https://','mailto:')):
    f,_,anchor=a[k].partition('#')
    refs.append((page,f or page,anchor))
for page in pages:Check().feed(Path(page).read_text())
for page,f,anchor in refs:
 assert f in pages+assets and (not anchor or anchor in targets[f]),(page,f,anchor)
for source in (False,True):
 files=pages+assets
 if source:files=files+['README.md','story.md',*Path('src').glob('*.py'),*Path('projects').glob('*.json')]
 name='robin-source.zip' if source else 'robin-portfolio.zip'
 with ZipFile(name,'w',ZIP_DEFLATED) as z:
  for f in files:z.write(f)
 with ZipFile(name) as z:assert z.testzip() is None
 print(name,len(files))
print(len(refs),'local references checked')
