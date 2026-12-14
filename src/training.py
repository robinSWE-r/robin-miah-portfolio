"""Selected public rooms from R0Bin's Completed tab, 14 December 2026."""
from html import escape

groups = [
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
