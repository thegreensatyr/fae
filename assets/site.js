/* Rainbow Route - small progressive-enhancement script. Site works without it. */
(function(){
  var t=document.querySelector('.nav-toggle'),n=document.querySelector('.nav');
  if(t&&n){t.addEventListener('click',function(){var o=n.classList.toggle('open');t.setAttribute('aria-expanded',o?'true':'false');});}
  // destination filter
  var chips=document.querySelectorAll('.filters .chip');
  chips.forEach(function(c){c.addEventListener('click',function(){
    chips.forEach(function(x){x.setAttribute('aria-pressed','false')});
    c.setAttribute('aria-pressed','true');
    var f=c.getAttribute('data-filter');
    document.querySelectorAll('[data-region]').forEach(function(card){
      card.classList.toggle('hidden', f!=='all' && card.getAttribute('data-region')!==f);
    });
  });});
  // affiliate link wrapping: reads /assets/affiliates.js (window.RR_AFFILIATES)
  var A=window.RR_AFFILIATES;
  if(A&&A.providers){
    document.querySelectorAll('a[data-aff]').forEach(function(a){
      var p=A.providers[a.getAttribute('data-aff')];
      if(!p) return;
      var tpl=p.template||'';
      if(!tpl||tpl.indexOf('YOUR_')===0) return;            // not configured yet: keep the plain public link
      var ids=A.ids||{},ok=true;
      (tpl.match(/\{id:[a-z_]+\}/g)||[]).forEach(function(tok){
        var key=tok.slice(4,-1),v=ids[key];
        if(!v||String(v).indexOf('YOUR_')===0){ok=false;} else {tpl=tpl.replace(tok,encodeURIComponent(v));}
      });
      if(!ok) return;
      var href=tpl.replace('{url}',encodeURIComponent(a.href)).replace('{url_raw}',a.href);
      // SubID: <page>_<brand>, e.g. london_aviasales, compare_airhelp. Travelpayouts allows letters, digits, and underscore only.
      if(/^https:\/\/(tp\.media\/|[a-z0-9-]+\.tp\.st\/)/.test(href)&&href.indexOf('sub_id=')<0){
        var m=location.pathname.match(/^\/guides\/([a-z0-9-]+)/);
        var page=m?m[1]:(location.pathname.replace(/^\/|\/$/g,'')||'home');
        var sub=(page+'_'+a.getAttribute('data-aff')).toLowerCase().replace(/[^a-z0-9_]+/g,'_');
        href+=(href.indexOf('?')<0?'?':'&')+'sub_id='+sub;
      }
      a.href=href;
    });
  }
  var y=document.getElementById('yr'); if(y) y.textContent=new Date().getFullYear();
})();
