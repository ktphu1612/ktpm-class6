import os, re, sys, collections, webbrowser
from pathlib import Path
from html import escape as h
from zipfile import ZipFile
from xml.etree import ElementTree as ET
from datetime import datetime
from os import chdir

chdir(Path(__file__).resolve().parent)
filename = "INT1401_Nhom05_HoSoKiemThu.xlsx"
source = Path("HoSo") / filename
if not source.exists():
    source = Path(filename)
ns = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def extract(name, start, columns):
    target = sheet_paths[name]
    doc = ET.fromstring(book.read(target))
    for row in doc.iter(ns+"row"):
        if int(row.get("r")) < start:
            continue
        values = [""] * columns
        for c in row.findall(ns+"c"):
            col = ord(c.get("r")[0]) - 65
            if col >= columns:
                continue
            v = c.findtext(ns+"v") or ""
            if c.get("t") == "inlineStr":
                v = "".join(t.text or "" for t in c.iter(ns+"t"))
            if c.get("t") == "s":
                v = shared[int(v)]
            values[col] = v
        yield values


with ZipFile(source) as book:
    rel_ns = "{http://schemas.openxmlformats.org/package/2006/relationships}"
    rid_ns = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
    rels = {
        r.get("Id"): (t if t.startswith("xl/") else "xl/" + t)
        for r in ET.fromstring(book.read("xl/_rels/workbook.xml.rels")).iter(rel_ns + "Relationship")
        for t in [r.get("Target").lstrip("/")]
    }
    sheet_paths = {
        s.get("name"): rels[s.get(rid_ns + "id")]
        for s in ET.fromstring(book.read("xl/workbook.xml")).iter(ns + "sheet")
    }
    shared = []
    if "xl/sharedStrings.xml" in book.namelist():
        for x in ET.fromstring(book.read("xl/sharedStrings.xml")):
            shared.append("".join(t.text or "" for t in x.iter(ns+"t")))
    T = [t for t in extract("07_CaKiemThu",8,14) if re.fullmatch(r"TC-[0-9]+",t[0])]
    B = [b for b in extract("11_BaoCaoLoi",6,20) if b[0].startswith("BUG-")]
    history = [r for r in extract("10_KetQuaKiemThu",7,12) if r[2].startswith("TC-")]
    metrics = list(extract("12_RuiRo_HieuQua",26,4))[:16]
    traces = [r for r in extract("14_MaTranTruyVet",6,10) if r[0].startswith("YC-")]

R, latest, first = {}, {}, {}
for r in sorted(history,key=lambda r: datetime.fromisoformat(r[1])):
    code = r[2]
    latest[code] = r
    if r[0] == "L1":
        first[code] = r
    if code in ("TC-61", "TC-62", "TC-71") and "không GMS" in r[4]:
        continue
    R[code] = r
if len(T)!=len(R) or set(R)!={r[0] for r in T}:
    raise ValueError("Kiểm tra mã trùng hoặc thiếu kết quả trong sheet 07 và 10.")
if len(T)!=int(metrics[2][2]) or sum(r[6]=="Đạt" for r in R.values())!=int(metrics[4][2]):
    raise ValueError("Đối chiếu lại chỉ số sheet 12 trước khi xuất.")
def status(t):return R[t[0]][6] or 'Chờ xác nhận'
def links(s):return ' · '.join('<a href="'+h(f)+'">'+h(Path(f).name)+'</a>' for f in s.splitlines() if not Path(f).is_absolute() and ".." not in Path(f).parts and Path(f).is_file())
def group(t):return t[13].split()[-1]
def counts(fn):return collections.Counter(map(fn,T))
def card(head,items,tot):
 return '<article><h3>'+head+'</h3>'+''.join(f'<label>{h(k)}<b>{v} / {tot}</b></label><progress value="{v}" max="{tot}"></progress>' for k,v in items.items())+'</article>'
