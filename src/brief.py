from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import simpleSplit
import json,os,pypdfium2 as pdf
from pathlib import Path
os.chdir(Path(__file__).resolve().parent.parent)
for lang in ('en','de'):
 def t(a,b):return a if lang=='en' else b
 d=json.loads(Path('projects/1-research.json').read_text())[lang]
 file=f'BHT-{lang}.pdf'
 c=Canvas(file,pagesize=A4);c.setAuthor('Robin Miah');c.setTitle(d['title'])
 def text(x,y,s,size=11,bold=False,color='#142332'):
  c.setFillColor(color);c.setFont('Helvetica-Bold' if bold else 'Helvetica',size);c.drawString(x,y,s)
 def body(y,s):
  for l in simpleSplit(s,'Helvetica',11,505):
   text(42,y,l);y-=15
  return y
 c.setFillColor('#101921');c.rect(0,707,596,140,fill=1,stroke=0)
 text(42,798,'ROBIN MIAH    /    BHT BERLIN    /    2026',10,True,'#ffbc68')
 text(42,759,d['title'],27,True,'#ffffff')
 text(42,731,t('Research brief   /   Master Colloquium B','Kurzbericht   /   Masterkolloquium B'),12,False,'#d7e2ee')
 text(42,676,t('Experimental design','Versuchsaufbau'),15,True)
 body(654,'CICIoT2023   /   '+d['method'])
 text(42,575,t('Results on the same 6,631 test records','Ergebnisse auf denselben 6.631 Testdaten'),15,True)
 import csv
 with open('results.csv') as f: rows=list(csv.reader(f))[1:]
 for i,row in enumerate([[t('Classifier','Modell'),t('Detected','Erkannt'),t('False alarms','Fehlalarme'),t('Cleared','Freigegeben'),t('Missed','Übersehen')]]+rows):
  y=545-i*24
  if i%2==0:c.setFillColor('#e8eff3');c.rect(42,y-7,508,24,fill=1,stroke=0)
  for x,s in zip([48,198,276,370,470],row):text(x,y,s,10,i==0)
 y=body(435,t('Random Forest and XGBoost both reached 99.11% accuracy. Random Forest caught five more attacks at the cost of five extra false alarms. One random split is insufficient to declare an overall winner.','Random Forest und XGBoost erreichten jeweils 99,11 % Genauigkeit. Random Forest erkannte fünf zusätzliche Angriffe bei fünf weiteren Fehlalarmen. Ein einzelner Test reicht für keine generelle Rangfolge.'))
 c.drawImage('importance.png',42,235,268,146,preserveAspectRatio=True)
 text(323,365,t('Model interpretation','Modellinterpretation'),13,True)
 y=342
 for s in simpleSplit(t('The plot shows Random Forest feature importance. A separate SHAP analysis of 500 test rows also highlighted Number, ACK behaviour and HTTPS. These are associations, not causes.','Die Grafik zeigt die Merkmalswichtigkeit bei Random Forest. Auch die separate SHAP-Analyse von 500 Testbeispielen hob Number, ACK-Verhalten und HTTPS hervor. Das belegt keine Kausalität.'),'Helvetica',11,225):
  text(323,y,s);y-=15
 text(42,209,t('Limits and next steps','Grenzen und nächste Schritte'),15,True)
 body(185,d['limit'])
 c.setStrokeColor('#b9c9d0');c.line(42,94,550,94)
 text(42,73,'AI-Based Intrusion Detection for IoT Networks   /   BHT Berlin   /   2026',10,True)
 text(42,55,t('Summary of chapters 6-8. Counts refer to the balanced binary experiment only.','Zusammenfassung der Kapitel 6-8. Zahlen gelten nur für das balancierte binäre Experiment.'),9)
 c.save()
 doc=pdf.PdfDocument(file);doc[0].render(scale=.72).to_pil().save('/private/tmp/'+file+'.png')
