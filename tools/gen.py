import json,re,html,os,datetime
# تفضيلات صاحب الموقع في صياغة أي نص بيتولد من الأوصاف
WORDING=[('أسهل في الفهم','أسهل في وضوح المعلومة')]
def fixw(s):
    for a,b in WORDING: s=s.replace(a,b)
    return s
from classify import *
E=html.escape
_URLRE=re.compile(r'https?://[^\s<>"«»،]+')
def linkify(s):
    out=[];last=0
    for m in _URLRE.finditer(s or ''):
        out.append(E(s[last:m.start()]))
        u=m.group(0)
        out.append('<a href="'+E(u)+'" target="_blank" rel="noopener noreferrer">'+E(u)+'</a>')
        last=m.end()
    out.append(E((s or '')[last:]))
    return ''.join(out)
CH='https://www.youtube.com/@SkillsSelf-growth'
SUB=CH+'?sub_confirmation=1'
FB='https://www.facebook.com/share/1EzjXLhFZm/'
CATINFO={
'money':('المال والثروة والدخل','money'),
'success':('النجاح والتحفيز والتغيير','success'),
'stocks':('البورصة والأسهم','stocks'),
'time':('التركيز والوقت والعادات','time'),
'sales':('التسويق والمبيعات والتواصل','sales'),
'psych':('فهم النفس والتفكير','psych'),
'mgmt':('الإدارة والقيادة والوظيفة','mgmt'),
'realestate':('العقارات','realestate'),
'projects':('إدارة المشروعات والأعمال','projects'),
}
COL={'money':'#f5b014','success':'#f97316','stocks':'#16a34a','time':'#0ea5e9','sales':'#ec4899','psych':'#8b5cf6','mgmt':'#0891b2','realestate':'#ca8a04','projects':'#1d4ed8'}
ORDER=['money','success','stocks','time','sales','projects','psych','mgmt','realestate']
# كروت إضافية مثبّتة في أول قسم: الفيديو بيفضل في قسمه الأساسي وبيظهر كمان أول كارت هنا
# صفحات نشاط قديمة بقت عندها دليل: الكونونيكال بيشاور على الدليل (محمد، ٢٤ ديسمبر ٢٠٢٦)
CANON_OVR={'maintenance':'map-guide-property-maintenance.html',
           'realestate':'map-guide-realestate.html'}
PIN={}
FIT={'المال والثروة والدخل': 4.73, 'النجاح والتحفيز والتغيير': 4.26, 'البورصة والأسهم': 5.9, 'التركيز والوقت والعادات': 4.16, 'التسويق والمبيعات والتواصل': 3.51, 'فهم النفس والتفكير': 4.88, 'الإدارة والقيادة والوظيفة': 3.99, 'العقارات': 8.24, 'إدارة المشروعات والأعمال': 3.95}
CBAND_CSS='.cimg{container-type:inline-size}.cband{position:absolute;top:78.3%;bottom:2.8%;left:27.5%;right:21.5%;display:flex;align-items:center;justify-content:center;background:linear-gradient(#12336f,#08204f);color:#fff;font-weight:800;font-size:15px;font-size:6cqw;line-height:1;border-radius:6px;white-space:nowrap;overflow:hidden}'
HCSS='@media(min-width:1201px){.top .bar{min-width:0}.top .nav{min-width:0;overflow-x:auto;overflow-y:hidden;scrollbar-width:none;-ms-overflow-style:none}.top .nav::-webkit-scrollbar{display:none}.top .nav a{flex:0 0 auto;padding:7px 9px}.top .bname{display:none}}@media(min-width:1201px) and (max-width:1299px){.top .nav a{padding:6px 7px;font-size:12.5px}}@media(min-width:761px) and (max-width:1200px){.top .burger{display:block;margin-inline-start:auto}.top .bar{flex-wrap:wrap;min-height:60px;padding-block:6px;gap:8px}.top .nav{display:none;order:5;flex:0 0 100%;flex-direction:column;margin:0 0 8px;gap:2px}.top .nav.open{display:flex}.top .nav a{padding:11px 14px;font-size:15px}.top .bname{display:inline}}'
_LFPATH=next((x for x in ('tools/link_fixes.json','link_fixes.json','../tools/link_fixes.json') if os.path.exists(x)),None)
_LINK_FIXES=json.load(open(_LFPATH,encoding='utf8')) if _LFPATH else {}
def _fix_video_desc(vid,desc):
    for old,new in _LINK_FIXES.get('labels',{}).get(vid,{}).items():
        desc=desc.replace(old,new)
    for old,new in _LINK_FIXES.get('videos',{}).get(vid,{}).items():
        desc=desc.replace(old,new)
    return desc
DESC={d['id']:_fix_video_desc(d['id'],d['desc']) for d in json.load(open('descriptions.json')) if (d.get('desc') or '').strip()}
# الفيديوهات المجدولة: القسم النهائي بعد النشر هو القسم المتخطط في tools/scheduled_videos.json
# (مش نتيجة تصنيف العنوان). اللي مش في الملف بيتصنّف بالعنوان زي ما هو.
_svpath=next((x for x in ('tools/scheduled_videos.json','scheduled_videos.json','../tools/scheduled_videos.json') if os.path.exists(x)),None)
SCHED=json.load(open(_svpath,encoding='utf8')).get('videos',[]) if _svpath else []
_gcp=next((x for x in ('tools/guide_content.json','guide_content.json','../tools/guide_content.json') if os.path.exists(x)),None)
GC=json.load(open(_gcp,encoding='utf8')) if _gcp else {}
GUIDECSS=('<style>'
 '.vgrid.gvstart{align-items:start}'
 '.vfoot .dlink.gvtog{background:none;border:0;font:inherit;font-size:13px;font-weight:700;color:var(--blue);padding:2px 2px;cursor:pointer}'
 '.gsoon{width:calc((100% - 32px)/3);margin:0 0 18px auto;text-align:center}.gsoon .gvline{margin:0 0 10px}'
 '@media(max-width:980px) and (min-width:621px){.gsoon{width:calc((100% - 16px)/2)}}'
 '@media(max-width:620px){.gsoon{width:100%;margin:0 0 18px}}'
 '.gcintro{background:#fff;border:1px solid #e6e9f0;border-radius:14px;padding:14px 16px;margin:14px 0}'
 '.gcintro p{margin:0 0 8px;line-height:1.9;color:#33405c}.gcintro p:last-child{margin:0}'
 '.gitems{display:grid;gap:12px;margin:12px 0}'
 '.gitem{background:#fff;border:1px solid #e6e9f0;border-radius:14px;padding:14px 16px;scroll-margin-top:96px}'
 '.gitem:target{border-color:#d6a83e;box-shadow:0 0 0 3px #d6a83e2e;background:#fffdf5}'
 '.gitem h3{margin:0 0 8px;font-size:17px;color:#12336f}'
 '.gitem p{margin:0 0 8px;line-height:1.9;color:#33405c}'
 '.gstep{margin:0;background:#f4f7ff;border-radius:10px;padding:9px 12px;font-size:14.5px;color:#1b3a72}'
 '.gfaqs{display:grid;gap:10px;margin:12px 0}'
 '.gfaq{background:#fff;border:1px solid #e6e9f0;border-radius:12px;padding:12px 14px}'
 '.gfaq summary{font-weight:700;color:#12336f;cursor:pointer;list-style:none}'
 '.gfaq summary::-webkit-details-marker{display:none}'
 '.gfaq p{margin:8px 0 0;line-height:1.9;color:#33405c}'
 '.ghero{display:grid;gap:10px;margin:14px 0}'
 '.ghero .mcard{max-width:560px}'
 '.gherl{font-size:13px;font-weight:800;color:#0e7c4a;background:#e9f8f0;border-radius:20px;padding:4px 12px;justify-self:start}'
 '.gts{display:inline-block;margin-top:8px;font-size:13.5px;font-weight:700;color:#0b57d0;background:#eef3ff;border-radius:8px;padding:5px 10px;text-decoration:none}'
 '.gmore{margin:14px 0 0;font-size:14px;line-height:2;color:#33405c}'
 '.gmore b{color:#12336f}'
 '.gmore a{color:#0b57d0;text-decoration:none;white-space:nowrap}'
 '.gstart{background:linear-gradient(#12336f,#08204f);color:#fff;border-radius:16px;padding:16px 18px;margin:16px 0}'
 '.gstart b{display:block;font-size:15px;color:#ffd34d;margin-bottom:6px}'
 '.gstart p{margin:0;line-height:1.9}'
 '.gvgrid{display:grid;gap:14px;margin:12px 0;grid-template-columns:1fr;align-items:start}'
 '.gvgrid.gvone{grid-template-columns:1fr}'
 '.gvgrid.gvone .gvcard{max-width:560px;margin:0 auto}'
 '.gvgrid.gvodd .gvcard:last-child{grid-column:1/-1;max-width:560px;margin:0 auto}'
 '@media(min-width:820px){.gvgrid{grid-template-columns:1fr 1fr}}'
 '.gvcard{background:#fff;border:1px solid #e6e9f0;border-radius:16px;padding:12px;display:flex;flex-direction:column}'
 '.gvcard .mlink{display:block;text-decoration:none;color:inherit}'
 '.gvbtns{display:flex;gap:8px;padding-top:10px;margin-top:auto;flex-wrap:wrap}'
 '.gvbtn{flex:1 1 0;min-width:128px;text-align:center;border:1px solid #12336f;background:#f4f7ff;color:#12336f;'
  'font:inherit;font-weight:800;font-size:14px;border-radius:10px;padding:9px 10px;cursor:pointer;text-decoration:none}'
 '.gvbtn:hover{background:#e6eeff}'
 '@media(max-width:560px){.gvbtns{gap:5px}.gvbtn{min-width:0;font-size:11.5px;padding:8px 3px;white-space:normal;line-height:1.2;letter-spacing:-.2px}}'
 '.gvbtns .shbtn{flex:1 1 0;min-width:0;background:#f4f7ff;color:#12336f;border:1px solid #12336f;border-radius:10px;'
  'padding:9px 10px;font-weight:800;font-size:14px;gap:0}'
 '.gvbtns .shbtn:hover{background:#e6eeff}'
 '.gvbtns .shbtn svg{display:none}'
 '.gvbtn[aria-expanded="true"]{background:#12336f;color:#fff}'
 '.gpanel{margin-top:10px;display:grid;gap:10px}'
 '.gpanel[hidden]{display:none}'
 '.gphead{display:flex;align-items:center;justify-content:space-between;gap:10px;background:#f4f7ff;'
  'border:1px solid #e6e9f0;border-radius:12px;padding:6px 8px 6px 12px;margin-bottom:10px}'
 '.gptitle{font-weight:800;color:#12336f;font-size:15px}'
 '.gpx{width:44px;height:44px;border-radius:50%;border:1px solid #d7ddea;background:#fff;color:#12336f;'
  'font:inherit;font-size:24px;font-weight:700;line-height:1;cursor:pointer;flex:0 0 auto;'
  'display:flex;align-items:center;justify-content:center}'
 '.gpx:hover{background:#eef3ff}'
 '.gpanel .gitem{padding:12px 14px}'
 '.gchips{display:flex;gap:6px;flex-wrap:wrap;margin-top:8px;font-size:12.5px;color:#5b6b8c}'
 '.gchips a{background:#eef3ff;border-radius:8px;padding:3px 8px;color:#0b57d0;text-decoration:none}'
 '</style>')
def withgcss(h):
    return h.replace('<link rel="stylesheet" href="assets/style.css">',
                     '<link rel="stylesheet" href="assets/style.css">'+GUIDECSS,1)
_AR_NUM='٠١٢٣٤٥٦٧٨٩'
def _arn(n): return ''.join(_AR_NUM[int(d)] for d in str(n))
def _tsec(t):
    try:
        m_=re.match(r'^(\d+):(\d{1,2})(?::(\d{1,2}))?$',str(t).strip())
        if not m_: return None
        if m_.group(3): return int(m_.group(1))*3600+int(m_.group(2))*60+int(m_.group(3))
        return int(m_.group(1))*60+int(m_.group(2))
    except Exception:
        return None
def guide_content_html(slug):
    c=GC.get(slug)
    if not c: return '','',''
    intro=''
    if c.get('intro'):
        intro='<div class="gcintro">'+''.join(f'<p>{E(x)}</p>' for x in c['intro'])+'</div>'
    mid=''
    if c.get('items'):
        mid+='<div class="mapsec"><span class="bar"></span><h2>بنود عملية</h2></div><div class="gitems">'
        for n,it in enumerate(c['items'],1):
            mid+=(f'<div class="gitem" id="b{n}"><h3>{_arn(n)}. {E(it["title"])}</h3><p>{E(it["text"])}</p>'
                  f'<p class="gstep"><b>خطوة التنفيذ:</b> {E(it["step"])}</p>')
            _sec=_tsec(it.get('at')) if it.get('at') else None
            if _sec is not None and it.get('vid'):
                mid+=(f'<a class="gts" href="https://youtu.be/{it["vid"]}?t={_sec}" target="_blank" '
                      f'rel="noopener noreferrer">شوف الجزء ده في الفيديو {E(it["at"])}</a>')
            mid+='</div>'
        mid+='</div>'
    if c.get('start'):
        mid+=f'<div class="gstart"><b>ابدأ بخطوة</b><p>{E(c["start"])}</p></div>'
    faqs=''
    if c.get('faqs'):
        faqs='<div class="mapsec"><span class="bar"></span><h2>أسئلة شائعة</h2></div><div class="gfaqs">'
        for q in c['faqs']:
            faqs+=f'<details class="gfaq"><summary>{E(q["q"])}</summary><p>{E(q["a"])}</p></details>'
        faqs+='</div>'
    return intro,mid,faqs
def grouped_items_html(slug):
    """بنود الدليل مقسّمة مجموعات (GI[slug]['groups']) — كل مجموعة عنوان + بنود مرقّمة + «شوف كمان»."""
    gd=GI.get(slug) or {}
    grp=gd.get('groups') or []
    if not grp: return ''
    itm={it['id']:it for it in gd.get('items',[])}
    out='<div class="mapsec"><span class="bar"></span><h2>بنود عملية</h2></div>'
    n=0
    for g in grp:
        out+=('<div class="mapsec"><span class="bar"></span><h3 style="margin:18px 0 8px;font-size:19px;color:var(--navy)">'+E(g['title'])+'</h3></div><div class="gitems">')
        for iid in g.get('items',[]):
            it=itm.get(iid)
            if not it: continue
            n+=1
            out+=(f'<div class="gitem" id="b{n}"><h3>{_arn(n)}. {E(it["title"])}</h3><p>{E(it["text"])}</p>')
            if it.get('step'): out+='<p class="gstep"><b>خطوة التنفيذ:</b> '+E(it['step'])+'</p>'
            out+='</div>'
        out+='</div>'
        see=g.get('see') or []
        if see:
            out+=('<p style="margin:6px 0 18px;font-size:15px;color:#42526e"><b>شوف كمان:</b> '
                  +' · '.join(f'<a href="{x["href"]}" style="color:#1d4ed8;font-weight:700">{E(x["label"])}</a>' for x in see)+'</p>')
    return out
SCHED_CAT={v['id']:v['cat'] for v in SCHED if v.get('cat') in CATS}
items=[]; seen=set()
for f,k in (('videos.json','V'),('shorts.json','S')):
    for e in json.load(open(f))['entries']:
        t=clean(e['title'])
        if e['id'] in seen: continue
        seen.add(e['id'])
        # مفيش استبعاد للشورت اللي عنوانه تاريخ: بيتعرض بعنوانه زي ما يوتيوب بيديه
        items.append(dict(id=e['id'],t=t,k=k,c=SCHED_CAT.get(e['id']) or cat_of(t),d=e.get('duration')))
UNT=sum(1 for f in ('shorts.json',) for e in json.load(open(f))['entries'] if untitled(clean(e['title'])))
NV=len(json.load(open('videos.json'))['entries']); NS=len(json.load(open('shorts.json'))['entries'])
byid={i['id']:i for i in items}
cnt={c:{'V':0,'S':0} for c in ORDER}
for i in items: cnt[i['c']][i['k']]+=1
for _pc,_pids in PIN.items():
    cnt[_pc]['V']+=sum(1 for _x in _pids if _x in byid and byid[_x]['c']!=_pc)
# عدّاد القسم = فيديوهات القناة في القسم + فيديوهات الأدلة المربوطة بالقسم (ربط مش نقل)
def _jpath(n):
    return next((x for x in ('tools/'+n,n,'../tools/'+n) if os.path.exists(x)),None)
_GV0=json.load(open(_jpath('guide_videos.json'),encoding='utf8')) if _jpath('guide_videos.json') else {'guides':{}}
_GD0=json.load(open(_jpath('guides.json'),encoding='utf8'))['groups'] if _jpath('guides.json') else []
_GCV={}; _GCS={}
for _gg0 in _GD0:
    for _gx0 in _gg0['guides']:
        _c0=_gx0.get('cat')
        if not _c0: continue
        _e0=(_GV0.get('guides',{}).get(_gx0['slug']) or {})
        for _r0 in (_e0.get('v') or []):
            _GCV.setdefault(_c0,[]).append(_r0[0])
        for _sg0 in (_e0.get('short_groups') or []):
            for _r0 in _sg0['v']:
                _GCS.setdefault(_c0,[]).append(_r0[0])
for _cc in set(list(_GCV.keys()) + list(_GCS.keys())):
    _vs=set(_GCV.get(_cc, []))
    cnt[_cc]['V']+=sum(1 for _x in _vs if not (_x in byid and byid[_x]['c']==_cc))
    _ss=set(_GCS.get(_cc, []))
    cnt[_cc]['S']+=sum(1 for _x in _ss if not (_x in byid and byid[_x]['c']==_cc))
def cat_count(c):
    ids={i['id'] for i in items if i['k']=='V' and i['c']==c}
    for _g in _GD0:
        for _x in _g['guides']:
            if _x.get('cat')==c:
                for _r in ((_GV0.get('guides',{}).get(_x['slug']) or {}).get('v') or []):
                    ids.add(_r[0])
    return len(ids)
# latest per type, newest first
latestV=[i for i in items if i['k']=='V'][:4]
latestS=[i for i in items if i['k']=='S'][:4]
# شارة «جديد»: آخر ٣ أيام بس، بتتحسب من تاريخ النشر في فيد القناة وبتختفي لوحدها بعد كده
NEW_DAYS=3
PUB={}
_fp=next((x for x in ('feed.xml','tools/feed.xml','../tools/feed.xml') if os.path.exists(x)),None)
if _fp:
    import xml.etree.ElementTree as _ET
    _A='{http://www.w3.org/2005/Atom}'; _Y='{http://www.youtube.com/xml/schemas/2015}'
    for _e in _ET.parse(_fp).getroot().findall(_A+'entry'):
        _vid=_e.findtext(_Y+'videoId'); _pub=_e.findtext(_A+'published')
        if _vid and _pub:
            try: PUB[_vid]=datetime.datetime.fromisoformat(_pub.replace('Z','+00:00'))
            except Exception: pass