def opts(fn):return ''.join('<option>'+h(k)+'</option>' for k in counts(fn))
s="""<!doctype html><html lang=vi><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>N05 • Kết quả kiểm thử</title>
<style>*{box-sizing:border-box}body{margin:auto;max-width:1210px;padding:4vw 3vw;color:#191919;font:15px/1.5 Arial,sans-serif;font-variant-numeric:tabular-nums}a{color:inherit;text-underline-offset:3px}header,section{border-top:2px solid;margin-top:32px}header{margin:0;padding-top:16px}h1{font-size:clamp(30px,4vw,56px);letter-spacing:-.04em;margin:20px 0 0;line-height:1.12}h2{font-size:24px;margin:16px 0}p{max-width:92ch}nav,label,.tools{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}nav{font-size:13px;letter-spacing:1px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(242px,100%),1fr));gap:14px}article{border:1px solid #ccc;padding:16px}h3{margin:0 0 10px}progress{width:100%;height:7px;display:block;margin:4px 0 9px;accent-color:#181818}strong{font-size:36px;display:block}.scroll{overflow:auto}table{width:100%;border-collapse:collapse;text-align:left;font-size:14px}td,th{vertical-align:top;border-bottom:1px solid #ddd;padding:11px 9px;min-width:80px}th{background:#eee}td:last-child{min-width:152px;overflow-wrap:anywhere}select,input,button{padding:9px;border:1px solid #999;background:white;color:inherit;font:inherit;max-width:100%}button{cursor:pointer}summary{cursor:pointer}details p{font-size:13px;max-width:55ch}small{display:block;color:#555}#cases tr:hover{background:#f6f6f6}@media print{.tools,nav{display:none}tr,article{break-inside:avoid}.scroll{overflow:visible}}</style>
<header><nav>INT1401　/　NHÓM 05　 ·　16–17.12.2026 <span><a href="#bug">Báo cáo lỗi</a>　 <a href="#tc">Tra cứu ca</a>　 <a href="#metric">16 chỉ số</a></span></nav><h1>Sauce Labs My Demo App</h1>
<p>Android 2.3.0 (27)　·　Phạm vi chức năng và tự động hóa　·　Chưa đề nghị phát hành</p></header>
<div class=grid>{{KET_QUA}}</div>
<p>Chốt ngày 17/12/2026. Mỗi mã dùng bản ghi gần nhất đủ điều kiện thiết bị. TC-61, 62 và 71 cần dịch vụ Google. Kết quả TC-62 trên Google APIs ghi theo phép thử cũ, chưa đối chiếu hai tọa độ khác nhau.</p>
<table><thead><tr><th>Phạm vi</th><th>Đạt</th><th>Không đạt</th><th>Bị chặn</th><th>Chờ</th></tr></thead><tbody>"""
for label,results in [("Lần đầu",first),("Theo điều kiện thiết bị",R),("Lần cuối trên mọi máy",latest)]:
    totals=collections.Counter(r[6] for r in results.values())
    s+=f"<tr><td>{label}</td>"+"".join(f"<td>{totals[key]}</td>" for key in ("Đạt","Không đạt","Bị chặn",""))+"</tr>"
s+="""</tbody></table>
<section id=bug><h2>Lỗi và sự cố</h2><div class=scroll><table><thead><tr><th>Mã</th><th>Phát hiện</th><th>Mức độ</th><th>Trạng thái</th><th>Bằng chứng</th></tr></thead><tbody>"""
for r in B:
 s+=f'<tr><td>{h(r[0])}</td><td>{h(r[5])}<small>{r[4]} · {r[3]}</small></td><td>{r[12] or "Chờ duyệt"}</td><td>{r[16]}</td><td>{links(r[15])}</td></tr>'
