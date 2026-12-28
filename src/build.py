from training import room_list
from soc import case_panel
from pathlib import Path
from html import escape
import os
os.chdir(Path(__file__).resolve().parent.parent)
email='mdrobin.rrrr@gmail.com'
gh='https://github.com/robinSWE-r'
li='https://www.linkedin.com/in/robin-miah-406278177/'
arrow='<span aria-hidden="true">↗</span>'
down='<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M12 2v13m-5-5 5 5 5-5M4 15v5h16v-5"/></svg>'
logo='<svg viewBox="0 0 78 36" width="70" height="34" aria-hidden="true"><path fill="currentColor" d="M1 34V2h19c16 0 17 18 5 22l9 10H23L10 18h10c5 0 5-8 0-8H9v24zm34 0V2h9l10 16L64 2h9v32h-9V17L54 32 44 17v17z"/></svg>'
Path('mark.svg').write_text(logo.replace('<svg','<svg xmlns="http://www.w3.org/2000/svg"').replace('currentColor','#ffba64'))
storyDE=[
'Bis zur neunten Klasse hatten wir zu Hause in Abdullahpur, einem kleinen Dorf in Bangladesch, keinen Strom. Wenn es dunkel wurde, machte ich meine Hausaufgaben bei Kerzenlicht oder im Schein einer Petroleumlampe. Wir nannten sie „Hurricane“.',
'In meiner Umgebung kannte ich niemanden, der die weiterführende Schule abgeschlossen hatte. Soweit ich weiß, war ich der Erste in meinem Umfeld, der sowohl den SSC- als auch den HSC-Abschluss schaffte. Was ich als Nächstes ausprobieren wollte, wusste ich oft viel genauer als das, was am Ende daraus werden sollte.',
'Meine Mutter ließ mir die Freiheit, meine Meinung zu ändern. In der Schule wählte ich den naturwissenschaftlichen Zweig. Später überlegte ich, zu den Geistes- oder Wirtschaftswissenschaften zu wechseln. Schließlich entschied ich mich für Computer Science and Engineering an der Green University of Bangladesh. Mit jedem neuen Plan kam ich zu meiner Mutter. Ihre Antwort blieb dieselbe. Wenn ich es für richtig hielt, sollte ich es versuchen.',
'Während meines Bachelorstudiums sah ich Videos von Studierenden aus Bangladesch, die in Deutschland lebten. Eines Tages erzählte ich meiner Mutter, dass ich dort auch studieren wollte. Dann sagte ich ihr, wie viel es kosten würde.',
'Sie wusste nicht, wie wir das bezahlen sollten. Trotzdem ermutigte sie mich, mich weiter vorzubereiten. Während ich mein Studium abschloss und die Englischprüfung ablegte, organisierte sie gemeinsam mit unseren Verwandten die Unterstützung, die mir den Weg nach Deutschland ermöglichte.',
'Heute studiere ich Information and Communication Engineering im Master an der BHT Berlin. Mich beschäftigt, wie maschinelles Lernen verdächtigen Netzwerkverkehr erkennt und wie Menschen nachvollziehen können, warum ein Modell Alarm schlägt.',
'Wenn ich an den Weg von Abdullahpur nach Berlin denke, fallen mir die vielen Male ein, in denen ich meine Meinung geändert habe. Meine Mutter hat mir zugetraut, eigene Entscheidungen zu treffen, auch als ich selbst noch nicht wusste, wohin ich wollte. Diesen Teil meiner Ausbildung verdanke ich ihr.']
for de in (False,True):
 def t(a,b):return b if de else a
 lang=t('en','de')
 cv='Robin-Miah-'+t('CV','Lebenslauf')+'.pdf'
 other=t('de','index')+'.html'
 work=t('Projects','Projekte')
 about=t('Experience','Werdegang')
 story=t('My story','Meine Geschichte')
 contact=t('Get in touch','Kontakt')
 download=t('Download CV','Lebenslauf')
 roles=t('Open to work','Offen für Angebote')
 import json,re
 catalog=[json.loads(path.read_text()) for path in sorted(Path('projects').glob('*.json'))]
 assert len({d["id"] for d in catalog})==len(catalog)
 home=t('index.html','de.html')
 suffix=t('.html','-de.html')
 edu=[
 (t('2025 — expected 2027','2025 — voraussichtlich 2027'),"Information and Communication Engineering",t('Master’s degree in progress · Berliner Hochschule für Technik','Masterstudium · Berliner Hochschule für Technik')),
 ('2019 — 2023','Computer Science and Engineering',t('Bachelor’s · Green University of Bangladesh · GPA 3.67/4.00','Bachelor · Green University of Bangladesh · GPA 3,67/4,00')+'<br>Vice Chancellor’s Award · Dean’s Awards'),
 (t('Since Feb 2026','Seit Feb. 2026'),t('Kitchen porter · Michelberger, Berlin','Küchenhilfe · Michelberger, Berlin'),t('I coordinate daily tasks with the kitchen team during busy shifts.','Ich stimme die täglichen Aufgaben auch unter Zeitdruck mit dem Küchenteam ab.')),
 ]
 rows=''.join(f'<div class="row"><small>{a}</small><div><h3>{b}</h3><p>{c}</p></div></div>' for a,b,c in edu)
 paragraphs=['<p>'+escape(p)+'</p>' for p in (storyDE if de else Path('story.md').read_text().strip().split('\n\n')[1:])]
 title='Robin Miah — '+t('Cybersecurity & IT in Berlin','IT-Sicherheit & IT in Berlin')
 desc=t('I investigate Linux security alerts with Wazuh, automate reviews in Python and research IoT intrusion detection at BHT Berlin.','Ich untersuche Linux-Sicherheitsmeldungen mit Wazuh, automatisiere Auswertungen mit Python und erforsche an der BHT Berlin die Angriffserkennung in IoT-Netzen.')
 header=f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<link rel="alternate" hreflang="{t('de','en')}" href="{other}"><link rel="icon" href="mark.svg"><link rel="stylesheet" href="style.css"><script defer src="site.js"></script></head>
