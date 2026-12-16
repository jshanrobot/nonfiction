#!/usr/bin/env python3
"""Builds admin.html: a control panel that edits ONE shared DATA model (design tokens/
typography, section on-off/order, per-section headers+highlights, and every section's
content fields) and renders it live into web.html / mobile.html preview iframes by
re-injecting the edited JSON into each template's own siteData script tag. Both files
already render everything (design tokens, headers+highlights, section order/on-off,
job card, MD/promo/goods/read/today content) straight from that JSON, so editing DATA
here is enough to keep the preview and the exported files correct."""
import json, re

def load_as_js_literal(path):
    text = open(path, encoding='utf-8').read()
    js = json.dumps(text, ensure_ascii=False)
    js = re.sub(r'</(script)', r'<\\/\1', js, flags=re.IGNORECASE)
    return js

TPL_WEB = load_as_js_literal('web.html')
TPL_MOBILE = load_as_js_literal('mobile.html')

ADMIN_HTML = r"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>TEAM 비문학.zip 관리도구</title>
<style>
:root{--bg:#F4F6FB;--panel:#FFFFFF;--line:#E3E8F2;--ink:#16213B;--ink-2:#5B6782;--accent:#2F6FED;--accent-ink:#FFFFFF}
*{box-sizing:border-box}
html,body{height:100%}
body{margin:0;font-family:'Noto Sans KR','Apple SD Gothic Neo','Malgun Gothic',sans-serif;background:var(--bg);color:var(--ink);display:flex;flex-direction:column;overflow:hidden}
header.top{display:flex;align-items:center;gap:14px;padding:12px 18px;background:var(--panel);border-bottom:1px solid var(--line);flex:none;z-index:30;flex-wrap:wrap}
header.top h1{font-size:16px;margin:0;white-space:nowrap}
.devtabs{display:flex;border:1px solid var(--line);border-radius:10px;overflow:hidden}
.devtabs button{border:0;background:var(--panel);color:var(--ink-2);font:inherit;font-weight:700;font-size:13px;padding:8px 16px;cursor:pointer}
.devtabs button.active{background:var(--accent);color:var(--accent-ink)}
.spacer{flex:1}
.btn{border:0;border-radius:8px;padding:9px 16px;font:inherit;font-weight:700;font-size:13px;cursor:pointer}
.btn.primary{background:var(--accent);color:var(--accent-ink)}
.btn.ghost{background:#fff;border:1px solid var(--line);color:var(--ink-2)}
main{display:flex;gap:0;align-items:stretch;flex:1;min-height:0}
#panel{width:430px;flex:none;height:100%;overflow-y:auto;background:var(--panel);border-right:1px solid var(--line);padding:14px 16px 60px}
#previewWrap{flex:1;min-width:0;height:100%;overflow-y:auto;padding:22px;display:flex;justify-content:center}
#previewHost{position:relative;width:100%;max-width:1180px}
.preview-frame{width:100%;border:1px solid var(--line);border-radius:14px;background:#fff;box-shadow:0 10px 30px rgba(16,30,70,.08)}
.preview-frame.mobileframe{max-width:420px;margin:0 auto;display:block;height:900px}
.preview-frame.webframe{height:1700px}
details.group{border:1px solid var(--line);border-radius:10px;margin-bottom:10px;background:#FBFCFF}
details.group>summary{cursor:pointer;padding:10px 12px;font-weight:700;font-size:13.5px;list-style:none;display:flex;align-items:center;gap:8px}
details.group>summary::-webkit-details-marker{display:none}
details.group>summary::before{content:'▸';color:var(--accent)}
details.group[open]>summary::before{content:'▾'}
details.group details.group{margin:8px 12px}
.row{display:flex;align-items:center;gap:8px;padding:6px 12px;flex-wrap:wrap}
.row label{flex:1;font-size:12.5px;color:var(--ink-2);min-width:90px}
.row input[type=color]{width:34px;height:28px;border:1px solid var(--line);border-radius:6px;padding:0;background:none}
.row input[type=number]{width:64px;font-size:12px;padding:4px 6px;border:1px solid var(--line);border-radius:6px}
.row input[type=text],.row textarea,.row select{flex:1.4;min-width:120px;font-size:12.5px;padding:5px 7px;border:1px solid var(--line);border-radius:6px;font-family:inherit}
.row textarea{resize:vertical;min-height:40px}
.hint{font-size:11px;color:#97A0B8;padding:0 12px 8px}
.guide{background:#FFF7E6;border:1px solid #F4DFA0;border-radius:10px;padding:12px 14px;font-size:12.5px;line-height:1.7;color:#6B5312;margin-bottom:14px}
.guide b{display:block;margin-bottom:4px;color:#7A4B12}
.secrow{display:flex;align-items:center;gap:8px;padding:8px 12px;border-bottom:1px solid var(--line)}
.secrow:last-child{border-bottom:0}
.secrow .nm{flex:1;font-size:13px;font-weight:700}
.secrow button{border:1px solid var(--line);background:#fff;border-radius:6px;font-size:12px;padding:3px 7px;cursor:pointer}
.secrow input[type=checkbox]{width:16px;height:16px}
.itemcard{border:1px dashed var(--line);border-radius:8px;margin:8px 12px;padding:6px 0}
.itemcard>.hd{font-size:12px;font-weight:700;color:var(--accent);padding:4px 12px}
footer.note{font-size:11.5px;color:#97A0B8;padding:10px 16px 30px}
@media(max-width:980px){
  html,body{height:auto}
  body{overflow:visible}
  main{flex-direction:column;height:auto}
  #panel{width:100%;height:auto;overflow-y:visible;border-right:0;border-bottom:1px solid var(--line)}
  #previewWrap{width:100%;height:auto;overflow-y:visible}
}
</style>
</head>
<body>
<header class="top">
  <h1>📚 TEAM 비문학.zip 관리도구</h1>
  <div class="devtabs">
    <button type="button" id="tabWeb" class="active">웹</button>
    <button type="button" id="tabMobile">모바일</button>
  </div>
  <div class="spacer"></div>
  <button type="button" class="btn ghost" id="btnReset">전체 초기화</button>
  <button type="button" class="btn ghost" id="btnCopy">HTML 클립보드에 복사</button>
  <button type="button" class="btn primary" id="btnExport">이 화면 HTML 다운로드</button>
</header>
<main>
  <div id="panel">
    <div class="guide">
      <b>사용법</b>
      왼쪽 패널에서 값을 바꾸면 오른쪽 미리보기에 바로 반영됩니다. 색상은 모두 디자인 마스터 팔레트 안에서만 고를 수 있어요.
      완료되면 위의 "HTML 다운로드"로 현재 보고 있는 화면(웹/모바일)의 완성된 파일을 받으세요. 웹/모바일 각각 다운로드해서 저장소에 올려주세요. 파일 대신 코드 자체가 필요하면 "HTML 클립보드에 복사"를 눌러 바로 붙여넣을 수 있어요.
    </div>
    <div id="controls"></div>
  </div>
  <div id="previewWrap"><div id="previewHost"></div></div>
</main>
<footer class="note">이 관리도구는 브라우저 안에서만 동작하며, 저장(다운로드)을 누르기 전까지는 어디에도 전송되지 않습니다.</footer>

<script id="tpl-web" type="application/json">__TPL_WEB__</script>
<script id="tpl-mobile" type="application/json">__TPL_MOBILE__</script>

<script>
(function(){
  var TPL = {
    web: JSON.parse(document.getElementById('tpl-web').textContent),
    mobile: JSON.parse(document.getElementById('tpl-mobile').textContent)
  };

  function extractData(tpl){
    var m = tpl.match(/<script type="application\/json" id="siteData">([\s\S]*?)<\/script>/);
    return JSON.parse(m[1]);
  }

  /* ---------- 웹/모바일이 함께 쓰는 값 vs 화면마다 따로 쓰는 콘텐츠 ----------
     컬러 팔레트(design.tokens)와 영역 on-off/순서, 카테고리 목록은 웹·모바일이
     항상 같은 값을 공유한다. 타이포그래피 사이즈/두께(design.type)는 화면마다
     다르게 둘 수 있다(모바일은 더 작은 사이즈가 필요하므로). 그 외(제목/본문
     텍스트, 사진, 버튼 등 '콘텐츠')도 화면마다 독립적으로 가질 수 있고, 각 영역
     편집 화면의 [이 영역 웹에 적용]/[이 영역 모바일에 적용] 버튼으로 그 영역만
     다른 쪽으로 1회성 복사할 수 있다(전체를 한번에 덮어쓰지 않도록 영역 단위로
     만 적용됨). */
  var SHARED_KEYS = {sections:1, cats:1, sd:1, sb:1}; // design은 tokens만 공유, type은 화면별
  function pickShared(d){
    var o={}; Object.keys(SHARED_KEYS).forEach(function(k){ o[k]=d[k]; });
    o.design = {tokens: d.design && d.design.tokens};
    return o;
  }
  function stripShared(d){
    var o={}; Object.keys(d).forEach(function(k){ if(!SHARED_KEYS[k] && k!=='design') o[k]=d[k]; });
    o.design = {type: d.design && d.design.type};
    return o;
  }

  var SHARED = pickShared(extractData(TPL.web));
  var CONTENT = {
    web: stripShared(extractData(TPL.web)),
    mobile: stripShared(extractData(TPL.mobile))
  };
  function mergeFor(device){
    var o = {};
    Object.keys(SHARED).forEach(function(k){ o[k] = SHARED[k]; });
    Object.keys(CONTENT[device]).forEach(function(k){
      if(k==='design'){ o.design = Object.assign({}, o.design, CONTENT[device].design); }
      else { o[k] = CONTENT[device][k]; }
    });
    return o;
  }
  var DATA; // 지금 패널에서 편집 중인 화면(state.device)의 공유값+콘텐츠를 합친 뷰

  /* ---------- path get/set helper: 'mds.h.likes[2][1]', 'goods[0][2]', 'books[3].cat' ---------- */
  function pathParts(path){
    var out=[];
    path.split('.').forEach(function(seg){
      var m = seg.match(/^([^\[]*)((\[\d+\])*)$/);
      if(m[1]!=='')out.push(m[1]);
      (m[2].match(/\[(\d+)\]/g)||[]).forEach(function(idx){ out.push(+idx.slice(1,-1)) });
    });
    return out;
  }
  function pget(path){
    return pathParts(path).reduce(function(o,p){return (o==null)?o:o[p]}, DATA);
  }
  function pset(path, val){
    var parts = pathParts(path), last = parts.pop();
    var o = parts.reduce(function(o,p){return o[p]}, DATA);
    o[last] = val;
    // 최상위(object/array가 아닌) 값을 바로 바꿀 때는 DATA가 mergeFor()로 매번 새로
    // 만들어지는 임시 객체라 CONTENT/SHARED 원본에 값이 반영되지 않는다(중첩 경로는
    // 참조가 같아서 자동 반영되지만, 최상위 문자열/숫자 값은 복사되기 때문).
    // 그래서 최상위 키는 원본 저장소에도 같이 써준다.
    if(o === DATA){
      if(SHARED_KEYS[last]) SHARED[last] = val;
      else CONTENT[state.device][last] = val;
    }
  }

  var TOKEN_LABELS = {
    bg1:'배경1',bg2:'배경2',bg3:'배경3',
    hl1:'하이라이트1',hl2:'하이라이트2',hl3:'하이라이트3',
    ac1:'강조1',ac2:'강조2',ac3:'강조3',
    btn1:'버튼1',btn2:'버튼2',btn3:'버튼3',
    text1:'텍스트1',text2:'텍스트2',text3:'텍스트3',text4:'텍스트4'
  };
  var TOKEN_KEYS = Object.keys(TOKEN_LABELS);

  var state = {device:'web', docs:{}, renderTimer:null};
  function refreshActiveData(){ DATA = mergeFor(state.device); }
  refreshActiveData();

  /* 영역 하나(md/promo/read/today/secret)의 콘텐츠만 다른 화면으로 1회성 복사.
     전체 복사가 아니라 영역 단위로 적용해서, 다른 영역에 이미 따로 입력해둔
     내용이 실수로 초기화되는 걸 막는다. */
  function applySectionTo(secId, target){
    var label = target==='web' ? '웹' : '모바일';
    var fromLabel = state.device==='web' ? '웹' : '모바일';
    if(!confirm(fromLabel + ' 화면의 "' + (SECTION_LABELS[secId]||secId) + '" 콘텐츠를 ' + label + ' 화면에 적용할까요?\n' + label + '의 이 영역 내용(텍스트·사진·색상)은 덮어써집니다. 다른 영역은 영향받지 않아요.')) return;
    var src = CONTENT[state.device], dst = CONTENT[target];
    var H = src.headers && src.headers[secId];
    if(H){ if(!dst.headers) dst.headers = {}; dst.headers[secId] = JSON.parse(JSON.stringify(H)); }
    if(secId==='md'){
      dst.mds = JSON.parse(JSON.stringify(src.mds));
    }else if(secId==='promo'){
      dst.promo = JSON.parse(JSON.stringify(src.promo));
      dst.goods = JSON.parse(JSON.stringify(src.goods));
    }else if(secId==='read'){
      dst.read = JSON.parse(JSON.stringify(src.read));
      dst.readLayout = src.readLayout;
      dst.readInterval = src.readInterval;
      var srcBooks = src.books||[], dstBooks = dst.books||(dst.books=[]);
      (src.read||[]).forEach(function(bid){
        var sb = srcBooks.filter(function(b){return b.id===bid})[0]; if(!sb) return;
        var clone = JSON.parse(JSON.stringify(sb));
        var di = dstBooks.map(function(b){return b.id}).indexOf(bid);
        if(di>=0) dstBooks[di] = clone; else dstBooks.push(clone);
      });
    }else if(secId==='today'){
      dst.books = JSON.parse(JSON.stringify(src.books));
      dst.today = JSON.parse(JSON.stringify(src.today));
      dst.todayActiveBg = src.todayActiveBg;
      dst.todayInactiveBg = src.todayInactiveBg;
    }else if(secId==='secret'){
      dst.job = JSON.parse(JSON.stringify(src.job));
      dst.secretDarkBg = src.secretDarkBg;
      dst.secretDarkInk = src.secretDarkInk;
      dst.secretLightBg = src.secretLightBg;
      dst.secretLightInk = src.secretLightInk;
    }
    scheduleRender(true);
    alert(label + ' 화면의 "' + (SECTION_LABELS[secId]||secId) + '"에 적용했어요.');
  }

  function scheduleRender(immediate){
    if(state.renderTimer)clearTimeout(state.renderTimer);
    if(immediate){ doRender(); return; }
    state.renderTimer = setTimeout(doRender, 350);
  }

  function doRender(){
    var panel = document.getElementById('panel');
    var panelScroll = panel ? panel.scrollTop : 0;
    ['web','mobile'].forEach(function(device){
      var d = state.docs[device];
      if(!d || !d.iframe) return;
      var win = d.iframe.contentWindow;
      var scrollPos = 0;
      try{ scrollPos = win && win.scrollY || 0; }catch(e){}
      var json = JSON.stringify(mergeFor(device));
      var html = TPL[device].replace(
        /(<script type="application\/json" id="siteData">)[\s\S]*?(<\/script>)/,
        function(_, a, b){ return a + json + b; }
      );
      d.scrollPos = scrollPos;
      d.iframe.srcdoc = html;
    });
    // 좌측 패널 자체는 다시 그리지 않지만, 혹시 모를 스크롤 튐을 막기 위해 위치를 고정.
    if(panel) requestAnimationFrame(function(){ panel.scrollTop = panelScroll; });
  }

  function makeFrame(device){
    var ifr = document.createElement('iframe');
    ifr.className = 'preview-frame ' + (device==='mobile' ? 'mobileframe' : 'webframe');
    ifr.style.display = device === state.device ? '' : 'none';
    document.getElementById('previewHost').appendChild(ifr);
    state.docs[device] = {iframe: ifr, scrollPos: 0};
    ifr.addEventListener('load', function(){
      var d = state.docs[device];
      if(!d) return;
      if(d.scrollPos){ try{ ifr.contentWindow.scrollTo(0, d.scrollPos); }catch(e){} }
      try{ enableInlineEditing(ifr.contentDocument); }catch(e){}
    });
    return ifr;
  }

  /* ---------- 미리보기 화면에서 직접 클릭해 텍스트 수정 ---------- */
  function enableInlineEditing(doc){
    var style = doc.createElement('style');
    style.textContent =
      '[data-ax]{outline:1px dashed transparent;cursor:text;border-radius:3px}'+
      '[data-ax]:hover{outline-color:#2F6FED}'+
      '[data-ax]:focus{outline:2px solid #2F6FED;outline-offset:1px}';
    doc.head.appendChild(style);

    // contenteditable 안의 <br>/<div> 줄바꿈을 \n 으로 되살려서 읽어온다
    // (el.textContent 는 <br> 을 무시하고 이어붙여버려서 줄바꿈이 사라짐)
    function readWithBreaks(node){
      var out = '';
      node.childNodes.forEach(function(n){
        if(n.nodeType===3){ out += n.nodeValue; }
        else if(n.nodeName==='BR'){ out += '\n'; }
        else if(n.nodeName==='DIV' || n.nodeName==='P'){ if(out) out += '\n'; out += readWithBreaks(n); }
        else { out += n.textContent; }
      });
      return out;
    }

    function bind(el, path, opt){
      if(!el || !path) return;
      el.setAttribute('contenteditable','true');
      el.setAttribute('data-ax', path);
      el.addEventListener('input', function(){
        var v = (opt && opt.multiline) ? readWithBreaks(el) : el.textContent;
        if(opt && opt.prefix && v.indexOf(opt.prefix)===0) v = v.slice(opt.prefix.length);
        pset(path, v);
        refreshPanelInputs(path);
      });
      el.addEventListener('blur', function(){ scheduleRender(true); });
      el.addEventListener('keydown', function(e){ if(e.key==='Enter' && !(opt && opt.multiline)){ e.preventDefault(); el.blur(); } });
    }

    var MDKEYS = ['h','p','s','c'];
    doc.querySelectorAll('.mdcard').forEach(function(card, i){
      var k = MDKEYS[i]; if(!k) return;
      bind(card.querySelector('.mdname'), 'mds.'+k+'.n');
      bind(card.querySelector('.mdcat'), 'mds.'+k+'.cat');
      bind(card.querySelector('.mdintro'), 'mds.'+k+'.intro', {multiline:true});
    });

    bind(doc.getElementById('promoMemo') && doc.getElementById('promoMemo').querySelector('.mtitle'), 'promo.t');
    bind(doc.getElementById('promoMemo') && doc.getElementById('promoMemo').querySelector('.msub'), 'promo.sub');
    bind(doc.getElementById('promoMemo') && doc.getElementById('promoMemo').querySelector('.mbody'), 'promo.d', {multiline:true});

    doc.querySelectorAll('#goodsBox .gcard').forEach(function(card, i){
      bind(card.querySelector('.gb b'), 'goods['+i+'][0]');
      bind(card.querySelector('.gb p'), 'goods['+i+'][2]', {multiline:true});
    });

    function bookIdx(bid){ return (DATA.books||[]).map(function(b){return b.id}).indexOf(bid); }
    doc.querySelectorAll('#readList .rd[data-book-id]').forEach(function(rd){
      var idx = bookIdx(rd.getAttribute('data-book-id')); if(idx<0) return;
      bind(rd.querySelector('.rinfo h3'), 'books['+idx+'].t');
      bind(rd.querySelector('.rinfo .au'), 'books['+idx+'].author');
      bind(rd.querySelector('.rinfo .rbody'), 'books['+idx+'].desc', {multiline:true});
    });
    doc.querySelectorAll('#todayPager .card').forEach(function(card){
      var bidEl = card.querySelector('[data-book-id]'); if(!bidEl) return;
      var idx = bookIdx(bidEl.getAttribute('data-book-id')); if(idx<0) return;
      bind(card.querySelector('.cbody h3'), 'books['+idx+'].t');
      bind(card.querySelector('.cbody .au'), 'books['+idx+'].author');
      var ps = card.querySelectorAll('.cbody p');
      bind(ps[ps.length-1], 'books['+idx+'].td', {multiline:true});
    });

    bind(doc.getElementById('jobBadge'), 'job.badge');
    bind(doc.getElementById('jobLead'), 'job.lead', {multiline:true});
    doc.querySelectorAll('#jobList .jr').forEach(function(jr, i){
      bind(jr.querySelector('dt'), 'job.rows['+i+'].dt');
      bind(jr.querySelector('dd'), 'job.rows['+i+'].dd', {multiline:true});
    });
    bind(doc.getElementById('infoBody'), 'job.noticeText', {multiline:true});
  }

  function switchDevice(device){
    state.device = device;
    document.getElementById('tabWeb').classList.toggle('active', device==='web');
    document.getElementById('tabMobile').classList.toggle('active', device==='mobile');
    Object.keys(state.docs).forEach(function(k){
      state.docs[k].iframe.style.display = (k===device) ? '' : 'none';
    });
    refreshActiveData();
    buildPanel();
  }

  function downloadFile(content, filename){
    var blob = new Blob([content], {type:'text/html;charset=utf-8'});
    var a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = filename;
    document.body.appendChild(a); a.click();
    setTimeout(function(){ a.remove(); URL.revokeObjectURL(a.href); }, 1000);
  }

  function buildExportHtml(device){
    var json = JSON.stringify(mergeFor(device), null, 2);
    return TPL[device].replace(
      /(<script type="application\/json" id="siteData">)[\s\S]*?(<\/script>)/,
      function(_, a, b){ return a + json + b; }
    );
  }

  function exportDevice(device){
    downloadFile(buildExportHtml(device), device === 'web' ? 'web.html' : 'mobile.html');
  }

  function copyDeviceHtml(device){
    var html = buildExportHtml(device);
    var done = function(){
      var btn = document.getElementById('btnCopy'); if(!btn) return;
      var old = btn.textContent;
      btn.textContent = '복사했어요!';
      setTimeout(function(){ btn.textContent = old; }, 1500);
    };
    var fail = function(){
      var btn = document.getElementById('btnCopy'); if(!btn) return;
      var old = btn.textContent;
      btn.textContent = '복사 실패(브라우저 권한 확인)';
      setTimeout(function(){ btn.textContent = old; }, 2000);
    };
    if(navigator.clipboard && navigator.clipboard.writeText){
      navigator.clipboard.writeText(html).then(done, function(){
        if(copyViaTextarea(html)) done(); else fail();
      });
    }else{
      if(copyViaTextarea(html)) done(); else fail();
    }
  }

  function copyViaTextarea(text){
    try{
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.style.position = 'fixed'; ta.style.left = '-9999px'; ta.style.top = '0';
      document.body.appendChild(ta);
      ta.focus(); ta.select();
      var ok = document.execCommand('copy');
      ta.remove();
      return ok;
    }catch(e){ return false; }
  }

  /* ======================= 패널 빌더 ======================= */
  var host;
  function group(title, open){
    var det = document.createElement('details'); det.className='group'; if(open)det.open=true;
    var sum = document.createElement('summary'); sum.textContent = title; det.appendChild(sum);
    return det;
  }
  function row(labelText){
    var r = document.createElement('div'); r.className='row';
    var l = document.createElement('label'); l.textContent = labelText; r.appendChild(l);
    return r;
  }
  function hint(text){ var h=document.createElement('div'); h.className='hint'; h.textContent=text; return h; }

  function refreshPanelInputs(path){
    var val = pget(path);
    document.querySelectorAll('[data-path="'+path.replace(/"/g,'\\"')+'"]').forEach(function(el){
      if(document.activeElement===el) return; // 지금 직접 타이핑 중인 입력은 건드리지 않음
      if(el.tagName==='SELECT'){ el.value = (val==null?'':val); }
      else { el.value = (val==null?'':val); }
    });
  }

  function textField(path, labelText, multiline){
    var r = row(labelText);
    var input = document.createElement(multiline?'textarea':'input');
    if(!multiline) input.type='text';
    input.dataset.path = path;
    var cur = pget(path);
    input.value = multiline ? (cur||'').split('\n').join('\n') : (cur==null?'':cur);
    input.addEventListener('input', function(){ pset(path, input.value); scheduleRender(false); });
    r.appendChild(input);
    return r;
  }
  function numberField(path, labelText, suffix){
    var r = row(labelText);
    var input = document.createElement('input'); input.type='number';
    input.dataset.path = path;
    input.value = pget(path);
    input.addEventListener('input', function(){ pset(path, +input.value); scheduleRender(false); });
    r.appendChild(input);
    if(suffix){ var s=document.createElement('span'); s.textContent=suffix; s.style.fontSize='11px'; s.style.color='#97A0B8'; r.appendChild(s); }
    return r;
  }
  function selectField(path, labelText, options, allowEmpty){
    var r = row(labelText);
    var sel = document.createElement('select');
    sel.dataset.path = path;
    if(allowEmpty){ var o0=document.createElement('option'); o0.value=''; o0.textContent='(기본값)'; sel.appendChild(o0); }
    options.forEach(function(opt){
      var o=document.createElement('option'); o.value=opt.value; o.textContent=opt.label; sel.appendChild(o);
    });
    sel.value = pget(path) || '';
    sel.addEventListener('change', function(){ pset(path, sel.value || (allowEmpty?'':sel.value)); scheduleRender(true); });
    r.appendChild(sel);
    return r;
  }
  function tokenColorField(path, labelText, allowEmpty){
    var opts = TOKEN_KEYS.map(function(k){ return {value:k, label: TOKEN_LABELS[k] + ' (' + (DATA.design.tokens[k]||'') + ')'}; });
    return selectField(path, labelText, opts, allowEmpty);
  }
  function colorHexField(path, labelText){
    var r = row(labelText);
    var input = document.createElement('input'); input.type='color';
    input.dataset.path = path;
    input.value = pget(path) || '#000000';
    var txt = document.createElement('input'); txt.type='text'; txt.style.flex='0 0 74px';
    txt.dataset.path = path;
    txt.value = pget(path) || '';
    input.addEventListener('input', function(){ pset(path, input.value); txt.value=input.value; scheduleRender(false); });
    txt.addEventListener('input', function(){ pset(path, txt.value); if(/^#[0-9a-fA-F]{6}$/.test(txt.value))input.value=txt.value; scheduleRender(false); });
    r.appendChild(input); r.appendChild(txt);
    return r;
  }
  function weightSelect(path, labelText){
    return selectField(path, labelText, [400,600,700,800].map(function(w){return {value:String(w), label:String(w)}}), false);
  }

  var CAT_OPTIONS = null; // filled once DATA is known
  function catOptions(){
    if(!CAT_OPTIONS) CAT_OPTIONS = DATA.cats.filter(function(c){return c[0]!=='all'}).map(function(c){return {value:c[0], label:c[1]}});
    return CAT_OPTIONS;
  }

  function headerEditor(secId, labelPrefix){
    var wrap = document.createElement('div');
    wrap.appendChild(textField('headers.'+secId+'.emoji', labelPrefix+' 이모지'));
    wrap.appendChild(textField('headers.'+secId+'.title', labelPrefix+' 타이틀 텍스트'));
    wrap.appendChild(textField('headers.'+secId+'.hl.text', labelPrefix+' 하이라이트할 부분'));
    wrap.appendChild(hint('타이틀 텍스트 안에 있는 문구를 그대로 입력하면 그 부분만 형광펜처럼 강조돼요. 비워두면 강조 없음.'));
    wrap.appendChild(tokenColorField('headers.'+secId+'.hl.color', labelPrefix+' 하이라이트 컬러', false));
    wrap.appendChild(textField('headers.'+secId+'.subtitle', labelPrefix+' 서브타이틀'));
    return wrap;
  }

  function itemCard(title){
    var c = document.createElement('div'); c.className='itemcard';
    var hd = document.createElement('div'); hd.className='hd'; hd.textContent=title; c.appendChild(hd);
    return c;
  }

  /* ---------- 영역1: MD 소개 ---------- */
  function buildMdSection(container){
    container.appendChild(headerEditor('md','타이틀'));
    [['h','인문 MD','친해지기'],['p','정치/사회·역사 MD','친해지기'],['s','과학 MD','친해지기'],['c','그리고 당신','함께하기']].forEach(function(pair){
      var k=pair[0], defaultBtn=pair[2];
      var card = itemCard(pair[1]);
      card.appendChild(textField('mds.'+k+'.photo', '사진 URL'));
      card.appendChild(textField('mds.'+k+'.n', '이름'));
      card.appendChild(textField('mds.'+k+'.cat', '분야'));
      card.appendChild(textField('mds.'+k+'.intro', '소개', true));
      card.appendChild(textField('mds.'+k+'.btnLabel', '버튼 텍스트 (기본값: '+defaultBtn+')'));
      card.appendChild(tokenColorField('mds.'+k+'.bg', '카드 배경색', true));
      card.appendChild(tokenColorField('mds.'+k+'.btnBg', '버튼 배경색', true));
      if(k!=='c'){
        card.appendChild(hint('"'+defaultBtn+'" 버튼을 누르면 뜨는 팝업에 들어갈 내용이에요. 정해진 형식 없이 원하는 만큼 자유롭게 추가·삭제할 수 있어요.'));
        var likesWrap = document.createElement('div');
        card.appendChild(likesWrap);
        function renderLikes(){
          likesWrap.innerHTML = '';
          var arr = pget('mds.'+k+'.likes') || [];
          arr.forEach(function(_, li){
            var row2 = itemCard('콘텐츠 '+(li+1));
            row2.appendChild(textField('mds.'+k+'.likes['+li+'][0]', '제목'));
            row2.appendChild(textField('mds.'+k+'.likes['+li+'][1]', '내용', true));
            var delBtn = document.createElement('button'); delBtn.type='button'; delBtn.className='btn ghost';
            delBtn.textContent='이 항목 삭제'; delBtn.style.margin='0 12px 8px';
            delBtn.addEventListener('click', function(){
              pget('mds.'+k+'.likes').splice(li,1);
              renderLikes(); scheduleRender(true);
            });
            row2.appendChild(delBtn);
            likesWrap.appendChild(row2);
          });
        }
        renderLikes();
        var addBtn = document.createElement('button'); addBtn.type='button'; addBtn.className='btn ghost';
        addBtn.textContent='+ 콘텐츠 항목 추가'; addBtn.style.margin='4px 12px 10px';
        addBtn.addEventListener('click', function(){
          var arr = pget('mds.'+k+'.likes');
          if(!Array.isArray(arr)){ arr=[]; pset('mds.'+k+'.likes', arr); }
          arr.push(['', '']);
          renderLikes(); scheduleRender(true);
        });
        card.appendChild(addBtn);
      }
      container.appendChild(card);
    });
  }

  /* ---------- 영역2: 프로젝트(롤링+메모) + 굿즈 카드 ---------- */
  function buildPromoSection(container){
    container.appendChild(headerEditor('promo','타이틀'));
    var memo = itemCard('롤링 사진 + 메모');
    memo.appendChild(tokenColorField('promo.memoBg', '메모 배경색 (기본값: 배경2)', true));
    memo.appendChild(textField('promo.t', '메모 타이틀1'));
    memo.appendChild(textField('promo.sub', '메모 타이틀2'));
    memo.appendChild(textField('promo.d', '메모 본문', true));
    memo.appendChild(textField('promo.btnText', '버튼 텍스트'));
    memo.appendChild(textField('promo.u', '버튼 링크 URL'));
    memo.appendChild(tokenColorField('promo.btnBg', '버튼 배경색', true));
    memo.appendChild(tokenColorField('promo.navBg', '좌우 화살표 배경색 (기본값: 배경2)', true));

    var galleryWrap = document.createElement('div');
    memo.appendChild(galleryWrap);
    function renderGallery(){
      galleryWrap.innerHTML = '';
      var arr = pget('promo.gallery') || [];
      arr.forEach(function(_, gi){
        var row2 = itemCard('롤링 사진 '+(gi+1));
        row2.appendChild(textField('promo.gallery['+gi+']', 'URL'));
        var delBtn = document.createElement('button'); delBtn.type='button'; delBtn.className='btn ghost';
        delBtn.textContent='이 사진 삭제'; delBtn.style.margin='0 12px 8px';
        delBtn.addEventListener('click', function(){
          pget('promo.gallery').splice(gi,1);
          renderGallery(); scheduleRender(true);
        });
        row2.appendChild(delBtn);
        galleryWrap.appendChild(row2);
      });
    }
    renderGallery();
    var addGalleryBtn = document.createElement('button'); addGalleryBtn.type='button'; addGalleryBtn.className='btn ghost';
    addGalleryBtn.textContent='+ 롤링 사진 추가'; addGalleryBtn.style.margin='4px 12px 10px';
    addGalleryBtn.addEventListener('click', function(){
      var arr = pget('promo.gallery');
      if(!Array.isArray(arr)){ arr=[]; pset('promo.gallery', arr); }
      arr.push('');
      renderGallery(); scheduleRender(true);
    });
    memo.appendChild(addGalleryBtn);
    container.appendChild(memo);
    (pget('goods')||[]).forEach(function(_, gi){
      var g = itemCard('굿즈 카드 '+(gi+1));
      g.appendChild(textField('goods['+gi+'][1]', '이미지 URL'));
      g.appendChild(textField('goods['+gi+'][0]', '타이틀'));
      g.appendChild(textField('goods['+gi+'][2]', '설명', true));
      g.appendChild(tokenColorField('goods['+gi+'][3]', '카드 배경색', true));
      container.appendChild(g);
    });
  }

  /* ---------- 영역3: 읽고 있는 책 ---------- */
  function bookById(id){ return (DATA.books||[]).filter(function(b){return b.id===id})[0]; }
  function bookIndexPath(bid){
    var idx = (DATA.books||[]).map(function(b){return b.id}).indexOf(bid);
    return '['+idx+']';
  }
  function nextBookId(){
    var nums = (DATA.books||[]).map(function(b){ var m=/^b(\d+)$/.exec(b.id||''); return m?+m[1]:0; });
    var max = nums.length ? Math.max.apply(null, nums) : 0;
    return 'b'+(max+1);
  }
  function makeBlankBook(id, cat, md){
    return {
      id:id, t:'', author:'', publisher:'', isbn:'', pid:'',
      img:'', linkUrl:'', mdLabel:'', title1:'', title2:'', desc:'',
      todayTitle1:'', todayTitle2:'', todayBg:'', readBg:'', td:'',
      md:md, cat:cat, date:''
    };
  }
  function buildReadSection(container){
    container.appendChild(headerEditor('read','타이틀'));

    var modeCard = itemCard('카드 표시 방식');
    modeCard.appendChild(selectField('readLayout', '표시 방식', [
      {value:'list', label:'하단에 나열'},
      {value:'roll', label:'롤링(한 장씩 보여주고 자동 전환, 영역2와 동일한 화살표 버튼)'}
    ], false));
    modeCard.appendChild(numberField('readInterval', '롤링 간격', '초 (롤링을 선택했을 때만 적용돼요)'));
    container.appendChild(modeCard);

    var listWrap = document.createElement('div');
    container.appendChild(listWrap);

    function renderBooks(){
      listWrap.innerHTML = '';
      (pget('read')||[]).forEach(function(bid, bi){
        var b = bookById(bid); if(!b) return;
        var c = itemCard('도서 '+(bi+1));
        var ip = 'books.'+bookIndexPath(bid);
        c.appendChild(tokenColorField(ip+'.readBg', '카드 배경색', true));
        c.appendChild(textField(ip+'.isbn', 'ISBN'));
        c.appendChild(textField(ip+'.pid', '도서코드'));
        c.appendChild(textField(ip+'.t', '도서명'));
        c.appendChild(textField(ip+'.author', '저자명'));
        c.appendChild(textField(ip+'.publisher', '출판사명'));
        c.appendChild(textField(ip+'.img', '표지 이미지 URL (비우면 ISBN 기준으로 자동 생성)'));
        c.appendChild(textField(ip+'.linkUrl', '표지 클릭 링크 URL (비우면 도서코드 기준으로 자동 생성)'));
        c.appendChild(textField(ip+'.mdLabel', '영역3_콘텐츠_MD명 (비우면 MD 이름이 자동 표시돼요. 사이즈는 본문3)'));
        c.appendChild(textField(ip+'.title1', '영역3_콘텐츠_타이틀1 (비우면 도서명과 동일하게 표시)'));
        c.appendChild(textField(ip+'.title2', '영역3_콘텐츠_타이틀2 (비우면 "저자명 ｜ 출판사명"으로 자동 표시)'));
        c.appendChild(textField(ip+'.desc', '서평/설명', true));
        var delBtn = document.createElement('button'); delBtn.type='button'; delBtn.className='btn ghost';
        delBtn.textContent='이 도서 카드 제외'; delBtn.style.margin='0 12px 10px';
        delBtn.addEventListener('click', function(){
          var arr = pget('read');
          var idx = arr.indexOf(bid); if(idx>=0) arr.splice(idx,1);
          renderBooks(); scheduleRender(true);
        });
        c.appendChild(delBtn);
        listWrap.appendChild(c);
      });
    }
    renderBooks();

    var addBtn = document.createElement('button'); addBtn.type='button'; addBtn.className='btn ghost';
    addBtn.textContent='+ 도서 카드 추가'; addBtn.style.margin='4px 12px 10px';
    addBtn.addEventListener('click', function(){
      var id = nextBookId();
      var firstCat = (catOptions()[0] && catOptions()[0].value) || 'h';
      var firstMd = Object.keys(DATA.mds||{})[0] || 'h';
      var newBook = makeBlankBook(id, firstCat, firstMd);
      if(!DATA.books) DATA.books = [];
      DATA.books.push(newBook);
      var arr = pget('read');
      if(!Array.isArray(arr)){ arr=[]; pset('read', arr); }
      arr.push(id);
      renderBooks(); scheduleRender(true);
    });
    container.appendChild(addBtn);
  }

  /* ---------- 영역4: 오늘의 책 ---------- */
  function buildTodaySection(container){
    container.appendChild(headerEditor('today','타이틀'));

    var colorCard = itemCard('필터 버튼 색상');
    colorCard.appendChild(hint('클릭(활성화)된 버튼의 글자색은 항상 텍스트4로 고정돼요.'));
    colorCard.appendChild(tokenColorField('todayActiveBg', '활성화된 버튼 배경 (기본값: 버튼1)', true));
    colorCard.appendChild(tokenColorField('todayInactiveBg', '활성화되지 않은 버튼 배경 (기본값: 배경1)', true));
    container.appendChild(colorCard);

    var bulkCard = itemCard('표 붙여넣기로 일괄 추가');
    bulkCard.appendChild(hint('스프레드시트에서 "ISBN, 도서코드, 도서명, 저자명, 출판사명, 분야명" 6개 열을 그대로 복사해서 아래 칸에 붙여넣고 버튼을 누르면, 입력한 순서 그대로 맨 위에 도서 카드가 추가돼요. 분야명은 "인문/역사·문화/과학/정치·사회/예술·대중문화" 중 하나로 적어주세요(비슷하게만 적어도 자동으로 매칭돼요). 헤더 행(열 이름이 그대로 적힌 첫 줄)이 섞여 있어도 자동으로 무시돼요.'));
    var bulkTa = document.createElement('textarea'); bulkTa.rows=5; bulkTa.style.width='100%'; bulkTa.style.boxSizing='border-box'; bulkTa.style.margin='0 12px'; bulkTa.style.width='calc(100% - 24px)';
    bulkTa.placeholder='9791141691998\tS000000479333\t도서명\t저자명\t출판사명\t인문';
    bulkCard.appendChild(bulkTa);
    var bulkMsg = hint(''); bulkMsg.style.margin='6px 12px 0';
    bulkCard.appendChild(bulkMsg);
    var bulkBtn = document.createElement('button'); bulkBtn.type='button'; bulkBtn.className='btn ghost';
    bulkBtn.textContent='표 내용 맨 위에 일괄 추가'; bulkBtn.style.margin='8px 12px 10px';
    bulkBtn.addEventListener('click', function(){
      var catMap = {};
      (DATA.cats||[]).forEach(function(c){
        if(c[0]==='all') return;
        catMap[c[1]] = c[0];
        catMap[c[1].replace(/[\s·\/]/g,'')] = c[0];
      });
      var lines = bulkTa.value.split(/\r?\n/).map(function(l){return l.replace(/\s+$/,'')}).filter(function(l){return l.trim()!==''});
      var newIds = [];
      lines.forEach(function(line){
        var cells = line.indexOf('\t')>=0 ? line.split('\t') : line.split(',');
        cells = cells.map(function(c){return (c==null?'':String(c)).trim()});
        if(/^isbn$/i.test(cells[0]||'')) return; // 헤더 행 무시
        var isbn=cells[0]||'', pid=cells[1]||'', t=cells[2]||'', author=cells[3]||'', publisher=cells[4]||'', catRaw=(cells[5]||'').trim();
        if(!isbn && !pid && !t) return;
        var cat = catMap[catRaw] || catMap[catRaw.replace(/[\s·\/]/g,'')] || (catOptions()[0]&&catOptions()[0].value) || 'h';
        var firstMd = Object.keys(DATA.mds||{})[0] || 'h';
        var id = nextBookId();
        var nb = makeBlankBook(id, cat, firstMd);
        nb.isbn=isbn; nb.pid=pid; nb.t=t; nb.author=author; nb.publisher=publisher;
        if(!DATA.books) DATA.books = [];
        DATA.books.push(nb);
        newIds.push(id);
      });
      if(newIds.length){
        var arr = pget('today');
        if(!Array.isArray(arr)){ arr=[]; pset('today', arr); }
        for(var i=newIds.length-1;i>=0;i--) arr.unshift(newIds[i]);
        bulkTa.value='';
        bulkMsg.textContent=newIds.length+'권을 맨 위에 추가했어요.';
        renderBooks(); scheduleRender(true);
      }else{
        bulkMsg.textContent='추가할 수 있는 행을 찾지 못했어요. 탭(또는 쉼표)으로 구분된 ISBN·도서코드·도서명·저자명·출판사명·분야명 순서인지 확인해주세요.';
      }
    });
    bulkCard.appendChild(bulkBtn);
    container.appendChild(bulkCard);

    var listWrap = document.createElement('div');
    container.appendChild(listWrap);

    function renderBooks(){
      listWrap.innerHTML = '';
      (pget('today')||[]).forEach(function(bid, bi){
        var b = bookById(bid); if(!b) return;
        var c = itemCard('도서 '+(bi+1));
        var ip = 'books.'+bookIndexPath(bid);
        c.appendChild(tokenColorField(ip+'.todayBg', '카드 배경색 (기본값: 배경1)', true));
        c.appendChild(textField(ip+'.isbn', 'ISBN'));
        c.appendChild(textField(ip+'.pid', '도서코드'));
        c.appendChild(textField(ip+'.t', '도서명'));
        c.appendChild(textField(ip+'.author', '저자명'));
        c.appendChild(textField(ip+'.publisher', '출판사명'));
        c.appendChild(selectField(ip+'.cat', '분야명', catOptions(), false));
        c.appendChild(textField(ip+'.img', '표지 이미지 URL (비우면 ISBN 기준으로 자동 생성)'));
        c.appendChild(textField(ip+'.linkUrl', '표지 클릭 링크 URL (비우면 도서코드 기준으로 자동 생성)'));
        c.appendChild(textField(ip+'.todayTitle1', '영역4_콘텐츠_타이틀1 (비우면 도서명과 동일하게 표시)'));
        c.appendChild(textField(ip+'.todayTitle2', '영역4_콘텐츠_타이틀2 (비우면 "저자명 ｜ 출판사명"으로 자동 표시)'));
        c.appendChild(textField(ip+'.date', '선정일 (예: 12.1)'));
        c.appendChild(textField(ip+'.td', '설명', true));
        var delBtn = document.createElement('button'); delBtn.type='button'; delBtn.className='btn ghost';
        delBtn.textContent='이 도서 카드 제외'; delBtn.style.margin='0 12px 10px';
        delBtn.addEventListener('click', function(){
          var arr = pget('today');
          var idx = arr.indexOf(bid); if(idx>=0) arr.splice(idx,1);
          renderBooks(); scheduleRender(true);
        });
        c.appendChild(delBtn);
        listWrap.appendChild(c);
      });
    }
    renderBooks();

    var addBtn = document.createElement('button'); addBtn.type='button'; addBtn.className='btn ghost';
    addBtn.textContent='+ 도서 카드 추가'; addBtn.style.margin='4px 12px 10px';
    addBtn.addEventListener('click', function(){
      var id = nextBookId();
      var firstCat = (catOptions()[0] && catOptions()[0].value) || 'h';
      var firstMd = Object.keys(DATA.mds||{})[0] || 'h';
      var newBook = makeBlankBook(id, firstCat, firstMd);
      if(!DATA.books) DATA.books = [];
      DATA.books.push(newBook);
      var arr = pget('today');
      if(!Array.isArray(arr)){ arr=[]; pset('today', arr); }
      arr.push(id);
      renderBooks(); scheduleRender(true);
    });
    container.appendChild(addBtn);
  }

  /* ---------- 영역5: 리크루팅(job card) ---------- */
  function buildSecretSection(container){
    container.appendChild(headerEditor('secret','타이틀'));

    var colorCard = itemCard('배경색 (진한 부분 / 연한 부분)');
    colorCard.appendChild(hint('진한 부분은 위쪽 소개 영역, 연한 부분은 그 아래 안내 목록·안내사항 영역이에요.'));
    colorCard.appendChild(tokenColorField('secretDarkBg', '진한 부분 배경 (기본값: 강조1)', true));
    colorCard.appendChild(tokenColorField('secretDarkInk', '진한 부분 글자색 (기본값: 텍스트4)', true));
    colorCard.appendChild(tokenColorField('secretLightBg', '연한 부분 배경 (기본값: 배경1)', true));
    colorCard.appendChild(tokenColorField('secretLightInk', '연한 부분 글자색 (기본값: 텍스트2)', true));
    container.appendChild(colorCard);

    var jc = itemCard('모집요강 카드');
    jc.appendChild(textField('job.badge', '배지 텍스트'));
    jc.appendChild(textField('job.headline', '헤드라인 (줄바꿈 가능)', true));
    jc.appendChild(textField('job.lead', '리드 문구', true));
    container.appendChild(jc);
    (pget('job.rows')||[]).forEach(function(_, ri){
      var r = itemCard('안내 행 '+(ri+1));
      r.appendChild(textField('job.rows['+ri+'].dt', '라벨'));
      r.appendChild(textField('job.rows['+ri+'].dd', '내용', true));
      container.appendChild(r);
    });
    var tb = itemCard('레트로 탭 (하단 4칸 반복 문구)');
    tb.appendChild(textField('job.tabText', '문구 (줄바꿈 가능)', true));
    container.appendChild(tb);

    var nc = itemCard('안내사항');
    nc.appendChild(hint('줄바꿈으로 구분해서 자유롭게 작성하세요. 번호나 기호(·, 1. 등)를 쓰고 싶으면 직접 입력하면 돼요.'));
    nc.appendChild(textField('job.noticeText', '내용', true));
    container.appendChild(nc);
  }

  var SECTION_LABELS = {md:'영역1 · MD 소개', promo:'영역2 · 프로젝트', read:'영역3 · 읽고 있는 책', today:'영역4 · 오늘의 책', secret:'영역5 · 리크루팅'};
  var SECTION_BUILDERS = {md:buildMdSection, promo:buildPromoSection, read:buildReadSection, today:buildTodaySection, secret:buildSecretSection};

  function buildDesignMaster(){
    var g = group('디자인 마스터 — 타이포그래피', false);
    g.appendChild(hint('지금 보고 있는 화면(' + (state.device==='web'?'웹':'모바일') + ') 기준이에요. 웹/모바일은 사이즈·두께를 서로 다르게 가질 수 있어요(화면을 전환하면 그 화면의 값이 보여요). 텍스트 컬러는 사이즈/두께와 분리해서 아래 "컬러 팔레트"의 텍스트1~4에서 따로 관리해요(같은 글자인데 사이즈 기준과 컬러 기준이 서로 다른 경우가 있어서 헷갈리지 않도록 나눴어요).'));
    [['h1','제목1'],['h2','제목2'],['b1','본문1'],['b2','본문2'],['b3','본문3']].forEach(function(pair){
      var key=pair[0], label=pair[1];
      var sub = group(label, false);
      sub.appendChild(numberField('design.type.'+key+'.size', '사이즈', 'px'));
      sub.appendChild(weightSelect('design.type.'+key+'.weight', '두께'));
      g.appendChild(sub);
    });
    host.appendChild(g);

    var g2 = group('디자인 마스터 — 컬러 팔레트', false);
    [['bg1','배경1'],['bg2','배경2'],['bg3','배경3'],
     ['hl1','하이라이트1'],['hl2','하이라이트2'],['hl3','하이라이트3'],
     ['ac1','강조1'],['ac2','강조2'],['ac3','강조3'],
     ['btn1','버튼1'],['btn2','버튼2'],['btn3','버튼3'],
     ['text1','텍스트1'],['text2','텍스트2'],['text3','텍스트3'],['text4','텍스트4']
    ].forEach(function(pair){
      g2.appendChild(colorHexField('design.tokens.'+pair[0], pair[1]));
    });
    host.appendChild(g2);
  }

  function buildSections(){
    var g = group('콘텐츠 영역 관리', true);
    g.appendChild(hint('각 영역을 "편집"으로 연 다음, 그 영역 안의 [이 영역 웹에 적용]/[이 영역 모바일에 적용] 버튼으로 해당 영역의 콘텐츠만 다른 화면에 복사할 수 있어요(전체가 아니라 그 영역만 적용되므로 다른 영역에 입력해둔 내용은 안전합니다). 색상 팔레트와 영역 on-off/순서는 원래부터 웹·모바일이 함께 씁니다.'));

    var listWrap = document.createElement('div');
    g.appendChild(listWrap);
    var detailWrap = document.createElement('div');
    g.appendChild(detailWrap);

    function renderList(){
      listWrap.innerHTML = '';
      (DATA.sections||[]).forEach(function(s, i){
        var r = document.createElement('div'); r.className='secrow';
        var cb = document.createElement('input'); cb.type='checkbox'; cb.checked = !!s.on;
        cb.addEventListener('change', function(){ s.on = cb.checked; scheduleRender(true); });
        r.appendChild(cb);
        var nm = document.createElement('div'); nm.className='nm'; nm.textContent = SECTION_LABELS[s.id]||s.id; r.appendChild(nm);
        var up = document.createElement('button'); up.type='button'; up.textContent='▲';
        up.disabled = i===0;
        up.addEventListener('click', function(){
          var arr=DATA.sections; var tmp=arr[i-1]; arr[i-1]=arr[i]; arr[i]=tmp;
          renderList(); scheduleRender(true);
        });
        r.appendChild(up);
        var down = document.createElement('button'); down.type='button'; down.textContent='▼';
        down.disabled = i===(DATA.sections.length-1);
        down.addEventListener('click', function(){
          var arr=DATA.sections; var tmp=arr[i+1]; arr[i+1]=arr[i]; arr[i]=tmp;
          renderList(); scheduleRender(true);
        });
        r.appendChild(down);
        var edit = document.createElement('button'); edit.type='button'; edit.textContent='편집';
        edit.addEventListener('click', function(){ renderDetail(s.id); });
        r.appendChild(edit);
        listWrap.appendChild(r);
      });
    }
    function renderDetail(secId){
      detailWrap.innerHTML = '';
      var box = group(SECTION_LABELS[secId]+' 상세 편집', true);
      var applyRow = document.createElement('div'); applyRow.className='row';
      var bW = document.createElement('button'); bW.type='button'; bW.className='btn ghost'; bW.textContent='이 영역 웹에 적용';
      var bM = document.createElement('button'); bM.type='button'; bM.className='btn ghost'; bM.textContent='이 영역 모바일에 적용';
      bW.style.marginRight = '8px';
      bW.disabled = state.device==='web';
      bM.disabled = state.device==='mobile';
      bW.addEventListener('click', function(){ applySectionTo(secId,'web'); });
      bM.addEventListener('click', function(){ applySectionTo(secId,'mobile'); });
      applyRow.appendChild(bW); applyRow.appendChild(bM);
      box.appendChild(applyRow);
      SECTION_BUILDERS[secId](box);
      detailWrap.appendChild(box);
    }
    renderList();
    host.appendChild(g);
  }

  function buildPanel(){
    host = document.getElementById('controls');
    host.innerHTML = '';
    buildDesignMaster();
    buildSections();
    if(host.firstElementChild) host.firstElementChild.open = true;
  }

  document.getElementById('tabWeb').addEventListener('click', function(){ switchDevice('web'); });
  document.getElementById('tabMobile').addEventListener('click', function(){ switchDevice('mobile'); });
  document.getElementById('btnExport').addEventListener('click', function(){ exportDevice(state.device); });
  document.getElementById('btnCopy').addEventListener('click', function(){ copyDeviceHtml(state.device); });
  document.getElementById('btnReset').addEventListener('click', function(){
    if(confirm('모든 수정 내용을 초기화할까요? (웹/모바일 모두 초기화됩니다)')){
      SHARED = pickShared(extractData(TPL.web));
      CONTENT = {
        web: stripShared(extractData(TPL.web)),
        mobile: stripShared(extractData(TPL.mobile))
      };
      CAT_OPTIONS = null;
      refreshActiveData();
      buildPanel();
      scheduleRender(true);
    }
  });

  buildPanel();
  makeFrame('web');
  makeFrame('mobile');
  scheduleRender(true);
})();
</script>
</body>
</html>
"""

ADMIN_HTML = ADMIN_HTML.replace('__TPL_WEB__', TPL_WEB).replace('__TPL_MOBILE__', TPL_MOBILE)
open('admin.html', 'w', encoding='utf-8').write(ADMIN_HTML)
print('wrote admin.html,', len(ADMIN_HTML), 'bytes')