_NOW=datetime.datetime.now(datetime.timezone.utc)
def isnew(i):
    p=PUB.get(i['id'])
    if not p: return False
    return datetime.timedelta(0) <= (_NOW-p) <= datetime.timedelta(days=NEW_DAYS)
allS=[i for i in items if i['k']=='S']
NEWCSS='<style>.newsub{font-size:19px;font-weight:800;color:#0d2257;margin:22px 0 12px}.newsubrow{display:flex;align-items:center;justify-content:space-between;margin-top:22px}.newsubrow .newsub{margin:0}</style>'
def url(i): return f"https://www.youtube.com/watch?v={i['id']}" if i['k']=='V' else f"https://www.youtube.com/shorts/{i['id']}"
# غلاف محلي بديل للفيديوهات اللي يوتيوب مش بيوفر لها صورة (كل المقاسات بترجع 404)
THUMB_OVR={'OnjecPh95UY':'assets/thumb-OnjecPh95UY.jpg',
           'LsE-AzsGd4g':'assets/thumb-LsE-AzsGd4g.jpg',
           'sozWy_N-_PY':'assets/thumb-sozWy_N-_PY.jpg',
           '9socuZ9_pfU':'assets/thumb-9socuZ9_pfU.jpg',
           'QK352PYPI5I':'assets/thumb-QK352PYPI5I.jpg',
           'Jny7H09Me7I':'assets/thumb-Jny7H09Me7I.jpg',
           'x1p2BsO0Iao':'assets/thumb-x1p2BsO0Iao.jpg',
           'F6txxF6BaAs':'assets/thumb-F6txxF6BaAs.jpg',
           'jxpVXX3CYE8':'assets/thumb-jxpVXX3CYE8.jpg',
           'n198zvsf7rg':'assets/thumb-n198zvsf7rg.jpg'}
def th(vid,size='hqdefault'):
    return THUMB_OVR.get(vid) or f'https://i.ytimg.com/vi/{vid}/{size}.jpg'
def thumb(i): return th(i['id'],'mqdefault' if i['k']=='V' else 'hqdefault')

# ---- الفيديوهات المجدولة: كروت «قريبًا» لحد ما ميعاد النزول يعدّي
# المصدر: tools/scheduled_videos.json (اتولد من ملفات الجدولة المعتمدة).
# القاعدة: لو ميعاد النزول لسه مجاش، الكارت بيطلع «قريبًا» ومش بيفتح.
# لو الميعاد عدّى، نفس الكارت بيطلع فيديو عادي شغال (والبناء اليومي بيثبّت الحالة).
NOW=datetime.datetime.now(datetime.timezone.utc)
AR_WD=['الاثنين','الثلاثاء','الأربعاء','الخميس','الجمعة','السبت','الأحد']
AR_MO=['يناير','فبراير','مارس','أبريل','مايو','يونيو','يوليو','أغسطس','سبتمبر','أكتوبر','نوفمبر','ديسمبر']

def _sdt(v): return datetime.datetime.fromisoformat(v['at'])
def sched_state(v): return 'soon' if (v.get('pending') or NOW < _sdt(v)) else 'live'
def _hm(d):
    h,m=d.hour,d.minute; ap='ص' if h<12 else 'م'
    return f"{(h%12) or 12}:{m:02d} {ap}"
def soon_when(v):
    d=_sdt(v); _y=(' '+str(d.year)) if d.year!=NOW.year else ''
    return f"{AR_WD[d.weekday()]} {d.day} {AR_MO[d.month-1]}{_y}"
def soon_time(v): return _hm(_sdt(v))
def sched_for_cat(c):
    return sorted([v for v in SCHED if v.get('cat')==c and v['id'] not in byid],key=lambda v:v['at'])
def sched_for_guide(slug):
    return sorted([v for v in SCHED if v.get('activity')==slug],key=lambda v:(v.get('band') or 0,v['at']))
def _soonattr(v):
    if v.get('pending'):
        return 'data-pending="1"'
    return (f'data-live-at="{int(_sdt(v).timestamp()*1000)}" data-href="{E(v["url"])}"'
            f' data-thumb="{E("https://i.ytimg.com/vi/"+v["id"]+"/hqdefault.jpg")}"')
def _soonbox(cls,sub=True):
    return (f'<span class="{cls}"><span class="soonin">'
            '<img src="assets/logo.png" alt="" width="38" height="38">'
            '<b>قريبًا</b>'+('<small>فيديو جديد</small>' if sub else '')+'</span></span>')
def _soond(v):
    if v.get('pending'):
        return '<span class="soond"><span>ينزل قريبًا</span></span>'
    return (f'<span class="soond"><span>{E("ينزل "+soon_when(v))}</span>'
            f'<span>{E(soon_time(v))}</span></span>')
def sooncard(v):
    return (f'<div class="vcard soon" {_soonattr(v)}>{_soonbox("th")}'
            f'<span class="tt">{E(v["title"])}</span>'+_soond(v)+'</div>')
def soonmcard(v):
    return (f'<div class="mcard soon" {_soonattr(v)}>{_soonbox("mimg",False)}'
            f'<span class="mbody"><span class="mt">{E(v["title"])}</span>'
            f'<span class="mg">فيديو جديد</span>'+_soond(v)+'</span></div>')
def sched_card_v(v):
    return sooncard(v) if sched_state(v)=='soon' else vcard({'id':v['id'],'t':v['title'],'k':'V','d':None})
def sched_card_m(v):
    if sched_state(v)=='soon': return soonmcard(v)
    vid=v['id']; href=v['url']
    img=th(vid)
    dlink=(f'<a class="dlink" href="m/{vid}.html">الوصف والتفاصيل</a>' if mv(vid) else '')
    share=(shbtn(SITE+f"m/{vid}.html",v['title'],img,'مشاركة',aria='مشاركة الفيديو',site=SITE) if mv(vid)
           else shbtn(v['url'],v['title'],img,'مشاركة',aria='مشاركة الفيديو',site=SITE))
    return (f'<div class="mcard"><a class="mlink" href="{E(href)}" target="_blank" rel="noopener noreferrer">'
            f'<span class="mimg"><img src="{img}" alt="" loading="lazy" width="480" height="360">'
            f'<span class="play" aria-hidden="true"></span></span>'
            f'<span class="mbody"><span class="mt">{E(v["title"])}</span><span class="mg">دليل عملي بالخطوات</span></span></a>'
            f'<div class="vfoot">{dlink}{share}</div></div>')