<body id="top"><a class="skip" href="#main">{t('Skip to content','Zum Inhalt')}</a>
<header><div class="wrap bar"><a class="logo" href="#top" aria-label="Robin Miah">{logo}</a>
<nav id="links"><a href="#about">{t("About","Über mich")}</a><a href="#projects">{work}</a><a href="#research-data">{t("Labs","Labore")}</a><a href="#awards">{t("Achievements","Erfolge")}</a><a href="#experience">{about}</a><a href="#contact">{t("Contact","Kontakt")}</a></nav>
<div class="tools"><div class="lang"><a href="index.html" lang="en" aria-label="English">EN</a><a href="de.html" lang="de" aria-label="Deutsch">DE</a></div>
<button id="menu" aria-controls="links" aria-expanded="false" aria-label="{t('Menu','Menü')}">☰</button></div></div></header>
'''
 footer=f'''<footer id="contact"><div class="wrap"><h2>{contact}<span>.</span></h2><p>{t('Hiring for a cybersecurity, security operations or IT support role in Germany? I’d love to hear about your team.','Sie suchen Verstärkung in der IT-Sicherheit, im Security Operations Center oder im IT-Support in Deutschland? Ich freue mich auf Ihre Nachricht.')}</p>
<div class="mail"><a href="mailto:{email}">{email} {arrow}</a><button id="copy" hidden>{t('Copy email','E-Mail kopieren')}</button><output></output></div>
<div class="bottom"><a href="{li}">LinkedIn {arrow}</a><a href="{gh}">GitHub {arrow}</a><a download href="{cv}">{download} ↓</a><a href="#top">{t('Back to top','Nach oben')} ↑</a></div></div></footer></body></html>'''
 def model():
  return f'''<div class="panel models"><small>BHT Berlin · CICIoT2023 · {t('6,631 test records','6.631 Testdaten')}</small>
  <h3>{t('Same accuracy, different mistakes','Gleiche Trefferquote, andere Fehler')}</h3>
  <label for="model">{t("Compare classifiers","Modelle vergleichen")}</label>
  <select id="model"><option>Random Forest</option><option>XGBoost</option><option>Logistic Regression</option></select>
  <div id="matrix" aria-live="polite"></div><p id="verdict"></p>
  <a class="textlink" href="results.csv" download>{t('All model results','Alle Modellergebnisse')} ↓ CSV</a></div>'''
 cards=''
 for n,d in enumerate(catalog):
  key=d['id']
  assert re.fullmatch('[a-z]+(?:-[a-z]+)*',key)
  filename=key+suffix
  content={k:escape(v) for k,v in d[lang].items()}
  stack=escape(d['stack'])
  repo=escape(d['repo'])
  link=f'<a class="button outline" href="{gh}/{repo}">{t("Source & tests","Code und Tests")} {arrow}</a>' if repo else ''
  flow='<span>→</span>'.join(f'<b>{item}</b>' for item in content['flow'].split(' → '))
  name=content['title']
  kind=content['kind']
  cards+=f'''<a href="{filename}" class="entry" id="{key}"><small>{n+1:02} / {kind}</small><div><h3>{name}</h3><p>{content["intro"]}</p><div class="stack">{stack}</div></div><b aria-hidden="true">↗</b></a>'''
  page=header.replace('href="#','href="'+home+'#').replace(home+'#main','#main').replace('href="index.html"',f'href="{key}.html"').replace('href="de.html"',f'href="{key}-de.html"').replace('href="'+other+'"',f'href="{key}{t("-de","")}.html"').replace(title,name+' · Robin Miah').replace(desc,content['intro'])
  extra=''
  if key=='wazuh-soc-lab':
   url=f'{gh}/{repo}'
   link=f'<a class="button primary" href="{url}">{t("View on GitHub","Auf GitHub ansehen")} {arrow}</a><a class="button outline" href="#trace-title">{t("Compare findings","Meldungen vergleichen")} ↓</a>'
   extra=case_panel(de,url)
  if key=='research':
   extra=model()+f'''<h3>{t("What shaped the predictions?","Welche Merkmale waren wichtig?")}</h3><p>{t("I ran SHAP TreeExplainer on 500 randomly selected test observations. Number, the ACK flag and HTTPS stood out. These associations help explain model behaviour. They cannot establish why an attack happened.","Ich nutzte SHAP TreeExplainer für 500 zufällige Testbeispiele. Number, das ACK-Flag und HTTPS fielen besonders auf. Diese Zusammenhänge erklären Modellverhalten, belegen aber keine Ursache für einen Angriff.")}</p>
   <div class="plots"><a href="shap.png"><img alt="SHAP · Random Forest" src="shap.png">SHAP ↗</a><a href="importance.png"><img src="importance.png" alt="{t('Feature importance','Merkmalswichtigkeit')}">{t('Feature importance','Merkmalswichtigkeit')} ↗</a><a href="matrix.png"><img src="matrix.png" alt="{t('Confusion matrix','Konfusionsmatrix')}">{t('Confusion matrix','Konfusionsmatrix')} ↗</a></div>
   <p>{t("Adding a small amount of Gaussian noise to the numeric features changed F1 from about 99.10% to 99.12%. That single trial says little about real network conditions.","Nach Zugabe von leichtem Gaußrauschen zu den numerischen Merkmalen stieg der F1-Wert von etwa 99,10 % auf 99,12 %. Dieser einzelne Versuch sagt wenig über reale Netzbedingungen aus.")}</p>
   <small>{t("Source · My BHT Master Colloquium B report, summer 2026, chapters 6–8","Quelle · Mein BHT-Bericht zum Masterkolloquium B, Sommer 2026, Kapitel 6–8")}</small>'''
   link=f'<a class="button primary" href="BHT-{lang}.pdf" download>{down} {t("Research brief","Kurzbericht")} (PDF)</a><a class="button outline" href="{home}#lab">{t("Try the lab","Zum Labor")} →</a>'
  if key=='docker':
   extra=f'''<div class="panel"><small>{t("Replay of documented local tests","Wiedergabe der dokumentierten Tests")}</small><h3 id="countLabel" aria-live="polite"></h3><progress max="6" value="1"></progress><p id="counter"></p><button class="button outline" id="advance"></button></div>'''
  if key=='logs':
   link=f'<a class="button primary" href="https://tryhackme.com/p/R0Bin">TryHackMe · R0Bin {arrow}</a>'
   extra=f'''<div id="skills" class="training"><small>TryHackMe · R0Bin · 12/2026</small><h3>{t("Skills from completed rooms","Praxis aus abgeschlossenen Übungen")}</h3>
   <p>{t("I completed 273 rooms on TryHackMe. These selected exercises show what I practised in training environments.","Ich habe 273 Übungen auf TryHackMe abgeschlossen. Diese Auswahl zeigt, was ich in den Trainingsumgebungen geübt habe.")}</p>{room_list(de)}</div>'''
  if key=='linux':
   extra=f'''<div class="panel"><small>{t("Two views of availability","Zwei Perspektiven auf Verfügbarkeit")}</small><h3>{t("What does a green check mean?","Was bedeutet ein grüner Status?")}</h3><details open><summary>systemd → localhost</summary><p>{t("A successful check confirms the local HTTPS response and certificate trust at that moment.","Eine erfolgreiche Prüfung belegt die lokale HTTPS-Antwort und das Zertifikatsvertrauen zu diesem Zeitpunkt.")}</p></details><details><summary>Browser → VM</summary><p>{t("The browser also depends on the network path and firewall. Local checks can pass while this path fails.","Der Browser ist zusätzlich auf Netzwerkpfad und Firewall angewiesen. Lokale Tests können trotzdem erfolgreich sein.")}</p></details></div>'''
  nextproject=catalog[(n+1)%len(catalog)]
  Path(filename).write_text(page+f'''<main class="wrap study" id="main"><a class="textlink" href="{home}#{key}">← {work}</a><small>{kind} · {stack}</small><h1>{name}</h1><p class="question">{content["intro"]}</p><div class="actions">{link}<button class="textlink print">{t("Print case study","Fallstudie drucken")}</button></div>
  <div class="flow">{flow}</div><h3>{t("How I approached it","Mein Vorgehen")}</h3><p>{content["method"]}</p><h3>{t("What I found","Ergebnis")}</h3><p>{content["result"]}</p>{extra}
  <h3>{t("Limits and next steps","Grenzen und nächste Schritte")}</h3><p>{content["limit"]}</p><a class="next" href="{nextproject["id"]}{suffix}">{t("Next","Weiter")} · {escape(nextproject[lang]["title"])} →</a></main>'''+footer.replace('href="#contact"',f'href="{home}#contact"'))
 html=header+f'''<main id="main">
