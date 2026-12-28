(function(){
var b=document.querySelector('.burger'),n=document.getElementById('nav');
if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)})}
document.querySelectorAll('.tab').forEach(function(t){t.addEventListener('click',function(){
 document.querySelectorAll('.tab').forEach(function(x){x.classList.remove('on')});t.classList.add('on');
 document.querySelectorAll('.panel').forEach(function(p){p.hidden=true});
 document.getElementById('p'+t.dataset.tab).hidden=false;})});
document.querySelectorAll('[data-more]').forEach(function(btn){btn.addEventListener('click',function(){
 var g=document.getElementById(btn.dataset.more),h=g.querySelectorAll('.extra'),i;
 for(i=0;i<24&&i<h.length;i++){h[i].classList.remove('extra')}
 if(g.querySelectorAll('.extra').length===0){btn.parentNode.removeChild(btn)}})});
})();
/* ---- share ---- */
(function(){
var P={wa:'<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>',fb:'<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z"/></svg>',ms:'<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M.001 11.639C.001 4.949 5.241 0 12.001 0S24 4.95 24 11.639c0 6.689-5.24 11.638-12 11.638-1.21 0-2.38-.16-3.47-.46a.96.96 0 00-.64.05l-2.39 1.05a.96.96 0 01-1.35-.85l-.07-2.14a.97.97 0 00-.32-.68A11.39 11.389 0 01.002 11.64zm8.32-2.19l-3.52 5.6c-.35.53.32 1.139.82.75l3.79-2.87c.26-.2.6-.2.87 0l2.8 2.1c.84.63 2.04.4 2.6-.48l3.52-5.6c.35-.53-.32-1.13-.82-.75l-3.79 2.87c-.25.2-.6.2-.86 0l-2.8-2.1a1.8 1.8 0 00-2.61.48z"/></svg>',tg:'<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z"/></svg>',x:'<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z"/></svg>',in:'<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>',pin:'<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M12.017 0C5.396 0 .029 5.367.029 11.987c0 5.079 3.158 9.417 7.618 11.162-.105-.949-.199-2.403.041-3.439.219-.937 1.406-5.957 1.406-5.957s-.359-.72-.359-1.781c0-1.663.967-2.911 2.168-2.911 1.024 0 1.518.769 1.518 1.688 0 1.029-.653 2.567-.992 3.992-.285 1.193.6 2.165 1.775 2.165 2.128 0 3.768-2.245 3.768-5.487 0-2.861-2.063-4.869-5.008-4.869-3.41 0-5.409 2.562-5.409 5.199 0 1.033.394 2.143.889 2.741.099.12.112.225.085.345-.09.375-.293 1.199-.334 1.363-.053.225-.172.271-.401.165-1.495-.69-2.433-2.878-2.433-4.646 0-3.776 2.748-7.252 7.92-7.252 4.158 0 7.392 2.967 7.392 6.923 0 4.135-2.607 7.462-6.233 7.462-1.214 0-2.354-.629-2.758-1.379l-.749 2.848c-.269 1.045-1.004 2.352-1.498 3.146 1.123.345 2.306.535 3.55.535 6.607 0 11.985-5.365 11.985-11.987C23.97 5.39 18.592.026 11.985.026L12.017 0z"/></svg>',rd:'<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M12 0C5.373 0 0 5.373 0 12c0 3.314 1.343 6.314 3.515 8.485l-2.286 2.286C.775 23.225 1.097 24 1.738 24H12c6.627 0 12-5.373 12-12S18.627 0 12 0Zm4.388 3.199c1.104 0 1.999.895 1.999 1.999 0 1.105-.895 2-1.999 2-.946 0-1.739-.657-1.947-1.539v.002c-1.147.162-2.032 1.15-2.032 2.341v.007c1.776.067 3.4.567 4.686 1.363.473-.363 1.064-.58 1.707-.58 1.547 0 2.802 1.254 2.802 2.802 0 1.117-.655 2.081-1.601 2.531-.088 3.256-3.637 5.876-7.997 5.876-4.361 0-7.905-2.617-7.998-5.87-.954-.447-1.614-1.415-1.614-2.538 0-1.548 1.255-2.802 2.803-2.802.645 0 1.239.218 1.712.585 1.275-.79 2.881-1.291 4.64-1.365v-.01c0-1.663 1.263-3.034 2.88-3.207.188-.911.993-1.595 1.959-1.595Zm-8.085 8.376c-.784 0-1.459.78-1.506 1.797-.047 1.016.64 1.429 1.426 1.429.786 0 1.371-.369 1.418-1.385.047-1.017-.553-1.841-1.338-1.841Zm7.406 0c-.786 0-1.385.824-1.338 1.841.047 1.017.634 1.385 1.418 1.385.785 0 1.473-.413 1.426-1.429-.046-1.017-.721-1.797-1.506-1.797Zm-3.703 4.013c-.974 0-1.907.048-2.77.135-.147.015-.241.168-.183.305.483 1.154 1.622 1.964 2.953 1.964 1.33 0 2.47-.81 2.953-1.964.057-.137-.037-.29-.184-.305-.863-.087-1.795-.135-2.769-.135Z"/></svg>'};
var MAIL='<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm1.6 2L12 12.4 19.4 7zM20 8.9l-7.4 5a1 1 0 0 1-1.2 0L4 8.9V17h16z"/></svg>';
var SMS='<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M4 3h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H9l-5 4V5a2 2 0 0 1 2-2zm3.2 4.6a1 1 0 1 0 0 2h9.6a1 1 0 1 0 0-2zm0 3.8a1 1 0 1 0 0 2h6a1 1 0 1 0 0-2z"/></svg>';
var COPY='<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M9 2h9a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2h-1v-2h1V4H9v1H7V4a2 2 0 0 1 2-2zM4 6h9a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2zm0 2v12h9V8z"/></svg>';
var ITEMS=[
 {k:'wa',n:'واتساب',c:'#25d366',s:P.wa},
 {k:'fb',n:'فيسبوك',c:'#1877f2',s:P.fb},
 {k:'ms',n:'ماسنجر',c:'#0084ff',s:P.ms},
 {k:'tg',n:'تليجرام',c:'#229ed9',s:P.tg},
 {k:'x',n:'X',c:'#0f1419',s:P.x},
 {k:'in',n:'لينكد إن',c:'#0a66c2',s:P.in},
 {k:'em',n:'إيميل',c:'#0d2257',s:MAIL},
 {k:'sms',n:'رسالة',c:'#16a34a',s:SMS},
 {k:'pin',n:'بينترست',c:'#bd081c',s:P.pin},
 {k:'rd',n:'ريديت',c:'#ff4500',s:P.rd},
 {k:'cp',n:'نسخ الرابط',c:'#f5b014',s:COPY,copy:1}
];
var sheetEl=null,lastFocus=null;
var SITE_NAME='موقع قناة النجاح';
var SITE_TAG='كل مهارة تقرّبك من هدفك.. وكل فكرة تفتح لك طريقًا.. اصنع فرصتك بنفسك.';
function site(s,b){return (b?'*'+SITE_NAME+'*':SITE_NAME)+'\n'+SITE_TAG+'\n'+s}
function siteonly(s,b){return site(s,b)}
function block(u,t,s,b){return s?(t+'\n'+u+'\n'+site(s,b)):(t+' '+u)}
function note(t,s,b){return s?(t+'\n'+site(s,b)):t}
function link(k,u,t,img,s,so){
 var eu=encodeURIComponent(u),et=encodeURIComponent(t),nb=encodeURIComponent(so?site(s,true):note(t,s,true)),np=encodeURIComponent(so?site(s,false):note(t,s,false));
 switch(k){
  case 'wa': return 'https://wa.me/?text='+encodeURIComponent(so?site(s,true):block(u,t,s,true));
  case 'fb': return 'https://www.facebook.com/sharer/sharer.php?u='+eu;
  case 'ms': return 'fb-messenger://share/?link='+eu;
  case 'tg': return 'https://t.me/share/url?url='+eu+'&text='+np;
  case 'x': return 'https://twitter.com/intent/tweet?url='+eu+'&text='+np;
  case 'in': return 'https://www.linkedin.com/sharing/share-offsite/?url='+eu;
  case 'em': return 'mailto:?subject='+et+'&body='+encodeURIComponent(so?site(s,false):(s?(u+'\n'+site(s,false)):(t+'\n'+u)));
  case 'sms': return 'sms:?&body='+encodeURIComponent(so?site(s,false):block(u,t,s,false));
  case 'pin': return 'https://pinterest.com/pin/create/button/?url='+eu+'&description='+np+(img?'&media='+encodeURIComponent(img):'');
  case 'rd': return 'https://www.reddit.com/submit?url='+eu+'&title='+et;
 }
 return u;
}
function close(){
 if(!sheetEl||sheetEl.hidden||sheetEl.className.indexOf('closing')>-1) return;
 sheetEl.className='shade closing';
 setTimeout(function(){
  sheetEl.hidden=true;
  sheetEl.className='shade';
  document.body.classList.remove('shopen');
  if(lastFocus&&lastFocus.focus){try{lastFocus.focus()}catch(e){}}
 },170);
}
function legacyCopy(u,cb){
 var ta=document.createElement('textarea');
 ta.value=u; ta.setAttribute('readonly','');
 ta.style.position='fixed'; ta.style.top='-1000px';
 document.body.appendChild(ta);
 ta.select(); ta.setSelectionRange(0,u.length);
 var ok=false;
 try{ok=document.execCommand('copy')}catch(e){}
 document.body.removeChild(ta);
 if(ok) cb();
}
function doCopy(u,el){
 var lab=el.querySelector('span');
 function ok(){el.className='sho ok';if(lab)lab.textContent='تم النسخ';}
 if(navigator.clipboard&&navigator.clipboard.writeText){
  navigator.clipboard.writeText(u).then(ok,function(){legacyCopy(u,ok)});
 } else legacyCopy(u,ok);
}
function build(){
 var d=document.createElement('div');
 d.className='shade'; d.id='shareSheet'; d.hidden=true; d.dir='rtl';
 d.innerHTML='<div class="shpanel" role="dialog" aria-modal="true" aria-labelledby="shTitle"><div class="shhead"><strong id="shTitle">مشاركة</strong><button type="button" class="shx" aria-label="إغلاق">&times;</button></div><p class="shurl"></p><div class="shgrid"></div></div>';
 d.addEventListener('click',function(ev){if(ev.target===d)close()});
 d.querySelector('.shx').addEventListener('click',close);
 document.body.appendChild(d);
 return d;
}
function fill(u,t,img,s,so){
 var g=sheetEl.querySelector('.shgrid'),i,it,el,cp=so?site(s,true):(s?block(u,t,s,true):u);
 g.innerHTML='';
 for(i=0;i<ITEMS.length;i++){
  it=ITEMS[i];
  if(it.copy){el=document.createElement('button');el.type='button';}
  else{
   el=document.createElement('a');
   el.href=link(it.k,u,t,img,s,so);
   el.rel='noopener noreferrer';
   if(it.k!=='em'&&it.k!=='sms'&&it.k!=='ms') el.target='_blank';
  }
  el.className='sho';
  el.innerHTML='<i style="background:'+it.c+(it.copy?';color:#0d2257':'')+'">'+it.s+'</i><span>'+it.n+'</span>';
  if(it.copy){el.addEventListener('click',function(){doCopy(cp,this)});}
  else{el.addEventListener('click',function(){setTimeout(close,120)});}
  g.appendChild(el);
 }
}
function openSheet(u,t,img,s,so){
 if(!sheetEl) sheetEl=build();
 sheetEl.className='shade';
 sheetEl.querySelector('.shurl').textContent=u;
 fill(u,t,img,s,so);
 sheetEl.hidden=false;
 document.body.classList.add('shopen');
 var x=sheetEl.querySelector('.shx');
 if(x) x.focus();
}
function share(u,t,img,s,so){
 if(navigator.share){
  try{
   var p=(s||so)?navigator.share({title:t,text:(so?site(s,true):block(u,t,s,true))}):navigator.share({title:t,url:u});
   if(p&&p.then){p.then(function(){},function(err){if(err&&err.name==='AbortError')return;openSheet(u,t,img,s)});return;}
   return;
  }catch(e){}
 }
 openSheet(u,t,img,s,so);
}
document.addEventListener('click',function(ev){
 var el=ev.target;
 while(el&&el!==document&&!(el.getAttribute&&el.getAttribute('data-share')!==null)) el=el.parentNode;
 if(!el||el===document) return;
 ev.preventDefault();
 lastFocus=el;
 var u=el.getAttribute('data-url')||location.href;
 var t=el.getAttribute('data-title')||document.title;
 var img=el.getAttribute('data-img')||'';
 var s=el.getAttribute('data-site')||'';
 var so=el.hasAttribute('data-siteonly');
 share(u,t,img,s,so);
});
document.addEventListener('keydown',function(ev){
 if((ev.key==='Escape'||ev.keyCode===27)&&sheetEl&&!sheetEl.hidden){ev.preventDefault();close();}
});
})();