def cat_extra(lst): return ''.join(sched_card_v(v) for v in lst)
def guide_extra(lst): return ''.join(sched_card_m(v) for v in lst)
def dur(d):
    if not d: return ''
    d=int(d); h,r=divmod(d,3600); m,s=divmod(r,60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"
YT_ICON='<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M21.6 7.2a2.5 2.5 0 0 0-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.4A2.5 2.5 0 0 0 2.4 7.2C2 8.8 2 12 2 12s0 3.2.4 4.8a2.5 2.5 0 0 0 1.8 1.8C5.8 19 12 19 12 19s6.2 0 7.8-.4a2.5 2.5 0 0 0 1.8-1.8c.4-1.6.4-4.8.4-4.8s0-3.2-.4-4.8zM10 15V9l5.2 3z"/></svg>'
FB_ICON='<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M13.5 21v-8h2.7l.4-3.2h-3.1V7.8c0-.9.3-1.5 1.600-1.500h1.700V3.400c-.3 0-1.300-.1-2.400-.1-2.400 0-4 1.400-4 4.100v2.400H7.700V13h2.700v8z"/></svg>'
SITE='https://selfgrowthskills.github.io/skills-site/'
# صفحات أدلة لسه فاضية بس مطلوب تعرض شكلها الكامل (الوصف/التفاصيل/البنود العملية/المشاركة)
EMPTY_FULL={
 'business-success':{
  'desc':'الدليل ده بيجمع فيديوهات إدارة المشروعات والأعمال: فهم السوق واحتياجات العملاء، أسباب ضعف المبيعات وتراجع الأرباح، وإزاي تطور الإدارة والتسويق وتبني مشروعًا أكثر نجاحًا واستقرارًا.',
  'details':['عدد الفيديوهات في الدليل بيتحسب من الفيديوهات المنشورة على القناة فعلًا، مش من أي رقم تاني.',
             'البنود العملية بتتكتب من كلام كل فيديو نفسه، من غير أي إضافة من عندنا.',
             'الدليل بيتحدّث تلقائيًا مع كل فيديو جديد ينزل ويخص القسم.',
             'كل فيديو ليه زرار «الوصف والتفاصيل» وزرار «مشاركة» جانب بنوده العملية.'],
 },
}
# ---- Google Analytics 4 (gtag) ----
GA_ID='G-6JXD0CVE8X'
GTAG=('<script async src="https://www.googletagmanager.com/gtag/js?id='+GA_ID+'"></script>'
      '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}'
      'gtag("js",new Date());gtag("config","'+GA_ID+'",{send_page_view:true});</script>')
SHARE_ICON='<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M18 16.08c-.76 0-1.44.3-1.96.77L8.91 12.7c.05-.23.09-.46.09-.7s-.04-.47-.09-.7l7.05-4.11c.54.5 1.25.81 2.04.81 1.66 0 3-1.34 3-3s-1.34-3-3-3-3 1.34-3 3c0 .24.04.47.09.7L8.04 9.81C7.5 9.31 6.79 9 6 9c-1.66 0-3 1.34-3 3s1.34 3 3 3c.79 0 1.5-.31 2.04-.81l7.12 4.16c-.05.21-.08.43-.08.65 0 1.61 1.31 2.92 2.92 2.92s2.92-1.31 2.92-2.92-1.31-2.92-2.92-2.92z"/></svg>'
def shbtn(u,t,img=None,label='مشاركة',cls='',aria=None,site=None,siteonly=False):
    c='shbtn'+((' '+cls) if cls else '')
    aria=aria or label or 'مشاركة'
    return (f'<button type="button" class="{c}" data-share data-url="{E(u)}" data-title="{E(t)}"'
      +(f' data-img="{E(img)}"' if img else '')
      +(f' data-site="{E(site)}"' if site else '')
      +(' data-siteonly="1"' if siteonly else '')
      +f' aria-label="{E(aria)}">{SHARE_ICON}'
      +(f'<span>{E(label)}</span>' if label else '')+'</button>')
SITE_SHARE=shbtn(SITE,'موقع قناة النجاح',SITE+'assets/logo.png',None,'icon','مشاركة الموقع',site=SITE,siteonly=True)
NAV=[('index.html','الرئيسية'),('categories.html','الأقسام'),('map.html','خريطة مشروعك'),('start.html','خد أول خطوة من هنا'),('assistant.html','مساعدك الشخصي'),('videos.html','الفيديوهات'),('shorts.html','الشورتس'),('skills.html','المهارات'),('self-growth.html','التطوير الذاتي'),('life-success.html','النجاح في الحياة'),('about.html','من نحن')]
def head(title,desc,active,path='',base=False,img=None,imgw=1200,imgh=630,ogtype='website'):
    BASE='<base href="../">' if base else ''
    CANON=SITE+path if path else SITE
    IMG=img or (SITE+'assets/og.jpg')
    nav=''.join(f'<a href="{h}"{" class=on aria-current=page" if h==active else ""}>{t}</a>' for h,t in NAV)
    return f'''<!doctype html>
<html lang="ar" dir="rtl">
<head>
{GTAG}
<meta charset="utf-8">
{BASE}
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{CANON}">
<meta property="og:type" content="{ogtype}">
<meta property="og:site_name" content="مهارات النجاح">
<meta property="og:locale" content="ar_AR">
<meta property="og:url" content="{CANON}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{IMG}">
<meta property="og:image:width" content="{imgw}">
<meta property="og:image:height" content="{imgh}">
<meta property="og:image:alt" content="مهارات النجاح">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="{IMG}">
<link rel="icon" href="assets/favicon.png">
<link rel="stylesheet" href="assets/style.css">
<style>{CBAND_CSS}{HCSS}</style>
<script>document.documentElement.className+=' js'</script>
</head>
<body>
<header class="top"><div class="wrap bar">
<a class="brand" href="index.html" aria-label="الرئيسية"><img src="assets/logo.png" alt="مهارات النجاح" width="52" height="52"><span class="bname">مهارات النجاح</span></a>
<button class="burger" aria-label="القائمة" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
<nav id="nav" class="nav">{nav}</nav>
<div class="soc"><a href="{FB}" target="_blank" rel="noopener noreferrer" class="fb" aria-label="فيسبوك">{FB_ICON}</a><a href="{CH}" target="_blank" rel="noopener noreferrer" class="yt" aria-label="يوتيوب">{YT_ICON}</a>{SITE_SHARE}</div>
</div></header>
'''
def foot():
    return f'''<footer class="foot"><div class="wrap fbar">
<div class="fbrand"><img src="assets/logo.png" alt="" width="46" height="46"><strong>النجاح ... طريقك للنجاح</strong></div>
<nav class="flinks"><a href="index.html">الرئيسية</a><a href="search.html">البحث</a><a href="about.html">من نحن</a><a href="faq.html">الأسئلة الشائعة</a><a href="privacy.html">سياسة الخصوصية</a></nav>
</div><p class="copy">© {datetime.date.today().year} مهارات النجاح</p></footer>
<script src="assets/app.js" defer></script>
<script data-goatcounter="https://skillsself.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body></html>'''
def vcard(i,badge=False,extra=False,new=False):
    inner=vcard0(i,badge,new)
    sh=shbtn(url(i),i['t'],thumb(i),'مشاركة',aria='مشاركة الفيديو',site=SITE)
    if i['k']=='V' and i['id'] in DESC:
        foot=f'<div class="vfoot"><a class="dlink" href="v/{i["id"]}.html">الوصف والتفاصيل</a>{sh}</div>'
        return f'<div class="vw{" extra" if extra else ""}">'+inner+foot+'</div>'
    foot=f'<div class="vfoot">{sh}</div>'
    return f'<div class="vc{" extra" if extra else ""}">'+inner+foot+'</div>'
def vcard0(i,badge=False,new=False):
    cls='vcard short' if i['k']=='S' else 'vcard'
    d=dur(i['d']) if i['k']=='V' else ''
    return (f'<a class="{cls}" href="{url(i)}" target="_blank" rel="noopener noreferrer">'
      f'<span class="th"><img src="{thumb(i)}" alt="" loading="lazy" width="{320 if i["k"]=="V" else 270}" height="{180 if i["k"]=="V" else 480}">'
      +('<span class="new">جديد</span>' if new else '')
      +(f'<span class="dur">{d}</span>' if d else '')
      +('<span class="tag">Shorts</span>' if i['k']=='S' else '')
      +'<span class="play" aria-hidden="true"></span>'
      +('<span class="wy">▶ شاهد على يوتيوب</span>' if badge else '')
      +f'</span><span class="tt">{E(i["t"])}</span></a>')
def catcard(c):
    n,s=CATINFO[c]; v,sh=cnt[c]['V'],cnt[c]['S']
    return (f'<a class="ccard" href="cat-{c}.html" style="--c:{COL[c]}"><span class="cimg"><img src="assets/cat-{c}.jpg" alt="" loading="lazy" width="433" height="272"><span class="cnt">{v+sh} مقطع</span><span class="cband" style="font-size:{FIT.get(n,5.0):.2f}cqw">{n}</span><img class="clogo" src="assets/logo.png" alt="" width="34" height="34"></span>'
      f'<span class="cbody"><span class="cinfo"><strong>{n}</strong><small>{vcount(v)} · {sh} شورت</small></span><span class="go">←</span></span></a>')
def vcount(n):
    """صيغة العدد العربي: فيديو واحد / فيديوهين / N فيديوهات (3-10) / N فيديو (11+)."""
    if n==0: return 'مفيش فيديوهات'
    if n==1: return 'فيديو واحد'
    if n==2: return 'فيديوهين'
    if 3<=n<=10: return f'{n} فيديوهات'
    return f'{n} فيديو'
SOON_LINE='انتظرونا: مجموعة فيديوهات متخصصة هتنزل هنا قريبًا'
SOON_LINE_BOTTOM = {
    'bookstores', 'ecommerce', 'gifts', 'medical-labs',
    'mobiles', 'personal-care', 'pet-supplies', 'sports-gyms',
    'travel-agencies', 'watches',
}

# محمد (٢١ ديسمبر ٢٠٢٦): الفيديو الترحيبي يفضل في المكتبة زي ما هو، بس مايتعرضش ككارت في كروت الدليل
HIDE_FROM_GUIDE_CARDS={'m2Me4yQt6ws'}

SUBSCRIBE_GUIDES_ALWAYS={'ecommerce','pet-supplies'}
def glcount(n,count_only=False,move_line=False,force_sub=False):
    """Count line for guide videos; selected guides keep the subscribe button up top and move the same note below videos."""
    if (n in (1,2) and not count_only) or force_sub:
        line=''  # محمد (٢٣ ديسمبر ٢٠٢٦): مفيش سطر «انتظرونا» في أي دليل فيه فيديو منشور
        return ('<div class="gsoon">'+line
                +'<a class="btn sub" href="'+CH+'" target="_blank" rel="noopener noreferrer"><span>يسعدنا انضمامك إلى</span><br><span>قناة مهارات النجاح</span></a></div>')
    return '<p class="gvline">'+vcount(n)+' في الدليل ده</p>'
def w(name,s): open(name,'w',encoding='utf8').write(fixw(s))

TV=sum(1 for i in items if i['k']=='V')
TS=sum(1 for i in items if i['k']=='S')
feat=[('<svg viewBox="0 0 48 48" width="44" height="44" fill="none" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><circle cx="22" cy="26" r="16" stroke="#e11d48"/><circle cx="22" cy="26" r="9" stroke="#f97316"/><circle cx="22" cy="26" r="3" fill="#e11d48" stroke="none"/><path d="M22 26 40 8M34 8h6v6" stroke="#0d2257"/></svg>','تحقيق التوازن<br>بين العمل والحياة'),('<svg viewBox="0 0 48 48" width="44" height="44" fill="none" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M17 33c0-3-5-6-5-12a12 12 0 0 1 24 0c0 6-5 9-5 12z" fill="#fde047" stroke="#f59e0b"/><path d="M18 39h12M20 44h8" stroke="#0d2257"/><path d="M24 3v3M7 9l2 2M41 9l-2 2" stroke="#f59e0b"/></svg>','أفكار ملهمة<br>للحياة الأفضل'),('<svg viewBox="0 0 48 48" width="44" height="44" fill="none" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="28" width="8" height="14" rx="1.500" fill="#4ade80"/><rect x="20" y="20" width="8" height="22" rx="1.500" fill="#22c55e"/><rect x="34" y="10" width="8" height="32" rx="1.500" fill="#16a34a"/><path d="M6 20 20 10l8 5 14-10" stroke="#0d2257" stroke-width="3"/></svg>','تطوير المهارات<br>وبناء القدرات'),('<svg viewBox="0 0 48 48" width="44" height="44" fill="none" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M14 6h20v12a10 10 0 0 1-20 0z" fill="#fbbf24" stroke="#d97706"/><path d="M14 10H7v4a7 7 0 0 0 7 7M34 10h7v4a7 7 0 0 1-7 7" stroke="#d97706"/><path d="M24 28v7M16 42h16M18 35h12v7H18z" fill="#fbbf24" stroke="#d97706"/></svg>','خطوات بسيطة<br>لتحقيق النجاح'),('<svg viewBox="0 0 48 48" width="44" height="44" fill="none" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M4 18l8-6 10 4 6-2 8 4 8 2v10l-8 2" stroke="#1d4ed8"/><path d="M4 18v12l8 2 8 8 4-2 4 4 5-3-2-4" stroke="#0d2257" fill="#bfdbfe"/><path d="M22 16l6 8a4 4 0 0 1-6 5l-6-6" stroke="#1d4ed8"/></svg>','نصائح عملية<br>لتطبيقها في حياتك')]
# ---- مساعدك الشخصي: شريط تحت الهيدر + زر عائم (فكرة ٣)
AST_CSS='''<style>
.astrip{background:linear-gradient(90deg,#13306f,#0d2257);border-bottom:1px solid #ffffff1a}
.astrip-in{display:block;text-align:center;padding:8px 0}
.astrip-t{display:block;max-width:322px;margin:0 auto;color:#fff;font-size:13.5px;font-weight:700;line-height:1.6;white-space:normal}
.astrip-b{display:inline-block;vertical-align:middle;margin-inline-start:8px;background:#f97316;color:#fff;text-decoration:none;font-size:12.5px;font-weight:800;padding:4px 14px;border-radius:999px;white-space:nowrap}
.afab{position:fixed;left:14px;bottom:16px;z-index:99;display:inline-flex;align-items:center;gap:6px;background:#f97316;color:#fff;text-decoration:none;font-size:13px;font-weight:800;padding:10px 14px;border-radius:999px;box-shadow:0 8px 20px #0000003d}
@media(min-width:760px){.astrip-t{max-width:640px;font-size:15px}}
</style>'''
AST_STRIP='<div class="astrip"><div class="wrap astrip-in"><span class="astrip-t">عندك مشكلة؟ اكتبها ومساعدك يلاقيلك الفيديو<a class="astrip-b" href="assistant.html">جرّب</a></span></div></div>'
AST_FAB='<a class="afab" href="assistant.html"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M12 2a7 7 0 0 0-7 7v5l-2 3v1h18v-1l-2-3V9a7 7 0 0 0-7-7zm0 20a3 3 0 0 0 3-3H9a3 3 0 0 0 3 3z"/></svg><span>مساعدك الشخصي</span></a>'
# ---- شريط «خريطة مشروعك» في الرئيسية: تحت شريط المساعد وفوق الكارت الكبير
PM_CSS='''<style>
.pmstrip{padding:12px 0 4px}
.pmcard{display:flex;align-items:center;gap:12px;background:#fff;border:1px solid #e5e8f0;border-radius:16px;padding:14px 16px;box-shadow:0 6px 18px #0d22571f}
.pmtxt{flex:1;min-width:0}
.pmlab{display:inline-flex;align-items:center;gap:7px;font-size:13px;font-weight:800;color:#b45309}
.pmico{display:inline-flex;align-items:center;justify-content:center;width:26px;height:26px;border-radius:8px;background:#fdf1d8;color:#c2820a}
.pmh{margin:8px 0 5px;font-size:17.5px;font-weight:900;line-height:1.35;color:#12336f}
.pmp{margin:0;font-size:12.8px;line-height:1.65;color:#4b5563}
.pmb{flex:0 0 auto;display:inline-flex;align-items:center;gap:6px;background:#f97316;color:#fff;text-decoration:none;font-size:13.5px;font-weight:800;padding:11px 13px;border-radius:12px;white-space:nowrap;box-shadow:0 4px 10px #f9731640}
.pmb:active{transform:translateY(1px)}
@media(min-width:760px){.pmstrip{padding:18px 0 6px}.pmcard{padding:18px 22px;gap:20px}.pmh{font-size:21px}.pmp{font-size:15px}.pmb{font-size:15px;padding:13px 20px}}
</style>'''
PM_STRIP='<div class="wrap pmstrip"><div class="pmcard"><div class="pmtxt"><span class="pmlab"><span class="pmico"><svg viewBox="0 0 24 24" width="19" height="19" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" d="M9 4 3 6.5v13L9 17l6 2.5 6-2.5v-13L15 6.5 9 4zM9 4v13M15 6.5v13"/></svg></span>خريطة مشروعك</span><p class="pmh">عندك مشروع وعايز تطوّره؟</p><p class="pmp">دليل عملي. اختار نشاطك وشوف أفكار تنفع في شغلك.</p></div><a class="pmb" href="map.html#acts"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" d="M15 6l-6 6 6 6"/></svg><span>اختار نشاطك</span></a></div></div>'
# ---- index
h=head('مهارات النجاح | طور مهاراتك وحقق أهدافك','محتوى ملهم ومفيد يساعدك على تطوير الذات وتحقيق التوازن بين العمل والحياة.','index.html')
h+=f'''<main>
<section class="hero"><div class="wrap herow">
<div class="htxt"><div class="hcard"><span class="hcap"><img src="assets/logo.png" alt="مهارات النجاح" width="96" height="96"></span>
<div class="tblock"><h1 class="t1">دليلك العملي لمهارات الشغل والحياة</h1><i class="swoosh"></i><div class="t2">تعلم <b>•</b> تطور <b>•</b> استثمر</div></div>
<p class="hsub">محتوى متنوع ومجاني في مختلف المجالات، يساعدك على التعلم وتطوير الذات واكتساب مهارات جديدة، في العمل والحياة، وبناء مستقبل أفضل.</p>
<div class="hpills"><a class="hp g" href="self-growth.html">التطوير الذاتي</a><a class="hp b" href="skills.html">المهارات</a><a class="hp p" href="cat-money.html">المال والاستثمار</a></div></div></div>
<div class="himg"><img src="assets/hero.jpg" alt="مهارات النجاح: نجاح وتوازن في الحياة" width="635" height="475"></div>
</div></section>
<div class="wrap"><ul class="feat">{''.join(f'<li><span class="fi">{a}</span><span>{b}</span></li>' for a,b in feat)}</ul></div>
<section class="wrap newbox">{NEWCSS}<div class="newhead"><h2>أحدث الفيديوهات</h2><a class="all" href="{CH}/videos" target="_blank" rel="noopener noreferrer">← شاهد كل الجديد</a></div>
<div class="newgrid">{''.join(vcard(i,True,new=isnew(i)) for i in latestV)}</div>
<div class="newsubrow"><h3 class="newsub">أحدث الشورتس</h3><a class="all" href="shorts.html">كل الشورتس ←</a></div>
<div class="newgrid">{''.join(vcard(i,True,new=isnew(i)) for i in latestS)}</div></section>
<section class="wrap" id="cats"><h2 class="sec"><span>اكتشف مجالات التطوير</span></h2>
<div class="pills"><span>{vcount(TV)}</span><span>{TS} شورت</span><span>{TV+TS} إجمالي</span></div>
<div class="cgrid">{''.join(catcard(c) for c in ORDER)}</div>
<p class="note">أرقام كل مجال بتجمع كل مقاطعه اللي على الموقع.</p></section>
<section class="why"><div class="wrap whyw"><div class="whytxt"><h2>لماذا مهارات النجاح؟</h2><ul class="checks"><li>{TV+TS} مقطع: {vcount(TV)} و{TS} شورت</li><li>أسلوب مبسط وسهل الفهم</li><li>مناسب لكل من يبحث عن التطوير والنجاح</li></ul><a class="btn" href="{CH}" target="_blank" rel="noopener noreferrer">انضم إلينا الآن</a></div></div><div class="whyimg" role="img" aria-label="أنت قادر على تحقيق المزيد"></div></section>
</main>'''+foot()
h=h.replace('</head>',AST_CSS+PM_CSS+'</head>',1)
h=h.replace('<main>',AST_STRIP+PM_STRIP+'<main>',1)
h=h.replace('</body>',AST_FAB+'</body>',1)
w('index.html',h)
# ---- cat pages
def tabs(c):
    vs=[i for i in items if i['c']==c and i['k']=='V']; ss=[i for i in items if i['c']==c and i['k']=='S']
    _gv_extra=[byid[_x] for _x in _GCV.get(c,[]) if _x in byid and _x not in [i['id'] for i in vs]]
    _gs_extra=[byid[_x] for _x in _GCS.get(c,[]) if _x in byid and _x not in [i['id'] for i in ss]]
    vs=[byid[_x] for _x in PIN.get(c,[]) if _x in byid and _x not in [i['id'] for i in vs]]+_gv_extra+vs
    ss=_gs_extra+ss
    def grid(lst,idn,cls,extra=''):
        return f'<div class="vgrid {cls}" id="{idn}">'+''.join(vcard(i,False,n>=24) for n,i in enumerate(lst))+extra+'</div>'+(f'<div class="more"><button class="btn ghost" data-more="{idn}">عرض المزيد</button></div>' if len(lst)>24 else '')
    return vs,ss,grid
for c in ORDER:
    n,_=CATINFO[c]; vs,ss,grid=tabs(c)
    _sch=sched_for_cat(c)
    _nv=len(vs)
    _nvline=vcount(_nv)+((f' · {vcount(len(_sch))} قريب') if _sch else '')
    p=head(f'{n} | مهارات النجاح',f'مقاطع {n} من قناة مهارات النجاح على يوتيوب.','',path=f'cat-{c}.html')
    p+=f'''<main class="wrap catpage" style="--c:{COL[c]}"><nav class="crumb"><a href="index.html">الرئيسية</a> / <span>{n}</span></nav>
<div class="chead"><img src="assets/cat-{c}.jpg" alt="" width="433" height="272"><div><h1>{n}</h1><p>{_nvline} · {len(ss)} شورت</p></div></div>
<div class="tabs" role="tablist"><button class="tab on" data-tab="v{c}" role="tab">الفيديوهات ({_nv})</button><button class="tab" data-tab="s{c}" role="tab">الشورتس ({len(ss)})</button></div>
<div class="panel" id="pv{c}">{grid(vs,'v'+c,'',cat_extra(_sch))}</div><div class="panel" id="ps{c}" hidden>{grid(ss,'s'+c,'shorts')}</div>
</main>'''+foot()
    if _nv==0 and not ss:
        p=p.replace('</head>','<meta name="robots" content="noindex,follow"></head>',1)
    w(f'cat-{c}.html',p)
RELCSS=('<style>'
 '.vdesc a{color:#0b57d0;text-decoration:underline;text-underline-offset:2px}'
 '.vdesc a:hover,.vdesc a:focus-visible{color:#12336f}'
 '.gcard{display:flex;align-items:center;justify-content:space-between;gap:14px;background:#fff;border:1px solid #dbe6f7;border-inline-start:5px solid #f5b014;border-radius:14px;padding:14px 16px;margin:24px 0 4px;text-decoration:none;color:inherit;box-shadow:0 6px 18px #0d22570f;transition:border-color .15s,box-shadow .15s}'
 '.gcard:hover,.gcard:focus-visible{border-color:#f5b014;box-shadow:0 8px 22px #0d22571f}'
 '.gcardtxt{display:block;min-width:0}'
 '.gcardl{display:block;font-size:12.5px;font-weight:800;color:#a97800;margin-bottom:5px}'
 '.gcardn{display:block;font-size:19px;line-height:1.6;color:var(--navy);margin-bottom:4px}'
 '.gcardd{display:block;font-size:14px;line-height:1.75;color:#42526e}'
 '.gcardgo{flex:0 0 auto;display:inline-block;background:var(--navy);color:#fff;border-radius:10px;padding:10px 15px;font-size:13.5px;font-weight:800;white-space:nowrap}'
 '.gcard:hover .gcardgo{background:var(--blue)}'
 '.relgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:0 0 10px}'
 '.relcard{display:flex;flex-direction:column;background:#fff;border:1px solid #e2eaf6;border-radius:12px;overflow:hidden;text-decoration:none;color:inherit;transition:border-color .15s,box-shadow .15s}'
 '.relcard:hover,.relcard:focus-visible{border-color:#9fbcf0;box-shadow:0 6px 16px #0d22571a}'
 '.relcard img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;display:block;background:#0d2257}'
 '.relt{display:block;font-size:13.5px;line-height:1.65;padding:9px 10px 11px;font-weight:700;color:#12233f}'
 '@media(max-width:620px){.relgrid{grid-template-columns:1fr 1fr;gap:10px}.relt{font-size:12.5px;padding:8px 8px 10px}'
 '.gcard{padding:13px 14px;gap:10px;flex-direction:column;align-items:stretch}.gcardn{font-size:17px}.gcardgo{text-align:center;padding:11px 14px}}'
 '.vguide{margin:30px 0 4px;padding-top:20px;border-top:1px solid #e6e9f0}'
 '.vguideline{margin:0 0 14px;font-size:15px;line-height:1.8;color:#42526e}'
 '.vguideline a{color:#1d4ed8;font-weight:800;text-decoration:none;border-bottom:1px solid #bcd0f7}'
 '.vguideline a:hover{border-bottom-color:#1d4ed8}'
 '.vglbl{margin:0 0 10px;font-size:15px;font-weight:800;color:var(--navy)}'
 '.vgrid{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}'
 '.gvcard{background:#fff;border:1px solid #e6e9f0;border-radius:16px;padding:12px;display:flex;flex-direction:column;transition:border-color .15s,box-shadow .15s}'
 '.gvcard:hover,.gvcard:focus-within{border-color:#9fbcf0;box-shadow:0 6px 16px #0d22571a}'
 '.gvcard .mlink{display:block;text-decoration:none;color:inherit}'
 '@media(max-width:700px){.vgrid{grid-template-columns:1fr;gap:12px}}'
 '</style>')
def withrelcss(h):
    # ستايل كارت الدليل وقسم «باقي فيديوهات نفس الموضوع»: inline في صفحات الحلقات وتفاصيل الفيديو
    return h.replace('<link rel="stylesheet" href="assets/style.css">',
                     '<link rel="stylesheet" href="assets/style.css">'+RELCSS,1)
# ---- بلوك صفحة الفيديو: سطر «الفيديو ده جوه دليل …» + كارتين «شوف كمان»
VGUIDE={}
# الأدلة الجديدة بتتأخر في الترتيب عشان سطر «الفيديو ده جوه دليل» في الصفحات القديمة ما يتغيرش
_VG_DEFER=('psychology','management')
for _vpass in (0,1):
  for _vgrp in _GD0:
    for _vx in _vgrp['guides']:
        if _vx.get('hidden'): continue
        if (_vx['slug'] in _VG_DEFER) != (_vpass==1): continue
        _gs=_vx['slug']
        _gv=(_GV0.get('guides',{}).get(_gs) or {})
        _gids=[r[0] for r in (_gv.get('v') or [])]
        _gids+=[v['id'] for v in sched_for_guide(_gs) if v['id'] not in _gids]
        _name=_gv.get('name') or _vx.get('name') or _gs
        for _ix,_vid in enumerate(_gids):
            VGUIDE.setdefault(_vid,(_gs,_name,_gids,_ix))
def vguideblock(i):
    e=VGUIDE.get(i['id'])
    if not e: return ''
    _slug,_name,_ids,_ix=e
    _lbl=_name if _name.startswith('دليل') else 'دليل '+_name
    _nxt=[v for v in _ids[_ix+1:] if v!=i['id']][:2]
    if len(_nxt)<2:
        for _v in reversed([x for x in _ids[:_ix] if x!=i['id']]):
            if len(_nxt)>=2: break
            if _v not in _nxt: _nxt.append(_v)
    _cards=''
    for _vid in _nxt:
        _d=byid.get(_vid)
        if not _d: continue
        _dd=dur(_d.get('d'))
        _cards+=('<div class="gvcard"><a class="mlink" href="v/'+_vid+'.html">'
                 '<span class="mimg"><img src="'+th(_vid)+'" alt="" loading="lazy" width="480" height="360">'
                 '<span class="play" aria-hidden="true"></span>'+('<span class="dur">'+_dd+'</span>' if _dd else '')+'</span>'
                 '<span class="mbody"><span class="mt">'+E(_d['t'])+'</span><span class="mg">دليل عملي بالخطوات</span></span></a></div>')
    _out=('<section class="vguide"><p class="vguideline">الفيديو ده جوه <a href="map-guide-'+_slug+'.html">'+E(_lbl)+'</a></p>')
    if _cards: _out+='<p class="vglbl">فيديوهات ذات صلة</p><div class="vgrid">'+_cards+'</div>'
    return _out+'</section>'
# ---- باقي فيديوهات نفس الموضوع في صفحة تفاصيل الفيديو (نفس القسم)
def vrel(i):
    pool=[x['id'] for x in items if x['k']=='V' and x['c']==i['c'] and x['id']!=i['id'] and x['id'] in DESC]
    if not pool: return ''
    cards=''
    for x in pool[:6]:
        cards+=(f'<a class="relcard" href="v/{x}.html"><img src="https://i.ytimg.com/vi/{x}/mqdefault.jpg" alt="" loading="lazy" width="320" height="180">'
                f'<span class="relt">{E(byid[x]["t"])}</span></a>')
    return f'<h2 class="epsec">باقي فيديوهات نفس الموضوع</h2><div class="relgrid">{cards}</div>'
# ---- video detail pages
import re as _re
os.makedirs('v',exist_ok=True)
_URLRE=_re.compile(r'https?://[^\s<>"]+')
def linkify(h):
    """يحوّل أي لينك http(s) جوه نص متعمول HTML لوصلة قابلة للضغط."""
    def rep(m):
        u=m.group(0); trail=''
        while u and u[-1] in '.,،؛':
            trail=u[-1]+trail; u=u[:-1]
        if u.endswith(')') and u.count('(')==0:
            trail=')'+trail; u=u[:-1]
        if not u: return m.group(0)
        return f'<a href="{u}" target="_blank" rel="noopener noreferrer">{u}</a>'+trail
    return _URLRE.sub(rep,h)
def fmt(d):
    out=[]
    for line in d.split('\n'):
        line=fixw(line.strip())
        if not line: continue
        if line.startswith('#'):
            out.append('<p class="tags">'+' '.join(f'<span>{E(t)}</span>' for t in line.split())+'</p>')
        elif line.startswith('-') or line.startswith('•'):
            out.append('<p class="bl">'+linkify(E(line.lstrip('-• ').strip()))+'</p>')
        else: out.append('<p>'+linkify(E(line))+'</p>')
    return ''.join(out)
for i in items:
    if i['k']!='V' or i['id'] not in DESC: continue
    n,_=CATINFO[i['c']]
    p=head(f"{i['t']} | مهارات النجاح",fixw(DESC[i['id']].split('\n')[0])[:150],'',base=True,path=f"v/{i['id']}.html",img=f"https://i.ytimg.com/vi/{i['id']}/hqdefault.jpg",imgw=480,imgh=360,ogtype='video.other')
    p+=f'''<main class="wrap vpage" style="--c:{COL[i['c']]}"><nav class="crumb"><a href="index.html">الرئيسية</a> / <a href="cat-{i['c']}.html">{n}</a> / <span>تفاصيل الفيديو</span></nav>
<article class="vdetail"><a class="vthumb" href="{url(i)}" target="_blank" rel="noopener noreferrer"><img src="{th(i['id'])}" alt="" width="480" height="360"><span class="play on" aria-hidden="true"></span></a>
<div class="vinfo"><h1>{E(i['t'])}</h1><div class="vdesc">{fmt(DESC[i['id']])}</div>
<div class="epcta v"><span class="epctatxt">الحلقة دي هتفرق في شغلك</span><div class="vbtns"><a class="btn yt" href="{url(i)}" target="_blank" rel="noopener noreferrer">ابدأ بخطوة</a>{shbtn(url(i),i['t'],thumb(i),'مشاركة',cls='lg',aria='مشاركة الفيديو',site=SITE)}<a class="btn sub" href="{SUB}" target="_blank" rel="noopener noreferrer"><span>يسعدنا انضمامك إلى</span><br><span>قناة مهارات النجاح</span></a></div></div></div></article>{vguideblock(i)}{vrel(i)}</main>'''+foot()
    open(f"v/{i['id']}.html",'w',encoding='utf8').write(withrelcss(fixw(p)))
# ---- hubs
def hub(fn,title,sub,cats):
    p=head(f'{title} | مهارات النجاح',sub,fn,path=fn)
    pool=[i for i in items if i['c'] in cats and i['k']=='V'][:12]
    p+=f'''<main class="wrap"><div class="phead"><h1>{title}</h1><p>{sub}</p></div>
<div class="cgrid hubgrid">{''.join(catcard(c) for c in cats)}</div>
<h2 class="sec"><span>أحدث الفيديوهات</span></h2><div class="vgrid">{''.join(vcard(i) for i in pool)}</div></main>'''+foot()
    w(fn,p)
hub('skills.html','المهارات','مهارات عملية في الوقت والتركيز، والمبيعات والتسويق، والإدارة والوظيفة، والعقارات.',['time','sales','mgmt','realestate'])
hub('self-growth.html','التطوير الذاتي','افهم نفسك وطوّر تفكيرك وابدأ التغيير من الداخل.',['psych','success'])
hub('life-success.html','النجاح في الحياة','المال والاستثمار وبناء حياة أكثر أماناً واستقراراً.',['money','stocks'])
# ---- categories page (image cards, most videos first)
def pcard(c):
    n,s=CATINFO[c]; v=cnt[c]['V']
    return (f'<a class="pcard" href="cat-{c}.html" style="--c:{COL[c]}"><img src="assets/cat-{c}.jpg" alt="{n}" loading="lazy" width="433" height="272">'
      f'<span class="pb"><span class="pn">{vcount(v)}</span><span class="go">←</span></span></a>')
_p=head('الأقسام | مهارات النجاح','اختر القسم اللي يناسبك وابدأ التعلم','categories.html')
_p+=f'''<main class="wrap"><div class="phead"><h1>الأقسام</h1><p>اختر القسم اللي يناسبك وابدأ التعلم</p></div>
<div class="pgrid">{''.join(pcard(c) for c in sorted(ORDER,key=lambda c:-cnt[c]['V']))}</div></main>'''+foot()
w('categories.html',_p)
# ---- start here page
PATHS=[
{
"slug": "self",
"name": "اكتشف قدراتك واصنع فرصتك",
"c": "#f97316",
"d": "الأساس: تعرف إنت فين، تحدد هدفك، وتمشي بانضباط.",
"why": "بنبدأ بالصورة الكبيرة والهدف، بعدين الانضباط، وبعدها المهارة اللي بتتحاسب عليها.",
"groups": [
[
"ابدأ بالفيديو التعريفي",
[
"m2Me4yQt6ws"
]
],
[
"شوف صورتك الحالية",
[
"Vy3S780fe1E",
"1a6LDDvQIJg",
"f4WRN-I3R5E",
"fvDv6ZaAhGo",
"f9lD7U5gXdk",
"dRgNv_BtEns",
"-sWM-nimeMQ",
"8bJBFu3B7PU",
"X8PL_8YJYg4",
"oW8W0tFlxMQ",
"J7TqZR9XxQI",
"NmX4l7JAhMU",
"LOdYMI-d_bY",
"aL8r83GfHAE"
]
],
[
"حدد هدفك",
[
"8pYQo2tmNXw",
"AJSGzswO5Ps",
"374W9G-XL1U",
"jeS7XuO6C1U",
"y-p7vOyV0kA",
"lTbpUQYLuNk"
]
],
[
"الانضباط والإنجاز",
[
"fuyCA1-EsvA",
"qRca_TuOxUE",
"hen7hQw-cfg",
"X4lKTTgZF_c",
"nIykoGRg0tI",
"o4E8FcT3yec"
]
],
[
"مهارتك وسوقك",
[
"7VmxSDHDVfA",
"q195c8bC_vk",
"PrIKS2rmU7U"
]
],
[
"لسه بدري تبدأ",
[
"_gsnbK0kKoQ",
"1BRsKmvvPgY",
"cO2S6XzxzDk",
"vmXvARraw80",
"l4_Ck7oEO7g",
"-50mGtO9tsY",
"hzU8DO-Qajw",
"NRWZgKndbM4",
"HP2nX9KFHws",
"ZR-6_uS1S2E",
"8QNsU7cbwTM",
"mNeVmHc2fyY",
"KB9qUN4_oeA",
"DgDGmvDDk48"
]
]
]
},
{
"slug": "mind",
"name": "اكتشف طريقة تفكيرك واتخذ قرارات أفضل",
"c": "#7c3aed",
"d": "تفكيرك وطاقتك وانتباهك، واللي بيوقفك.",
"why": "بنبدأ من جوه: أفكارك وطاقتك، وبعدين إرادتك، وبعد كده تعاملك مع الناس.",
"groups": [
[
"افهم أفكارك",
[
"Q72jetIHEZM",
"U7-0qai1wn4",
"vSZVyyP7-b0",
"aQ-IJdMSu2Y",
"Im5FtyYyzj0",
"YPS2ivVBygw"
]
],
[
"طاقتك وحدودك",
[
"uPU57R-XbZc",
"ekblwh558ac",
"GCPbjnF7Fq4"
]
],
[
"إرادتك",
[
"XAjVd8F9wyg",
"CECJ8rcBx18"
]
],
[
"تعامل مع الناس",
[
"DR9aKEy5ffI",
"812KbAki85M",
"TKYNqrOjhyA",
"_G91qdOZiJo",
"U24vYLUr1bw"
]
],
[
"برنامج 30 يوم",
[
"33lO8g-UTAw",
"ACtbNb6WeT0",
"p_U759XrDl4",
"u9Ony3g1qyA",
"Tivv6Fr2TeE",
"p8kqlRjzVcA"
]
]
]
},
{
"slug": "time",
"name": "نظّم وقتك",
"c": "#0ea5e9",
"d": "من ضياع اليوم لحد أول ساعة بتحدد كل حاجة.",
"why": "الأول تشوف وقتك بيروح فين، بعدين ترجّع انتباهك، وبعدها الروتين والعادات.",
"groups": [
[
"وقتك بيروح فين",
[
"APnoLHppZTw",
"wbEtU3A-dfk",
"B22QHRT3hHk",
"EqT3srRMii0",
"9euCGgvgNbQ",
"sMoi1oefAPU"
]
],
[
"رجّع تركيزك",
[
"q51b_miXw60",
"ziUuYE3WPM8"
]
],
[
"أول ساعة",
[
"CaXFQ0TLMEU",
"X1eqA83QcyA"
]
],
[
"عاداتك",
[
"z6t9yzEi1Hg",
"4g-4Efm685c"
]
],
[
"نظّم وقتك",
[
"3FoAQl2ee7w",
"PI_OUYXBTqI"
]
]
]
},
{
"slug": "money",
"name": "كيف تصنع ثروتك",
"c": "#16a34a",
"d": "فلوسك، دخلك، وأصولك، وإزاي تفكر فيهم صح.",
"why": "مش هتقدر تحوّل دخلك لأصول قبل ما تعرف فلوسك بتروح فين، ولا تستثمر قبل ما تفهم الفرق بين الدخل والثروة.",
"groups": [
[
"افهم فلوسك",
[
"JfP2VqOX7bg",
"6wMxExLb2tY",
"AGA0QOkpi6A",
"FMZdXNIJJi8",
"stIXOhT6DT4",
"LiFqLKc1Hoc"
]
],
[
"حوّل دخلك لأصول",
[
"tUc1PeA1jGI",
"leGDDPzxnyE",
"fy757eew6FA",
"xR7fukdHD3I",
"zvkmul1WIZs",
"s00K0MtTGls"
]
],
[
"ادّخر وخطط",
[
"5SWFqfNJB2c",
"rfdKuWXhbR4",
"xoUXKaLTuO8",
"bsO8xluWUWc",
"elP0aGE6Lm0"
]
],
[
"عاداتك المالية",
[
"nkN7FioAQ-U",
"SkMOfT-vdFg",
"_UqRl03IO7U"
]
],
[
"عقلية الثروة",
[
"J567KcubQl8",
"XkJsY6iQbPs",
"DC3D6OrmMYw",
"st00qgxgzho",
"cC2heHNFQ30",
"1RpIq4eP0rE",
"LjaTyLZL06k",
"V00K1hEPvlo",
"tP4UZrsYHQw",
"mnjXslEU8Xs",
"HE2_fh0veHI",
"O0cDOXTpXwQ",
"4UJAJEdVEy4",
"J0T_W2hvmDA",
"eERKf-stK3M",
"7XzzEOgBKXI",
"mFW_oGE9yNg",
"zMbYiv3IwI0",
"Uhfyhkaztus",
"vQNIsl17vcA"
]
]
]
},
{
"slug": "stocks",
"name": "استثمر بذكاء: البورصة والأسهم",
"c": "#0d2257",
"d": "من مفهوم السوق لحد أول صفقة بخطة.",
"why": "الفهم الأول، بعدين النفس والتجهيز، بعدين قراءة السوق، والتحليل في الآخر لأنه محتاج أساس قبله.",
"groups": [
[
"افهم السوق",
[
"1eP4OFgmoiA",
"bdjDlF4ac3s",
"x7zu9vuPQno",
"XrKBZA3HRKE",
"dLYyvj0_eT4",
"WNlXSgJVuRU",
"NCxw2skBKOU"
]
],
[
"المستثمر ونفسه",
[
"NZLpbPzD-ZY",
"sgsSIRPCPds",
"WQECHgXlR84"
]
],
[
"جهّز نفسك للتداول",
[
"ZJomXmionEY",
"Wx_blHCPXx8",
"YluQdQTCTxs"
]
],
[
"اقرأ حركة السوق",
[
"gYVLPPEVyy8",
"ddezQdA0s8s",
"VVc8Wi5_utw",
"aBnc3J4F1No",
"jFOuXuw8VQI",
"uowC8oujseY",
"XzD3ZFuGGIM",
"xQMdoGfDVB8",
"53cCXhmtMtM",
"UZg257GxjTo",
"R-XJEhxxy_0"
]
],
[
"خطتك وهدفك",
[
"ZEUqYOelPIg",
"-5LsdVtXvnI",
"cBJqzlgDlD4"
]
]
]
},
{
"slug": "re",
"name": "اكتشف السوق العقاري",
"c": "#0f766e",
"d": "شراء وإيجار وبيع، من غير ما تتسرع.",
"why": "الأول تفهم السوق والإعلانات، بعدين قرار الإيجار أو التمليك، وبعدها البيع والوسيط، والاستثمار في الآخر.",
"groups": [
[
"افهم السوق والإعلانات",
[
"jN6MUceCEZU",
"Y86O8WKvBxI",
"mBB5ilnxMXw"
]
],
[
"إيجار ولا تمليك",
[
"V9NhdMRyX3M"
]
],
[
"البيع والوسيط",
[
"q_7key6paqw",
"IDpa7Fcm7Cc"
]
],
[
"استثمر في العقار",
[
"-m08XAs0s_0"
]
]
]
},
{
"slug": "work",
"name": "إدارة الأعمال وقيادة الفريق",
"c": "#e11d48",
"d": "شغلك ومسارك، وفريقك، ومشروعك.",
"why": "شغلك كموظف الأول، بعدين إدارتك للفريق، وبعدها مشروعك، عشان تجرّب التنفيذ قبل ما تدير ناس.",
"groups": [
[
"شغلك ومسارك",
[
"kd2KtWOe1mQ",
"vlqe7wOWtFs",
"tMRl6EB2CtY",
"ce9pJzqcFU8",
"paH2KWbiDyo"
]
],
[
"إدارة وقيادة",
[
"eAYamvn1-go",
"rjzD5HcS8T0",
"kvXAEhnAPtw"
]
],
[
"مشروعك",
[
"q9byN_nQOfw",
"Avz-Of3n9Ns",
"B1SEVoa1HdI"
]
]
]
},
{
"slug": "sales",
"name": "استراتيجيات التسويق وزيادة المبيعات",
"c": "#d97706",
"d": "العميل والقيمة والسعر والإقناع.",
"why": "مبتقدرش تدافع عن سعرك قبل ما تعرف قيمة اللي بتبيعه، ومبتقدرش تقنع قبل ما تفهم عميلك.",
"groups": [
[
"افهم عميلك",
[
"Kuphy8dSqKY",
"rFw7iaX9TwA",
"waBNg4W_o8o",
"PVUWLf2f6Xs"
]
],
[
"القيمة والسعر",
[
"eP1NqR83oUk",
"qqn4NvgCnCI",
"pfWSR-t3RBw",
"cWfSQII441A",
"sGoHZfBKndQ"
]
],
[
"أقنع واغلب",
[
"HZqJdMijdfI",
"g-tTV9WjztM",
"kdoBMgBCiLQ"
]
]
]
}
]
PCSS='<style>'+r'''.pwrap{max-width:920px}
.pintro{background:linear-gradient(135deg,#0d2257,#13306f 55%,#1d4ed8);border-radius:22px;padding:26px 22px;color:#fff;margin:6px 0 20px}
.pintro .eb{display:inline-block;font-size:12px;font-weight:800;letter-spacing:.5px;color:#ffd88a;background:rgba(255,255,255,.12);padding:5px 12px;border-radius:999px}
.pintro h1{margin:12px 0 10px;font-size:25px;line-height:1.4;color:#fff}
.pintro p{margin:0 0 10px;font-size:14px;line-height:1.85;color:#dbe6ff}
.pintro p:last-child{margin-bottom:0}
.plist{display:flex;flex-direction:column;gap:12px}
.prow{height:152px}
.pmain h3{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.pmain p{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.prow{position:relative;display:flex;gap:13px;align-items:center;background:#fff;border:1px solid #dfe9f8;border-radius:18px;padding:14px 16px;text-decoration:none;color:inherit;box-shadow:0 6px 18px rgba(13,34,87,.06);overflow:hidden;min-height:104px}
.pimg{flex:0 0 auto;width:56px;height:56px;border-radius:14px;overflow:hidden;background:var(--pt);border:1px solid var(--pb);display:block}
.pimg img{display:block;width:100%;height:100%;object-fit:cover}
.prow:before{content:"";position:absolute;top:0;bottom:0;right:0;width:6px;background:var(--pc)}
.pnum{flex:0 0 auto;width:46px;height:46px;border-radius:14px;background:var(--pt);color:var(--pc);font-weight:800;font-size:18px;display:grid;place-items:center;border:1px solid var(--pb)}
.pmain{flex:1;min-width:0}
.pmain h3{margin:0;font-size:17.5px;color:#0d2257;line-height:1.4}
.pmain p{margin:5px 0 0;font-size:13px;color:#4a5b7a;line-height:1.6}
.pmeta{display:flex;gap:7px;margin-top:8px;flex-wrap:wrap}
.chip{font-size:11.5px;font-weight:800;padding:3px 9px;border-radius:999px;background:#eef3fb;color:#3b5a92}
.chip.c{background:var(--pt);color:var(--pc)}
.pgo{flex:0 0 auto;width:32px;height:32px;border-radius:50%;background:var(--pt);color:var(--pc);font-weight:800;font-size:17px;display:grid;place-items:center;border:1px solid var(--pb)}
.pend{margin:18px 0 4px;font-size:13.5px;color:#4a5b7a;text-align:center}
.crumb{display:inline-flex;gap:6px;align-items:center;font-size:13px;color:#3b5a92;text-decoration:none;margin:4px 0 12px;font-weight:700}
.phead{border-radius:20px;padding:22px 20px;background:var(--pt);border:1px solid var(--pb);margin-bottom:14px}
.phead h1{margin:0;font-size:24px;color:#0d2257;line-height:1.4}
.phead .m{margin-top:10px;display:flex;gap:7px;flex-wrap:wrap}
.why{display:flex;gap:10px;background:#fff;border:1px solid #dfe9f8;border-radius:16px;padding:13px 15px;margin-bottom:14px}
.why b{color:var(--pc);font-size:13px;white-space:nowrap}
.why span{font-size:13px;color:#42526e;line-height:1.7}
.rows{display:grid;grid-template-columns:1fr 1fr;gap:12px;align-items:start}
.rows .vw,.rows .vc{height:100%}
.rows .vfoot{display:flex;align-items:center;justify-content:space-between;gap:6px;margin-top:4px}
.rows .dlink{font-size:11.5px;padding:2px 0}
.rows .shbtn{font-size:11px;padding:4px 8px;gap:4px}
.rows .shbtn svg{width:13px;height:13px}
.rows .tt{font-size:13px;line-height:1.55}
.stg{display:flex;align-items:center;gap:9px;margin:20px 0 10px}
.stg .sl{width:5px;height:20px;border-radius:3px;background:var(--pc);flex:0 0 auto}
.stg h2{margin:0;font-size:15.5px;color:#0d2257;line-height:1.4}
.nextp{margin:22px 0 8px;display:flex;gap:10px;align-items:center;justify-content:space-between;background:#0d2257;color:#fff;border-radius:16px;padding:14px 16px;text-decoration:none}
.nextp span{font-size:12.5px;color:#c9d8ff}
.nextp b{font-size:15px}
@media(min-width:760px){
 .pintro{padding:34px 32px}.pintro h1{font-size:32px}.pintro p{font-size:15px;max-width:780px}
 .plist{display:grid;grid-template-columns:1fr 1fr;gap:14px;grid-auto-rows:1fr}
 .prow{flex-direction:column;align-items:stretch;padding:20px;gap:0;height:100%;min-height:170px}
 .pimg{width:48px;height:48px;margin-bottom:12px;border-radius:12px}
 .prow:before{top:0;bottom:auto;left:0;right:0;height:6px;width:auto}
 .pmain h3{font-size:19px}
 .pmain p{margin-top:7px;font-size:13.5px;min-height:38px}
 .pmeta{margin-top:12px}
 .pgo{position:absolute;top:16px;left:16px;width:30px;height:30px;font-size:16px}
 .phead{padding:26px}.phead h1{font-size:30px}
 .rows{gap:14px}
 .rows .tt{font-size:14.5px}
 .rows .dlink{font-size:13px}
 .rows .shbtn{font-size:12px;padding:5px 10px}
 .stg{margin:26px 0 12px}.stg h2{font-size:17px}
}'''+'</style>'
PTITLE='مسارات لتطوير مهاراتك وصناعة مستقبلك'
PP1='اكتشف مجموعة من المسارات المعرفية والعملية التي تساعدك على تطوير قدراتك، وتوسيع خبراتك، واكتساب المهارات اللازمة لتحقيق أهدافك وبناء مستقبل أفضل.'
PP2='اكتشف مسارات متخصصة تجمع بين المعرفة والتطبيق العملي، وتهدف إلى تنمية قدراتك، وتعزيز مهاراتك، وتوسيع آفاقك في مختلف المجالات. استثمر في تطوير ذاتك، واكتسب الخبرات التي تدعم تطورك الشخصي والمهني، وتساعدك على اتخاذ قرارات أكثر وعيًا، واغتنام الفرص، وتحقيق أهدافك بكفاءة وثبات.'
def _tint(h,p):
    h=h.lstrip('#'); r,gg,b=[int(h[i:i+2],16) for i in (0,2,4)]
    f=lambda c:round(c+(255-c)*p)
    return '#%02x%02x%02x'%(f(r),f(gg),f(b))
CAT2PATH={'money':'money','success':'self','stocks':'stocks','time':'time','sales':'sales','psych':'mind','mgmt':'work','realestate':'re','projects':'work'}
_placed={x for p in PATHS for _,ids in p['groups'] for x in ids}
_extra={}
for _i in items:
    if _i['k']=='V' and _i['id'] not in _placed: _extra.setdefault(CAT2PATH.get(_i['c'],'self'),[]).append(_i['id'])
def _pitems(p):
    gl=[]
    for gi,(gn,ids) in enumerate(p['groups']):
        ids=[x for x in ids if x in byid]
        if gi==len(p['groups'])-1: ids=ids+_extra.get(p['slug'],[])
        if ids: gl.append((gn,ids))
    return gl
def _pw(name,html_):
    return html_
_rows=[]
CATIMG={'self':'success','mind':'psych','time':'time','money':'money','stocks':'stocks','re':'realestate','work':'mgmt','sales':'sales'}
for p in PATHS:
    p['gl']=_pitems(p); p['n']=sum(len(x) for _,x in p['gl'])
    pt=_tint(p['c'],.90); pb=_tint(p['c'],.72)
    _rows.append(f'<a class="prow" href="path-{p["slug"]}.html" style="--pc:{p["c"]};--pt:{pt};--pb:{pb}"><span class="pimg"><img src="assets/cat-{CATIMG.get(p["slug"],"success")}.jpg" alt="" width="56" height="56" loading="lazy"></span><span class="pmain"><h3>{p["name"]}</h3><p>{p["d"]}</p><span class="pmeta"><span class="chip c">{vcount(p["n"])}</span></span></span><span class="pgo">←</span></a>')
_first=PATHS[0]['name']
sp0=head('خد أول خطوة من هنا | مهارات النجاح',PP1,'start.html',path='start.html').replace('</head>',PCSS+'</head>',1)
sp0+=f'<main class="wrap pwrap"><section class="pintro"><span class="eb">خد أول خطوة من هنا</span><h1>{PTITLE}</h1><p>{PP1}</p><p>{PP2}</p></section><div class="plist">'+''.join(_rows)+f'</div><p class="pend">مش عارف تبدأ منين؟ ابدأ بمسار «{_first}».</p></main>'+foot()
w('start.html',sp0)
for k,p in enumerate(PATHS):
    pt=_tint(p['c'],.92); pb=_tint(p['c'],.72)
    rr=''
    for gn,ids in p['gl']:
        rr+=f'<div class="stg"><span class="sl"></span><h2>{gn}</h2></div><div class="rows">'
        for x in ids:
            i=byid[x]
            rr+=vcard(i)
        rr+='</div>'
    nx=PATHS[(k+1)%len(PATHS)]
    pg=head(p['name']+' | مهارات النجاح',p['d'],'start.html',path='path-'+p['slug']+'.html').replace('</head>',PCSS+'</head>',1)
    pg+=f'<main class="wrap pwrap" style="--pc:{p["c"]};--pt:{pt};--pb:{pb}"><a class="crumb" href="start.html">→ خد أول خطوة من هنا</a><section class="phead"><h1>{p["name"]}</h1><p style="margin:8px 0 0;font-size:14px;color:#42526e;line-height:1.7">{p["d"]}</p><div class="m"><span class="chip c">{vcount(p["n"])}</span></div></section><div class="why"><b>ليه الترتيب ده</b><span>{p["why"]}</span></div>{rr}<a class="nextp" href="path-{nx["slug"]}.html"><span>المسار التالي</span><b>{nx["name"]} ←</b></a></main>'+foot()
    w('path-'+p['slug']+'.html',pg)

# ---- static pages
def page(fn,title,body,active=''):
    w(fn,head(f'{title} | مهارات النجاح',title,active,path=fn)+f'<main class="wrap prose"><h1>{title}</h1>{body}</main>'+foot())
page('about.html','من نحن',f'''<p>مهارات النجاح قناة على يوتيوب، تقدم محتوى مبسطاً في تطوير الذات، والنجاح، وإدارة الوقت والتركيز، والمبيعات والتواصل، والمال والاستثمار، والعقارات.</p>
<p>هدفنا أن نقدم أفكاراً عملية بلغة سهلة تساعدك على تحقيق التوازن بين العمل والحياة. تضم القناة حالياً {vcount(TV)} و{TS} شورت.</p>
<p>هذا الموقع واجهة تنظم محتوى القناة حسب المجال. كل مقطع يفتح على يوتيوب في صفحة جديدة.</p>
<p><a class="btn" href="{CH}" target="_blank" rel="noopener noreferrer">زور القناة على يوتيوب</a></p>''','about.html')
faq=[('ما هي مهارات النجاح؟','قناة يوتيوب تقدم محتوى في تطوير الذات والنجاح وتحقيق التوازن بين العمل والحياة.'),
('أين أشاهد المقاطع؟','اضغط على أي مقطع وسيفتح على يوتيوب في صفحة جديدة.'),
('ما الفرق بين الفيديو والشورت؟','الفيديو مقطع أطول يشرح الفكرة بتفصيل. الشورت مقطع قصير رأسي بفكرة واحدة سريعة.'),
('كيف أتابع الجديد؟','اشترك في القناة على يوتيوب، أو افتح قسم «أحدث الفيديوهات» في الصفحة الرئيسية.'),
('هل محتوى البورصة والاستثمار نصيحة مالية؟','لا. محتوى الأسهم والاستثمار للتعليم والمعرفة فقط، وليس توصية بالشراء أو البيع. القرار مسؤوليتك، ويفضل استشارة مختص.'),
('هل الموقع يجمع بياناتي؟','لا. الموقع لا يطلب تسجيلاً ولا يجمع بيانات. التفاصيل في صفحة سياسة الخصوصية.')]
page('faq.html','الأسئلة الشائعة',''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faq))
page('privacy.html','سياسة الخصوصية','''<p>نحترم خصوصيتك. الموقع ثابت ومش بيطلب منك إنشاء حساب ولا بيانات شخصية (مفيش اسم ولا إيميل ولا رقم)، ومفيهوش نماذج اشتراك ولا تعليقات.</p>
<h2>الصور والمقاطع</h2><p>تُحمّل صور المقاطع المصغرة من خوادم يوتيوب. عند الضغط على أي مقطع تنتقل إلى يوتيوب، وتسري هناك سياسة الخصوصية الخاصة بيوتيوب.</p>
<h2>إحصائيات الزيارات</h2><p>بنستخدم أداتين لإحصاء الزيارات، والهدف واحد: نعرف أكتر الصفحات اللي بيستخدمها الزوار فنحسّن المحتوى اللي بيفيد فعلاً. الإحصاء مجمّع، مش لمعرفة شخص بعينه.</p>
<p><b>Google Analytics</b> (كود القياس G-6JXD0CVE8X) بيحسب عدد الزيارات والصفحات الأكثر استخدامًا ومصدر الزيارة والجهاز المستخدم، وبيستخدم ملفات تعريف ارتباط (كوكيز) عشان يميّز الزيارة. البيانات بتتعالج عند Google حسب سياسة الخصوصية بتاعتها.</p>
<p><b>GoatCounter</b> عدّاد زيارات بسيط بيحافظ على الخصوصية، من غير ملفات تعريف ارتباط، وبيحسب عدد الزيارات لكل صفحة بس.</p>
<p>مفيش بيانات شخصية بتتطلب منك على الموقع، ومفيش حاجة بتربط الزيارة باسمك. ولو مش حابب الإحصاء، امنع ملفات تعريف الارتباط أو استخدم مانع تتبع من المتصفح، والصفحات هتفتح عادي.</p>
<h2>روابط خارجية</h2><p>يحتوي الموقع على روابط إلى يوتيوب وفيسبوك. نحن غير مسؤولين عن سياسات الخصوصية في المواقع الخارجية.</p>
<h2>محتوى الاستثمار</h2><p>المحتوى المتعلق بالأسهم والاستثمار تعليمي فقط، وليس نصيحة مالية.</p>''')
w('404.html',head('الصفحة غير موجودة | مهارات النجاح','404','',path='404.html')+'<main class="wrap prose" style="text-align:center"><h1>الصفحة غير موجودة</h1><p><a class="btn" href="index.html">العودة للرئيسية</a></p></main>'+foot())
# ---- videos page
allV=[i for i in items if i['k']=='V']
vp=head('الفيديوهات | مهارات النجاح',f'{vcount(len(allV))} في التطوير الذاتي والنجاح والمهارات، الأحدث أولاً.','videos.html',path='videos.html')
vp+=f'''<main class="wrap"><div class="phead"><h1>الفيديوهات</h1><p>{vcount(len(allV))}، الأحدث أولاً.</p></div>
<div class="vgrid" id="allvd">{''.join(vcard(i,False,n>=24) for n,i in enumerate(allV))}</div>'''
if len(allV)>24: vp+='<div class="more"><button class="btn ghost" data-more="allvd">عرض المزيد</button></div>'
vp+='</main>'+foot()
w('videos.html',vp)
# ---- shorts page
sp=head(f'الشورتس | مهارات النجاح',f'{len(allS)} شورت قصير في التطوير الذاتي والنجاح والمهارات وإدارة الوقت.','shorts.html',path='shorts.html')
sp+=f'''<main class="wrap"><div class="phead"><h1>الشورتس</h1><p>{len(allS)} شورت قصير، فكرة واحدة في أقل من دقيقة.</p></div>
<div class="vgrid shorts" id="allsh">{''.join(vcard(i,False,n>=24) for n,i in enumerate(allS))}</div>'''
if len(allS)>24: sp+='<div class="more"><button class="btn ghost" data-more="allsh">عرض المزيد</button></div>'
sp+=f'<p class="note">القناة تضم {TS} شورت، وكلها معروضة هنا.</p>'
sp+='</main>'+foot()
w('shorts.html',sp)