s+='''</tbody></table></div><p>BUG-01 chờ xác nhận phạm vi YC-36. BUG-03 và BUG-04 ghi nhận sai khác so với kỳ vọng của nhóm. Cần xác minh quy tắc thẻ mô phỏng ở YC-27.</p></section>
<section><h2>Chạy lặp trên Android 14</h2><p><a href="BangChung/A48376/L3/result.xml">Khanh · L3</a> đạt 9/9 bài pytest, bao phủ 25 ca. <a href="BangChung/A49047/L3/result.xml">Việt · L3</a> đạt 6/10 ca. DNS chặn TC-58. Thiếu Google Play Services chặn TC-61, TC-62 và TC-71. Hộp trắng và kiểm thử sau sửa được miễn.</p><div class=grid>'''
for title,vals,total in [('Kết quả',counts(status),71),('Số ca theo thành viên',counts(group),71),('Loại ca',counts(lambda t:t[5]),71),('Ưu tiên',counts(lambda t:t[11]),71),('Tự động hóa',counts(lambda t:t[12]),71),('Báo cáo theo mức độ',collections.Counter(r[12] or 'Chờ duyệt' for r in B),4),('Lượt 3 của Việt',{'Đạt':6,'DNS':1,'Thiếu GMS':3},10),('Truy vết yêu cầu',collections.Counter(r[6] if r[6]!='—' else 'Chưa kết luận' for r in traces),37)]:s+=card(title,vals,total)
s+='</div></section><section id=tc><h2>Tra cứu ca kiểm thử</h2><div class=tools><input id=q aria-label="Tìm ca" placeholder="Mã, chức năng, lỗi…"><select id=who aria-label="Thành viên"><option value="">Cả nhóm</option>'+opts(group)+'</select><select id=state aria-label="Kết quả"><option value="">Mọi kết quả</option>'+opts(status)+'</select><button id=clearAll>Xóa bộ lọc</button><b id=count>71 / 71</b></div><p>Chọn tên ca để xem kỳ vọng, kết quả và lịch sử từng lượt.</p><div class=scroll><table><thead><tr><th>Mã</th><th>Ca kiểm thử</th><th>Phụ trách</th><th>Kết quả</th><th>Bằng chứng</th></tr></thead><tbody id=cases>'
for t in T:
 r=R[t[0]];z=status(t)
 past=""
 for x in history:
  if x[2]!=t[0]:continue
  ev=links(x[8]) if not x[8].startswith("Chưa") else h(x[8])
  past+=f"<p><b>{h(x[0])} · {h(x[6] or 'Chờ')}</b>　{h(x[1])}<br>{h(x[4])}<br>{h(x[5])}<br>{ev}</p>"
 s+=f'<tr data-w="{group(t)}" data-s="{z}"><td>{t[0]}</td><td><details><summary>{h(t[4])}</summary><p>{t[1]} · {t[2]} · {t[3]}</p><p><b>Mong đợi</b>　{h(t[9])}</p><p><b>Thực tế</b>　{h(r[5])}</p><b>Lịch sử chạy</b>{past}</details></td><td>{t[13]}</td><td>{z}<small>{r[0]}　{r[7] or ""}</small></td><td>{links(r[8])}</td></tr>'
s+='</tbody></table></div></section><section id=metric><h2>Chỉ số theo sheet 12 · 15 mục áp dụng</h2><table><tr><th>Chỉ số</th><th>Giá trị</th><th>Ghi chú</th></tr>'
for label,_,v,c in metrics:s+=f'<tr><td>{h(label)}</td><td>{h(v)}</td><td>{h(c)}</td></tr>'
s+='''</table></section><script>
const [q,who,state,clearAll,count,cases]=['q','who','state','clearAll','count','cases'].map(id=>document.getElementById(id));
function filterRows(){let n=0;for(const r of cases.rows){r.hidden=!!((who.value&&who.value!==r.dataset.w)||(state.value&&state.value!==r.dataset.s)||!r.textContent.toLowerCase().includes(q.value.trim().toLowerCase()));if(!r.hidden)n++}count.textContent=n+' / '+cases.rows.length}
for(const e of [q,who,state])e.oninput=filterRows;clearAll.onclick=()=>{q.value=who.value=state.value='';filterRows()}
</script></html>'''
# Các thẻ kết quả dùng cùng tập ca với bảng tra cứu.
cards = []
for label in ("Đạt", "Không đạt", "Bị chặn", "Chờ xác nhận"):
    ids = [t[0] for t in T if status(t)==label]
    if label=="Đạt":
        value = f"{len(ids)} / {len(T)}"
        detail = f"{len(ids)/len(T):.2%}".replace(".", ",") + " tổng số ca"
    else:
        value = str(len(ids))
        detail = ", ".join(ids[:5]) + ("…" if len(ids)>5 else "")
    cards.append(f"<article>{label}<strong>{value}</strong>{detail}</article>")
s=s.replace("{{KET_QUA}}", "".join(cards))
out = Path("Dashboard.html").resolve()
out.write_text(s, "utf8")
print(f"Da xuat {out}")
if "--no-open" not in sys.argv and not os.environ.get("CI"):
    webbrowser.open(out.as_uri())
