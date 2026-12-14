const menu=document.querySelector('#menu'), links=document.querySelector('#links');
function toggle(open){
 links.classList.toggle('open',open);
 menu.setAttribute('aria-expanded',String(open));
 menu.textContent=open?'×':'☰';
}
menu.onclick=()=>toggle(!links.classList.contains('open'));
document.addEventListener('click',e=>{if(!menu.contains(e.target))toggle(false)});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&links.classList.contains('open')){toggle(false);menu.focus()}});
for(const a of document.querySelectorAll('.lang a')){
 a.onclick=()=>{a.hash=location.hash};
}
const copy=document.querySelector('#copy'),out=document.querySelector('output');
if(navigator.clipboard){
 copy.hidden=false;
 copy.onclick=async()=>{
 const de=document.documentElement.lang==='de';
 try{await navigator.clipboard.writeText(document.querySelector('.mail a').href.slice(7));out.textContent=de?'Kopiert!':'Copied!'}
 catch{out.textContent=de?'Bitte Adresse markieren und kopieren.':'Select the address to copy it.'}
 setTimeout(()=>out.textContent='',3000)
 }
}
const $=s=>document.querySelector(s), de=document.documentElement.lang==='de',t=(en,ger)=>de?ger:en;
const slider=$('#threshold'), csv=$('#csv');
if(slider){
const events=Array.from({length:100},(_,i)=>{
 const threat=i%4===0;
 const score=threat?Math.round(34+64*Math.sqrt(((i/4)*17%25)/24)):Math.round(4+82*((i*43%100)/100)**3);
 return {id:i+1,score,threat}
});
function update(){
 const threshold=+slider.value, counts=[0,0,0,0];
 $('#score').textContent=threshold+'%';
 const lines=['event_id,score_percent,threshold_percent,ground_truth,decision'];
 $('#dots').replaceChildren(...events.map(({id,score,threat})=>{
  const alert=score>=threshold,k=alert?(threat?0:1):(threat?2:3);
  counts[k]++;
  const dot=document.createElement('b');dot.className='d'+k;
  lines.push([id,score,threshold,threat?'threat':'benign',alert?'review':'pass'].join(','));
  return dot;
 }));
 const [hit,fp,miss]=counts,total=hit+fp;
 $('#results').innerHTML=[[total,t('Alerts','Alarme')],[total?Math.round(hit/total*100)+'%':'—','Precision'],[hit*4+'%','Recall']].map(([n,k])=>'<div><strong>'+n+'</strong>'+k+'</div>').join('');
 $('#decision').textContent=t('Threats caught: '+hit+' of 25. False alarms: '+fp+'. Missed threats: '+miss+'.','Erkannte Bedrohungen: '+hit+' von 25. Fehlalarme: '+fp+'. Übersehen: '+miss+'.');
 csv.href='data:text/csv;charset=utf-8,'+encodeURIComponent(lines.join('\r\n'));
}
slider.oninput=update;$('#reset').onclick=()=>{slider.value=65;update()};update();
}
const model=$('#model');
if(model){
 const results=[[3262,5,3310,54],[3257,0,3315,59],[3239,4,3311,77]];
 function compare(){
  const [a,b,c,d]=results[model.selectedIndex];
  const pct=(x,y)=>(100*x/y).toLocaleString(de?'de':'en',{maximumFractionDigits:2})+'%';
  $('#matrix').innerHTML='<div class="metrics">'+[[pct(a+c,6631),t('Accuracy','Genauigkeit')],[pct(a,a+b),'Precision'],[pct(a,a+d),'Recall']].map(([v,k])=>'<div><strong>'+v+'</strong>'+k+'</div>').join('')+'</div><div class="cells">'+[[a,t('Detected attacks','Erkannt')],[d,t('Missed attacks','Übersehen')],[c,t('Correctly cleared','Korrekt freigegeben')],[b,t('False alarms','Fehlalarme')]].map(([v,k])=>'<div><b>'+v+'</b>'+k+'</div>').join('')+'</div>';
  $('#verdict').textContent=[t('Five fewer missed attacks than XGBoost, with five more false alarms.','Fünf übersehene Angriffe weniger als bei XGBoost, fünf Fehlalarme mehr.'),t('No false alarms on this test set. Still, 59 attacks went undetected.','Keine Fehlalarme in diesem Test. 59 Angriffe blieben unentdeckt.'),t('The linear baseline missed 23 more attacks than Random Forest.','Das lineare Modell übersah 23 Angriffe mehr als Random Forest.')][model.selectedIndex]
 }
 model.onchange=compare;compare()
}
if($('#advance')){
 let position=0;
 function step(){
  const rows=[t('First request','Erste Anfrage'),t('Second request','Zweite Anfrage'),t('Third request','Dritte Anfrage'),t('Containers recreated, volume retained','Container neu erstellt, Volume erhalten'),t('Redis stopped · Database unavailable','Redis gestoppt · Datenbank nicht verfügbar'),t('Redis restored · HTTP 200','Redis neu gestartet · HTTP 200')];
  $('progress').value=position+1;
  $('#countLabel').textContent=t('Visit count','Besuche')+' · '+[1,2,3,4,'—',5][position];
  $('#counter').textContent=rows[position];
  $('#advance').textContent=position===5?t('Replay ↺','Wiederholen ↺'):t('Next test →','Nächster Test →');
 }
 $('#advance').onclick=()=>{position=(position+1)%6;step()};step()
}
if($('.print'))$('.print').onclick=()=>window.print();
if($('#scope')){
 function review(){
  const advice=[];
  if(!$('#scope').checked)advice.push(t('Restrict access to assigned tickets to limit exposure of unrelated customer data.','Zugriff auf zugewiesene Tickets beschränken, um fremde Kundendaten zu schützen.'));
  if($('#send').checked)advice.push(t('Remove sending rights. The task only requires a draft summary.','Senderecht entfernen. Eine Zusammenfassung als Entwurf genügt.'));
  if(!$('#audit').checked)advice.push(t('Record the agent identity, ticket ID and action for review. Avoid storing ticket text in logs.','Agentenkennung, Ticket-ID und Aktion protokollieren. Ticketinhalte aus Protokollen heraushalten.'));
  $('#risk').innerHTML='<h4>'+(advice.length?t('Revise before the pilot','Vor dem Pilotversuch anpassen'):t('Ready for a supervised test','Bereit für einen begleiteten Test'))+'</h4>'+advice.map(x=>'<p>'+x+'</p>').join('')+'<p class="limit">'+t('Three illustrative checks. No cloud account is connected.','Drei Beispielprüfungen. Kein Cloud-Konto verbunden.')+'</p>';
  $('#notes').href='data:text/plain;charset=utf-8,'+encodeURIComponent([...document.querySelectorAll('#governance label')].map(l=>l.innerText+' — '+(l.querySelector('input').checked?t('yes','ja'):t('no','nein'))).join('\n')+'\n'+$('#risk').innerText)
 }
 $('#governance').onchange=review;review()
}
if($('#motion')){
 const pref=matchMedia('(prefers-reduced-motion: reduce)');
 const scene=$('.scene'),motion=$('#motion');
 for(let i=0;i<32;i++){
  const node=document.createElement('b');
  node.style.cssText='left:'+(49+(i*29%42))+'%;top:'+(34+(i*13%27))+'%;animation-delay:-'+i*.73+'s;animation-duration:'+(3+i%6)+'s';
  $('#embers').append(node)
 }
 function pause(off){
 scene.classList.toggle('still',off);motion.textContent=off?'▶':'Ⅱ';
 motion.setAttribute('aria-label',off?t('Play motion','Animation starten'):t('Pause motion','Animation pausieren'))
 }
 pause(pref.matches);pref.onchange=()=>pause(pref.matches);motion.onclick=()=>pause(!scene.classList.contains('still'))
}