# ---- خريطة مشروعك
import mapgen
MAP=mapgen.load()
MAPVID=mapgen.load_videos()
MAPTEXT=mapgen.load_texts()
_MDPATH=next((x for x in ('tools/map_detail_additions.json','map_detail_additions.json','../tools/map_detail_additions.json') if os.path.exists(x)),None)
MAPDETAIL=json.load(open(_MDPATH,encoding='utf8')) if _MDPATH else {}
_gvpath=next((x for x in ('tools/guide_videos.json','guide_videos.json','../tools/guide_videos.json') if os.path.exists(x)),None)
_gipath=next((x for x in ('tools/guide_items.json','guide_items.json','../tools/guide_items.json') if os.path.exists(x)),None)
GI=json.load(open(_gipath,encoding='utf8')) if _gipath else {}

GV=json.load(open(_gvpath,encoding='utf8')) if _gvpath else {'guides':{},'all':[]}
# إعدادات عرض فيديوهات كل دليل على حدة (الدليل اللي مش مذكور هنا زي ما هو)
_laypath=next((x for x in ('tools/guide_layout.json','guide_layout.json','../tools/guide_layout.json') if os.path.exists(x)),None)
LAY=json.load(open(_laypath,encoding='utf8')) if _laypath else {}
# Scheduled activity assignments take priority over the older named guide lists.
for _gs_slug,_guide in GV.get('guides',{}).items():
    _sched_guide_ids={v['id'] for v in SCHED if v.get('activity')==_gs_slug}
    _guide['v']=[row for row in _guide['v'] if row[0] not in _sched_guide_ids]
