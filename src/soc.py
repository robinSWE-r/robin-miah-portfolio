"""Render the three paired rule matches from the public synthetic example."""

def case_panel(de, repo):
    def t(en, german):
        return german if de else en

    events = [
        ('10:00', 'tee', t('File created', 'Datei erstellt'), t('Low', 'Niedrig')),
        ('10:01', 'tee', t('File modified', 'Datei geändert'), t('Medium', 'Mittel')),
        ('10:02', 'rm', t('File deleted', 'Datei gelöscht'), t('Medium', 'Mittel')),
    ]
    rows = []
    for i, (time, process, action, level) in enumerate(events, 1):
        rows.append(f"""<details{' open' if i == 1 else ''}>
<summary><time>{time}</time><b>{action}</b><code>{process}</code></summary>
<div class="match"><span>{t('Built-in rule', 'Standardregel')} · {action}</span><b>{level}</b></div>
<div class="match"><span>{t('Custom rule · Sensitive path changed', 'Eigene Regel · Sensibler Pfad geändert')}</span><b class="high">{t('High','Hoch')}</b></div>
<small>{t('Shared source','Gemeinsame Quelle')} <span>example-events / event-{i}</span></small>
</details>""")

    return f"""<section class="panel soc-trace" aria-labelledby="trace-title">
<small>{t('Python demo · Synthetic data · UTC','Python-Demo · Synthetische Daten · UTC')}</small>
<h3 id="trace-title">{t('Six findings, three file events','Sechs Meldungen, drei Dateiereignisse')}</h3>
<p>{t('Open an event to compare the two rules that matched it.', 'Öffne ein Ereignis, um die beiden Regeltreffer zu vergleichen.')}</p>
{''.join(rows)}
<a class="textlink" href="{repo}#run-the-demo">{t('Run the Python demo locally', 'Python-Demo lokal ausführen')} ↗</a>
</section>
<h3>{t('From alert to investigation','Vom Alarm zur Untersuchung')}</h3>
<p>{t('In one of five investigations, I linked a failed SSH login to a successful retry 11 seconds later. Both records shared the same account, source address, port and process ID. The operator confirmed a file transfer, so I closed the case without blocking access.', 'In einem von fünf Fällen konnte ich einen SSH-Fehlversuch einer erfolgreichen Anmeldung elf Sekunden später zuordnen. Konto, Quelladresse, Port und Prozess-ID stimmten überein. Der Nutzer bestätigte den Dateitransfer. Ich schloss den Fall ab, ohne den Zugang zu sperren.')}</p>
<p>{t('I built five dashboards to review findings, SSH logins, privileged activity, file changes and vulnerabilities. My daily email reports counts by severity. The detailed findings stay on my Mac.', 'Für Sicherheitsmeldungen, SSH-Anmeldungen, privilegierte Aktionen, Dateiänderungen und Schwachstellen habe ich fünf Dashboards erstellt. Die tägliche E-Mail fasst die Zahlen nach Schweregrad zusammen. Die Details bleiben auf meinem Mac.')}</p>
<div class="social">
<a class="textlink" href="{repo}/blob/main/cases.md">{t('Five case reports','Fünf Fallberichte')} ↗</a>
<a class="textlink" href="{repo}/tree/main/dashboards">{t('Explore the dashboards','Dashboards ansehen')} ↗</a>
<a class="textlink" href="{repo}/blob/main/validation.md">{t('Test results','Testergebnisse')} ↗</a>
</div>"""
