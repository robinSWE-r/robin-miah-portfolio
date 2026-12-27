"""Recreate the bilingual PDF downloads from the one-page CV layouts."""
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
from docx import Document
from docx.shared import Mm, Pt, RGBColor
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT

root=Path(__file__).resolve().parent.parent
black='000000'
body='172336'
muted='44556C'
accent='89480C'
FONT='Arial'
gh='https://github.com/robinSWE-r'
lab=gh+'/wazuh-soc-lab'
web='https://robinswe-r.github.io/robin-miah-portfolio/'
email='mdrobin.rrrr@gmail.com'
def node(tag, **attrs):
    o=OxmlElement('w:'+tag)
    for k,v in attrs.items():o.set(qn('w:'+k),str(v))
    return o

def build(de, out):
    def t(a,b):return b if de else a
    lang=t('en-GB','de-DE')
    doc=Document()
    sec=doc.sections[0]
    sec.page_width=Mm(210)
    sec.page_height=Mm(297)
    sec.left_margin=sec.right_margin=Pt(42)
    sec.top_margin=Pt(35)
    sec.bottom_margin=Pt(32)
    sec.header_distance=sec.footer_distance=Pt(12)
    props=doc.core_properties
    props.title='Robin Miah | '+t('Cybersecurity CV','Lebenslauf IT-Sicherheit')
    props.author=props.last_modified_by='Robin Miah'
    props.subject=t('Security operations and incident analysis','Security Operations und Vorfallanalyse')
    props.keywords='SOC, Wazuh, Linux, Python'
    props.comments=''
    settings=doc.settings.element
    settings.append(node('autoHyphenation',val='0'))
    # Set the proofing language for the entire version.
    defaults=doc.styles.element.find('.//'+qn('w:lang'))
    if defaults is not None:defaults.set(qn('w:val'),lang)
    def style(name,fs,line,bold=False,color=body,before=0,after=0,keep=False):
        if name in doc.styles:s=doc.styles[name]
        else:s=doc.styles.add_style(name,WD_STYLE_TYPE.PARAGRAPH)
        if name!='Normal': s.base_style=doc.styles['Normal']
        for field in ('w:pPr','w:rPr'):
            prop=s.element.find(qn(field))
            if prop is not None:s.element.remove(prop)
        s.font.name=FONT
        s.font.size=Pt(fs)
        s.font.bold=bold
        s.font.color.rgb=RGBColor.from_string(color)
        s.element.get_or_add_rPr().append(node('lang',val=lang))
        par=s.paragraph_format
        par.space_before=Pt(before)
        par.space_after=Pt(after)
        par.line_spacing=Pt(line)
        par.widow_control=False
        par.keep_with_next=keep
        par.keep_together=True
        return s
    def tab(s):
        s.paragraph_format.tab_stops.add_tab_stop(Pt(510),WD_TAB_ALIGNMENT.RIGHT)
    style('Normal',10.5,14)
    style('Title',29,35,True,black,keep=True)
    style('Focus',13,18,True,black,0,1,True)
    style('Contact',10,15,False,body,2,7)
    style('Profile',11,15)
    hs=style('Heading 1',11,15,True,black,13,6,True)
    hs.element.get_or_add_pPr().append(node('outlineLvl',val=0))
    hs.element.get_or_add_rPr().append(node('spacing',val=20))
    tab(style('Entry',11,15,True,black,7,2,True))
    tab(style('Compact',10.5,15,True,black,3,0))
    style('Links',10,14,False,accent,0,2.5)
    style('Evidence',10.5,14,False,body,0,2.5)
    style('Skill',10.5,14.5,False,body,2,0)
    # A true Word bullet list, with an explicit hanging indent.
    numbering=doc.part.numbering_part.element
    aid=max(int(a.get(qn('w:abstractNumId'))) for a in numbering.findall(qn('w:abstractNum')))+1
    an=node('abstractNum',abstractNumId=aid)
    an.append(node('multiLevelType',val='singleLevel'))
    lvl=node('lvl',ilvl='0')
    for n,v in [('start','1'),('numFmt','bullet'),('lvlText','•'),('lvlJc','left')]:
        lvl.append(node(n,val=v))
    pp=node('pPr')
    tabs=node('tabs')
    tabs.append(node('tab',val='num',pos=270))
    pp.append(tabs)
    pp.append(node('ind',left=270,hanging=245))
    lvl.append(pp)
    rp=node('rPr')
    rp.append(node('rFonts',ascii=FONT,hAnsi=FONT))
    rp.append(node('color',val=accent))
    rp.append(node('sz',val=19))
    lvl.append(rp)
    an.append(lvl)
    numbering.insert(0,an)
    num=numbering.add_num(aid).numId
    def para(s='Normal'):
        return doc.add_paragraph(style=s)
    def r(p,txt,color=None,size=None,b=None):
        x=p.add_run(txt)
        if color:x.font.color.rgb=RGBColor.from_string(color)
        if size:x.font.size=Pt(size)
        if b is not None:x.bold=b
        return x
    def link(p,txt,url):
        rl=doc.part.relate_to(url,RT.HYPERLINK,is_external=True)
        a=node('hyperlink')
        a.set(qn('r:id'),rl)
        a.set(qn('w:tooltip'),url)
        run=r(p,txt,accent,10,False)
        run.underline=True
        a.append(run._r)
        p._p.append(a)
    def sep(p):
        r(p,'   |   ','8190A1',9,False)
    def bodyline(txt):
        r(para(),txt)
    def heading(txt):
        p=para('Heading 1')
        r(p,txt.upper())
        bdr=node('pBdr')
        bdr.append(node('bottom',val='single',sz='5',space='1',color='B6C5D5'))
        p._p.get_or_add_pPr().append(bdr)
    def entry(title,org,date,first=False,compact=False):
        p=para('Compact' if compact else 'Entry')
        if first:p.paragraph_format.space_before=Pt(0)
        r(p,title)
        if org:
            sep(p)
            r(p,org,body,10.5,False)
        if date:r(p,'\t'+date,muted,10,False)
        return p
    def bullet(txt):
        p=para('Evidence')
        li=p._p.get_or_add_pPr().get_or_add_numPr()
        li.get_or_add_ilvl().val=0
        li.get_or_add_numId().val=num
        r(p,txt)
    def skill(title,txt):
        p=para('Skill')
        r(p,title,black,b=True)
        sep(p)
        r(p,txt)
    r(para('Title'),'Robin Miah')
    r(para('Focus'),t('Security Operations and Detection Engineering','Security Operations und Detection Engineering'))
    p=para('Contact')
    r(p,t('Berlin, Germany','Berlin'))
    for label,url in [(email,'mailto:'+email),('github.com/robinSWE-r',gh),('LinkedIn','https://www.linkedin.com/in/robin-miah-406278177/'),('Portfolio',web+t('','de.html'))]:
        sep(p)
        link(p,label,url)
    r(para('Profile'),t(
        'I’m a master’s student at BHT Berlin seeking a junior SOC analyst role in Germany. In my Linux lab, I investigate security alerts with Wazuh and automate daily reports with Python.',
        'Ich studiere im Master an der BHT Berlin und suche eine Stelle als Junior SOC Analyst. In meinem Linux-Labor untersuche ich Wazuh-Alarme und automatisiere die tägliche Auswertung mit Python.'))
    heading(t('Cybersecurity projects and research','IT-Sicherheitsprojekte und Forschung'))
    entry(t('Linux SOC lab','SOC-Labor für Linux'),t('Independent project','Eigenes Projekt'),t('Dec 2026','Dez. 2026'),True)
    p=para('Links')
    link(p,'github.com/robinSWE-r/wazuh-soc-lab',lab)
    sep(p)
    link(p,t('Python demo','Python-Demo'),lab+'#run-the-demo')
    sep(p)
    link(p,t('Investigation notes','Fallberichte'),lab+'/blob/main/cases.md')
    sep(p)
    link(p,'Dashboards',lab+'/tree/main/dashboards')
    bullet(t(
        'Set up Wazuh and OpenSearch on Ubuntu to monitor a CentOS Stream 10 server. Built five dashboards and wrote five detection rules for sudo activity, account changes and file integrity monitoring (FIM).',
        'Mit Wazuh und OpenSearch auf Ubuntu einen Server mit CentOS Stream 10 überwacht. Fünf Dashboards und fünf eigene Regeln für sudo-Aufrufe, Kontoänderungen und Dateiüberwachung (FIM) erstellt.'))
    bullet(t(
        'Built an SSH monitor and tested it with synthetic logs. It sent one email for five failed logins from one IP in two minutes and none for the same total split across two IPs.',
        'SSH-Alarm eingerichtet und mit synthetischen Daten getestet. Fünf Fehlversuche von einer IP-Adresse in zwei Minuten lösten eine E-Mail aus. Bei Verteilung auf zwei IP-Adressen blieb der Alarm aus.'))
    bullet(t(
        'Documented five investigations. Used the process ID and source port to link a failed SSH login to a successful retry 11 seconds later. Confirmed both attempts were part of an authorised file transfer.',
        'Fünf Fälle dokumentiert. Über Prozess-ID und Quellport einen SSH-Fehlversuch und die erfolgreiche Anmeldung 11 Sekunden später demselben autorisierten Dateitransfer zugeordnet.'))
    bullet(t(
        'Wrote a Python tool that groups findings by source index and document ID. In a sudoers test, it traced six findings to three file events and kept both rule matches for each event.',
        'Ein Python-Tool entwickelt, das Meldungen nach Quellindex und Dokument-ID gruppiert. Im sudoers-Test ließen sich so sechs Meldungen auf drei Dateiänderungen zurückführen, ohne Regeltreffer zu verlieren.'))
    p=entry(t('Linux and container security','Linux- und Containersicherheit'),None,None)
    sep(p)
    link(p,t('Web server','Webserver'),gh+'/secure-linux-web-server')
    sep(p)
    link(p,t('Docker project','Docker-Projekt'),gh+'/docker-visit-counter')
    r(p,'\t'+t('Nov 2026','Nov. 2026'),muted,10,False)
    bodyline(t(
        'Configured Nginx with HTTPS and SELinux in enforcing mode. Automated health checks with systemd and tested recovery from a backup. Ran Flask without root privileges and isolated Redis on a Docker network.',
        'Nginx mit HTTPS und SELinux abgesichert, den Dienst mit systemd überwacht und ein Backup eingespielt. Flask ohne Root-Rechte betrieben und Redis auf das interne Docker-Netz beschränkt.'))
    p=entry(t('IoT intrusion detection','Angriffserkennung in IoT-Netzen'),'BHT Berlin',None)
    sep(p)
    link(p,t('Research results','Ergebnisse'),web+t('research.html','research-de.html'))
    r(p,'\t'+t('Summer 2026','Sommer 2026'),muted,10,False)
    bodyline(t(
        'Evaluated three models on 6,631 held-out CICIoT2023 records. Random Forest and XGBoost both reached 99.11% accuracy. Random Forest detected five more attacks and raised five more false alarms. Used SHAP to explain which features influenced predictions.',
        'Drei Modelle anhand von 6.631 Testfällen aus CICIoT2023 verglichen. Random Forest und XGBoost erreichten jeweils 99,11 % Genauigkeit. Random Forest erkannte fünf Angriffe mehr und löste fünf zusätzliche Fehlalarme aus. Den Einfluss einzelner Merkmale mit SHAP untersucht.'))
    heading(t('Education','Studium'))
    entry('Information and Communication Engineering',t('M.Eng. in progress','M.Eng. (laufend)'),t('May 2025 – present','Seit Mai 2025'),True)
    bodyline(t('Berliner Hochschule für Technik, Berlin  |  Expected graduation in June 2027','Berliner Hochschule für Technik, Berlin  |  Voraussichtlicher Abschluss im Juni 2027'))
    entry('Computer Science and Engineering','B.Sc.','2019 – 2023')
    bodyline(t('Green University of Bangladesh  |  GPA 3.67/4.00  |  Vice Chancellor’s Award and two Dean’s Awards','Green University of Bangladesh  |  GPA 3,67/4,00  |  Vice Chancellor’s Award und zweimal Dean’s Award'))
    heading(t('Skills and training','Kenntnisse und Weiterbildung'))
    skill(t('SIEM and log analysis','SIEM und Loganalyse'),'Wazuh, OpenSearch, Linux Audit (auditd), Splunk, Elastic')
    skill(t('Systems and scripting','Systeme und Skripte'),'Linux, Python, Bash, SQL, Git, Docker Compose, Nginx, SELinux')
    p=para('Skill')
    link(p,'TryHackMe','https://tryhackme.com/p/R0Bin')
    sep(p)
    r(p,t('Top 1% with 270 rooms completed as of Dec 2026. Triaged alerts in Splunk and Elastic, analysed traffic in Wireshark and linked a suspicious Windows executable to a domain.','Top 1 % mit 270 abgeschlossenen Übungen (Dez. 2026). Alarme in Splunk und Elastic geprüft, Datenverkehr mit Wireshark analysiert und eine Domain zu einer verdächtigen Windows-Datei ermittelt.'))
    skill('CompTIA Security+',t('Preparing for the exam','Prüfungsvorbereitung'))
    skill(t('Languages','Sprachen'),t('German B1, English C1, Bengali (native)','Deutsch B1, Englisch C1, Bengalisch (Muttersprache)'))
    heading(t('Work experience','Berufserfahrung'))
    entry(t('Kitchen porter','Küchenhilfe'),'Michelberger, Berlin',t('Feb 2026 – present','Seit Feb. 2026'),True,True)
    doc.save(out/('Robin-Miah-'+t('CV','Lebenslauf')+'.docx'))

def main():
    office = shutil.which('soffice') or shutil.which('libreoffice') or '/Applications/LibreOffice.app/Contents/MacOS/soffice'
    if not Path(office).is_file():
        raise SystemExit('Install LibreOffice to regenerate the PDF downloads.')
    with TemporaryDirectory() as tmp:
        folder = Path(tmp).resolve()
        for de in (False, True):
            build(de, folder)
        docs = sorted(folder.glob('*.docx'))
        subprocess.run([office, '-env:UserInstallation=' + (folder / 'profile').as_uri(),
                        '--headless', '--convert-to', 'pdf', '--outdir', str(folder),
                        *map(str, docs)], check=True)
        pdfs = [doc.with_suffix('.pdf') for doc in docs]
        if len(pdfs) != 2 or not all(p.is_file() and p.stat().st_size for p in pdfs):
            raise SystemExit('Conversion failed. Existing downloads were left unchanged.')
        for pdf in pdfs:
            shutil.copyfile(pdf, root / pdf.name)

if __name__ == '__main__':
    main()