<section class="wrap" id="about">
<div class="intro">
<div><h1>Robin Miah – {t("Cybersecurity & IT","IT-Sicherheit & IT")}</h1>
<p>{t("I’m a master’s student at BHT Berlin. I investigate Linux security alerts with Wazuh and use Python to automate daily reviews. I’m looking for a role in security operations, junior IT security or IT support in Germany.","Ich studiere im Master an der BHT Berlin. Mit Wazuh untersuche ich Sicherheitsmeldungen von Linux-Systemen und mit Python automatisiere ich die tägliche Auswertung. Ich suche eine Einstiegsstelle in Deutschland im Bereich Security Operations, IT-Sicherheit oder IT-Support.")}</p>
<h3>{t("Highlights","Schwerpunkte")}</h3>
<ul><li><a href="wazuh-soc-lab{suffix}">{t("Linux SOC lab · Wazuh and Python","Linux-SOC-Labor · Wazuh und Python")}</a></li>
<li><a href="research{suffix}">{t("IoT intrusion detection research · BHT Berlin","Angriffserkennung in IoT-Netzen · BHT Berlin")}</a></li>
<li><a href="logs{suffix}#skills">{t("Top 1% on TryHackMe · 273 rooms completed","Top 1 % auf TryHackMe · 273 Übungen abgeschlossen")}</a></li>
<li><a href="#awards">{t("Preparing for CompTIA Security+","Vorbereitung auf CompTIA Security+")}</a></li></ul>
<h3>{t("Professional profiles","Berufliche Profile")}</h3>
<div class="social"><a href="{li}">{arrow} LinkedIn</a><a href="{gh}">{arrow} GitHub</a><a href="https://tryhackme.com/p/R0Bin">{arrow} TryHackMe</a></div>
<p class="location"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M20 10q0 5-8 12Q4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="3"/></svg>Berlin, {t("Germany","Deutschland")} <span>{roles}</span></p>
<div class="actions"><a class="button" download href="{cv}">{down}{download}</a><a class="button" href="mailto:{email}"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m2 5 10 8 10-8"/></svg>{t("Email me","E-Mail")}</a></div></div>
<div class="ring"><img src="robin-miah.png" width="1122" height="1402" fetchpriority="high" alt="Robin Miah"></div></div>
<div class="switch" hidden><button aria-controls="story" aria-pressed="true">{story}</button><button aria-controls="current" aria-pressed="false">{t("Current focus","Aktueller Fokus")}</button></div>
<article id="story"><h2>{t("From Abdullahpur to Berlin","Von Abdullahpur nach Berlin")}</h2>
{paragraphs[0]}{paragraphs[1]}
<details><summary>{t("Read the rest of my story","Meine Geschichte weiterlesen")}</summary><img src="lantern.png" loading="lazy" width="1536" height="1024" alt="{t('A hurricane lamp on a schoolbook between Abdullahpur and Berlin','Eine Petroleumlampe auf einem Schulbuch zwischen Abdullahpur und Berlin')}">{''.join(paragraphs[2:])}</details></article>
<article id="current"><h2>{t("What I’m working on","Woran ich arbeite")}</h2>
<p>{t("In my SOC lab, I wrote a Python tool that connects Wazuh findings to the Linux events behind them.", "Für mein SOC-Labor habe ich ein Python-Tool entwickelt, das Wazuh-Meldungen den zugrunde liegenden Linux-Ereignissen zuordnet.")} <a href="wazuh-soc-lab{suffix}">{t("Explore the lab","Zum SOC-Labor")} →</a></p>
<p>{t("I’m preparing for the CompTIA Security+ exam. In my TryHackMe labs, I’ve used Splunk and Elastic to investigate alerts and Wireshark to inspect traffic.","Ich bereite mich auf CompTIA Security+ vor. In TryHackMe-Laboren habe ich mit Splunk und Elastic Alarme untersucht und mit Wireshark den Netzwerkverkehr analysiert.")} <a href="logs{suffix}#skills">{t("Explore the rooms","Übungen ansehen")} →</a></p>
<p>{t("I’m also exploring cloud security and AI governance. In my interactive exercise, you decide which permissions a support agent needs to summarise tickets.","Ich beschäftige mich auch mit Cloud-Sicherheit und KI-Governance. In meiner interaktiven Übung entscheidest du, welche Rechte ein KI-Agent zum Zusammenfassen von Supporttickets braucht.")} <a href="#governance">{t("Try the exercise","Zur Übung")} →</a></p></article>
</section>
<section class="wrap" id="projects"><div class="heading"><h2>{t("Selected work","Projekte")}</h2><a class="textlink" href="{gh}">GitHub {arrow}</a></div>{cards}</section>
<div class="lab"><div class="wrap jump"><a href="#research-data">{t("Model comparison","Modellvergleich")} ↓</a><a href="#lab">{t("Alert simulator","Alarmsimulator")} ↓</a><a href="#governance">{t("AI governance","KI-Governance")} ↓</a></div><section class="wrap profile" id="research-data"><div><small>{t("Research · Measured results","Forschung · Messwerte")}</small><h2>{t("Which errors <i>matter most?</i>","Welche Fehler <i>wiegen schwerer?</i>")}</h2><p>{t("Random Forest and XGBoost both scored 99.11% accuracy in my IoT study. One missed five fewer attacks. The other raised no false alarms. Choose a model to see the trade-off.","Random Forest und XGBoost erreichten in meiner IoT-Studie jeweils 99,11 % Genauigkeit. Ein Modell übersah fünf Angriffe weniger. Das andere löste keinen Fehlalarm aus. Vergleiche die Ergebnisse.")}</p><a class="textlink" href="research{suffix}">{t("Explore the SHAP plots","SHAP-Grafiken ansehen")} ↗</a></div>{model()}</section></div>
<div class="lab"><section class="wrap profile" id="lab"><div><small>{t("Interactive lab · Synthetic data","Interaktives Labor · Beispieldaten")}</small>
<h2>{t('When should AI <i>raise an alert?</i>','Wann sollte KI <i>Alarm schlagen?</i>')}</h2>
<p>{t('Move the threshold to decide which events reach an analyst. A lower threshold catches more threats but can also send harmless events for review.','Verschiebe den Schwellenwert. Je niedriger er ist, desto mehr Bedrohungen werden erkannt. Aber auch harmlose Ereignisse landen häufiger zur Prüfung beim Team.')}</p>
<p class="limit">{t('These 100 synthetic events illustrate the trade-off. They are separate from my university research.','Die 100 simulierten Ereignisse veranschaulichen den Zielkonflikt. Sie stammen nicht aus meiner Hochschulforschung.')}</p>
<a class="textlink" id="csv" download="robin-alerts.csv">{t('Download results','Ergebnisse speichern')} ↓ CSV</a></div>
<div class="panel"><label for="threshold">{t('Alert threshold','Schwellenwert')} <output id="score">65%</output></label><input id="threshold" type="range" min="0" max="100" value="65">
<div id="dots" aria-hidden="true"></div><div class="legend"><span>{t('Detected','Erkannt')}</span><span>{t('False alarm','Fehlalarm')}</span><span>{t('Missed','Übersehen')}</span><span>{t('Benign','Harmlos')}</span></div>
<div class="metrics" id="results" aria-live="polite"></div><p id="decision"></p><button id="reset">{t('Reset','Zurücksetzen')} ↺</button></div></section></div>
<section class="wrap profile" id="governance"><div><small>{t("Practice scenario · Fictional","Übung · Fiktives Szenario")}</small><h2>{t("What can an <i>AI agent</i> do?","Was darf ein <i>KI-Agent?</i>")}</h2>
<p>{t("A support team wants a cloud agent to summarise tickets. Set its permissions and review the risks. This exercise illustrates my learning interests in cloud security and AI governance.","Ein Cloud-Agent soll Support-Tickets zusammenfassen. Wähle Berechtigungen und prüfe die Risiken. Diese Übung veranschaulicht meine Lernfelder Cloud-Sicherheit und KI-Governance.")}</p></div>
<div class="panel"><small>{t("Illustrative policy review","Beispielhafte Prüfung")}</small>
<label><input type="checkbox" id="scope" checked>{t("Read only assigned tickets","Nur zugewiesene Tickets lesen")}</label>
<label><input type="checkbox" id="send">{t("Send responses without approval","Antworten ohne Freigabe senden")}</label>
<label><input type="checkbox" id="audit">{t("Log actions for review","Aktionen protokollieren")}</label><div id="risk" aria-live="polite"></div><a id="notes" download="agent-review.txt" class="textlink">{t("Export review","Prüfung exportieren")} ↓</a></div></section>
<section class="wrap profile" id="awards"><div><small>{t("Recognition & training","Auszeichnungen und Weiterbildung")}</small><h2>{t("Milestones","Meilensteine")}</h2></div><div>
<div class="row"><small>{t("Exam preparation in progress","Prüfungsvorbereitung läuft")}</small><h3>CompTIA Security+</h3><p>{t("I’m currently preparing for the exam.","Ich bereite mich derzeit auf die Prüfung vor.")}</p></div>
<div class="row thm"><small>TryHackMe / R0Bin · {t("December 2026 snapshot","Stand Dezember 2026")}</small>
<h3>{t("Top 1% ranking","Platzierung unter den besten 1 %")}</h3>
<p>{t("Across 273 completed rooms, I practised investigating alerts in Splunk and Elastic, analysing traffic with Wireshark and checking suspicious files and emails.","In 273 abgeschlossenen Übungen untersuchte ich unter anderem Warnmeldungen in Splunk und Elastic, analysierte Netzwerkverkehr mit Wireshark und prüfte verdächtige Dateien und E-Mails.")}</p>
<details><summary>{t("Skills and example rooms","Kenntnisse und Beispielübungen")}</summary>{room_list(de)}</details>
<details><summary>{t("Highlights from 46 badges","Auswahl aus 46 Badges")}</summary><p>Phish Hunter · Wireshark · Malware Explorer · Linux Guardian · Windows Guardian · Defensive Toolsmith · SOC Apprentice</p></details>
<div class="social"><a class="textlink" href="https://tryhackme.com/p/R0Bin">{t("View profile","Zum Profil")} ↗</a><a href="logs{suffix}">{t("Read the investigation","Zur Untersuchung")} →</a></div></div>
<div class="row"><small>Green University of Bangladesh</small><h3>Vice Chancellor’s Award</h3><p>{t("Awarded once during my bachelor’s degree.","Einmal im Bachelorstudium erhalten.")}</p><h3>Dean’s Awards</h3><p>{t("Twice recognised for academic performance. Final GPA 3.67/4.00.","Zweimal für Studienleistungen ausgezeichnet. Abschlussnote 3,67/4,00.")}</p></div>
<div class="row"><small>BHT Berlin · 2026</small><h3>{t("Master’s colloquium B · Grade 1.3","Masterkolloquium B · Note 1,3")}</h3><p>AI-Based Intrusion Detection for IoT Networks</p><a class="textlink" href="BHT-{lang}.pdf" download>{t("Download brief","Kurzbericht herunterladen")} ↓ PDF</a></div>
</div></section>
<div class="tint"><section id="experience" class="wrap"><h2>{t("Experience & education","Beruf und Studium")}</h2><div class="profile"><aside><h3>{t('Technical skills','Technische Kenntnisse')}</h3><p>Wazuh, OpenSearch, Linux, Python, Bash, SQL, Git, Docker, Nginx, Splunk, Elastic, Wireshark, SHAP</p>
<h3>{t('Currently learning','Aktuelle Lernfelder')}</h3><p>{t('Cloud security, governance, risk and compliance (GRC), AI governance and permissions for AI agents.','Cloud-Sicherheit, Governance, Risiko und Compliance (GRC), KI-Governance und Berechtigungen für KI-Agenten.')}</p>
<h3>{t('Languages','Sprachen')}</h3><p>{t('German B1 · English C1 · Native Bengali','Deutsch B1 · Englisch C1 · Bengalisch als Muttersprache')}</p><a class="button outline" download href="{cv}">{down} {download} (PDF)</a></aside><div>{rows}</div></div></section></div>
</main>'''+footer
 Path(home).write_text(html)
