#!/usr/bin/env python3
"""Builds admin.html by embedding web.html / mobile.html as safe JS string literals
inside a control-panel page that lets the user edit text, photos, colors and sizes,
then export a new web.html / mobile.html."""
import json, re

def load_as_js_literal(path):
    text = open(path, encoding='utf-8').read()
    js = json.dumps(text, ensure_ascii=False)
    # Break up any literal "</script" sequence so it can't terminate our wrapping <script> tag.
    js = re.sub(r'</(script)', r'<\\/\1', js, flags=re.IGNORECASE)
    return js

TPL_WEB = load_as_js_literal('web.html')
TPL_MOBILE = load_as_js_literal('mobile.html')

ADMIN_HTML = """<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>비문학 MD 관리도구</title>
<style>
:root{--bg:#F4F6FB;--panel:#FFFFFF;--line:#E3E8F2;--ink:#16213B;--ink-2:#5B6782;--accent:#2F6FED;--accent-ink:#FFFFFF}
*{box-sizing:border-box}
body{margin:0;font-family:'Noto Sans KR','Apple SD Gothic Neo','Malgun Gothic',sans-serif;background:var(--bg);color:var(--ink)}
header.top{display:flex;align-items:center;gap:14px;padding:12px 18px;background:var(--panel);border-bottom:1px solid var(--line);position:sticky;top:0;z-index:20;flex-wrap:wrap}
header.top h1{font-size:16px;margin:0;white-space:nowrap}
.devtabs{display:flex;border:1px solid var(--line);border-radius:10px;overflow:hidden}
.devtabs button{border:0;background:var(--panel);color:var(--ink-2);font:inherit;font-weight:700;font-size:13px;padding:8px 16px;cursor:pointer}
.devtabs button.active{background:var(--accent);color:var(--accent-ink)}
.spacer{flex:1}
.btn{border:0;border-radius:8px;padding:9px 16px;font:inherit;font-weight:700;font-size:13px;cursor:pointer}
.btn.primary{background:var(--accent);color:var(--accent-ink)}
.btn.ghost{background:#fff;border:1px solid var(--line);color:var(--ink-2)}
main{display:flex;gap:0;align-items:flex-start}
#panel{width:380px;flex:none;max-height:calc(100vh - 56px);overflow-y:auto;background:var(--panel);border-right:1px solid var(--line);padding:14px 16px 60px}
#previewWrap{flex:1;min-width:0;padding:22px;display:flex;justify-content:center}
#previewHost{position:relative;width:100%;max-width:1180px}
.preview-frame{width:100%;border:1px solid var(--line);border-radius:14px;background:#fff;box-shadow:0 10px 30px rgba(16,30,70,.08)}
.preview-frame.mobileframe{max-width:420px;margin:0 auto;display:block;height:850px}
.preview-frame.webframe{height:1600px}
details.group{border:1px solid var(--line);border-radius:10px;margin-bottom:10px;background:#FBFCFF}
details.group>summary{cursor:pointer;padding:10px 12px;font-weight:700;font-size:13.5px;list-style:none}
details.group>summary::-webkit-details-marker{display:none}
details.group>summary::before{content:'▸ ';color:var(--accent)}
details.group[open]>summary::before{content:'▾ '}
.row{display:flex;align-items:center;gap:8px;padding:6px 12px}
.row label{flex:1;font-size:12.5px;color:var(--ink-2)}
.row input[type=color]{width:34px;height:28px;border:1px solid var(--line);border-radius:6px;padding:0;background:none}
.row input[type=range]{width:110px}
.row input[type=text]{width:110px;font-size:12px;padding:4px 6px;border:1px solid var(--line);border-radius:6px}
.row .val{width:40px;font-size:11px;color:var(--ink-2);text-align:right}
.hint{font-size:11px;color:#97A0B8;padding:0 12px 8px}
.guide{background:#FFF7E6;border:1px solid #F4DFA0;border-radius:10px;padding:12px 14px;font-size:12.5px;line-height:1.7;color:#6B5312;margin-bottom:14px}
.guide b{display:block;margin-bottom:4px;color:#7A4B12}
.content-field{padding:6px 12px}
.content-field label{display:block;font-size:12px;color:var(--ink-2);margin-bottom:4px}
.content-field input[type=text]{width:100%;font-size:12.5px;padding:6px 8px;border:1px solid var(--line);border-radius:6px}
footer.note{font-size:11.5px;color:#97A0B8;padding:10px 16px 30px}
@media(max-width:980px){
  main{flex-direction:column}
  #panel{width:100%;max-height:none;border-right:0;border-bottom:1px solid var(--line)}
  #previewWrap{width:100%}
}
</style>
</head>
<body>
<header class="top">
  <h1>📚 비문학 MD 관리도구</h1>
  <div class="devtabs">
    <button type="button" id="tabWeb" class="active">웹</button>
    <button type="button" id="tabMobile">모바일</button>
  </div>
  <div class="spacer"></div>
  <button type="button" class="btn ghost" id="btnReset">이 화면 초기화</button>
  <button type="button" class="btn primary" id="btnExport">HTML 다운로드</button>
</header>
<main>
  <div id="panel">
    <div class="guide">
      <b>사용법</b>
      미리보기 화면에서 글자를 직접 클릭해 수정하고, 사진 위에 마우스를 올려 "📷 사진 변경"이 보이면 클릭해서 새 이미지로 바꿀 수 있어요.
      아래 패널에서는 각 요소의 배경색·글자색·크기를 따로 지정할 수 있습니다. 완료되면 위의 "HTML 다운로드" 버튼으로 최종 파일을 받으세요.
      (웹 화면은 web.html과 index.html 두 파일에 동일하게 쓰이니, 받은 파일을 두 이름 모두로 저장해 주세요.)
    </div>
    <div class="content-field">
      <label>페이지 제목 (브라우저 탭에 표시)</label>
      <input type="text" id="pageTitleInput">
    </div>
    <div id="controls"></div>
  </div>
  <div id="previewWrap"><div id="previewHost"></div></div>
</main>
<footer class="note">이 관리도구는 브라우저 안에서만 동작하며, 편집 중인 내용은 저장을 누르기 전까지는 어디에도 전송되지 않습니다.</footer>

<script id="tpl-web" type="application/json">__TPL_WEB__</script>
<script id="tpl-mobile" type="application/json">__TPL_MOBILE__</script>

<script>
(function(){
  var TPL = {
    web: JSON.parse(document.getElementById('tpl-web').textContent),
    mobile: JSON.parse(document.getElementById('tpl-mobile').textContent)
  };

  var CONTROLS = [
    {group:'헤더', items:[
      {v:'--hero-bg', l:'헤더 배경색', t:'color'},
      {v:'--hero-ratio', l:'헤더 비율 (가로/세로)', t:'text', hint:'예: 1/1, 16/9, 32/7'},
      {v:'--hero-radius', l:'헤더 모서리', t:'text', hint:'예: 0 0 28px 28px'}
    ]},
    {group:'MD 소개 카드', items:[
      {v:'--md-bg-h', l:'인문 MD 배경색', t:'color'},
      {v:'--md-ink-h', l:'인문 MD 글자색', t:'color'},
      {v:'--md-bg-p', l:'정치사회 MD 배경색', t:'color'},
      {v:'--md-ink-p', l:'정치사회 MD 글자색', t:'color'},
      {v:'--md-bg-s', l:'과학 MD 배경색', t:'color'},
      {v:'--md-ink-s', l:'과학 MD 글자색', t:'color'},
      {v:'--hist-bg', l:'역사 MD 배경색', t:'color'},
      {v:'--hist-ink', l:'역사 MD 글자색', t:'color'},
      {v:'--md-radius', l:'카드 모서리', t:'range', min:0,max:40,unit:'px'},
      {v:'--md-gap', l:'카드 간격', t:'range', min:0,max:30,unit:'px'},
      {v:'--md-avatar', l:'아바타 크기', t:'range', min:40,max:110,unit:'px'},
      {v:'--md-title-size', l:'이름 글자 크기', t:'range', min:10,max:22,step:0.5,unit:'px'},
      {v:'--md-desc-size', l:'소개 글자 크기', t:'range', min:9,max:18,step:0.5,unit:'px'}
    ]},
    {group:'프로모션', items:[
      {v:'--promo-bg', l:'배경색', t:'color'},
      {v:'--promo-title', l:'제목 글자색', t:'color'}
    ]},
    {group:'손글씨 메모', items:[
      {v:'--note', l:'메모지 배경색', t:'color'},
      {v:'--note-ink', l:'메모 글자색', t:'color'},
      {v:'--note-font-size', l:'글자 크기', t:'range', min:11,max:24,unit:'px'},
      {v:'--note-radius', l:'모서리', t:'text', hint:'예: 4px 4px 18px 4px'}
    ]},
    {group:'굿즈 카드', items:[
      {v:'--goods-card-bg', l:'카드 배경색', t:'color'}
    ]},
    {group:'먼저 읽은 책', items:[
      {v:'--read-card-bg', l:'카드 배경색', t:'color'},
      {v:'--read-border', l:'카드 테두리색', t:'color'},
      {v:'--rcover-w', l:'표지 크기', t:'text', hint:'모바일은 %, 웹은 px 권장 (예: 42%, 300px)'},
      {v:'--read-title-size', l:'제목 글자 크기', t:'range', min:12,max:26,unit:'px'},
      {v:'--read-desc-size', l:'해제 글자 크기', t:'range', min:10,max:18,unit:'px'},
      {v:'--btn-bg', l:'버튼 배경색', t:'color'},
      {v:'--btn-ink', l:'버튼 글자색', t:'color'}
    ]},
    {group:'오늘의 책', items:[
      {v:'--today-card-bg', l:'카드 배경색', t:'color'},
      {v:'--today-cols', l:'한 줄에 보일 카드 수', t:'range', min:1,max:4,step:1,unit:''},
      {v:'--today-title-size', l:'제목 글자 크기', t:'range', min:11,max:18,unit:'px'},
      {v:'--today-desc-size', l:'설명 글자 크기', t:'range', min:9,max:16,unit:'px'},
      {v:'--tab-active-bg', l:'선택된 탭 배경색', t:'color'},
      {v:'--tab-active-ink', l:'선택된 탭 글자색', t:'color'}
    ]},
    {group:'시크릿 영역', items:[
      {v:'--secret-bg1', l:'배경 그라디언트 1', t:'color'},
      {v:'--secret-bg2', l:'배경 그라디언트 2', t:'color'},
      {v:'--secret-ink', l:'글자색', t:'color'},
      {v:'--secret-btn-bg', l:'버튼 배경색', t:'color'},
      {v:'--secret-btn-ink', l:'버튼 글자색', t:'color'},
      {v:'--secret-radius', l:'모서리', t:'range', min:0,max:40,unit:'px'}
    ]},
    {group:'안내사항 아코디언', items:[
      {v:'--info-bg', l:'배경색', t:'color'},
      {v:'--info-ink', l:'글자색', t:'color'}
    ]},
    {group:'전체 공통 톤', items:[
      {v:'--bg', l:'페이지 배경', t:'color'},
      {v:'--ink', l:'기본 글자색', t:'color'},
      {v:'--ink-2', l:'보조 글자색', t:'color'},
      {v:'--blue', l:'포인트 색상', t:'color'},
      {v:'--blue-deep', l:'진한 포인트 색상', t:'color'},
      {v:'--line', l:'테두리/구분선 색상', t:'color'}
    ]}
  ];

  var state = {device:'web', docs:{}, overrides:{web:{}, mobile:{}}, titleOverride:{web:null, mobile:null}};
  var inputsByVar = {};

  function toHex(c){
    c = (c||'').trim();
    if(c[0]==='#') return c.length===4 ? '#'+[...c.slice(1)].map(function(x){return x+x}).join('') : c.slice(0,7);
    var m = c.match(/rgba?\\((\\d+)[,\\s]+(\\d+)[,\\s]+(\\d+)/);
    if(!m) return '#000000';
    return '#'+[1,2,3].map(function(i){return (+m[i]).toString(16).padStart(2,'0')}).join('');
  }

  function buildPanel(){
    var host = document.getElementById('controls');
    host.innerHTML = '';
    CONTROLS.forEach(function(g){
      var det = document.createElement('details');
      det.className = 'group';
      var sum = document.createElement('summary'); sum.textContent = g.group; det.appendChild(sum);
      g.items.forEach(function(item){
        var row = document.createElement('div'); row.className = 'row';
        var label = document.createElement('label'); label.textContent = item.l; row.appendChild(label);
        var input;
        if(item.t === 'color'){
          input = document.createElement('input'); input.type = 'color';
        } else if(item.t === 'range'){
          input = document.createElement('input'); input.type = 'range';
          input.min = item.min; input.max = item.max; input.step = item.step || 1;
        } else {
          input = document.createElement('input'); input.type = 'text';
        }
        input.dataset.var = item.v; input.dataset.unit = (item.unit===undefined?'':item.unit);
        input.addEventListener('input', function(){
          var raw = input.value;
          var out = item.t === 'range' ? (raw + (input.dataset.unit||'')) : raw;
          setVar(state.device, item.v, out);
          if(item.t === 'range' && valEl) valEl.textContent = raw + (input.dataset.unit||'');
        });
        row.appendChild(input);
        var valEl = null;
        if(item.t === 'range'){ valEl = document.createElement('span'); valEl.className = 'val'; row.appendChild(valEl); }
        det.appendChild(row);
        if(item.hint){ var hint = document.createElement('div'); hint.className = 'hint'; hint.textContent = item.hint; det.appendChild(hint); }
        inputsByVar[item.v] = inputsByVar[item.v] || [];
        inputsByVar[item.v].push({input:input, valEl:valEl, type:item.t});
      });
      host.appendChild(det);
    });
    if(host.firstElementChild) host.firstElementChild.open = true;
  }

  function getVar(doc, name){
    return getComputedStyle(doc.documentElement).getPropertyValue(name).trim();
  }
  function setVar(device, name, value){
    var d = state.docs[device];
    if(!d || !d.doc) return;
    d.doc.documentElement.style.setProperty(name, value);
    state.overrides[device][name] = value;
  }

  function populateControls(){
    var d = state.docs[state.device];
    if(!d || !d.doc) return;
    Object.keys(inputsByVar).forEach(function(name){
      var raw = getVar(d.doc, name);
      inputsByVar[name].forEach(function(entry){
        if(entry.type === 'color'){
          entry.input.value = toHex(raw);
        } else if(entry.type === 'range'){
          var num = parseFloat(raw) || 0;
          entry.input.value = num;
          if(entry.valEl) entry.valEl.textContent = num + (entry.input.dataset.unit||'');
        } else {
          entry.input.value = raw;
        }
      });
    });
    var titleInput = document.getElementById('pageTitleInput');
    if(titleInput) titleInput.value = d.doc.title || '';
  }

  function makeFrame(device){
    var ifr = document.createElement('iframe');
    ifr.className = 'preview-frame ' + (device==='mobile' ? 'mobileframe' : 'webframe');
    ifr.style.display = device === state.device ? '' : 'none';
    document.getElementById('previewHost').appendChild(ifr);
    ifr.srcdoc = TPL[device];
    ifr.addEventListener('load', function(){ onFrameLoad(device, ifr); });
    return ifr;
  }

  function onFrameLoad(device, ifr){
    state.docs[device] = {iframe: ifr, doc: ifr.contentDocument};
    injectEditing(device, ifr.contentDocument, ifr.contentWindow);
    // re-apply any overrides already set (e.g. after a manual reset+rebuild)
    Object.keys(state.overrides[device]).forEach(function(name){
      ifr.contentDocument.documentElement.style.setProperty(name, state.overrides[device][name]);
    });
    if(device === state.device) populateControls();
  }

  function injectEditing(device, doc, win){
    var style = doc.createElement('style');
    style.textContent =
      '[data-editable]{outline:1px dashed transparent;cursor:text;border-radius:3px}'+
      '[data-editable]:hover{outline-color:#2F6FED}'+
      '[data-editable]:focus{outline:2px solid #2F6FED;outline-offset:1px}'+
      '[data-photo]{cursor:pointer;position:relative}'+
      '[data-photo]::after{content:"📷 사진 변경";position:absolute;inset:0;display:flex;align-items:center;justify-content:center;'+
      'background:rgba(10,20,40,.5);color:#fff;font-size:12px;font-weight:700;opacity:0;transition:opacity .15s;pointer-events:none;z-index:6;text-align:center}'+
      '[data-photo]:hover::after{opacity:1}';
    doc.head.appendChild(style);

    var editableSelectors = [
      '#md h2','#promo h2','#read h2','#today h2','.secret h2',
      '#promo .sub','#read .sub',
      '#mdGrid .mdcard .av','#mdGrid .mdcard b','#mdGrid .mdcard p',
      '#promoMain .tile b','#promoMain .tile p',
      '#notesBox .nt small','#notesBox .nt .msg',
      '#goodsBox .gcard .gb b','#goodsBox .gcard .gb p',
      '#readList .rinfo h3','#readList .au','#readList .rbody',
      '#todayPager .cbody h3','#todayPager .cbody p',
      '.secret .sub','.secret .btn',
      '#infoBody p'
    ];
    editableSelectors.forEach(function(sel){
      doc.querySelectorAll(sel).forEach(function(el){
        el.setAttribute('contenteditable','true');
        el.setAttribute('data-editable','1');
      });
    });

    doc.querySelectorAll('a').forEach(function(a){ a.addEventListener('click', function(e){ e.preventDefault(); }); });

    var fileInput = doc.createElement('input');
    fileInput.type = 'file'; fileInput.accept = 'image/*'; fileInput.style.display = 'none';
    doc.body.appendChild(fileInput);
    var activeTarget = null;
    fileInput.addEventListener('change', function(){
      var f = fileInput.files[0];
      if(!f || !activeTarget) return;
      var reader = new FileReader();
      reader.onload = function(){ applyPhoto(device, activeTarget, reader.result); };
      reader.readAsDataURL(f);
      fileInput.value = '';
    });
    function bindPhoto(el, kind, extra){
      if(!el) return;
      el.setAttribute('data-photo','1');
      el.addEventListener('click', function(ev){
        ev.preventDefault(); ev.stopPropagation();
        activeTarget = {kind:kind, el:el, extra:extra};
        fileInput.click();
      });
    }
    bindPhoto(doc.getElementById('hero'), 'hero');
    bindPhoto(doc.getElementById('promoMain'), 'promo');
    doc.querySelectorAll('#goodsBox .gcard .sq').forEach(function(el){
      bindPhoto(el, 'goods', el.getAttribute('data-goods-index'));
    });
    doc.querySelectorAll('[data-book-id]').forEach(function(el){
      bindPhoto(el, 'book', el.getAttribute('data-book-id'));
    });

    var tabsBox = doc.getElementById('todayTabs');
    if(tabsBox){
      tabsBox.addEventListener('click', function(){ scrapeTodayCards(doc, win); }, true);
    }
  }

  function applyPhoto(device, target, dataUrl){
    var d = state.docs[device];
    var win = d.iframe.contentWindow, doc = d.doc;
    var DATA = win.__SITE__.DATA, BOOKS = win.__SITE__.BOOKS;
    if(target.kind === 'hero'){
      var hero = doc.getElementById('hero');
      hero.innerHTML = '';
      var him = new Image(); him.src = dataUrl; him.alt = '헤더 이미지';
      him.style.cssText = 'width:100%;height:100%;object-fit:cover;display:block';
      hero.appendChild(him);
      DATA.heroImg = dataUrl;
    } else if(target.kind === 'promo'){
      var im1 = doc.querySelector('#promoMain img');
      if(!im1){ im1 = new Image(); doc.getElementById('promoMain').appendChild(im1); }
      im1.src = dataUrl;
      DATA.promo.img = dataUrl;
    } else if(target.kind === 'goods'){
      var sq = target.el, im2 = sq.querySelector('img');
      if(!im2){ im2 = new Image(); sq.appendChild(im2); }
      im2.src = dataUrl;
      if(DATA.goods[target.extra]) DATA.goods[target.extra][1] = dataUrl;
    } else if(target.kind === 'book'){
      var bid = target.extra;
      doc.querySelectorAll('[data-book-id="'+bid+'"]').forEach(function(wrap){
        var im3 = wrap.querySelector('img');
        if(!im3){ im3 = new Image(); wrap.appendChild(im3); }
        im3.src = dataUrl;
      });
      var b = BOOKS.filter(function(x){return x.id===bid})[0];
      if(b) b.img = dataUrl;
    }
  }

  function scrapeTodayCards(doc, win){
    var BOOKS = win.__SITE__.BOOKS;
    doc.querySelectorAll('#todayPager .card[data-book-id]').forEach(function(card){
      var bid = card.getAttribute('data-book-id');
      var b = BOOKS.filter(function(x){return x.id===bid})[0];
      if(!b) return;
      var h3 = card.querySelector('.cbody h3'); if(h3) b.t = h3.textContent.trim();
      var p = card.querySelector('.cbody p'); if(p) b.td = p.textContent.trim();
    });
  }

  function scrapeAllToData(doc, win){
    var DATA = win.__SITE__.DATA, BOOKS = win.__SITE__.BOOKS;
    var mdKeys = ['h','p','s','c'];
    doc.querySelectorAll('#mdGrid .mdcard').forEach(function(card, i){
      var k = mdKeys[i]; if(!k || !DATA.mds[k]) return;
      var av = card.querySelector('.av'), b = card.querySelector('b'), p = card.querySelector('p');
      if(av) DATA.mds[k].e = av.textContent.trim();
      if(b) DATA.mds[k].n = b.textContent.trim();
      if(p) DATA.mds[k].line = p.textContent.trim();
    });
    var ptile = doc.querySelector('#promoMain .tile');
    if(ptile){
      var pb = ptile.querySelector('b'); if(pb) DATA.promo.t = pb.textContent.trim();
      var pp = ptile.querySelector('p'); if(pp) DATA.promo.d = pp.textContent.trim();
    }
    doc.querySelectorAll('#notesBox .nt').forEach(function(nt, i){
      if(!DATA.notes[i]) return;
      var sm = nt.querySelector('small'); if(sm) DATA.notes[i][0] = sm.textContent.trim();
      var msg = nt.querySelector('.msg'); if(msg) DATA.notes[i][1] = msg.textContent.trim();
    });
    doc.querySelectorAll('#goodsBox .gcard').forEach(function(g, i){
      if(!DATA.goods[i]) return;
      var nameEl = g.querySelector('.gb b'), descEl = g.querySelector('.gb p');
      if(nameEl) DATA.goods[i][0] = nameEl.textContent.trim();
      if(descEl) DATA.goods[i][2] = descEl.textContent.trim();
    });
    doc.querySelectorAll('#readList .rd[data-book-id]').forEach(function(rd){
      var bid = rd.getAttribute('data-book-id');
      var b = BOOKS.filter(function(x){return x.id===bid})[0]; if(!b) return;
      var h3 = rd.querySelector('.rinfo h3'); if(h3) b.t = h3.textContent.trim();
      var au = rd.querySelector('.au'); if(au) b.author = au.textContent.trim();
      var rb = rd.querySelector('.rbody'); if(rb) b.desc = rb.textContent.trim();
    });
    scrapeTodayCards(doc, win);
  }

  function applyStaticTextEdits(freshDoc, doc){
    ['#md h2','#promo h2','#read h2','#today h2','.secret h2','.secret .sub','.secret .btn','#promo .sub','#read .sub'].forEach(function(sel){
      var liveEl = doc.querySelector(sel), freshEl = freshDoc.querySelector(sel);
      if(liveEl && freshEl) freshEl.innerHTML = liveEl.innerHTML;
    });
    var liveHref = doc.querySelector('.secret .btn');
    var freshHref = freshDoc.querySelector('.secret .btn');
    if(liveHref && freshHref && liveHref.getAttribute('href')) freshHref.setAttribute('href', liveHref.getAttribute('href'));
    var liveInfo = doc.querySelectorAll('#infoBody p');
    var freshInfo = freshDoc.querySelectorAll('#infoBody p');
    liveInfo.forEach(function(p, i){ if(freshInfo[i]) freshInfo[i].innerHTML = p.innerHTML; });
  }

  function downloadFile(content, filename){
    var blob = new Blob([content], {type:'text/html;charset=utf-8'});
    var a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = filename;
    document.body.appendChild(a); a.click();
    setTimeout(function(){ a.remove(); URL.revokeObjectURL(a.href); }, 1000);
  }

  function exportDevice(device){
    var d = state.docs[device];
    if(!d || !d.doc) return;
    var win = d.iframe.contentWindow, doc = d.doc;
    scrapeAllToData(doc, win);
    var updatedJson = JSON.stringify(win.__SITE__.DATA, null, 2);

    var freshDoc = new DOMParser().parseFromString(TPL[device], 'text/html');
    var dataScript = freshDoc.getElementById('siteData');
    if(dataScript) dataScript.textContent = updatedJson;
    applyStaticTextEdits(freshDoc, doc);
    if(state.titleOverride[device] != null && freshDoc.querySelector('title')){
      freshDoc.querySelector('title').textContent = state.titleOverride[device];
    }

    var ov = state.overrides[device];
    var ovStr = Object.keys(ov).map(function(k){ return k+':'+ov[k]; }).join(';');
    if(ovStr) freshDoc.documentElement.setAttribute('style', ovStr);

    var html = '<!doctype html>\\n' + freshDoc.documentElement.outerHTML;
    downloadFile(html, device === 'web' ? 'web.html' : 'mobile.html');
  }

  function switchDevice(device){
    state.device = device;
    document.getElementById('tabWeb').classList.toggle('active', device==='web');
    document.getElementById('tabMobile').classList.toggle('active', device==='mobile');
    Object.keys(state.docs).forEach(function(k){
      state.docs[k].iframe.style.display = (k===device) ? '' : 'none';
    });
    populateControls();
  }

  function resetDevice(device){
    var old = state.docs[device];
    if(old) old.iframe.remove();
    state.overrides[device] = {};
    state.titleOverride[device] = null;
    makeFrame(device);
  }

  document.getElementById('tabWeb').addEventListener('click', function(){ switchDevice('web'); });
  document.getElementById('tabMobile').addEventListener('click', function(){ switchDevice('mobile'); });
  document.getElementById('btnExport').addEventListener('click', function(){ exportDevice(state.device); });
  document.getElementById('btnReset').addEventListener('click', function(){
    if(confirm('이 화면의 모든 수정 내용을 초기화할까요?')) resetDevice(state.device);
  });
  document.getElementById('pageTitleInput').addEventListener('input', function(e){
    var d = state.docs[state.device];
    if(!d || !d.doc) return;
    d.doc.title = e.target.value;
    state.titleOverride[state.device] = e.target.value;
  });

  buildPanel();
  makeFrame('web');
  makeFrame('mobile');
})();
</script>
</body>
</html>
"""

ADMIN_HTML = ADMIN_HTML.replace('__TPL_WEB__', TPL_WEB).replace('__TPL_MOBILE__', TPL_MOBILE)
open('admin.html', 'w', encoding='utf-8').write(ADMIN_HTML)
print('wrote admin.html,', len(ADMIN_HTML), 'bytes')
