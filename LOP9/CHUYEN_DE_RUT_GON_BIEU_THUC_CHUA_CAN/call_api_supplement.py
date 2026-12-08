# -*- coding: utf-8 -*-
"""
Gọi API (claude-sonnet-5-5) song song theo 5 chunk cực gọn (4 bài/chunk)
để không bao giờ bị cắt token, lưu nguyên văn và kiểm chứng 100% bằng SymPy.
"""
import os
import json
import concurrent.futures
import requests
import sympy as sp
from dotenv import load_dotenv

CUR_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(CUR_DIR, "..", "..", ".env"))

url = os.getenv("APIVN_BASE_URL", "https://apivn.vn/v1").rstrip("/") + "/chat/completions"
key = os.getenv("APIVN_API_KEY")
model = os.getenv("APIVN_MODEL", "claude-sonnet-5-5")

COMMON_FMT = r"""Trả về DUY NHẤT một mảng JSON `[...]` thật ngắn gọn (KHÔNG giải thích ngoài JSON), mỗi phần tử gồm đúng 5 trường:
{"cond":"x \\ge 0, x \\ne 4","expr":"A = ...","sym":"...","ans_sym":"...","ans":"...","step":"..."}
Trong đó `sym` và `ans_sym` là biểu thức Python dùng biến `t` (t = sqrt(x) hoặc sqrt(a), biến gốc viết là `t**2`). Nhớ escape `\\` trong JSON cho LaTeX và tính cực kỳ chính xác!"""

CHUNKS = [
    ("d1_a", r"""Thiết kế đúng 4 bài Rút gọn biểu thức chứa căn thuộc Dạng 1 (tích hai ngoặc kiểu (3 + (x+2\sqrt{x})/(\sqrt{x}+2))... hoặc đặt nhân tử chung khử trực tiếp, đổi dấu k-\sqrt{x}). KHÔNG trùng (1+(x+\sqrt{x})/(1+\sqrt{x}))(1+(x-\sqrt{x})/(1-\sqrt{x})) và (2+(x+3\sqrt{x})/(\sqrt{x}+3))(2+(x-3\sqrt{x})/(3-\sqrt{x})). Kết quả cực gọn (9-x, 16-x, 4-a, x-1...).
""" + COMMON_FMT),
    ("d1_b", r"""Thiết kế đúng 4 bài Rút gọn biểu thức chứa căn thuộc Dạng 1 (phân tích tử/mẫu bằng hằng đẳng thức x-k^2, (\sqrt{x}+-k)^2, đặt nhân tử chung \sqrt{x} rồi nhân/chia khử trực tiếp, số liệu đẹp đa dạng k=2,3,4,5, dùng biến x hoặc a). Kết quả cực gọn như 2/\sqrt{x}, -3, \sqrt{x}+2, 2\sqrt{a}...
""" + COMMON_FMT),
    ("d5_lp_a", r"""Thiết kế đúng 4 bài Rút gọn biểu thức chứa căn chuẩn đề thi vào 10 thuộc Dạng 5a: Mẫu chứa hằng đẳng thức lập phương x\sqrt{x}-1 hoặc x\sqrt{x}+1 (kết hợp x+\sqrt{x}+1 hoặc x-\sqrt{x}+1 và \sqrt{x}\pm 1). Bài 1 dễ-vừa để làm Ví dụ mẫu; Bài 2..4 hay và đa dạng. Kết quả tối giản cực đẹp!
""" + COMMON_FMT),
    ("d5_lp_b", r"""Thiết kế đúng 3 bài Rút gọn biểu thức chứa căn chuẩn đề thi vào 10 thuộc Dạng 5a: Mẫu chứa hằng đẳng thức lập phương x\sqrt{x}-8, x\sqrt{x}+8 và x\sqrt{x}-27 (kết hợp x\pm 2\sqrt{x}+4 hoặc x+3\sqrt{x}+9 và \sqrt{x}\pm 2, \sqrt{x}-3). Tất cả phải rút gọn tối giản cực đẹp!
""" + COMMON_FMT),
    ("d5_tt", r"""Thiết kế đúng 5 bài Rút gọn biểu thức chứa căn chuẩn đề thi vào 10 thuộc Dạng 5b: Mẫu chứa tam thức bậc hai tổng quát theo \sqrt{x}, lần lượt dùng 5 mẫu:
1) x-3\sqrt{x}+2 = (\sqrt{x}-1)(\sqrt{x}-2) (làm Ví dụ mẫu)
2) x-5\sqrt{x}+6 = (\sqrt{x}-2)(\sqrt{x}-3)
3) x-\sqrt{x}-2 = (\sqrt{x}-2)(\sqrt{x}+1)
4) x+\sqrt{x}-6 = (\sqrt{x}-2)(\sqrt{x}+3)
5) x-4\sqrt{x}+3 = (\sqrt{x}-1)(\sqrt{x}-3)
Mỗi bài có 2 hoặc 3 phân thức quy đồng theo MTC là tam thức đó, tử sau thu gọn phải chia hết cho ít nhất 1 nhân tử của mẫu để ra kết quả thật gọn đẹp!
""" + COMMON_FMT),
]

def run_one(item):
    name, prompt = item
    headers = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}
    payload = {"model": model, "messages": [{"role": "user", "content": prompt}], "temperature": 0.2}
    res = requests.post(url, headers=headers, json=payload, timeout=90)
    res.raise_for_status()
    raw = res.json()["choices"][0]["message"].get("content") or ""
    with open(os.path.join(CUR_DIR, f"api_raw_{name}.txt"), "w", encoding="utf-8") as f:
        f.write(raw)
    s, e = raw.find("["), raw.rfind("]")
    if s == -1 or e == -1:
        return name, None, f"No JSON array found (len={len(raw)})"
    try:
        arr = json.loads(raw[s:e+1])
        return name, arr, None
    except Exception as ex:
        return name, None, f"JSON parse err: {ex}"

results = {}
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
    for name, arr, err in ex.map(run_one, CHUNKS):
        print(f"[{name}] {'OK ('+str(len(arr))+' items)' if arr else 'ERR: '+str(err)}")
        if arr:
            results[name] = arr

out_json = os.path.join(CUR_DIR, "api_supplement.json")
with open(out_json, "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

# Verify with SymPy
t = sp.Symbol("t", positive=True)
env = {"t": t, "x": t**2, "a": t**2}
print("\n=== SYMPY CHECK ===")
for name, arr in results.items():
    print(f"--- {name} ---")
    for i, it in enumerate(arr, 1):
        try:
            e = eval(it["sym"], {"__builtins__": {}}, env)
            ans = eval(it["ans_sym"], {"__builtins__": {}}, env)
            diff = sp.simplify(sp.cancel(e - ans))
            simp = sp.factor(sp.cancel(e))
            print(f"  [{i}] {'PASS' if diff==0 else 'FAIL got='+str(simp)} | ans={it['ans']} | expr={it['expr'][:65]}")
        except Exception as exc:
            print(f"  [{i}] ERR: {exc} | sym={it.get('sym')}")
