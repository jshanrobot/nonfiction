#!/usr/bin/env python3
"""Builds admin2.html: a control panel for the NEW web2.html/mobile2.html site
(hero/MD소개/다이어리/굿즈/읽고있는책/오늘의책/모집요강), built on the same
architecture as build_admin.py (shared DATA model rendered live into two preview
iframes by re-injecting edited JSON into each template's siteData script tag)."""
import json, re

def load_as_js_literal(path):
    text = open(path, encoding='utf-8').read()
    js = json.dumps(text, ensure_ascii=False)
    js = re.sub(r'</(script)', r'<\\/\1', js, flags=re.IGNORECASE)
    return js

TPL_WEB2 = load_as_js_literal('web2.html')
TPL_MOBILE2 = load_as_js_literal('mobile2.html')

ADMIN_HTML = r"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>TEAM 비문학.zip 관리도구 2 (신규 디자인)</title>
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
  <h1>📚 TEAM 비문학.zip 관리도구 2 (신규 디자인)</h1>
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
      이 관리도구는 새로 전달된 디자인(히어로·MD소개·다이어리·굿즈·읽고있는책·오늘의책·모집요강)을 지금 사이트의 폰트·컬러 정책에 맞춰 재구성한 web2.html/mobile2.html 전용이에요. 왼쪽 패널에서 값을 바꾸면 오른쪽 미리보기에 바로 반영됩니다. 완료되면 위의 "HTML 다운로드"로 현재 보고 있는 화면(웹/모바일)의 완성된 파일을 받으세요.
    </div>
    <div id="controls"></div>
  </div>
  <div id="previewWrap"><div id="previewHost"></div></div>
</main>
<footer class="note">이 관리도구는 브라우저 안에서만 동작하며, 저장(다운로드)을 누르기 전까지는 어디에도 전송되지 않습니다.</footer>

