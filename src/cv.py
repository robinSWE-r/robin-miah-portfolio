from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import simpleSplit
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent.parent)
for de in [False,True]:
 def t(a,b):return b if de else a
 name='Robin-Miah-'+t('CV','Lebenslauf')+'.pdf'
 c=Canvas(name,pagesize=A4)
 c.setTitle('Robin Miah | '+t('Cybersecurity and IT','IT-Sicherheit und IT-Betrieb'))
 c.setAuthor('Robin Miah')
 blue='#965413'
 dark='#121d31'
 y=784
 def line(s,size=10.6,b=False,color=dark,step=14.5):
  global y
  f='Helvetica-Bold' if b else 'Helvetica'
  c.setFillColor(color);c.setFont(f,size)
  for l in simpleSplit(s.replace('  |  Vice Chancellor','\nVice Chancellor'),f,size,510):
   c.drawString(42,y,l);y-=step
 def head(s):
  global y
  y-=t(21,17);line(s.upper(),11,True,blue,8)
  c.setStrokeColor('#becde4');c.line(42,y+2,553,y+2);y-=14
 def item(s,p):
  global y
  line(s,11,True,step=15);line(p);y-=t(10,8)
 line('Robin Miah',30,True,step=23)
 line(t('Cybersecurity  /  Security Operations  /  IT Support','IT-Sicherheit  /  Security Operations  /  IT-Support'),14,True,blue,22)
 line('Berlin    |    mdrobin.rrrr@gmail.com    |    github.com/robinSWE-r    |    linkedin.com/in/robin-miah-406278177',10,step=20)
 for label,link in [('mdrobin.rrrr@gmail.com','mailto:mdrobin.rrrr@gmail.com'),('github.com/robinSWE-r','https://github.com/robinSWE-r'),('linkedin.com/in/robin-miah-406278177','https://www.linkedin.com/in/robin-miah-406278177/')]:
  pre='Berlin    |    mdrobin.rrrr@gmail.com    |    github.com/robinSWE-r    |    linkedin.com/in/robin-miah-406278177'.split(label)[0]
  x=42+c.stringWidth(pre,'Helvetica',10);c.linkURL(link,(x,y+18,x+c.stringWidth(label,'Helvetica',10),y+30))
 line(t('Master’s student at BHT Berlin researching explainable intrusion detection. I am looking for an IT role in Germany where I can apply my experience with Linux administration, log analysis and machine learning.','Masterstudent an der BHT Berlin mit Forschungsschwerpunkt erklärbare Angriffserkennung. Ich suche eine IT-Stelle in Deutschland, in der ich meine Kenntnisse in Linux-Administration, Protokollanalyse und maschinellem Lernen einsetzen kann.'))
 head(t('Education','Studium'))
 item('Information and Communication Engineering  |  '+t("Master’s student","Masterstudium"),t('Berliner Hochschule für Technik, Berlin  |  May 2025 - expected June 2027','Berliner Hochschule für Technik, Berlin  |  Mai 2025 - voraussichtlich Juni 2027'))
 item('Computer Science and Engineering  |  B.Sc.',t('Green University of Bangladesh  |  2019 - 2023  |  GPA 3.67/4.00  |  Vice Chancellor’s Award and Dean’s Awards','Green University of Bangladesh  |  2019 - 2023  |  GPA 3,67/4,00  |  Vice Chancellor’s Award und Dean’s Awards'))
 head(t('Research and practical projects','Forschung und Praxisprojekte'))
 item(t('IoT intrusion detection  |  BHT Berlin','Angriffserkennung in IoT-Netzwerken  |  BHT Berlin'),t('Prepared 33,151 network records and evaluated a random forest on held-out data. Measured 99.85% precision and 98.37% recall on the test set. Used SHAP to explain predictions and tested sensitivity to noise.','33.151 Datensätze aufbereitet und ein Random-Forest-Modell mit separaten Testdaten evaluiert. Ergebnis auf diesen Daten: 99,85 % Precision und 98,37 % Recall. Vorhersagen mit SHAP erklärt und Empfindlichkeit gegenüber Rauschen untersucht.'))
 item(t('Linux web server  |  Independent lab','Linux-Webserver  |  Eigenes Laborprojekt'),t('Configured Nginx with HTTPS on CentOS Stream 10, tested firewall rules with SELinux enforcing and automated health checks with systemd. Documented recovery from a configuration error.','Nginx mit HTTPS auf CentOS Stream 10 eingerichtet, Firewall-Regeln bei aktivem SELinux getestet und Statusprüfungen mit systemd automatisiert. Wiederherstellung nach einem Konfigurationsfehler dokumentiert.'))
 item(t('Docker visit counter  |  Independent project','Besuchszähler mit Docker  |  Eigenes Projekt'),t('Built a Flask and Redis application with Docker Compose. Ran the web service as a non-root user and kept Redis on the internal network.','Flask und Redis mit Docker Compose kombiniert. Webdienst ohne Root-Rechte betrieben und Redis auf das interne Netzwerk beschränkt.'))
 item(t('Security operations  |  TryHackMe labs','Security Operations  |  TryHackMe-Übungen'),t('Examined a suspicious Windows executable in Shadow Trace and identified a related domain. Triaged alerts in Splunk and Elastic and analysed packet captures in Wireshark.','In Shadow Trace eine verdächtige Windows-Datei untersucht und eine zugehörige Domain ermittelt. Alarme in Splunk und Elastic geprüft und Paketmitschnitte mit Wireshark analysiert.'))
 head(t('Work and volunteering','Berufserfahrung und Ehrenamt'))
 item(t('Kitchen porter  |  Michelberger, Berlin  |  Feb 2026 - present','Küchenhilfe  |  Michelberger, Berlin  |  Seit Februar 2026'),t('Coordinate daily tasks with the kitchen team during busy shifts.','Tägliche Aufgaben im Küchenteam auch unter Zeitdruck koordinieren.'))
 item(t('Volunteer career coach  |  Imagine Foundation e.V.  |  Oct 2022 - Jun 2025','Ehrenamtlicher Karrierecoach  |  Imagine Foundation e.V.  |  Oktober 2022 - Juni 2025'),t('Supported job seekers with career planning and application advice.','Ratsuchende bei der Berufsorientierung und Bewerbung unterstützt.'))
 head(t('Skills and languages','Kenntnisse und Sprachen'))
 line('Python, SQL, Bash, Git, Linux, Docker Compose, Nginx, Splunk, SHAP')
 c.linkURL('https://tryhackme.com/p/R0Bin',(42,y-3,550,y+11))
 line(t('TryHackMe  |  Top 1% in Dec 2026  |  263 rooms completed  |  tryhackme.com/p/R0Bin','TryHackMe  |  Top 1 % im Dez. 2026  |  263 Übungen abgeschlossen  |  tryhackme.com/p/R0Bin'),10,False,blue)
 line(t('Currently preparing for the CompTIA Security+ exam.','Aktuell in Vorbereitung auf die Prüfung CompTIA Security+.'))
 line(t('Learning interests: cloud security, governance, risk and compliance (GRC), AI governance.','Aktuelle Lernfelder: Cloud-Sicherheit, Governance, Risiko und Compliance (GRC), KI-Governance.'))
 line(t('German B1  |  English C1  |  Bengali (native)','Deutsch B1  |  Englisch C1  |  Bengalisch (Muttersprache)'))
 print(name,y)
 assert y>18
 c.save()
 import pypdfium2 as pdf
 doc=pdf.PdfDocument(name)
 doc[0].render(scale=.74).to_pil().save('/private/tmp/'+name+'.png')