/* حلقة: صورة الغلاف الأول، والفيديو بيتحمّل لما المستخدم يدوس */
document.addEventListener('click',function(e){
 var t=e.target, f=(t&&t.closest)?t.closest('.epfacade'):null;
 if(!f) return;
 var box=f.parentNode, id=box&&box.getAttribute?box.getAttribute('data-video'):null;
 if(!id) return;
 e.preventDefault();
 var fr=document.createElement('iframe');
 fr.src='https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0';
 fr.title=f.getAttribute('aria-label')||'فيديو';
 fr.setAttribute('allow','autoplay; encrypted-media; picture-in-picture');
 fr.setAttribute('allowfullscreen','');
 box.innerHTML='';
 box.appendChild(fr);
});

/* قايمة الأنشطة في map.html: تقفل بالضغط برة أو بـ Escape */
document.addEventListener('click',function(e){
 var t=e.target;
 document.querySelectorAll('details.actdd[open]').forEach(function(d){
  if(!d.contains(t)) d.removeAttribute('open');
 });
});
document.addEventListener('keydown',function(e){
 if(e.key!=='Escape'&&e.keyCode!==27) return;
 var o=document.querySelector('details.actdd[open]');
 if(!o) return;
 o.removeAttribute('open');
 var s=o.querySelector('summary');
 if(s) s.focus();
});