<script id="tpl-web" type="application/json">__TPL_WEB2__</script>
<script id="tpl-mobile" type="application/json">__TPL_MOBILE2__</script>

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

  /* sections(온오프/순서)와 design.tokens(컬러 팔레트)만 웹·모바일 공유.
     그 외(헤더 텍스트, MD·다이어리·굿즈·도서·모집요강 콘텐츠, design.type)는
     화면마다 독립적으로 가질 수 있고, 각 영역의 [이 영역 ...에 적용] 버튼으로
     그 영역만 1회성 복사할 수 있다. */
  var SHARED_KEYS = {sections:1};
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
  var DATA;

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

  function applySectionTo(secId, target){
    var label = target==='web' ? '웹' : '모바일';
    var fromLabel = state.device==='web' ? '웹' : '모바일';
    if(!confirm(fromLabel + ' 화면의 "' + (SECTION_LABELS[secId]||secId) + '" 콘텐츠를 ' + label + ' 화면에 적용할까요?\n' + label + '의 이 영역 내용은 덮어써집니다. 다른 영역은 영향받지 않아요.')) return;
    var src = CONTENT[state.device], dst = CONTENT[target];
    var H = src.headers && src.headers[secId];
    if(H){ if(!dst.headers) dst.headers = {}; dst.headers[secId] = JSON.parse(JSON.stringify(H)); }
    if(secId==='hero'){
      // 헤더 텍스트 외에는 별도 콘텐츠가 없음
    }else if(secId==='md'){
      dst.mds = JSON.parse(JSON.stringify(src.mds));
    }else if(secId==='year'){
      dst.year = JSON.parse(JSON.stringify(src.year));
    }else if(secId==='goods'){
      dst.goods = JSON.parse(JSON.stringify(src.goods));
    }else if(secId==='read'){
      dst.read = JSON.parse(JSON.stringify(src.read));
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
    }else if(secId==='job'){
      dst.job = JSON.parse(JSON.stringify(src.job));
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
    });
    return ifr;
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
    downloadFile(buildExportHtml(device), device === 'web' ? 'web2.html' : 'mobile2.html');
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
  function weightSelect(path, labelText){
    return selectField(path, labelText, [400,600,700,800].map(function(w){return {value:String(w), label:String(w)}}), false);
  }

  var MD_CAT_OPTIONS = [
    {value:'h', label:'인문'}, {value:'p', label:'정치/사회'},
    {value:'s', label:'과학'}, {value:'c', label:'역사/문화'}
  ];

  function headerEditor(secId, labelPrefix){
    var wrap = document.createElement('div');
    wrap.appendChild(textField('headers.'+secId+'.emoji', labelPrefix+' 이모지'));
    wrap.appendChild(textField('headers.'+secId+'.title', labelPrefix+' 타이틀 텍스트'));
    wrap.appendChild(textField('headers.'+secId+'.hl.text', labelPrefix+' 하이라이트할 부분'));
    wrap.appendChild(hint('타이틀 텍스트 안에 있는 문구를 그대로 입력하면 그 부분만 형광펜처럼 강조돼요. 비워두면 강조 없음.'));
    wrap.appendChild(tokenColorField('headers.'+secId+'.hl.color', labelPrefix+' 하이라이트 컬러', false));
    wrap.appendChild(textField('headers.'+secId+'.subtitle', labelPrefix+' 서브타이틀 (줄바꿈 가능)', true));
    return wrap;
  }

  function itemCard(title){
    var c = document.createElement('div'); c.className='itemcard';
    var hd = document.createElement('div'); hd.className='hd'; hd.textContent=title; c.appendChild(hd);
    return c;
  }
  function delButton(label, onClick){
    var b = document.createElement('button'); b.type='button'; b.className='btn ghost';
    b.textContent=label; b.style.margin='0 12px 10px';
    b.addEventListener('click', onClick);
    return b;
  }
  function addButton(label, onClick){
    var b = document.createElement('button'); b.type='button'; b.className='btn ghost';
    b.textContent=label; b.style.margin='4px 12px 10px';
    b.addEventListener('click', onClick);
    return b;
  }

  /* ---------- 히어로 ---------- */
  function buildHeroSection(container){
    container.appendChild(headerEditor('hero','타이틀'));
    container.appendChild(hint('히어로는 큰 제목(H1) 한 줄 + 설명 문구만 있는 인트로 영역이에요. 상단의 GIF 배너(header.gif/header_m.gif)는 파일이 없으면 자동으로 숨겨져요.'));
  }

  /* ---------- MD 소개(플립 카드) ---------- */
  function buildMdSection2(container){
    container.appendChild(headerEditor('md','타이틀'));
    [['h','인문 MD','알아가기'],['p','정치/사회 MD','알아가기'],['s','과학 MD','알아가기'],['c','그리고 당신(추천 카드)','함께하기']].forEach(function(pair){
      var k=pair[0], defaultBtn=pair[2];
      var card = itemCard(pair[1]);
      card.appendChild(textField('mds.'+k+'.photo', '사진 URL (비우면 이모지로 대체)'));
      card.appendChild(textField('mds.'+k+'.e', '이모지'));
      card.appendChild(textField('mds.'+k+'.n', '이름'));
      if(k!=='c') card.appendChild(textField('mds.'+k+'.cat', '분야'));
      card.appendChild(textField('mds.'+k+'.intro', '소개 문구(한 줄 또는 줄바꿈)', true));
      card.appendChild(textField('mds.'+k+'.btnLabel', '버튼 텍스트 (기본값: '+defaultBtn+')'));
      card.appendChild(tokenColorField('mds.'+k+'.bg', '카드 배경색', true));
      card.appendChild(tokenColorField('mds.'+k+'.btnBg', '버튼 배경색', true));
      if(k!=='c'){
        card.appendChild(hint('카드를 뒤집으면(알아가기) 보이는 항목이에요. 정해진 형식 없이 원하는 만큼 자유롭게 추가·삭제할 수 있어요.'));
        var likesWrap = document.createElement('div');
        card.appendChild(likesWrap);
        function renderLikes(){
          likesWrap.innerHTML = '';
          var arr = pget('mds.'+k+'.likes') || [];
          arr.forEach(function(_, li){
            var row2 = itemCard('항목 '+(li+1));
            row2.appendChild(textField('mds.'+k+'.likes['+li+'][0]', '제목'));
            row2.appendChild(textField('mds.'+k+'.likes['+li+'][1]', '내용', true));
            row2.appendChild(delButton('이 항목 삭제', function(){
              pget('mds.'+k+'.likes').splice(li,1);
              renderLikes(); scheduleRender(true);
            }));
            likesWrap.appendChild(row2);
          });
        }
        renderLikes();
        card.appendChild(addButton('+ 항목 추가', function(){
          var arr = pget('mds.'+k+'.likes');
          if(!Array.isArray(arr)){ arr=[]; pset('mds.'+k+'.likes', arr); }
          arr.push(['', '']);
          renderLikes(); scheduleRender(true);
        }));
      }else{
        card.appendChild(hint('추천 카드는 클릭 시 모집요강(job) 영역으로 스크롤 이동해요.'));
      }
      container.appendChild(card);
    });
  }

  /* ---------- 다이어리(연간 피쳐 + 미니) ---------- */
  function buildYearSection(container){
    container.appendChild(headerEditor('year','타이틀'));

    var featWrap = document.createElement('div');
    container.appendChild(featWrap);
    function renderFeats(){
      featWrap.innerHTML = '';
      (pget('year.feat')||[]).forEach(function(_, fi){
        var fp = 'year.feat['+fi+']';
        var c = itemCard('피쳐 카드 '+(fi+1));
        c.appendChild(textField(fp+'.t', '타이틀'));
        c.appendChild(textField(fp+'.d', '한 줄 설명'));
        c.appendChild(textField(fp+'.u', '이벤트 링크 URL'));
        c.appendChild(textField(fp+'.by', '작성자'));
        c.appendChild(textField(fp+'.text', '본문(기획 의도·비하인드, 300자 넘으면 전문 보기로 접힘)', true));
        var imgsWrap = document.createElement('div');
        c.appendChild(imgsWrap);
        function renderImgs(){
          imgsWrap.innerHTML = '';
          (pget(fp+'.imgs')||[]).forEach(function(_, ii){
            var r2 = itemCard('사진 '+(ii+1)+' (1080×1350)');
            r2.appendChild(textField(fp+'.imgs['+ii+']', 'URL'));
            r2.appendChild(delButton('이 사진 삭제', function(){
              pget(fp+'.imgs').splice(ii,1);
              renderImgs(); scheduleRender(true);
            }));
            imgsWrap.appendChild(r2);
          });
        }
        renderImgs();
        c.appendChild(addButton('+ 사진 추가', function(){
          var arr = pget(fp+'.imgs');
          if(!Array.isArray(arr)){ arr=[]; pset(fp+'.imgs', arr); }
          arr.push('');
          renderImgs(); scheduleRender(true);
        }));
        c.appendChild(delButton('이 피쳐 카드 삭제', function(){
          pget('year.feat').splice(fi,1);
          renderFeats(); scheduleRender(true);
        }));
        featWrap.appendChild(c);
      });
    }
    renderFeats();
    container.appendChild(addButton('+ 피쳐 카드 추가', function(){
      var arr = pget('year.feat');
      if(!Array.isArray(arr)){ arr=[]; pset('year.feat', arr); }
      arr.push({t:'',d:'',u:'',by:'',imgs:[],text:''});
      renderFeats(); scheduleRender(true);
    }));

    var miniWrap = document.createElement('div');
    container.appendChild(miniWrap);
    function renderMinis(){
      miniWrap.innerHTML = '';
      (pget('year.minis')||[]).forEach(function(_, mi){
        var mp = 'year.minis['+mi+']';
        var c = itemCard('미니 카드 '+(mi+1));
        c.appendChild(textField(mp+'.t', '타이틀'));
        c.appendChild(textField(mp+'.d', '한 줄 설명'));
        c.appendChild(textField(mp+'.u', '이벤트 링크 URL'));
        c.appendChild(delButton('이 미니 카드 삭제', function(){
          pget('year.minis').splice(mi,1);
          renderMinis(); scheduleRender(true);
        }));
        miniWrap.appendChild(c);
      });
    }
    renderMinis();
    container.appendChild(addButton('+ 미니 카드 추가', function(){
      var arr = pget('year.minis');
      if(!Array.isArray(arr)){ arr=[]; pset('year.minis', arr); }
      arr.push({t:'',d:'',u:''});
      renderMinis(); scheduleRender(true);
    }));
  }

  /* ---------- 굿즈(4칸 페이지 넘기기) ---------- */
  function buildGoodsSection2(container){
    container.appendChild(headerEditor('goods','타이틀'));
    container.appendChild(hint('4개씩 한 페이지로 묶여서 좌우로 넘어가요(모바일에서는 2개씩 보여요).'));
    var wrap = document.createElement('div');
    container.appendChild(wrap);
    function renderGoods(){
      wrap.innerHTML = '';
      (pget('goods')||[]).forEach(function(_, gi){
        var g = itemCard('굿즈 '+(gi+1));
        g.appendChild(textField('goods['+gi+'][1]', '이미지 URL'));
        g.appendChild(textField('goods['+gi+'][0]', '타이틀'));
        g.appendChild(textField('goods['+gi+'][2]', '설명', true));
        g.appendChild(tokenColorField('goods['+gi+'][3]', '카드 배경색', true));
        g.appendChild(delButton('이 굿즈 삭제', function(){
          pget('goods').splice(gi,1);
          renderGoods(); scheduleRender(true);
        }));
        wrap.appendChild(g);
      });
    }
    renderGoods();
    container.appendChild(addButton('+ 굿즈 추가', function(){
      var arr = pget('goods');
      if(!Array.isArray(arr)){ arr=[]; pset('goods', arr); }
      arr.push(['', '', '', '']);
      renderGoods(); scheduleRender(true);
    }));
  }

  /* ---------- 도서 풀(읽고 있는 책 / 오늘의 책 공유) ---------- */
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
  function makeBlankBook2(id, cat, md){
    return {id:id, t:'', author:'', publisher:'', isbn:'', pid:'', img:'', linkUrl:'', md:md, cat:cat, date:'', readBody:''};
  }

  function buildReadSection2(container){
    container.appendChild(headerEditor('read','타이틀'));
    var listWrap = document.createElement('div');
    container.appendChild(listWrap);
    function renderBooks(){
      listWrap.innerHTML = '';
      (pget('read')||[]).forEach(function(bid, bi){
        var b = bookById(bid); if(!b) return;
        var c = itemCard('도서 '+(bi+1));
        var ip = 'books.'+bookIndexPath(bid);
        c.appendChild(textField(ip+'.isbn', 'ISBN'));
        c.appendChild(textField(ip+'.pid', '도서코드'));
        c.appendChild(textField(ip+'.t', '도서명'));
        c.appendChild(textField(ip+'.author', '저자명'));
        c.appendChild(textField(ip+'.img', '표지 이미지 URL (비우면 ISBN 기준으로 자동 생성)'));
        c.appendChild(textField(ip+'.linkUrl', '표지/도서보기 링크 URL (비우면 도서코드 기준으로 자동 생성)'));
        c.appendChild(selectField(ip+'.md', '읽는 사람(MD)', Object.keys(DATA.mds||{}).filter(function(k){return k!=='c'}).map(function(k){return {value:k, label:DATA.mds[k].n}}), false));
        c.appendChild(textField(ip+'.readBody', '서평(목록에는 400자까지만 보이고, 전체 보기 팝업에서 전부 보여요)', true));
        c.appendChild(delButton('이 도서 카드 제외', function(){
          var arr = pget('read');
          var idx = arr.indexOf(bid); if(idx>=0) arr.splice(idx,1);
          renderBooks(); scheduleRender(true);
        }));
        listWrap.appendChild(c);
      });
    }
    renderBooks();
    container.appendChild(addButton('+ 도서 카드 추가', function(){
      var id = nextBookId();
      var firstMd = Object.keys(DATA.mds||{}).filter(function(k){return k!=='c'})[0] || 'h';
      var newBook = makeBlankBook2(id, 'h', firstMd);
      if(!DATA.books) DATA.books = [];
      DATA.books.push(newBook);
      var arr = pget('read');
      if(!Array.isArray(arr)){ arr=[]; pset('read', arr); }
      arr.push(id);
      renderBooks(); scheduleRender(true);
    }));
  }

  function buildTodaySection2(container){
    container.appendChild(headerEditor('today','타이틀'));
    container.appendChild(hint('선정일(날짜)이 최신인 책부터 보여줘요. 12권이 넘으면 "전체보기" 버튼과 팝업이 자동으로 나타나요.'));
    var listWrap = document.createElement('div');
    container.appendChild(listWrap);
    function renderBooks(){
      listWrap.innerHTML = '';
      (pget('today')||[]).forEach(function(bid, bi){
        var b = bookById(bid); if(!b) return;
        var c = itemCard('도서 '+(bi+1));
        var ip = 'books.'+bookIndexPath(bid);
        c.appendChild(textField(ip+'.isbn', 'ISBN'));
        c.appendChild(textField(ip+'.pid', '도서코드'));
        c.appendChild(textField(ip+'.t', '도서명'));
        c.appendChild(textField(ip+'.author', '저자명'));
        c.appendChild(textField(ip+'.publisher', '출판사명'));
        c.appendChild(selectField(ip+'.cat', '분야명', MD_CAT_OPTIONS, false));
        c.appendChild(textField(ip+'.img', '표지 이미지 URL (비우면 ISBN 기준으로 자동 생성)'));
        c.appendChild(textField(ip+'.linkUrl', '표지 클릭 링크 URL (비우면 도서코드 기준으로 자동 생성)'));
        c.appendChild(textField(ip+'.date', '선정일 (예: 12.1, 최신순 정렬 기준)'));
        c.appendChild(textField(ip+'.readBody', '한 줄 소개(카드 하단, 비워도 됨)', true));
        c.appendChild(delButton('이 도서 카드 제외', function(){
          var arr = pget('today');
          var idx = arr.indexOf(bid); if(idx>=0) arr.splice(idx,1);
          renderBooks(); scheduleRender(true);
        }));
        listWrap.appendChild(c);
      });
    }
    renderBooks();
    container.appendChild(addButton('+ 도서 카드 추가', function(){
      var id = nextBookId();
      var firstMd = Object.keys(DATA.mds||{}).filter(function(k){return k!=='c'})[0] || 'h';
      var newBook = makeBlankBook2(id, 'h', firstMd);
      if(!DATA.books) DATA.books = [];
      DATA.books.push(newBook);
      var arr = pget('today');
      if(!Array.isArray(arr)){ arr=[]; pset('today', arr); }
      arr.push(id);
      renderBooks(); scheduleRender(true);
    }));
  }

  /* ---------- 모집 요강 ---------- */
  function buildJobSection2(container){
    container.appendChild(headerEditor('job','타이틀'));
    var jc = itemCard('모집요강 카드');
    jc.appendChild(textField('job.badge', '배지 텍스트'));
    jc.appendChild(textField('job.headline', '헤드라인 (줄바꿈 가능)', true));
    jc.appendChild(textField('job.lead', '리드 문구', true));
    container.appendChild(jc);
    var rowsWrap = document.createElement('div');
    container.appendChild(rowsWrap);
    function renderRows(){
      rowsWrap.innerHTML = '';
      (pget('job.rows')||[]).forEach(function(_, ri){
        var r = itemCard('안내 행 '+(ri+1));
        r.appendChild(textField('job.rows['+ri+'].dt', '라벨'));
        r.appendChild(textField('job.rows['+ri+'].dd', '내용', true));
        r.appendChild(delButton('이 행 삭제', function(){
          pget('job.rows').splice(ri,1);
          renderRows(); scheduleRender(true);
        }));
        rowsWrap.appendChild(r);
      });
    }
    renderRows();
    container.appendChild(addButton('+ 안내 행 추가', function(){
      var arr = pget('job.rows');
      if(!Array.isArray(arr)){ arr=[]; pset('job.rows', arr); }
      arr.push({dt:'',dd:''});
      renderRows(); scheduleRender(true);
    }));

    var tb = itemCard('점선 하단 탭 (4칸 반복 문구)');
    tb.appendChild(textField('job.tabText', '문구 (줄바꿈 가능)', true));
    container.appendChild(tb);

    var ac = itemCard('가입하기 버튼');
    ac.appendChild(textField('job.applyUrl', '링크 URL (비우면 버튼이 비활성화돼요)'));
    container.appendChild(ac);

    var nc = itemCard('안내사항');
    nc.appendChild(hint('줄바꿈으로 구분해서 자유롭게 작성하세요.'));
    nc.appendChild(textField('job.noticeText', '내용', true));
    container.appendChild(nc);
  }

  var SECTION_LABELS = {
    hero:'히어로', md:'MD 소개', year:'다이어리', goods:'굿즈',
    read:'읽고 있는 책', today:'오늘의 책', job:'모집 요강'
  };
  var SECTION_BUILDERS = {
    hero:buildHeroSection, md:buildMdSection2, year:buildYearSection, goods:buildGoodsSection2,
    read:buildReadSection2, today:buildTodaySection2, job:buildJobSection2
  };

  function buildDesignMaster(){
    var g = group('디자인 마스터 — 타이포그래피', false);
    g.appendChild(hint('지금 보고 있는 화면(' + (state.device==='web'?'웹':'모바일') + ') 기준이에요. 웹/모바일은 사이즈·두께를 서로 다르게 가질 수 있어요.'));
    [['h1','제목1'],['h2','제목2'],['b1','본문1'],['b2','본문2'],['b3','본문3']].forEach(function(pair){
      var key=pair[0], label=pair[1];
      var sub = group(label, false);
      sub.appendChild(numberField('design.type.'+key+'.size', '사이즈', 'px'));
      sub.appendChild(weightSelect('design.type.'+key+'.weight', '두께'));
      g.appendChild(sub);
    });
    host.appendChild(g);

    var g2 = group('디자인 마스터 — 컬러 팔레트 (웹·모바일 공유)', false);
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
    g.appendChild(hint('각 영역을 "편집"으로 연 다음, [이 영역 웹에 적용]/[이 영역 모바일에 적용] 버튼으로 그 영역의 콘텐츠만 다른 화면에 복사할 수 있어요.'));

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

ADMIN_HTML = ADMIN_HTML.replace('__TPL_WEB2__', TPL_WEB2).replace('__TPL_MOBILE2__', TPL_MOBILE2)
open('admin2.html', 'w', encoding='utf-8').write(ADMIN_HTML)
print('wrote admin2.html,', len(ADMIN_HTML), 'bytes')
