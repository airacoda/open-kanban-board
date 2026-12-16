/* Board behaviour. No brand values here. */
(function(){
var root=document.documentElement,KEY='board-theme';
function setTheme(t,save){root.setAttribute('data-theme',t);if(save){try{localStorage.setItem(KEY,t)}catch(e){}}
 document.querySelectorAll('[data-theme-btn]').forEach(function(b){var on=b.getAttribute('data-theme-btn')===t;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on?'true':'false')})}
var saved=null;try{saved=localStorage.getItem(KEY)}catch(e){}
var fromUrl=(location.search.match(/[?&]theme=(dark|light)/)||[])[1];
setTheme(fromUrl||saved||(window.matchMedia&&matchMedia('(prefers-color-scheme: light)').matches?'light':'dark'),false);
document.addEventListener('click',function(ev){
 var t=ev.target.closest('[data-theme-btn]');if(t){setTheme(t.getAttribute('data-theme-btn'),true);return}
 var fb=ev.target.closest('[data-filter]');if(fb){needs(fb.getAttribute('data-filter')==='need');return}
 var rc=ev.target.closest('a[data-needs]');if(rc){needs(true)}
 var a=ev.target.closest('a[data-open]');if(a){var d=document.getElementById(a.getAttribute('data-open'));if(d){var pp=d;while(pp){if(pp.tagName==='DETAILS')pp.open=true;pp=pp.parentElement}ev.preventDefault();d.scrollIntoView({behavior:'smooth',block:'start'});history.replaceState(null,'','#'+d.id)}return}
 var k=ev.target.closest('details.kcol>summary');if(k&&wide()){ev.preventDefault();return}
 var mo=ev.target.closest('#moreq');if(mo){document.querySelectorAll('.q[hidden]').forEach(function(x){x.hidden=false});mo.parentNode.removeChild(mo);return}
 var q=ev.target.closest('.q');if(!q)return;
 var act=ev.target.closest('[data-act]');if(!act)return;var what=act.getAttribute('data-act');
 if(what==='yes'||what==='no'){finish(q,what==='yes'?'Yes':'No')}
 else if(what==='defer'){q.classList.toggle('defering')}
 else if(what==='until'){finish(q,'Deferred to '+act.getAttribute('data-label'))}
 else if(what==='answer'){q.classList.toggle('open');var ta=q.querySelector('textarea');if(q.classList.contains('open')&&ta){ta.focus()}}
 else if(what==='send'){var ta2=q.querySelector('textarea');if(ta2&&ta2.value.trim())finish(q,'Answered in words')}
});
/* Concept only: nothing is sent. When an endpoint exists: POST {questionId, answer, text?, deferUntil?} and collapse only on success. */
function finish(q,label){var d=new Date(),hh=('0'+d.getHours()).slice(-2)+':'+('0'+d.getMinutes()).slice(-2);
 var dl=q.querySelector('.dl');dl.textContent=q.getAttribute('data-short')+': '+label.toLowerCase()+' · '+hh;
 q.classList.remove('open','defering');q.classList.add('done');q.parentNode.appendChild(q);
 var c=document.getElementById('answered');if(c){c.textContent=String(document.querySelectorAll('.q.done').length)}}
/* Needs me filter: hides initiatives with nothing waiting on the owner */
function needs(on){var ib=document.getElementById('inbox');if(!ib)return;ib.classList.toggle('need',on);
 document.querySelectorAll('[data-filter]').forEach(function(b){var p=(b.getAttribute('data-filter')==='need')===on;b.classList.toggle('on',p);b.setAttribute('aria-pressed',p?'true':'false')})}
function wide(){return window.matchMedia('(min-width:640px)').matches}
function syncKan(){document.querySelectorAll('details.kcol').forEach(function(d){if(wide())d.open=true})}
syncKan();window.addEventListener('resize',syncKan);
document.addEventListener('focusin',function(e){if(e.target.tagName==='TEXTAREA'){setTimeout(function(){var s=e.target.closest('.q').querySelector('[data-act=send]');if(s)s.scrollIntoView({block:'center'})},300)}});
if(location.hash){var h=document.getElementById(location.hash.slice(1));if(h){var hp=h;while(hp){if(hp.tagName==='DETAILS')hp.open=true;hp=hp.parentElement}}}
})();