_gp_path=next((x for x in ('tools/guides.json','guides.json','../tools/guides.json') if os.path.exists(x)),'tools/guides.json')
GUIDES=json.load(open(_gp_path,encoding='utf8'))['groups']
def mv(vid):
    i=byid.get(vid)
    if i: return {'id':vid,'t':i['t'],'d':i.get('d'),'k':'V'}
    s=MAPVID.get(vid)
    if not s: return None
    return {'id':vid,'t':s['t'],'d':s.get('d'),'k':'V'}
def map_cover(a):
    for g in a['groups']:
        for vid in g['ids']:
            if vid in byid: return vid
    return None
def map_share(path,title,img):
    return shbtn(SITE+path,title,img,'مشاركة',aria='مشاركة الصفحة',site=SITE)
def act_count(a):
    if a['slug']=='all' and GV.get('all'):
        return sum(len(g['v']) for g in GV['all'])
    return mapgen.count(a)+len(sched_for_guide(a['slug']))
def acard(a):
    cov=map_cover(a); img=(f'https://i.ytimg.com/vi/{cov}/hqdefault.jpg' if cov else 'assets/og.jpg')
    return (f'<div class="mcard act"><a class="mlink" href="map-{a["slug"]}.html">'
      f'<span class="mimg"><img src="{img}" alt="" loading="lazy" width="480" height="360"></span>'
      f'<span class="mbody"><span class="mt at">{E(a["name"])}</span><span class="msub">{E(a.get("short",""))}</span>'
      f'<span class="mg">دليل عملي بالخطوات</span><span class="mcount">{vcount(act_count(a))}</span></span></a>'
      f'<div class="vfoot">{map_share("map-"+a["slug"]+".html",a["name"],(img if img.startswith("http") else SITE+img))}</div></div>')
def mcard(vid,t=None):
    i=mv(vid)
    if not i: return ''
    ttl=t or i['t']
    if vid == 'q9byN_nQOfw':
        d=dur(i['d']); img=f'https://i.ytimg.com/vi/{vid}/mqdefault.jpg'; detail=f'v/{vid}.html'
        return (f'<div class="mcard"><a class="mlink" href="{E(url(i))}" target="_blank" rel="noopener noreferrer">'
          f'<span class="mimg"><img src="{img}" alt="" loading="lazy" width="320" height="180">'
          f'<span class="play" aria-hidden="true"></span><span class="dur">{d}</span>'
          +f'</span><span class="mbody"><span class="mt">{E(ttl)}</span><span class="mg">دليل عملي بالخطوات</span></span></a>'
          f'<div class="vfoot"><a class="dlink" href="{detail}">الوصف والتفاصيل</a>'
          f'{shbtn(url(i),ttl,img,"مشاركة",aria="مشاركة الفيديو",site=SITE)}</div></div>')
    d=dur(i['d']); img=th(vid); detail=f'm/{vid}.html'
    return (f'<div class="mcard"><a class="mlink" href="{E(url(i))}" target="_blank" rel="noopener noreferrer">'
      f'<span class="mimg"><img src="{img}" alt="" loading="lazy" width="480" height="360">'
      f'<span class="play" aria-hidden="true"></span>'
      +(f'<span class="dur">{d}</span>' if d else '')
      +f'</span><span class="mbody"><span class="mt">{E(ttl)}</span><span class="mg">دليل عملي بالخطوات</span></span></a>'
      f'<div class="vfoot"><a class="dlink" href="{detail}">الوصف والتفاصيل</a>'
      f'{map_share(detail,ttl,img)}</div></div>')
# أوصاف اتسحبت أوتوماتيك من يوتيوب (مش مكتوبة بإيد صاحب الموقع)
_APATH=next((x for x in ('tools/auto_descriptions.json','auto_descriptions.json','../tools/auto_descriptions.json') if os.path.exists(x)),None)
_AUTO={x['id'] for x in json.load(open(_APATH,encoding='utf8'))} if _APATH else set()
_MPATH=next((x for x in ('../tools/descriptions.json','tools/descriptions.json','descriptions.json') if os.path.exists(x)),None)
if _MPATH:
    # الوصف المكتوب بإيد صاحب الموقع بيكسب على اللي اتسحب من يوتيوب
    _AUTO-= {x['id'] for x in json.load(open(_MPATH,encoding='utf8'))}