/* ---- فيديوهات مجدولة: الكارت يبقى فيديو عادي شغال أول ما ميعاد النزول يعدّي ---- */
(function(){
var now=Date.now(),cards=document.querySelectorAll('[data-live-at]');
if(!cards.length)return;
Array.prototype.forEach.call(cards,function(c){
 var at=parseInt(c.getAttribute('data-live-at'),10);
 if(!at||now<at)return;
 var url=c.getAttribute('data-href')||''; if(!url)return;
 var box=c.querySelector('.th,.mimg'), body=c.querySelector('.tt,.mbody');
 if(box){
  var inn=box.querySelector('.soonin'); if(inn)box.removeChild(inn);
  var th=document.createElement('img'); th.alt=''; th.loading='lazy';
  th.onload=function(){if(th.naturalWidth>200&&th.naturalHeight>100)box.insertBefore(th,box.firstChild)};
  th.src=c.getAttribute('data-thumb')||'';
  var pl=document.createElement('span'); pl.className='play'; pl.setAttribute('aria-hidden','true'); box.appendChild(pl);
 }
 var dt=c.querySelector('.soond'); if(dt&&dt.parentNode)dt.parentNode.removeChild(dt);
 var mg=c.querySelector('.mg'); if(mg)mg.textContent='دليل عملي بالخطوات';
 var a=document.createElement('a'); a.href=url; a.target='_blank'; a.rel='noopener noreferrer';
 if(c.classList.contains('mcard')){
  a.className='mlink';
  if(box)a.appendChild(box);
  if(body)a.appendChild(body);
  c.insertBefore(a,c.firstChild);
  c.className=c.className.replace(/\bsoon\b/,'').replace(/\s+/g,' ').replace(/^\s+|\s+$/g,'');
 }else{
  a.className=c.className.replace(/\bsoon\b/,'').replace(/\s+/g,' ').replace(/^\s+|\s+$/g,'');
  if(box)a.appendChild(box);
  if(body)a.appendChild(body);
  c.parentNode.replaceChild(a,c);
 }
});
})();
/* تفاصيل الفيديو داخل الكارت: تُحمّل عند الفتح فقط، وتبقى روابط m/ و v/ المباشرة متاحة. */
(function(){
'use strict';
var seq=0;
var allowed={a:1,b:1,br:1,div:1,em:1,h2:1,h3:1,li:1,ol:1,p:1,span:1,strong:1,ul:1};
var safeClasses={bl:1,eplist:1,epnote:1,epsec:1,epsum:1,mapdescription:1,tags:1,vdesc:1};
function detailAnchor(node){
 if(!node||!node.closest)return null;
 var link=node.closest('a.dlink, a.asst-more, a.gvbtn');
 if(!link)return null;
 return link.textContent.replace(/\s+/g,' ').trim()==='الوصف والتفاصيل'?link:null;
}
function baseNode(link){
 return link.closest('.vfoot, .sfoot, .asst-foot')||link.parentElement;
}
function detailPanel(link){
 var foot=baseNode(link);
 if(!foot||!foot.parentNode)return null;
 var key=link.getAttribute('data-detail-panel-id');
 var panel=key?document.getElementById(key):null;
 if(panel)return panel;
 key='detail-inline-'+Date.now().toString(36)+'-'+(++seq);
 panel=document.createElement('div');
 panel.id=key;
 panel.className='gpanel detail-inline-panel';
 panel.hidden=true;
 panel.setAttribute('role','region');
 panel.setAttribute('aria-labelledby',key+'-heading');
 var header=document.createElement('div');
 header.className='gphead';
 var title=document.createElement('span');
 title.className='gptitle';
 title.id=key+'-heading';
 title.textContent='الوصف والتفاصيل';
 var close=document.createElement('button');
 close.type='button';
 close.className='gpx detail-inline-close';
 close.setAttribute('aria-label','إغلاق الوصف والتفاصيل');
 close.textContent='×';
 header.appendChild(title);
 header.appendChild(close);
 var body=document.createElement('div');
 body.className='detail-inline-content';
 body.setAttribute('aria-live','polite');
 body.textContent='جاري تحميل الوصف والتفاصيل…';
 panel.appendChild(header);
 panel.appendChild(body);
 foot.insertAdjacentElement('afterend',panel);
 link.setAttribute('data-detail-panel-id',key);
 link.setAttribute('aria-controls',key);
 link.setAttribute('aria-expanded','false');
 return panel;
}
function resetLink(panel){
 if(!panel||!panel.id)return;
 document.querySelectorAll('a[data-detail-panel-id]').forEach(function(link){
  if(link.getAttribute('data-detail-panel-id')===panel.id)link.setAttribute('aria-expanded','false');
 });
}
function closePanels(except){
 document.querySelectorAll('.gpanel:not([hidden])').forEach(function(panel){
  if(panel!==except){panel.hidden=true;resetLink(panel);}
 });
 document.querySelectorAll('.gvtog[aria-expanded="true"]').forEach(function(button){
  button.setAttribute('aria-expanded','false');
 });
}
function closePanel(panel,returnFocus){
 if(!panel)return;
 panel.hidden=true;
 resetLink(panel);
 if(returnFocus){
  var link=document.querySelector('a[data-detail-panel-id="'+panel.id.replace(/"/g,'')+'"]');
  if(link&&link.focus)link.focus();
 }
}
function copySafe(node,base){
 if(node.nodeType===3)return document.createTextNode(node.nodeValue||'');
 if(node.nodeType!==1)return null;
 var tag=node.tagName.toLowerCase();
 if(tag==='script'||tag==='style'||tag==='iframe'||tag==='object'||tag==='form'||tag==='button'||tag==='img'||tag==='svg'||tag==='input'||tag==='video'||tag==='audio')return null;
 if(!allowed[tag]){
  var frag=document.createDocumentFragment();
  Array.prototype.forEach.call(node.childNodes,function(child){var copied=copySafe(child,base);if(copied)frag.appendChild(copied);});
  return frag;
 }
 var clean=document.createElement(tag);
 var classes=(node.getAttribute('class')||'').split(/\s+/).filter(function(name){return safeClasses[name];});
 if(classes.length)clean.className=classes.join(' ');
 if(tag==='a'){
  var raw=node.getAttribute('href');
  if(raw){
   try{
    var url=new URL(raw,base);
    if(url.protocol==='https:'||url.protocol==='http:'){
     clean.href=url.href;
     clean.target='_blank';
     clean.rel='noopener noreferrer';
    }
   }catch(e){}
  }
 }
 Array.prototype.forEach.call(node.childNodes,function(child){var copied=copySafe(child,base);if(copied)clean.appendChild(copied);});
 return clean;
}
function extractedContent(doc,target){
 var root=doc.querySelector('.epis');
 var fragment=document.createDocumentFragment();
 if(root){
  Array.prototype.forEach.call(root.children,function(node){
   if(node.matches('.epvideo, .epcta, .relgrid, .eprel'))return;
   if(node.matches('.epsec')&&/باقي فيديوهات نفس الموضوع/.test(node.textContent||''))return;
   if(node.matches('h1'))return;
   if(node.matches('.epsum, .epnote, .epsec, .mapdescription, .eplist')){
    var copied=copySafe(node,target.href);if(copied)fragment.appendChild(copied);
   }
  });
 }else{
  var info=doc.querySelector('.vinfo');
  var desc=info&&info.querySelector('.vdesc');
  if(desc){var copied=copySafe(desc,target.href);if(copied)fragment.appendChild(copied);}
 }
 return fragment;
}
function hasContent(fragment){return !!fragment&&fragment.childNodes&&fragment.childNodes.length>0;}
function loadPanel(link,panel,target){
 if(panel.getAttribute('data-loaded')==='1'||panel.getAttribute('data-loading')==='1')return;
 var body=panel.querySelector('.detail-inline-content');
 panel.setAttribute('data-loading','1');
 body.textContent='جاري تحميل الوصف والتفاصيل…';
 fetch(target.href,{credentials:'same-origin'}).then(function(response){
  if(!response.ok)throw new Error('detail page not available');
  return response.text();
 }).then(function(html){
  var doc=new DOMParser().parseFromString(html,'text/html');
  var content=extractedContent(doc,target);
  if(!hasContent(content))throw new Error('detail content not available');
  body.textContent='';
  body.appendChild(content);
  panel.setAttribute('data-loaded','1');
  panel.removeAttribute('data-loading');
 }).catch(function(){
  panel.removeAttribute('data-loading');
  window.location.assign(target.href);
 });
}
document.addEventListener('click',function(event){
 var control=event.target&&event.target.closest?event.target.closest('button[data-panel]'):null;
 if(control){
  document.querySelectorAll('.detail-inline-panel:not([hidden])').forEach(function(panel){closePanel(panel,false);});
 }
},true);
document.addEventListener('click',function(event){
 var close=event.target&&event.target.closest?event.target.closest('.detail-inline-close'):null;
 if(close){
  var panel=close.closest('.detail-inline-panel');
  if(panel){event.preventDefault();closePanel(panel,true);}
  return;
 }
 var link=detailAnchor(event.target);
 if(!link||event.defaultPrevented||event.button!==0||event.metaKey||event.ctrlKey||event.shiftKey||event.altKey)return;
 var href=link.getAttribute('href');
 if(!href)return;
 var target;
 try{target=new URL(href,location.href);}catch(e){return;}
 if(target.origin!==location.origin||!/(?:^|\/)(?:m|v)\/[^/]+\.html$/i.test(target.pathname))return;
 var panel=detailPanel(link);
 if(!panel)return;
 event.preventDefault();
 if(!panel.hidden){closePanel(panel,false);return;}
 closePanels(panel);
 panel.hidden=false;
 link.setAttribute('aria-expanded','true');
 loadPanel(link,panel,target);
});
document.addEventListener('keydown',function(event){
 if(event.key!=='Escape'&&event.keyCode!==27)return;
 var panel=document.querySelector('.detail-inline-panel:not([hidden])');
 if(panel){event.preventDefault();closePanel(panel,true);}
});
})();
