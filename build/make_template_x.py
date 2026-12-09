# 서울대 템플릿을 바탕으로 새 학교 템플릿을 만든다:  python3 ../make_template_x.py <school>
import re, sys, json, colorsys
S = sys.argv[1]
C = json.load(open('../schools_x.json'))[S]
t = open('../snu/site/template.html').read()
def sub(a, b, n=1):
    global t
    assert t.count(a) >= n, (a[:60], t.count(a))
    t = t.replace(a, b)
P = C['pal']
# 색 (서울대 팔레트 -> 학교 팔레트)
for a, k in [('#012D84', 'main'), ('#0A1D52', 'ink'), ('#EEF2FA', 'soft'), ('#CCD6EE', 'line'), ('#8C9FD0', 't2'), ('#C3CEEA', 'light'),
             ('#E9EEF8', 'on'), ('#9AAEDC', 'onb'), ('#4A5C8C', 'ont'), ('#DEE5F5', 'onh'), ('#8AA0D4', 'onhb'), ('#C8D3EE', 'onx')]:
    t = t.replace(a, P[k]).replace('%23' + a[1:], '%23' + P[k][1:])
r, g, b = (int(P['main'][i:i + 2], 16) for i in (1, 3, 5))
t = t.replace('rgba(1,45,132', f'rgba({r},{g},{b}')
# 글자
desc = f"{C['short']} {C['deptline']} 연구실 __N__곳을 연구 분야, 2024–26 논문 실적(T1/T2), 학부 인턴, 졸업생 진로로 한눈에 비교해 보세요."
t = re.sub(r'(<meta (?:property="og:description"|name="twitter:description") content=")[^"]*"', lambda m: m.group(1) + desc + '"', t)
t = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{C["short"]} {C["deptline"]} 연구실을 연구 분야, 학회 등급(T1/T2), 2024–26 논문 실적으로 정리한 디렉토리">', t)
t = t.replace('vercel.app/snu/', f'vercel.app/{S}/')
sub('data-page="snu"', f'data-page="{S}"')
sub('컴랩 · Seoul National University', f"컴랩 · {C['en']}")
sub('<span>SNU · LABS</span>', f"<span>{C['tag']} · LABS</span>")
sub("const depts = [['전체',true,''],['컴퓨터공학부',false,''],['데이터사이언스대학원',false,''],['전기·정보공학부',false,'']];",
    "const depts = [['전체',true,'']," + ','.join(f"['{d}',false,'']" for d in C['depts'].values()) + "];")
sub("const INFO_DEPTS = ['컴퓨터공학부','전기·정보공학부'];", "const COLL = " + json.dumps(C['coll'], ensure_ascii=False) + ";")
sub("const c = INFO_DEPTS.includes(d) ? '공과대학' : '대학원';", "const c = COLL[d] || '';")
sub('placeholder="예: 천둥 연구실, 데이터 마이닝 연구실, 교수 이름, World Model, LLM 서빙"', f'placeholder="{C["ph"]}"')
t = t.replace('`<i>${e.c}</i>', '`${e.c?`<i>${e.c}</i>`:\'\'}')
t = t.replace('alt="서울대학교"', f'alt="{C["full"]}"')
t = t.replace('서울대학교', C['full']).replace('서울대', C['short'])
t = re.sub(r"const KLOGO = 'data:image/[^']*';", lambda m: "const KLOGO = 'data:image/png;base64," + open('logo.b64').read().strip() + "';", t)
t = t.replace('연구실 홈페이지 기준 (2026-12-08)', '연구실 홈페이지 기준 (2026-12-09)')
open('site/template.html', 'w').write(t)
left = [w for w in ['서울대', 'SNU', 'snu', '012D84', '0A1D52', '천둥'] if w in t]
print(S, 'left:', left)
