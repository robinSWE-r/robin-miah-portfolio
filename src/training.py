"""Selected public rooms from R0Bin's Completed tab, 28 December 2026."""
from html import escape

groups = [
    ('Network fundamentals and authorised testing','Netzwerkgrundlagen und autorisierte Tests',
     'I reviewed how devices communicate, used Nmap to identify services in a lab and practised documenting findings within an agreed testing scope.',
     'Ich vertiefte meine Kenntnisse zur Kommunikation zwischen Geräten, identifizierte im Labor Dienste mit Nmap und dokumentierte Befunde im vereinbarten Prüfrahmen.',
     [('What is Networking?','whatisnetworking7qn'),('Casing the Joint','nmap-aoc2026-qd4d569xun'),('Battle Plan','offensivefundamentals-aoc2026-b9j7b9y7dh')]),
    ('Detecting misuse of system tools','Missbrauch von Systemwerkzeugen erkennen',
     'In Homemade, I investigated how an attacker used legitimate system tools to blend in with routine activity. This technique is known as living off the land.',
     'In Homemade untersuchte ich, wie ein Angreifer legitime Systemwerkzeuge einsetzte, um in der alltäglichen Systemaktivität unauffällig zu bleiben. Diese Technik heißt Living off the Land.',
     [('Homemade','livingofftheland-aoc2026-c6bd7rx4o6')]),
    ('Incident investigation and evidence recovery','Vorfallanalyse und Datenrettung',
     'I traced repeated SSH login attempts in Linux authentication logs, examined network traffic in Wireshark and recovered evidence from a damaged file.',
     'Ich verfolgte wiederholte SSH-Anmeldeversuche in Linux-Authentifizierungsprotokollen, untersuchte Netzwerkverkehr mit Wireshark und stellte Beweismaterial aus einer beschädigten Datei wieder her.',
     [('Footprints in the Snow','loganalysis-aoc2026-84rlodr7fx'),('Who Turned Out the Lights?','networktrafficanalysis-aoc2026-f9nsphgbrg'),('Unwrap the Evidence','digitalforensics-aoc2026-0hl4xr6ed8')]),
    ('Web security and credential protection','Websicherheit und Schutz von Zugangsdaten',
     'In a guided web lab, I examined how several weaknesses can combine. I also studied how infostealers target saved browser passwords and how to reduce exposure.',
     'In einer angeleiteten Webübung untersuchte ich, wie mehrere Schwachstellen zusammenwirken. Außerdem lernte ich, wie Infostealer gespeicherte Browserpasswörter auslesen und wie sich das Risiko verringern lässt.',
     [('Guided Pentest: Web','guidedpentestweb'),('The Pickpocket','malwareawareness-aoc2026-593d0b1e31')]),
    ('Advent of Cyber 2026 side quests','Zusatzaufgaben im Advent of Cyber 2026',
     'I practised solving a game puzzle and looking for clues in a video message.',
     'Ich löste ein Spielrätsel und untersuchte eine Videobotschaft auf versteckte Hinweise.',
     [('SQ1: The Unwinnable Game','sq1-the-unwinnable-game-se4d'),('SQ2: Box Office','sq2-box-office-4npjbgdt')]),
    ('Alert triage and SIEM', 'Alarmprüfung und SIEM',
     'I searched logs with SPL and compared the evidence behind alerts in Splunk and Elastic.',
     'Ich durchsuchte Protokolle mit SPL und verglich die Belege für Warnmeldungen in Splunk und Elastic.',
     [('Alert Triage With Splunk','alerttriagewithsplunk'),('Alert Triage With Elastic','alerttriagewithelastic'),('Splunk: Exploring SPL','splunkexploringspl'),('Log Analysis with SIEM','loganalysiswithsiem')]),
    ('Network forensics','Netzwerkforensik',
     'I examined packet captures in Wireshark and NetworkMiner and looked for unusual traffic and signs of data leaving the network.',
     'Ich untersuchte Paketmitschnitte mit Wireshark und NetworkMiner auf ungewöhnlichen Datenverkehr und Hinweise auf Datenabfluss.',
     [('Wireshark: Traffic Analysis','wiresharktrafficanalysis'),('NetworkMiner','networkminer'),('Snort','snort'),('Data Exfiltration Detection','dataexfildetection')]),
    ('Windows and Linux investigations','Windows- und Linux-Analyse',
     'I reviewed Windows and Linux logs for suspicious activity and investigated a simulated incident on a workstation.',
     'Ich wertete Windows- und Linux-Protokolle auf verdächtige Aktivitäten aus und untersuchte einen simulierten Vorfall auf einem Arbeitsplatzrechner.',
     [('Windows Logging for SOC','windowsloggingforsoc'),('Linux Logging for SOC','linuxloggingforsoc'),('Tempest','tempestincident')]),
    ('Phishing and threat intelligence','Phishing und Threat Intelligence',
     'I analysed a suspicious email and used threat intelligence to put domains, IP addresses and file hashes in context.',
     'Ich untersuchte eine verdächtige E-Mail und nutzte Threat Intelligence, um Domains, IP-Adressen und Datei-Hashes einzuordnen.',
     [('Phishing Analysis Fundamentals','phishingemails1tryoe'),('The Greenholt Phish','phishingemails5fgjlzxc'),('IP and Domain Threat Intel','ipanddomainthreatintel'),('File and Hash Threat Intel','fileandhashthreatintel')]),
    ('Malware analysis','Schadsoftwareanalyse',
     'I practised classifying malware and tracing clues from suspicious files. In Shadow Trace, I identified a domain linked to a Windows executable.',
     'Ich übte die Klassifikation von Schadsoftware und verfolgte Spuren in verdächtigen Dateien. In Shadow Trace fand ich eine mit einer Windows-Datei verknüpfte Domain.',
     [('Shadow Trace','shadowtrace'),('Intro to Malware Analysis','intromalwareanalysis'),('Malware Classification','malwareclassification')]),
    ('AI security and governance','KI-Sicherheit und Governance',
     'I studied risks introduced by AI systems, the role of AI in digital forensics and how security policies guide organisations.',
     'Ich beschäftigte mich mit Risiken von KI-Systemen, KI in der digitalen Forensik und der Rolle von Sicherheitsrichtlinien in Organisationen.',
     [('AI Security Threats','aisecuritythreats'),('AI Forensics','aiforensics'),('Governance & Regulation','cybergovernanceregulation')])
]

def room_list(de):
    sections=[]
    for i,group in enumerate(groups):
        links=''.join(f'<li><a href="https://tryhackme.com/room/{slug}">{escape(name)} ↗</a></li>' for name,slug in group[-1])
        sections.append(f'<details {"open" if i==0 else ""}><summary>{group[de]}</summary><p>{group[2+de]}</p><ul>{links}</ul></details>')
    return '<div class="rooms">'+''.join(sections)+'</div>'