_EP_NOISE=re.compile(r'^(الوصف(\s*\(يوتيوب\))?\s*:?|الفصول\s*:?|المصادر\s*:?|الهاشتاجات?\s*:?|الموقع\s*:?)$')
_EP_PROMO=('كل الحلقات والتفاصيل على موقعنا','كل الحلقات على موقعنا','تابعنا على','اشترك في القناة')
def _ep_ok(s):
    """سطر ينفع يبقى بند حقيقي: مش لينك، ولا عنوان قسم، ولا سطر فصول بتوقيت، ولا سطر ترويجي."""
    s=s.strip()
    if not s or len(s)<4: return False
    if 'http://' in s or 'https://' in s or 'www.' in s: return False
    if s.startswith('#') or s.endswith(':'): return False
    if _EP_NOISE.match(s): return False
    if any(s.startswith(p) for p in _EP_PROMO): return False
    if re.search(r'\d{1,2}:\d{2}',s): return False
    return True
_REF_HEAD=re.compile(r'(مراجع|المراجع|المصادر|مصادر|للقراءة|اقرا|اقرأ)')
_REF_START=re.compile(r'^(تقرير|دراسة|مراجعة|ورقة|بحث|كتاب|مقال|مصدر|المرجع)')
def _ep_refs(body):
    """أول سطر عنوان مراجع + أسطر البنود اللي هي مراجع مش خطوات عملية."""
    ref_at=len(body)
    for j,l in enumerate(body):
        if l[:1] not in '-•' and len(l)<80 and _REF_HEAD.search(l):
            ref_at=j; break
    refs=set()
    for j,l in enumerate(body):
        if l[:1] not in '-•': continue
        txt=l.lstrip('-• ').strip()
        nxt=body[j+1] if j+1<len(body) else ''
        if j>ref_at or re.match(r'^https?://',txt) or re.match(r'^https?://',nxt) or _REF_START.match(txt):
            refs.add(j)
    return ref_at,refs
def ep_content(vid):
    d=DESC.get(vid)
    if not d: return None
    body=[fixw(l.strip()) for l in d.split('\n') if l.strip() and not l.strip().startswith('#')]
    _ref_at,_refs=_ep_refs(body)
    bullets=[l.lstrip('-• ').strip() for j,l in enumerate(body) if l[:1] in '-•' and j not in _refs]
    bullets=[b for b in bullets if _ep_ok(b)]
    SKIP=('مناسب ل','مفيد ل','الكلام موجه','الفيديو موجه','ومفيد','وكمان لو','ومفيد كمان')
    plain=[l for l in body if l[:1] not in '-•' and not l.rstrip().endswith(':') and not l.startswith(SKIP) and _ep_ok(l)]
    steps=[l for l in body if re.match(r'^\d+[\.\)]',l) and _ep_ok(l)]
    if len(bullets)>=2:
        key=bullets[:3]
    elif _ref_at<len(body) or vid in _AUTO:
        key=[]   # قسم مراجع أو وصف يوتيوب خام: مفيش بنود عملية، فالقسم بيتشال
    else:
        key=plain[2:5][:3]
    return {'sum':(plain[:1] if vid in _AUTO else plain[:2]),'key':key,'steps':steps}
MAPINTRO=['كل مشروع ناجح بيبدأ بفهم صحيح لطبيعة السوق واحتياجات العملاء.',
'في «خريطة مشروعك» بنقدم لك دليلك العملي لاكتشاف مهارات النجاح في مختلف الأنشطة التجارية، من المحلات والمطاعم ومعارض السيارات إلى المشروعات الخدمية والتجارية.',
'هتتعرف على أهم التحديات اللي بتواجه أصحاب المشروعات، وأسباب ضعف المبيعات وتراجع الأرباح، وإزاي تطور الإدارة والتسويق وتكسب ثقة العملاء وتستغل فرص السوق.',
'من فهم مشروعك إلى تطويره.. خطوات عملية تساعدك تتجنب الأخطاء، وتكتشف الفرص، وتبني مشروعًا أكثر نجاحًا واستقرارًا.']
mp=head('خريطة مشروعك | مهارات النجاح','دليلك العملي لاكتشاف مهارات النجاح في مختلف الأنشطة التجارية.','map.html',path='map.html')
mp+='<main><section class="maphero"><div class="wrap"><h1>خريطة مشروعك</h1><div class="ms">مهارات النجاح</div>'
mp+=''.join(f'<p>{p}</p>' for p in MAPINTRO)
_vtot=sum(1 for i in items if i['k']=='V')
mp+=f'<p class="topfilter"><a class="btn ghost" href="filter.html">كل الفيديوهات ({_arn(_vtot)}) — فلتر</a></p>'
_gp=[]
# مجموعات بتتشال من أكورديون «الأنشطة» في map.html بس — صفحة الدليل نفسها بتتبني زي ما هي
_ACTS_HIDE={'selfdev'}
for _g in GUIDES:
    if _g.get('slug') in _ACTS_HIDE: continue
    _links=''.join(f'<li><a href="map-guide-{x["slug"]}.html">{E(x["name"])}</a></li>' for x in _g['guides'] if not x.get('hidden'))
    _gp.append('<details class="agrp"><summary><span class="agrpt">'+E(_g["name"])+'</span>'
               '<svg class="chev" viewBox="0 0 24 24" width="15" height="15" aria-hidden="true">'
               '<path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.6" '
               'stroke-linecap="round" stroke-linejoin="round"/></svg></summary>'
               '<ul>'+_links+'</ul></details>')
_gp.append('<details class="agrp"><summary><span class="agrpt">التطوير الذاتي</span>'
           '<svg class="chev" viewBox="0 0 24 24" width="15" height="15" aria-hidden="true">'
           '<path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.6" '
           'stroke-linecap="round" stroke-linejoin="round"/></svg></summary><ul>'
           '<li><a href="cat-psych.html">فهم النفس والتفكير</a></li>'
           '<li><a href="cat-success.html">النجاح والتحفيز والتغيير</a></li>'
           '<li><a href="map-focus.html">التركيز والوقت والعادات</a></li>'
           '<li><a href="self-growth.html">صفحة التطوير الذاتي</a></li>'
           '<li><a href="map-guide-success-motivation.html">دليل النجاح والتحفيز</a></li>'
           '<li><a href="map-guide-time-focus.html">إدارة الوقت والتركيز</a></li>'
           '<li><a href="map-guide-psychology.html">دليل فهم النفس والتفكير</a></li></ul></details>')
_dd=('<details class="actdd"><summary aria-haspopup="true">الأنشطة'
     '<svg class="chev" viewBox="0 0 24 24" width="15" height="15" aria-hidden="true">'
     '<path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
     '</summary><div class="actddpanel">'+''.join(_gp)+'</div></details>')
_used=set(x.get('activity') for _g2 in GUIDES for x in _g2['guides'] if x.get('activity'))
_rest=''.join(acard(a) for a in MAP['activities'] if a['slug'] not in _used and not a.get('parent'))
mp+='</div></section><section class="wrap mapbody"><div class="mapsec" id="acts" style="scroll-margin-top:80px"><span class="bar"></span><h2>حدد نشاط مشروعك</h2>'+_dd+'</div>'
if _rest: mp+='<div class="agrid">'+_rest+'</div>'
mp+='<p class="note">القسم بيزيد كل ما ينزل فيديو جديد على القناة يخص نشاط جديد.</p></section></main>'
mp+='<script>(function(){if(location.hash!==\'#acts\')return;var d=document.querySelector(\'.actdd\');if(d)d.open=true;var t=document.getElementById(\'acts\');if(t)t.scrollIntoView();})();</script>'+foot()
w('map.html',mp)
for a in MAP['activities']:
    _pa=a.get('parent')
    ap=head(f"{a['name']} | {_pa['name'] if _pa else 'خريطة مشروعك'}",a['desc'],(_pa['href'] if _pa else 'map.html'),path=f"map-{a['slug']}.html")
    inner=''
    for g in a['groups']:
        ids=[v for v in g['ids'] if mv(v)]
        if not ids: continue
        if g.get('title'): inner+=f'<div class="mapsec"><span class="bar"></span><h2>{E(g["title"])}</h2></div>'
        inner+='<div class="mgrid">'+''.join(mcard(v) for v in ids)+'</div>'
    _agc=GC.get(a['slug'])
    if _agc:
        _agi,_agm,_agf=guide_content_html(a['slug'])
        _lst=[]
        for g in a['groups']:
            for v in g['ids']:
                if mv(v): _lst.append(mcard(v))
                else:
                    _sv=next((z for z in SCHED if z['id']==v),None)
                    if _sv: _lst.append(sched_card_m(_sv))
        _hero=''
        _grid=''
        if _lst:
            _hero=('<div class="ghero"><span class="gherl">الفيديو الأساسي</span>'+_lst[0]+'</div>')
            if len(_lst)>1:
                _grid='<div class="mgrid">'+''.join(_lst[1:])+'</div>'
        inner=(_agi+_hero+_agm+_agf
               +'<div class="mapsec"><span class="bar"></span><h2>فيديوهات النشاط</h2></div>'
               +_grid)
    elif a['slug']!='all': inner+=guide_extra(sched_for_guide(a['slug']))
    _pc=(f'<a href="{_pa["href"]}">{E(_pa["name"])}</a> / ' if _pa else '<a href="map.html">خريطة مشروعك</a> / ')
    ap+=f'<main class="wrap mapbody"><nav class="crumb"><a href="index.html">الرئيسية</a> / '+_pc+f'<span>{E(a["name"])}</span></nav>'
    _cnt=act_count(a)
    if a['slug']=='all' and GV.get('all'):
        inner=''
        for _grp in GV['all']:
            inner+=f'<div class="mapsec"><span class="bar"></span><h2>{E(_grp["name"])}</h2></div>'
            inner+='<div class="mgrid">'+''.join(mcard(v,t) for v,t in _grp['v'])+'</div>'
    ap+=f'<div class="acthead"><h1>{E(a["name"])}</h1><p>{E(a["desc"])}</p><span class="mcount">{vcount(_cnt)}</span></div>'+inner+'</main>'+foot()
    _apg=withgcss(ap) if _agc else ap
    # صفحات أنشطة قديمة ليها دليل مقابل: الكونونيكال يروح للدليل عشان جوجل يفهرس الدليل مش النسخة القديمة
    _cov=CANON_OVR.get(a['slug'])
    if _cov:
        _apg=_apg.replace('<link rel="canonical" href="'+SITE+f'map-{a["slug"]}.html">',
                          '<link rel="canonical" href="'+SITE+_cov+'">',1)
    w(f"map-{a['slug']}.html",_apg)
# ---- صفحات الأدلة
def _gcard(x):
    a=next((v for v in MAP['activities'] if v['slug']==x.get('activity')),None)
    return ('<div class="agrid one">'+acard(a)+'</div>') if a else ''
# This short has no working detail page. Keep the video card, but do not emit a dead details link.
DETAIL_LINK_OMIT={'PZriFFvUpE0'}
for _g in GUIDES:
    for _x in _g['guides']:
        _p='map-guide-%s.html'%_x['slug']
        _h=head(f"{_x['name']} | خريطة مشروعك",(_x.get('desc') or (_x['name']+' ضمن '+_g['name']+' — دليل عملي لأصحاب المشروعات.')),'map.html',path=_p)
        _gv=GV.get('guides',{}).get(_x['slug']) or {}
        _lay=LAY.get(_x['slug']) or {}
        _sch=sched_for_guide(_x['slug'])
        _gdesc=_x.get('desc')
        _hasv=bool(_gv.get('v') or _sch or _lay.get('add'))
        _gi,_gm,_gf=guide_content_html(_x['slug'])
        _vl=[]
        for _s in _sch:
            _vl.append((_s['id'], _s.get('title') or (mv(_s['id']) or {}).get('t') or '', _s['at'], sched_state(_s)=='live'))
        _gorder=[]
        if _gv.get('groups'):
            for _grp in _gv['groups']:
                _gorder.append((_grp['name'],_grp.get('note') or '',[_r[0] for _r in _grp['v']]))
                for _r in _grp['v']:
                    _vl.append((_r[0],_r[1],None,True))
        else:
            for _r in _gv.get('v',[]):
                _vl.append((_r[0],_r[1],None,True))
        for _r in _lay.get('add',[]):
            _vl.append((_r[0],_r[1] or (mv(_r[0]) or {}).get('t') or '',_r[2] if len(_r)>2 else None,True))
        if _x.get('cat'):
            for _i2 in items:
                if _i2['k']=='V' and _i2.get('c')==_x['cat']:
                    _vl.append((_i2['id'],_i2['t'],None,True))
        _seen=set()
        _vl=[z for z in _vl if not (z[0] in _seen or _seen.add(z[0]))]
        _vl=[z for z in _vl if z[0] not in HIDE_FROM_GUIDE_CARDS]
        _wd=[z for z in _vl if z[2]]
        _wd.sort(key=lambda z:z[2],reverse=True)
        _vl=_wd+[z for z in _vl if not z[2]]
        if _lay.get('hero'):
            _pin=[z for z in _vl if z[0]==_lay['hero']]
            if _pin: _vl=_pin+[z for z in _vl if z[0]!=_lay['hero']]
        _hero=''
        _rest=''
        if _vl:
            _hid,_ht,_hat,_hlive=_vl[0]
            _lab='أحدث فيديو' if _hat else 'الفيديو الأساسي'
            _hero=('<div class="ghero"><span class="gherl">'+_lab+'</span>'+mcard(_hid,_ht)+'</div>')
            _others=[z for z in _vl[1:]]
            if _others:
                _cd=''.join(mcard(z[0],z[1]) for z in _others if z[3]) if _lay.get('cards') else ''
                if _cd:
                    _rest=('<div class="mapsec"><span class="bar"></span><h2>باقي فيديوهات الدليل</h2></div>'
                           '<div class="gmorecards">'+_cd+'</div>')
                _lr=[z for z in _others if not z[3]] if _cd else _others
                if _lr:
                    _rest+=('<p class="gmore"><b>'+('فيديوهات لسه هتنزل:' if _cd else 'باقي فيديوهات الدليل:')+'</b> '
                            +' · '.join(f'<a href="{("m/"+z[0]+".html") if z[3] else ("https://youtu.be/"+z[0])}">{E(z[1])}</a>' for z in _lr)
                            +'</p>')
        if _lay.get('videos_first') and _vl:
            _gd=GI.get(_x['slug']) or {}
            _itm={it['id']:it for it in _gd.get('items',[])}
            _vmap=_gd.get('videos') or {}
            if _gd.get('groups'): _vmap={}  # البنود بتتعرض مجموعات تحت، مش جوه كارت كل فيديو
            if _gv.get('reuse_items'):
                _itm={}; _vmap={}
                _ord=[_x['slug']]+[g for g in GI if not g.startswith('_') and g!=_x['slug']]
                for _gs in _ord:
                    _gdv=GI.get(_gs) or {}
                    for _it in _gdv.get('items',[]): _itm.setdefault(_it['id'],_it)
                    for _vid,_iids in (_gdv.get('videos') or {}).items():
                        if _vmap.get(_vid): continue
                        _vmap[_vid]=list(_iids)
            _durs=_gv.get('dur') or {}
            _rev={}
            for _vid,_ids in _vmap.items():
                for _iid in _ids: _rev.setdefault(_iid,[]).append(_vid)
            _cards=[]; _cardmap={}
            for _z in [z for z in _vl if z[3]]:
                _md=mv(_z[0]) or {}
                _dd=dur(_md.get('d') or _durs.get(_z[0]))
                _pane=''; _more=''; _cap=_lay.get('items_cap') or 0
                for _n,_iid in enumerate(_vmap.get(_z[0],[]),1):
                    _it=_itm.get(_iid)
                    if not _it: continue
                    _vids=_rev.get(_iid,[])
                    _chips=''
                    if len(_vids)>1:
                        _chips=('<span class="gchips">شوفها في: '+''.join('<a href="https://www.youtube.com/watch?v='+_vv+'" target="_blank" rel="noopener noreferrer">'+E((mv(_vv) or {}).get('t') or _vv)+'</a>' for _vv in _vids)+'</span>')
                    _gts=''
                    if _it.get('at') and _it.get('vid'):
                        _gts='<a class="gts" href="https://youtu.be/'+_it['vid']+'?t='+str(_tsec(_it['at']) or 0)+'" target="_blank" rel="noopener noreferrer">شوف الجزء ده في الفيديو '+E(_it['at'])+'</a>'
                    _stp=('<p class="gstep"><b>خطوة التنفيذ:</b> '+E(_it['step'])+'</p>') if _it.get('step') else ''
                    _blk=('<div class="gitem" id="'+E(_iid)+'"><h3>'+_arn(_n)+'. '+E(_it['title'])+'</h3><p>'+E(_it['text'])+'</p>'
                          +_stp+_gts+_chips+'</div>')
                    if _cap and _n>_cap: _more+=_blk
                    else: _pane+=_blk
                if _more:
                    _pane+=('<div class="grest" id="gr-'+_z[0]+'" hidden>'+_more+'</div>'
                            '<button type="button" class="gvbtn gvmore" data-rest="gr-'+_z[0]+'" aria-expanded="false">شوف باقي البنود</button>')
                _btns=((('<button type="button" class="gvbtn gvtog" data-panel="gp-'+_z[0]+'" aria-expanded="false"'
                           ' aria-controls="gp-'+_z[0]+'">بنود عملية</button>') if _pane else '')
                       + (('<a class="gvbtn" href="m/'+_z[0]+'.html">الوصف والتفاصيل</a>') if _z[0] not in DETAIL_LINK_OMIT else '')
                       +shbtn('https://www.youtube.com/watch?v='+_z[0],_z[1],th(_z[0]),'مشاركة',cls='gvbtn',aria='مشاركة الفيديو',site=SITE))
                _ch=('<div class="gvcard"><a class="mlink" href="https://www.youtube.com/watch?v='+_z[0]+'" target="_blank" rel="noopener noreferrer">'
                  '<span class="mimg"><img src="'+th(_z[0])+'" alt="" loading="lazy" width="480" height="360">'
                  '<span class="play" aria-hidden="true"></span>'+('<span class="dur">'+_dd+'</span>' if _dd else '')+'</span>'
                  '<span class="mbody"><span class="mt">'+E(_z[1])+'</span><span class="mg">دليل عملي بالخطوات</span></span></a>'
                  '<div class="gvbtns">'+_btns+'</div>'
                  '<div class="gpanel" id="gp-'+_z[0]+'" hidden>'
                  '<div class="gphead"><span class="gptitle">بنود عملية</span>'
                  '<button type="button" class="gpx" data-panel="gp-'+_z[0]+'" data-close="1" aria-label="إغلاق البنود">×</button></div>'
                  +_pane+'</div></div>')
                if _lay.get('vcard'):
                    _it0=byid.get(_z[0]) or dict(id=_z[0],t=_z[1],k='V',c='projects',d=_durs.get(_z[0]))
                    _ch=('<div class="vw">'+vcard0(_it0)
                         +'<div class="vfoot">'
                         +(('<button type="button" class="dlink gvtog" data-panel="gp-'+_z[0]+'" aria-expanded="false" aria-controls="gp-'+_z[0]+'">بنود عملية</button>') if _pane else '')
                         +(('<a class="dlink" href="m/'+_z[0]+'.html">الوصف والتفاصيل</a>') if _z[0] not in DETAIL_LINK_OMIT else '')
                         +shbtn('https://www.youtube.com/watch?v='+_z[0],_z[1],'https://i.ytimg.com/vi/'+_z[0]+'/mqdefault.jpg','مشاركة',aria='مشاركة الفيديو',site=SITE)
                         +'</div>'
                         +'<div class="gpanel" id="gp-'+_z[0]+'" hidden><div class="gphead"><span class="gptitle">بنود عملية</span>'
                         +'<button type="button" class="gpx" data-panel="gp-'+_z[0]+'" data-close="1" aria-label="إغلاق البنود">×</button></div>'+_pane+'</div>'
                         +'</div>')
                _cards.append(_ch); _cardmap[_z[0]]=_ch
            if _gorder:
                _grid=''
                for _gn,_gnt,_gids in _gorder:
                    _gc=[_cardmap[_i] for _i in _gids if _i in _cardmap]
                    if _gnt:
                        _grid+=('<div class="mapsec"><span class="bar"></span><h2>'+E(_gn)+'</h2></div>'
                                '<p class="gnote">'+E(_gnt)+'</p>')
                    if not _gc: continue
                    if not _gnt:
                        _grid+='<div class="mapsec"><span class="bar"></span><h2>'+E(_gn)+'</h2></div>'
                    _gcls='vgrid gvstart' if _lay.get('vcard') else 'gvgrid'+(' gvone' if len(_gc)==1 else (' gvodd' if len(_gc)%2 else ''))
                    _grid+='<div class="'+_gcls+'">'+''.join(_gc)+'</div>'
            else:
                _gcls='vgrid gvstart' if _lay.get('vcard') else 'gvgrid'+(' gvone' if len(_cards)==1 else (' gvodd' if len(_cards)%2 else ''))
                _grid=('<div class="mapsec"><span class="bar"></span><h2>فيديوهات الدليل</h2></div>'
                       '<div class="'+_gcls+'">'+''.join(_cards)+'</div>')
            _cardhtml=(glcount(len(_cards),bool(_lay.get('count_line')),_x['slug'] in SOON_LINE_BOTTOM,_x['slug'] in SUBSCRIBE_GUIDES_ALWAYS)+_grid+
                 '<script>(function(){var b=document.querySelectorAll("[data-panel]");'
                 'for(var i=0;i<b.length;i++){b[i].addEventListener("click",function(){'
                 'var id=this.getAttribute("data-panel");var p=document.getElementById(id);if(!p)return;'
                 'var closing=this.hasAttribute("data-close")||!p.hasAttribute("hidden");'
                 'if(closing){p.setAttribute("hidden","")}else{'
                 'var ps=document.querySelectorAll(".gpanel");for(var q=0;q<ps.length;q++){if(ps[q]!==p){ps[q].setAttribute("hidden","")}}'
                 'p.removeAttribute("hidden")}'
                 'var t=document.querySelectorAll(".gvtog");'
                 'for(var k=0;k<t.length;k++){if(t[k].getAttribute("data-panel")===id){t[k].setAttribute("aria-expanded",closing?"false":"true");}}'
                 '});}'
                 'var r=document.querySelectorAll(".gvmore");for(var j=0;j<r.length;j++){r[j].addEventListener("click",function(){'
                 'var d=document.getElementById(this.getAttribute("data-rest"));if(!d)return;'
                 'var vis=!d.hasAttribute("hidden");if(vis){d.setAttribute("hidden","")}else{d.removeAttribute("hidden")}'
                 'this.setAttribute("aria-expanded",vis?"false":"true");'
                 'this.textContent=vis?"شوف باقي البنود":"اقفل الباقي";});}'

                 '})();</script>')
            _sgroups=_gv.get('short_groups') or []
            if _sgroups:
                _sall=[]; _shtml=('<div class="mapsec"><span class="bar"></span><h2>شورتس الدليل</h2></div>')
                for _sgrp in _sgroups:
                    _sids=[_r[0] for _r in _sgrp['v'] if _r[0] in byid]
                    _sall+= [x for x in _sids if x not in _sall]
                    if not _sids: continue
                    _shtml+=('<div class="mapsec"><span class="bar"></span><h2>'+E(_sgrp['name'])+'</h2></div>'
                             '<div class="vgrid shorts">'+''.join(vcard(byid[_i],False,False) for _i in _sids)+'</div>')
                _shtml=_shtml.replace('</h2></div>','</h2></div>',1)
                _shtml=('<div class="mapsec"><span class="bar"></span><h2>شورتس الدليل</h2></div>'
                        '<p class="gvline">'+str(len(_sall))+' شورت في الدليل ده</p>'+_shtml.split('</h2></div>',1)[1])
                _cardhtml+=_shtml
            _smap={v['id']:v for v in SCHED}
            def _zcard(z):
                if not z[3] and z[0] in _smap: return sched_card_m(_smap[z[0]])
                return mcard(z[0],z[1])
            _gm=(_cardhtml if _cards else (glcount(len(_vl),bool(_lay.get('count_line')),_x['slug'] in SOON_LINE_BOTTOM,_x['slug'] in SUBSCRIBE_GUIDES_ALWAYS)+'<div class="mgrid">'+''.join(_zcard(z) for z in _vl)+'</div>'))+_gm
            _hero=''; _rest=''
        _pub=[z for z in _vl if z[3]]
        _isempty=(not _pub) and (not _gi) and (not _vl)
        if _isempty:
            _act=_x['name']
            if _x.get('cat'):
                _act=CATINFO.get(_x['cat'],(_x['name'],''))[0]
            else:
                for _pre in ('دليل إدارة ','دليل '):
                    if _act.startswith(_pre):
                        _act=_act[len(_pre):]; break
            _sect=('map-%s.html'%_x['activity']) if _x.get('activity') else 'map.html#acts'
            _body=('<div class="gempty"><p class="gvline">الدليل ده لسه بيتجهّز — قريبًا هتلاقي هنا فيديوهات '+E(_act)+'</p>'
                   '<a class="btn sub" href="'+CH+'" target="_blank" rel="noopener noreferrer"><span>يسعدنا انضمامك إلى</span><br><span>قناة مهارات النجاح</span></a>'
                   '<p class="glinks"><a href="map.html">← خريطة مشروعك</a><a href="'+_sect+'">'+E(_g['name'])+'</a></p></div>')
            _full=EMPTY_FULL.get(_x['slug'])
            if _full:
                _body+=('<div class="gblock gbp"><h2>بنود عملية</h2>'
                        '<p class="gbempty">لسه مفيش بنود عملية في الدليل ده. أول ما ينزل أول فيديو، بنكتب من كلامه ٣–٦ بنود عملية، وكل بند معاه «خطوة التنفيذ».</p></div>'
                        '<div class="gblock"><h2>الوصف</h2><p>'+E(_full['desc'])+'</p></div>'
                        '<div class="gblock"><h2>التفاصيل</h2><ul>'+''.join('<li>'+E(_d)+'</li>' for _d in _full['details'])+'</ul></div>'
                        '<div class="gblock"><h2>مشاركة</h2><p>ابعت الدليل لأي حد بيدير مشروع أو ناوي يبدأ.</p>'
                        '<div class="shrow">'+shbtn(SITE+'map-guide-'+_x['slug']+'.html',_x['name'],SITE+'assets/cat-projects.jpg','مشاركة الدليل',aria='مشاركة الدليل',site=SITE)+'</div></div>')
            _cch=''.join(mcard(z[0],z[1]) for z in _vl)
            if _cch:
                _body+='<div class="mgrid">'+_cch+'</div>'
        elif _gi:
            _body=_gi+_hero+_gm+grouped_items_html(_x['slug'])+_gf+_rest
        elif _lay.get('videos_first') and _gm:
            _body=_hero+_gm+grouped_items_html(_x['slug'])+_gf+_rest
        elif _vl:
            _body=(glcount(len(_vl),bool(_lay.get('count_line')),_x['slug'] in SOON_LINE_BOTTOM,_x['slug'] in SUBSCRIBE_GUIDES_ALWAYS)+
                   f'<div class="mgrid">'+''.join(mcard(z[0],z[1]) for z in _vl)+'</div>')
        else:
            _body=(_gcard(_x)+
                   '<p class="epnote">محتوى الدليل التفصيلي لسه بيتجهّز. هيتضاف هنا أول ما يكون جاهز.</p>')
        if _gdesc:
            _body='<p class="gintro">'+E(_gdesc)+'</p>'+_body
        # محمد (٢٣ ديسمبر ٢٠٢٦): سطر «انتظرونا» يختفي من أي دليل بقى فيه فيديو منشور
        if _x['slug'] in SOON_LINE_BOTTOM and not _pub:
            _body+='<p class="gvline">'+SOON_LINE+'</p>'
        if _x['slug'] in SUBSCRIBE_GUIDES_ALWAYS and 'class="btn sub"' not in _body:
            _cta=('<div class="gsoon"><a class="btn sub" href="'+CH+'" target="_blank" rel="noopener noreferrer">'
                  '<span>يسعدنا انضمامك إلى</span><br><span>قناة مهارات النجاح</span></a></div>')
            if _body.startswith('<p class="gintro">'):
                _end=_body.find('</p>')
                _body=_body[:_end+4]+_cta+_body[_end+4:]
            else:
                _body=_cta+_body
        _h+=(f'<main class="wrap mapbody"><nav class="crumb"><a href="index.html">الرئيسية</a> / '
             f'<a href="map.html">خريطة مشروعك</a> / <span>{E(_g["name"])}</span> / <span>{E(_x["name"])}</span></nav>'
             f'<div class="acthead"><h1>{E(_x["name"])}</h1>'
             f'<span class="mcount">{E(_g["name"])}</span></div>'
             +_body
             +f'<a class="nextp" href="map.html"><b>← رجوع لخريطة مشروعك</b></a></main>'+foot())
        _pg=withgcss(_h) if (_gi or _gm or 'class="gsoon"' in _h) else _h
        if _isempty:
            _pg=_pg.replace('</head>','<meta name="robots" content="noindex,follow">'
                '<style>.gempty{background:#fff;border:1px solid #e3ebfa;border-radius:16px;padding:22px 18px;text-align:center;box-shadow:0 8px 24px #0d22570d;margin:6px 0 18px}'
                '.gempty .gvline{font-size:16px;margin:0 0 16px;line-height:1.6}'
                '.gempty .glinks{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:16px 0 0;font-size:14px;color:#42526e}'
                '.gempty .glinks a{display:inline-block;margin:4px 3px 0;padding:6px 13px;border:1px solid #cfdcf3;border-radius:999px;background:#f6f9ff;color:#1b56b3;text-decoration:none;font-weight:700}'
                
                '</style></head>',1)
        if _isempty and EMPTY_FULL.get(_x['slug']):
            _pg=_pg.replace('</head>','<style>.gblock{background:#fff;border:1px solid #e3ebfa;border-radius:16px;padding:18px 16px;box-shadow:0 8px 24px #0d22570d;margin:0 0 14px}.gblock h2{font-size:17px;margin:0 0 10px;color:#0d2257}.gblock p{margin:0;line-height:1.8;font-size:15px;color:#243b53}.gblock ul{margin:0;padding:0 18px 0 0;font-size:15px;line-height:1.8;color:#243b53}.gblock li{margin:0 0 8px}.gblock .gbempty{color:#42526e}.gbp{border-color:#cfe0ff;background:#f7faff}.gblock .shrow{display:flex;justify-content:flex-start;margin-top:10px}.gblock .shrow .shbtn{display:inline-flex;align-items:center;gap:8px;padding:9px 16px;border:1px solid #cfdcf3;border-radius:999px;background:#f6f9ff;color:#1b56b3;font-weight:700;font-size:14px}</style></head>',1)
        if _lay.get('cards'):
            _pg=_pg.replace('</head>','<style>.gmorecards{display:grid;gap:12px;margin:14px 0}'
                             '.gmorecards .mcard{max-width:560px}</style></head>',1)
        w(_p,_pg)
# ---- الأدلة اللي اتدمجت: صفحاتها القديمة بتحوّل للدليل الجديد (مفيش لينك بيقع)
REDIRECTS={'gyms':'sports-gyms','sports-clubs':'sports-gyms',
           'accessories':'accessories-gifts-toys','gifts':'accessories-gifts-toys','toys':'accessories-gifts-toys'}
for _old,_new in REDIRECTS.items():
    _tgt='map-guide-'+_new+'.html'
    _nm=next((x['name'] for _gg in GUIDES for x in _gg['guides'] if x['slug']==_new),'خريطة مشروعك')
    w('map-guide-'+_old+'.html',
      '<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'
      '<meta name="viewport" content="width=device-width,initial-scale=1">'
      '<title>'+E(_nm)+' | خريطة مشروعك</title>'
      '<link rel="canonical" href="'+SITE+_tgt+'">'
      '<meta name="robots" content="noindex,follow">'
      '<meta http-equiv="refresh" content="0;url='+_tgt+'">'
      '<script>location.replace('+repr(_tgt)+')</script>'
      '</head><body style="font-family:system-ui,Tahoma,sans-serif;padding:24px;text-align:center">'
      '<p>الدليل ده بقى جزء من <a href="'+_tgt+'">'+E(_nm)+'</a>.</p>'
      '</body></html>')

# ---- أنشطة قسم التطوير الذاتي: بتظهر جوه صفحة القسم نفسها (self-growth.html)
_sgacts=[a for a in MAP['activities'] if a.get('parent')]
if _sgacts:
    _ins=('<h2 class="sec"><span>أنشطة القسم</span></h2><div class="agrid">'
          +''.join(acard(a) for a in _sgacts)+'</div>')
    _sgp=open('self-growth.html',encoding='utf8').read()
    _mark='<h2 class="sec"><span>أحدث الفيديوهات</span></h2>'
    assert _mark in _sgp
    w('self-growth.html',_sgp.replace(_mark,_ins+_mark,1))
# ---- صفحات الحلقات
def _step(x):
    return re.sub(r'^[0-9]+[\.\)]\s*','',x)
os.makedirs('m',exist_ok=True)
# خريطة كل صفحة حلقة: الفيديو -> الـcrumb + العنوان + بطاقة الدليل/النشاط + مجمّع «باقي الفيديوهات».
# بنجهّزها كلها الأول عشان لينك أي فيديو جوه القسم يختار الصفحة الصح.
_GMAP={}
for _g in GUIDES:
    for _x in _g['guides']:
        _GMAP[_x['slug']]=_g['name']
EP={}
def _ep_add(vid,crumb,t,coll,parent=None):
    if not mv(vid): return
    EP[vid]=dict(crumb=crumb,t=t,coll=coll,parent=parent)
def _acrumb(a):
    return f'<a href="map-{a["slug"]}.html">{E(a["name"])}</a>'
for a in MAP['activities']:
    _pool=[v for g in a['groups'] for v in g['ids']]
    _coll=dict(label='نشاط المشروع',name=a['name'],line=a.get('short') or a['desc'],
               href=f'map-{a["slug"]}.html',pool=_pool)
    for g in a['groups']:
        for vid in g['ids']:
            _ep_add(vid, _acrumb(a), None, _coll, a.get('parent'))
# الأنشطة اللي عندها محتوى دليل: صفحات فيديوهاتها بتشاور على الدليل
for a in MAP['activities']:
    if a['slug'] not in GC: continue
    _pool=[v for g in a['groups'] for v in g['ids']]
    _coll=dict(label='نشاط المشروع',name=a['name'],line=a.get('short') or a['desc'],
               href=f'map-{a["slug"]}.html',pool=_pool)
    for g in a['groups']:
        for vid in g['ids']:
            _ep_add(vid, _acrumb(a), None, _coll, a.get('parent'))
_GPOOL={}
for _g in GUIDES:
    _gids=[]
    for _x in _g['guides']:
        _gids+=[r[0] for r in ((GV.get('guides',{}).get(_x['slug']) or {}).get('v') or [])]+[s['id'] for s in sched_for_guide(_x['slug'])]
    for _x in _g['guides']:
        _GPOOL[_x['slug']]=_gids
for _gs,_gv in GV.get('guides',{}).items():
    _pool=[x[0] for x in _gv['v']]+[v['id'] for v in sched_for_guide(_gs)]
    _coll=dict(label='دليل النشاط',name=_gv['name'],group_pool=_GPOOL.get(_gs,[]),
               line='ضمن '+_GMAP.get(_gs,'خريطة مشروعك')+' — دليل عملي لأصحاب المشروعات.',
               href=f'map-guide-{_gs}.html',pool=_pool)
    for _id,_t in _gv['v']:
        if _id in EP: continue
        _ep_add(_id, f'<a href="map-guide-{_gs}.html">{E(_gv["name"])}</a>', _t, _coll)
for _grp in GV.get('all',[]):
    _coll=dict(label='القسم',name=_grp['name'],line='من قسم كل المشاريع',
               href='map-all.html',pool=[x[0] for x in _grp['v']],
               group_pool=[r[0] for _q in GV.get('all',[]) for r in _q['v']])
    for _id,_t in _grp['v']:
        if _id in EP: continue
        _ep_add(_id, '<a href="map-all.html">كل المشاريع</a>', _t, _coll)
for _v in SCHED:
    if not _v.get('activity') or sched_state(_v)!='live': continue
    if any(_a['slug']==_v['activity'] for _a in MAP['activities']): continue
    if _v['id'] in EP: continue
    _gs=_v['activity']
    _pool=[x[0] for x in (GV.get('guides',{}).get(_gs) or {}).get('v',[])]+[v['id'] for v in sched_for_guide(_gs)]
    _coll=dict(label='دليل النشاط',group_pool=_GPOOL.get(_gs,[]),name=_v.get('activity_name') or _gs,
               line='ضمن '+_GMAP.get(_gs,'خريطة مشروعك')+' — دليل عملي لأصحاب المشروعات.',
               href=f'map-guide-{_gs}.html',pool=_pool)
    _ep_add(_v['id'], f'<a href="map-guide-{_gs}.html">{E(_v.get("activity_name") or _gs)}</a>', _v['title'], _coll)
def _ep_link(vid):
    if vid in EP: return f'm/{vid}.html'
    if os.path.exists(f'v/{vid}.html'): return f'v/{vid}.html'
    return None
def _ep_rel(vid,n=6):
    c=EP[vid]['coll']
    out=[]
    def _fill(pool):
        for x in (pool or []):
            if x==vid or x in out: continue
            if not mv(x) or not _ep_link(x): continue
            out.append(x)
            if len(out)>=n: return True
        return False
    if _fill(c['pool']): return out
    if _fill(c.get('group_pool')): return out
    _c=(byid.get(vid) or {}).get('c')
    if _c:
        _fill([i['id'] for i in items if i['k']=='V' and i['c']==_c and i['id'] in DESC])
    return out[:n]
def rel_block(vid):
    ids=_ep_rel(vid)
    if not ids: return ''
    cards=''
    for x in ids:
        cards+=(f'<a class="relcard" href="{_ep_link(x)}"><img src="https://i.ytimg.com/vi/{x}/mqdefault.jpg" '
                f'alt="" loading="lazy" width="320" height="180"><span class="relt">{E(mv(x)["t"])}</span></a>')
    return f'<h2 class="epsec">باقي فيديوهات نفس الموضوع</h2><div class="relgrid">{cards}</div>'
def coll_card(vid):
    c=EP[vid]['coll']
    return (f'<a class="gcard" href="{c["href"]}"><span class="gcardtxt">'
            f'<span class="gcardl">{c["label"]}</span>'
            f'<b class="gcardn">{E(c["name"])}</b><span class="gcardd">{E(c["line"])}</span></span>'
            f'<span class="gcardgo">افتح الصفحة ←</span></a>')
def ep_write(vid):
    i=mv(vid)
    if not i or vid not in EP: return False
    e=EP[vid]
    title=e['t'] or i['t']
    c=ep_content(vid)
    _pp=e.get('parent')
    ttl=f"{title} | {_pp['name'] if _pp else 'خريطة مشروعك'}"
    _md0=MAPDETAIL.get(vid,{}) or {}
    sumtxt=_md0.get('disclaimer') or MAPTEXT.get(vid) or ((_md0.get('description') or [''])[0]) or (' '.join(c['sum']) if c and c['sum'] else '')
    dsc=(re.sub(r'\s+',' ',sumtxt) or title)[:150]
    ep=head(ttl,dsc,(_pp['href'] if _pp else 'map.html'),base=True,path=f"m/{vid}.html",img=f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg",imgw=480,imgh=360,ogtype='video.other')
    _pc=(f'<a href="{_pp["href"]}">{E(_pp["name"])}</a> / ' if _pp else '<a href="map.html">خريطة مشروعك</a> / ')
    ep+=f'<main class="wrap epage"><nav class="crumb"><a href="index.html">الرئيسية</a> / '+_pc+f'{e["crumb"]} / <span>الحلقة</span></nav>'
    ep+=f'<article class="epis"><h1>{E(title)}</h1>'
    if sumtxt:
        _paras=[x.strip() for x in sumtxt.split('\n') if x.strip()]
        ep+='<div class="epsum"><b>الحل</b>'+''.join(f'<p>{E(x)}</p>' for x in _paras)+'</div>'
    ep+=(f'<div class="epvideo"><a class="epfacade" href="{url(i)}" target="_blank" rel="noopener noreferrer" aria-label="شاهد الحلقة على يوتيوب">'
         f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="{E(title)}" width="480" height="360">'
         f'<span class="epplay" aria-hidden="true"></span></a></div>')
    if not sumtxt:
        ep+='<p class="epnote">محتوى الحلقة التفصيلي لسه مش متاح. الفيديو نفسه فيه الشرح كامل.</p>'
    _md=MAPDETAIL.get(vid)
    if _md:
        ep+='<h2 class="epsec">الوصف</h2><div class="mapdescription">'
        ep+=''.join(f'<p>{linkify(x)}</p>' for x in _md.get('description',[]))
        ep+='</div>'
        if _md.get('items'):
            ep+='<h2 class="epsec">بنود عملية</h2><ol class="eplist epitems">'
            ep+=''.join(f'<li>{E(x["text"])}'+(f' <a class="eptime" href="{url(i)}&amp;t={int(x["t"])}s" target="_blank" rel="noopener noreferrer">{E(x["at"])}</a>' if x.get('at') and x.get('t') is not None else '')+'</li>' for x in _md.get('items',[]))
            ep+='</ol>'
        if _md.get('chapters'):
            ep+='<h2 class="epsec">الشابترز</h2><ol class="eplist">'
            ep+=''.join(f'<li>{E(x)}</li>' for x in _md.get('chapters',[]))
            ep+='</ol>'
        if _md.get('sources'):
            ep+='<h2 class="epsec">المصادر</h2><ol class="eplist">'
            ep+=''.join((f'<li><a href="{E(x["url"])}" target="_blank" rel="noopener noreferrer">{E(x["text"])}</a></li>' if x.get('url') else f'<li>{E(x["text"])}</li>') for x in _md.get('sources',[]))
            ep+='</ol>'
    if not _md and c and c['key']:
        ep+='<h2 class="epsec">أهم ٣ حاجات تبدأ بها</h2><ol class="eplist">'+''.join(f'<li>{E(x)}</li>' for x in c['key'])+'</ol>'
    if not _md and c and c['steps']:
        ep+='<h2 class="epsec">الخطوات</h2><ol class="eplist">'+''.join('<li>'+E(_step(x))+'</li>' for x in c['steps'])+'</ol>'
    ep+='<div class="epcta"><span class="epctatxt">الحلقة دي هتفرق في شغلك</span>'
    ep+=f'<div class="epbtns"><a class="btn yt" href="{url(i)}" target="_blank" rel="noopener noreferrer">ابدأ بخطوة</a>{shbtn(SITE+f"m/{vid}.html",title,thumb(i),"مشاركة",cls="lg",aria="مشاركة الحلقة",site=SITE)}</div></div></article>'
    ep+=coll_card(vid)+rel_block(vid)+'</main>'+foot()
    w(f'm/{vid}.html',withrelcss(ep))
    return True
for _vid in EP:
    ep_write(_vid)
# ---- صفحة البحث: فهرس JSON مدمج + بحث client-side (يشتغل على GitHub Pages من غير سيرفر)
# بند الدليل اللي بيشرح كل فيديو: (slug الدليل, رقم البند) عشان سطر «موجود في» يوصل للبند نفسه
_GITEM={}
for _gs,_gc in GC.items():
    for _n,_it in enumerate(_gc.get('items') or [],1):
        _gv=_it.get('vid')
        if _gv and _gv not in _GITEM: _GITEM[_gv]=(_gs,_n)
def search_activity(vid, category):
    coll=(EP.get(vid) or {}).get('coll') or {}
    if coll.get('href') and coll.get('name'):
        href=coll['href']
        item=_GITEM.get(vid)
        if item and href==f'map-guide-{item[0]}.html': href+=f'#b{item[1]}'
        return coll['name'],href
    if category in CATINFO:
        return CATINFO[category][0],f'cat-{category}.html'
    return '',''

# Share the site's existing activity assignments with the personal assistant.
_astp=os.path.join('..','tools','assistant.html')
if os.path.exists(_astp):
    _ast=open(_astp,encoding='utf8').read()
    _ast_acts={i['id']:search_activity(i['id'],i['c'])
               for i in items if i['k']=='V'}
    _ast_json=json.dumps(_ast_acts,ensure_ascii=False).replace('</','<\\/')
    _ast_marker='/* assistant-activities */ {}'
    if _ast.count(_ast_marker)!=1: raise ValueError('Expected one assistant activity placeholder')
    w('assistant.html',_ast.replace(_ast_marker,_ast_json,1))
else: print('WARN: tools/assistant.html مش موجود')

_SIDX=[]
for _i in items:
    if _i['k']!='V': continue
    _vid=_i['id']
    if _vid in EP: _u=f'm/{_vid}.html'
    elif os.path.exists(f'v/{_vid}.html'): _u=f'v/{_vid}.html'
    else: continue
    _d=' '.join((DESC.get(_vid) or '').split())[:280]
    # صفحة «الوصف والتفاصيل»: صفحة الفيديو اللي فيها الوصف الكامل
    _det=f'v/{_vid}.html' if (_vid in DESC and os.path.exists(f'v/{_vid}.html')) else _u
    _an,_ah=search_activity(_vid,_i['c'])
    _at='موجود في: '+_an if _an else ''
    _SIDX.append([_i['t'],_u,_d,thumb(_i),dur(_i.get('d')),_at,_ah,_det])
_SPCSS=('<style>'
 '.spage{max-width:820px}'
 '.spage h1{font-size:32px;margin:6px 0 14px}'
 '.sform{display:flex;gap:8px;margin:0 0 10px}'
 '.sform input{flex:1;min-width:0;font:inherit;font-size:17px;padding:14px 16px;border:1px solid #c7d6ef;border-radius:14px;background:#fff;color:#0d2257}'
 '.sform input:focus{outline:none;border-color:#1d4ed8;box-shadow:0 0 0 3px #1d4ed822}'
 '.sform button{font:inherit;font-weight:800;font-size:16px;padding:0 20px;border:0;border-radius:14px;background:#0d2257;color:#fff;cursor:pointer}'
 '.scnt{margin:6px 0 14px;font-size:14px;color:#3b5a92;font-weight:700;min-height:20px}'
 '.sres{list-style:none;margin:0;padding:0;display:grid;gap:14px}'
 '.sres li{margin:0}'
 '.scard{background:#fff;border:1px solid #e2eaf6;border-radius:16px;overflow:hidden;box-shadow:0 4px 14px #0d225714;transition:transform .15s,box-shadow .15s}'
 '.scard:hover{transform:translateY(-2px);box-shadow:0 10px 24px #0d225726}'
 '.simg{display:block;position:relative;background:#0d2257;line-height:0}'
 '.simg img{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover}'
 '.sbody{display:block;padding:12px 14px 14px}'
 '.st{display:block;font-size:16.5px;font-weight:800;line-height:1.7;color:#12233f;text-decoration:none;text-align:center}'
 '.st:hover,.st:focus-visible{color:#1d4ed8}'
 '.sact{display:flex;align-items:center;gap:8px;margin-top:11px;background:#fdf6e7;border:1px solid #ebd9a8;border-inline-end:4px solid #d6a83e;border-radius:11px;padding:9px 12px;text-decoration:none}'
 '.sactx{flex:1;font-size:14px;font-weight:800;color:#12336f;line-height:1.6}'
 '.sar{flex:0 0 auto;color:#a97800;font-size:17px;line-height:1}'
 '.sact:hover{border-color:#d6a83e;background:#fcf1da}'
 '.sfoot{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px;margin-top:12px}'
 '.sempty{background:#f1f5fb;border:1px dashed #c7d6ef;border-radius:12px;padding:14px;color:#41536f;font-size:15px}'
 '@media(max-width:620px){.spage h1{font-size:26px}.sform input{font-size:16px;padding:13px 14px}.sform button{padding:0 16px;font-size:15px}.st{font-size:15.5px}.sactx{font-size:13px}}'
 '</style>')
_SPJS=('<script>var IDX='+json.dumps(_SIDX,ensure_ascii=False).replace('</','<\\/')+';var SHI='+json.dumps(SHARE_ICON)+';var SITE='+json.dumps(SITE)+';'
 r'''(function(){
var inp=document.getElementById("q"),out=document.getElementById("res"),cnt=document.getElementById("cnt");
var mm=location.search.match(/[?&]q=([^&]*)/);if(mm){inp.value=decodeURIComponent(mm[1].replace(/\+/g," "))}
function n(s){return String(s||"").toLowerCase().replace(/[\u0623\u0625\u0622\u0671]/g,"\u0627").replace(/\u0649/g,"\u064A").replace(/\u0629/g,"\u0647").replace(/[\u064B-\u0652\u0670\u0640]/g,"")}
var N=IDX.map(function(r){return [n(r[0]),n(r[2])]});
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c]})}
function card(r){
var d=r[4]?"<span class=\"dur\">"+esc(r[4])+"</span>":"";
var a=r[5]?"<a class=\"sact\" href=\""+esc(r[6])+"\"><span class=\"sactx\">"+esc(r[5])+"</span><span class=\"sar\" aria-hidden=\"true\">‹</span></a>":"";
return "<li><div class=\"scard\"><a class=\"simg\" href=\""+esc(r[1])+"\"><img src=\""+esc(r[3])+"\" alt=\"\" loading=\"lazy\" width=\"320\" height=\"180\">"+d+"</a>"
 +"<div class=\"sbody\"><a class=\"st\" href=\""+esc(r[1])+"\">"+esc(r[0])+"</a>"+a
 +"<div class=\"sfoot\"><a class=\"dlink\" href=\""+esc(r[7])+"\">الوصف والتفاصيل</a>"
 +"<button type=\"button\" class=\"shbtn\" data-share data-url=\""+esc(SITE+r[1])+"\" data-title=\""+esc(r[0])+"\" data-img=\""+esc(r[3])+"\" data-site=\""+esc(SITE)+"\">"+SHI+"<span>مشاركة</span></button></div></div></div></li>";
}
function run(){
var terms=n(inp.value).split(/\s+/).filter(Boolean);
if(!terms.length){out.innerHTML="";cnt.textContent="";return}
var hits=[];
for(var i=0;i<IDX.length;i++){var hay=N[i][0]+" "+N[i][1],ok=true;
for(var j=0;j<terms.length;j++){if(hay.indexOf(terms[j])<0){ok=false;break}}
if(ok)hits.push(IDX[i])}
if(!hits.length&&terms.length>1){for(var i2=0;i2<IDX.length;i2++){var h2=N[i2][0]+" "+N[i2][1];for(var j2=0;j2<terms.length;j2++){if(h2.indexOf(terms[j2])>=0){hits.push(IDX[i2]);break}}}
cnt.textContent=hits.length?(hits.length+" نتيجة قريبة"):"";}
else{cnt.textContent=hits.length?(hits.length+" نتيجة"):"";}
if(!hits.length){out.innerHTML="<li><div class=\"sempty\">مفيش فيديو فيه الكلمة دي. جرب كلمة أقصر أو مرادف تاني.</div></li>";return}
out.innerHTML=hits.slice(0,40).map(card).join("");
if(hits.length>40)cnt.textContent=hits.length+" نتيجة — بنعرض أول 40";
}
inp.addEventListener("input",run);
document.getElementById("f").addEventListener("submit",function(e){e.preventDefault();run()});
if(inp.value)run();
})();</script>''')
_sp=head('البحث في فيديوهات الموقع | مهارات النجاح','ابحث في عناوين ووصف فيديوهات قناة مهارات النجاح، والنتايج بتفتح صفحة الفيديو.','search.html',path='search.html')
_sp+=_SPCSS
_sp+='<main class="wrap spage"><h1>ابحث في الفيديوهات</h1>'
_sp+='<form class="sform" id="f" role="search" action="search.html" method="get"><input id="q" name="q" type="search" placeholder="اكتب كلمة… مثال: الثقة بالنفس" aria-label="ابحث في الفيديوهات" autocomplete="off"><button type="submit">ابحث</button></form>'
_sp+='<p class="scnt" id="cnt" aria-live="polite"></p><ul class="sres" id="res"></ul>'
_sp+=f'<p class="note">البحث بيدوّر في عناوين ووصف {vcount(len(_SIDX))} على الموقع.</p></main>'
_sp+=_SPJS+foot()
w('search.html',_sp)

json.dump(dict(cnt=cnt,latest=[i['id'] for i in latestV+latestS],items=len(items),unt=UNT,shorts=len(allS)),open('/tmp/summary.json','w'))
# ---- sitemap.xml: كل الصفحات المتولدة (تتجدد مع كل بناء)
import glob as _glob
# Pages that are retained on the site but no longer generated from current video data
# still need the current subscribe markup so future deployments do not leave old styling.
if os.path.basename(os.getcwd()) == '_b' and os.path.isdir('../v'):
    _built_v={os.path.basename(f) for f in _glob.glob('v/*.html')}
    _old_label='يسعدنا انضمامك في قناة مهارات النجاح'
    _new_label='<span>يسعدنا انضمامك إلى</span><br><span>قناة مهارات النجاح</span>'
    for _old_v in _glob.glob('../v/*.html'):
        _name=os.path.basename(_old_v)
        if _name in _built_v: continue
        try:
            _html=open(_old_v,encoding='utf8').read()
        except Exception:
            continue
        if 'class="btn sub"' in _html and _old_label in _html:
            os.makedirs('v',exist_ok=True)
            open(os.path.join('v',_name),'w',encoding='utf8').write(_html.replace(_old_label,_new_label,1))
            print('v/ sync: refreshed subscribe markup in retained page',_name)
_today=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d')
def _empty_guide(p):
    """صفحة دليل من غير أي فيديو ولا بنود ولا أسئلة = فاضية: مش بتتحط في السايتماب (الصفحة نفسها بتفضل موجودة)"""
    if not p.endswith('.html'): return False
    try: _t=open(p,encoding='utf8').read()
    except Exception: return False
    if 'name="robots" content="noindex' in _t: return True
    if not p.startswith('map-guide-'): return False
    return ('i.ytimg.com' not in _t) and ('class="gitem"' not in _t) and ('class="gfaq"' not in _t)
_pages=[p for p in sorted(_glob.glob('*.html'))+sorted(_glob.glob('m/*.html'))+sorted(_glob.glob('v/*.html')) if p!='404.html' and p not in ('map-guide-gyms.html','map-guide-sports-clubs.html') and not _empty_guide(p)]
_locs=[SITE if p=='index.html' else SITE+p for p in _pages]
# صفحة الفلتر بتتنسخ من tools/filter.html في الوركفلو، مش بتتولد هنا
_locs.append(SITE+'filter.html')
_sm=['<?xml version="1.0" encoding="UTF-8"?>',
     '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
_sm+= [f'<url><loc>{L}</loc><lastmod>{_today}</lastmod></url>' for L in _locs]
_sm.append('</urlset>')
open('sitemap.xml','w',encoding='utf8').write('\n'.join(_sm)+'\n')
print('sitemap urls',len(_locs))

print(cnt,len(items),UNT,len(allS),[i['t'][:30] for i in latestV+latestS])

# Keep all existing public m/ URLs even when the current build no longer emits them.
# They may still be bookmarked or indexed, so this build never removes old m/ files.
if os.path.basename(os.getcwd()) == '_b' and os.path.isdir('../m'):
    _oldm = {os.path.basename(f) for f in _glob.glob('../m/*.html')}
    _newm = {os.path.basename(f) for f in _glob.glob('m/*.html')}
    _retained = sorted(_oldm - _newm)
    if _retained:
        print('m/ sync: retaining', len(_retained), 'existing public pages absent from this build')
