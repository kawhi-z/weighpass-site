#!/usr/bin/env python3
"""Generate WeighPass landing page SEO, 5-language hreflang ELP self-check pages, legal pages, sitemap, robots, and llms.txt."""

from __future__ import annotations

import html
import json
import subprocess
from pathlib import Path

SITE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = SITE_DIR / "elp-check" / "data" / "weighpass-elp-data.json"
DOMAIN = "https://weighpass.krisfun.com"
IOS_URL = "https://apps.apple.com/app/id6841892409"
TODAY = "2026-12-06"

LANG_SPECS = [
    {
        "code": "en",
        "html_lang": "en",
        "hreflang": "en",
        "subpath": "",
        "native_label": "English",
        "title": "2026 DOT English 60-Second Self-Check & CDL Air Brakes Test | WeighPass",
        "desc": "Free 60-second FMCSA 49 CFR § 391.11(b)(2) DOT roadside English & CDL Air Brakes self-check for Android Chrome and iPhone—no translators allowed.",
        "faq_heading": "2026 FMCSA DOT English (ELP) & CDL Quick Guide",
        "reg_summary": "Under 49 CFR § 391.11(b)(2) and 2026 CVSA enforcement, commercial drivers must answer trooper BOL, ELD, highway sign, and Air Brakes questions directly in spoken English without smartphone translation apps.",
        "faqs": [
            (
                "Can I use Google Translate during a 2026 DOT weigh station inspection?",
                "No. FMCSA guidance prohibits translation apps, flashcards, or phone interpreters during roadside English Language Proficiency (ELP) interviews.",
            ),
            (
                "What Air Brakes PSI numbers are mandatory to state in a CDL oral?",
                "Applied leakage must not exceed 4 PSI/min in a combination vehicle, low-air warning activates at or above 60 PSI (≥ 55 PSI older spec), and spring brakes pop out between 20 and 45 PSI.",
            ),
            (
                "Does WeighPass work on Android trucks/phones as well as iPhone?",
                "Yes. This 5-language 60-second self-check runs natively in Android Chrome and Safari, with a one-time $39.99 90-Day Web Pass and $199/yr 10-Driver Fleet Pack + printable 49 CFR § 391.11(b)(2) reimbursement invoice.",
            ),
        ],
    },
    {
        "code": "es",
        "html_lang": "es",
        "hreflang": "es",
        "subpath": "es/",
        "native_label": "Español",
        "title": "Test Gratis de Inglés DOT 2026 (60 Seg) y Frenos de Aire CDL en Español | WeighPass",
        "desc": "Evalúe en 60 segundos su inglés de carretera DOT (49 CFR § 391.11) y los frenos de aire CDL en Android o iPhone, con explicación inmediata en español.",
        "faq_heading": "Guía Rápida DOT English (49 CFR § 391.11) y CDL en Español",
        "reg_summary": "Bajo la norma federal 49 CFR § 391.11(b)(2), el inspector de báscula exige responder en inglés sobre su conocimiento de carga (BOL), reloj ELD y señales luminosas sin usar aplicaciones de traducción.",
        "faqs": [
            (
                "¿Puedo usar Google Translate con el oficial DOT en la báscula?",
                "No. La guía vigente de FMCSA prohíbe usar aplicaciones de traducción o intérpretes durante la inspección de inglés en carretera.",
            ),
            (
                "¿Qué números de PSI son obligatorios en la prueba de Frenos de Aire CDL?",
                "La fuga con freno aplicado en combinación no debe superar 4 PSI/min, la alarma de baja presión debe sonar a 60 PSI o más, y la válvula de resorte debe botar entre 20 y 45 PSI.",
            ),
            (
                "¿Funciona WeighPass en teléfonos Android y puedo pedir reembolso a mi empresa?",
                "Sí. Este examen web y el Pase de 90 Días ($39.99) funcionan en Android Chrome y iPhone e incluyen factura oficial bajo 49 CFR § 391.11(b)(2) para reembolso de su compañía.",
            ),
        ],
    },
    {
        "code": "pa",
        "html_lang": "pa",
        "hreflang": "pa",
        "subpath": "pa/",
        "native_label": "ਪੰਜਾਬੀ",
        "title": "ਮੁਫ਼ਤ 2026 DOT ਅੰਗਰੇਜ਼ੀ 60-ਸਕਿੰਟ ਟੈਸਟ ਅਤੇ CDL ਏਅਰ ਬ੍ਰੇਕ ਜਾਂਚ (ਪੰਜਾਬੀ) | WeighPass",
        "desc": "49 CFR § 391.11(b)(2) ਤਹਿਤ 60 ਸਕਿੰਟਾਂ ਵਿੱਚ DOT ਵੇਅ-ਸਟੇਸ਼ਨ ਅੰਗਰੇਜ਼ੀ ਅਤੇ CDL Air Brakes ਦੀ ਜਾਂਚ ਕਰੋ—Android ਅਤੇ iPhone 'ਤੇ ਪੰਜਾਬੀ ਗਾਈਡ ਸਮੇਤ।",
        "faq_heading": "2026 DOT ਅੰਗਰੇਜ਼ੀ ਅਤੇ CDL ਏਅਰ ਬ੍ਰੇਕ ਜ਼ਰੂਰੀ ਨਿਯਮ",
        "reg_summary": "49 CFR § 391.11(b)(2) ਮੁਤਾਬਕ ਟਰੱਕ ਡਰਾਈਵਰ ਨੂੰ ਬਿਨਾਂ Google Translate ਦੇ ਅਫ਼ਸਰ ਨਾਲ BOL, ELD ਘੰਟਿਆਂ ਅਤੇ ਹਾਈਵੇ ਸਾਈਨ ਬੋਰਡਾਂ ਬਾਰੇ ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ ਗੱਲ ਕਰਨੀ ਪੈਂਦੀ ਹੈ।",
        "faqs": [
            (
                "ਕੀ ਵੇਅ-ਸਟੇਸ਼ਨ 'ਤੇ Google Translate ਵਰਤਣ ਦੀ ਇਜਾਜ਼ਤ ਹੈ?",
                "ਨਹੀਂ। 2026 FMCSA ਨਿਯਮਾਂ ਤਹਿਤ ਸੜਕ ਕਿਨਾਰੇ DOT ਅੰਗਰੇਜ਼ੀ ਜਾਂਚ ਵਿੱਚ ਕੋਈ ਵੀ ਟ੍ਰਾਂਸਲੇਸ਼ਨ ਐਪ ਜਾਂ ਦੁਭਾਸ਼ੀਆ ਵਰਤਣਾ ਮਨ੍ਹਾ ਹੈ।",
            ),
            (
                "CDL Air Brakes ਟੈਸਟ ਵਿੱਚ ਕਿਹੜੇ PSI ਨੰਬਰ ਪੁੱਛੇ ਜਾਂਦੇ ਹਨ?",
                "Combination ਵਿੱਚ Applied Air Loss 4 PSI/min ਤੋਂ ਘੱਟ, Low-Air Buzzer ਘੱਟੋ-ਘੱਟ 60 PSI 'ਤੇ ਅਤੇ Spring Brake Pop-Out 20 ਤੋਂ 45 PSI ਵਿਚਕਾਰ ਹੋਣਾ ਜ਼ਰੂਰੀ ਹੈ।",
            ),
            (
                "ਕੀ ਇਹ Android 'ਤੇ ਚੱਲਦਾ ਹੈ ਤੇ ਕੀ ਕੰਪਨੀ ਤੋਂ ਪੈਸੇ ਵਾਪਸ ਮਿਲ ਸਕਦੇ ਹਨ?",
                "ਹਾਂ। ਇਹ ਟੈਸਟ Android Chrome ਤੇ iPhone ਦੋਵਾਂ 'ਤੇ ਚੱਲਦਾ ਹੈ ਅਤੇ ਤੁਸੀਂ 49 CFR § 391.11(b)(2) ਅਧੀਨ PDF ਇਨਵੌਇਸ ਡਾਊਨਲੋਡ ਕਰਕੇ ਕੰਪਨੀ ਤੋਂ ਰੀਇੰਬਰਸਮੈਂਟ ਲੈ ਸਕਦੇ ਹੋ।",
            ),
        ],
    },
    {
        "code": "ru",
        "html_lang": "ru",
        "hreflang": "ru",
        "subpath": "ru/",
        "native_label": "Русский",
        "title": "Бесплатный тест английского DOT 2026 (60 сек) и CDL Air Brakes на русском | WeighPass",
        "desc": "Проверьте готовность к проверке DOT на весах (49 CFR § 391.11) и тесту тормозов CDL Air Brakes за 60 секунд на Android и iPhone с разбором на русском.",
        "faq_heading": "Краткий справочник по проверке DOT English и CDL на русском",
        "reg_summary": "По правилу 49 CFR § 391.11(b)(2) водитель трака должен на весовой станции устно ответить инспектору на английском по накладной BOL, логам ELD и знакам без переводчика в телефоне.",
        "faqs": [
            (
                "Можно ли пользоваться Google Translate при общении с офицером DOT?",
                "Нет. Актуальные инструкции FMCSA запрещают приложения-переводчики и разговорники во время проверки уровня английского на дороге.",
            ),
            (
                "Какие цифры PSI обязательны на устном экзамене CDL Air Brakes?",
                "Утечка при нажатой педали на сцепке — не более 4 PSI/мин, сигнал низкого давления — при падении до 60 PSI или выше, срабатывание пружинных тормозов — от 20 до 45 PSI.",
            ),
            (
                "Работает ли WeighPass на Android и подходит ли для отчётности автопарка?",
                "Да. Тренажёр работает прямо в браузере Android Chrome и iPhone, а встроенный генератор формирует официальный инвойс по 49 CFR § 391.11(b)(2) для компенсации компанией.",
            ),
        ],
    },
    {
        "code": "zh",
        "html_lang": "zh-Hans",
        "hreflang": "zh-Hans",
        "subpath": "zh/",
        "native_label": "中文",
        "title": "2026 美国 DOT 英语路检 60 秒免费自测（中文指导）& CDL 气刹考试 | WeighPass",
        "desc": "根据 49 CFR § 391.11(b)(2) 实测美国磅房 DOT 英语问答、公路电子牌与 CDL 四步气刹 PSI 数值——安卓 Chrome 与苹果通用，做完立刻中文复盘。",
        "faq_heading": "2026 美国 DOT 路检英语与 CDL 气刹核心红线",
        "reg_summary": "依据联邦法规 49 CFR § 391.11(b)(2)，卡车司机过磅面对 DOT 警员提问（提单 BOL、ELD 工时、道路指示牌及气刹检查）时严禁使用手机翻译软件，必须能用基础英语口头作答。",
        "faqs": [
            (
                "过磅遇到 DOT 警员抽查英语，可以打开谷歌翻译吗？",
                "不可以。FMCSA 最新执法细则明确禁止在路检语言能力核查（ELP）期间使用手机翻译 App 或第三方口译，沟通失败可能当场被判 Out-of-Service 停运。",
            ),
            (
                "CDL 四步气刹（Air Brakes）测试必须报准哪些 PSI 数值？",
                "踩住刹车测漏气（牵引车+挂车组合）1 分钟不超过 4 PSI；低气压报警器必须在气压降至不少于 60 PSI 时响起；继续放气至 20–45 PSI 之间保护阀必须自动弹出。",
            ),
            (
                "安卓手机能用吗？公司或车队能报销费用吗？",
                "可以。本自测和网页端通票支持安卓 Chrome 与苹果手机直接使用，并内置 49 CFR § 391.11(b)(2) 合规培训 PDF 发票生成器供向车队或雇主报销。",
            ),
        ],
    },
]


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def load_ui_strings() -> dict[str, dict[str, str]]:
    cmd = [
        "node",
        "-e",
        (
            "const e = require('./elp-check/elp-engine.js');"
            "console.log(JSON.stringify(Object.fromEntries(e.LANGUAGES.map(l => [l.code, e.getStrings(l.code)]))))"
        ),
    ]
    out = subprocess.check_output(cmd, cwd=SITE_DIR, text=True)
    return json.loads(out)


def hreflang_links_html() -> str:
    lines = []
    for spec in LANG_SPECS:
        href = f"{DOMAIN}/elp-check/{spec['subpath']}"
        lines.append(f'  <link rel="alternate" hreflang="{spec["hreflang"]}" href="{href}" />')
    lines.append(f'  <link rel="alternate" hreflang="x-default" href="{DOMAIN}/elp-check/" />')
    return "\n".join(lines)


def build_root_index(stations: list[dict]) -> None:
    station_rows = []
    for st in stations:
        station_rows.append(
            f"""          <tr>
            <td><strong>{esc(st['name'])}</strong></td>
            <td style="font-family:monospace;">{esc(st['highway'])} · {esc(st['milepost'])}</td>
            <td style="font-family:monospace;">{esc(st['state_code'])}</td>
            <td>{esc(st['steep_grade_note'])}</td>
            <td>{esc(st['inspection_focus'])}</td>
          </tr>"""
        )

    root_faqs = [
        (
            "What is the 2026 FMCSA DOT English rule (49 CFR § 391.11(b)(2))?",
            "Under 49 CFR § 391.11(b)(2), interstate CMV drivers must read and speak the English language sufficiently to converse with highway officers, understand highway traffic signs/signals, respond to official inquiries, and make entries on reports and records.",
        ),
        (
            "Are drivers allowed to use Google Translate at US weigh stations?",
            "No. FMCSA roadside English proficiency guidance prohibits using smartphone translation apps, interpreters, or pre-written cue cards during inspection questioning.",
        ),
        (
            "What happens in Stage 1 vs Stage 2 of a roadside ELP inspection?",
            "Stage 1 tests basic spoken conversation about origin, cargo/BOL, hazmat status, and ELD Hours of Service. Stage 2 tests comprehension of highway signs, including glowing Variable Message Signs (crosswinds, chain controls, steep grades, low clearances).",
        ),
        (
            "What Air Brakes PSI thresholds cause automatic CDL checkride failures?",
            "On a combination vehicle, applied air leakage must stay at or below 4 PSI per minute, the low-air warning must activate at or above 60 PSI, and the tractor/trailer protection valves must pop out between 20 and 45 PSI.",
        ),
        (
            "How do Android drivers or trucking fleets use WeighPass?",
            "Drivers on both Android Chrome and iPhone can run our free 5-language 60-second check on the web right now, unlock the 90-Day Web Pass ($39.99) or 10-Driver Fleet Pack ($199/yr), and generate a printable 49 CFR § 391.11(b)(2) compliance training invoice.",
        ),
    ]

    faq_details = []
    faq_schema = []
    for idx, (q, a) in enumerate(root_faqs):
        open_attr = " open" if idx == 0 else ""
        faq_details.append(
            f"""        <details style="background:#0A110F;border:1px solid rgba(52,211,153,0.18);border-radius:12px;padding:13px 16px;margin-bottom:10px;"{open_attr}>
          <summary style="cursor:pointer;font-weight:800;color:#F8FAFC;">{esc(q)}</summary>
          <p style="margin:8px 0 0;color:#CBD5E1;font-size:14px;">{esc(a)}</p>
        </details>"""
        )
        faq_schema.append(
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        )

    ld_graph = json.dumps(
        {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "SoftwareApplication",
                    "name": "DOT English & CDL: WeighPass",
                    "operatingSystem": "iOS, iPadOS, Web",
                    "applicationCategory": "EducationalApplication",
                    "url": f"{DOMAIN}/",
                    "downloadUrl": IOS_URL,
                    "description": "Voice-first DOT roadside English (49 CFR § 391.11), FHWA MUTCD road signs, and CDL Class A/B 4-step Air Brakes & Pre-Trip oral simulator with 5-language coaching across 20 US weigh stations.",
                    "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                },
                {
                    "@type": "Organization",
                    "name": "WeighPass",
                    "url": f"{DOMAIN}/",
                    "logo": f"{DOMAIN}/app-icon.png",
                },
                {"@type": "FAQPage", "mainEntity": faq_schema},
            ],
        },
        ensure_ascii=False,
        indent=2,
    )

    root_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>DOT English &amp; CDL: WeighPass — 2026 Roadside ELP, MUTCD Signs &amp; Air Brakes</title>
  <meta name="description" content="Pass 2026 FMCSA DOT roadside English stops (49 CFR § 391.11), glowing MUTCD highway signs, and CDL Class A/B 4-step Air Brakes PSI orals hands-free—with instant coaching in Español, ਪੰਜਾਬੀ, Русский, 中文 &amp; English." />
  <meta name="keywords" content="DOT English test, FMCSA ELP 49 CFR 391.11, CDL prep 2026, CDL pre-trip inspection, CDL air brakes test, weigh station inspection, MUTCD road signs test, CDL en español" />
  <meta name="robots" content="index, follow, max-image-preview:large" />
  <meta name="theme-color" content="#070D0B" />
  <meta name="apple-itunes-app" content="app-id=6841892409" />
  <link rel="canonical" href="{DOMAIN}/" />
  <link rel="icon" type="image/png" href="apple-touch-icon.png" />
  <link rel="apple-touch-icon" href="apple-touch-icon.png" />

  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="WeighPass" />
  <meta property="og:url" content="{DOMAIN}/" />
  <meta property="og:title" content="DOT English &amp; CDL: WeighPass — Pass Every Weigh Station Without a Translator" />
  <meta property="og:description" content="Live AI DOT Trooper voice stops across 20 US weigh stations, glowing MUTCD LED highway signs, interactive 4-step CDL Air Brakes PSI lab &amp; free 5-language 60-sec check." />
  <meta property="og:image" content="{DOMAIN}/og-card.png" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="DOT English &amp; CDL: WeighPass — Pre-Trip, Air Brakes &amp; 49 CFR § 391.11 Prep" />
  <meta name="twitter:description" content="Free 60-sec 5-language DOT English self-check for Android &amp; iPhone + 20 US weigh stations." />
  <meta name="twitter:image" content="{DOMAIN}/og-card.png" />

  <script type="application/ld+json">
{ld_graph}
  </script>

  <style>
    :root {{
      --bg: #070D0B;
      --card: #0F1916;
      --border: rgba(52, 211, 153, 0.18);
      --green: #059669;
      --mint: #34D399;
      --amber: #F59E0B;
      --yellow: #FBBF24;
      --crimson: #FB7185;
      --text: #F8FAFC;
      --muted: #94A3B8;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", Roboto, sans-serif; }}
    body {{
      background:
        radial-gradient(90% 45% at 50% 0%, rgba(5, 150, 105, 0.24) 0%, transparent 62%),
        var(--bg);
      color: var(--text);
      line-height: 1.55;
    }}
    .wrap {{ max-width: 1020px; margin: 0 auto; padding: 32px 20px 72px; }}
    .nav {{ display: flex; align-items: center; justify-content: space-between; margin-bottom: 36px; gap: 16px; flex-wrap: wrap; }}
    .brand {{ display: flex; align-items: center; gap: 14px; text-decoration: none; color: var(--text); }}
    .brand img {{ width: 52px; height: 52px; border-radius: 13px; box-shadow: 0 8px 24px rgba(0,0,0,0.45), 0 0 0 1px rgba(255,255,255,0.18); }}
    .brand-t {{ font-size: 21px; font-weight: 800; letter-spacing: -0.02em; }}
    .brand-s {{ font-size: 12px; color: var(--mint); font-weight: 700; letter-spacing: 0.03em; }}
    .badge {{ display: inline-block; background: rgba(245, 158, 11, 0.14); border: 1px solid rgba(251, 191, 36, 0.5); color: var(--yellow); font-weight: 800; font-size: 12px; letter-spacing: 0.06em; padding: 7px 15px; border-radius: 999px; margin-bottom: 18px; }}
    h1 {{ font-size: clamp(32px, 5.4vw, 54px); font-weight: 900; line-height: 1.08; letter-spacing: -0.03em; margin-bottom: 16px; }}
    h1 span {{ color: var(--mint); }}
    h1 em {{ font-style: normal; color: var(--yellow); }}
    .lead {{ color: #CBD5E1; font-size: 18px; max-width: 760px; margin-bottom: 24px; }}
    .lang-strip {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 30px; }}
    .lang-pill {{ padding: 6px 13px; border-radius: 999px; background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.14); font-size: 13px; font-weight: 700; color: #E2E8F0; text-decoration: none; }}
    .lang-pill:hover {{ border-color: var(--mint); color: #fff; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 18px; margin: 28px 0; }}
    .card {{ background: var(--card); border: 1px solid var(--border); border-radius: 18px; padding: 24px; box-shadow: 0 16px 40px rgba(0,0,0,0.32); margin-bottom: 20px; }}
    .vms {{ background: #090C0E; border: 3px solid var(--amber); border-radius: 14px; padding: 22px; text-align: center; font-family: ui-monospace, SFMono-Regular, Menlo, monospace; color: #FFB703; text-shadow: 0 0 12px rgba(245,158,11,0.7); font-weight: 900; font-size: 20px; margin: 14px 0; box-shadow: 0 0 32px rgba(245, 158, 11, 0.16); }}
    .btn {{ display: inline-block; background: linear-gradient(90deg, #059669, #10B981); color: #fff; font-weight: 800; border: none; border-radius: 12px; padding: 14px 24px; font-size: 16px; cursor: pointer; text-decoration: none; box-shadow: 0 10px 24px rgba(16, 185, 129, 0.3); }}
    .btn-amber {{ background: linear-gradient(90deg, #D97706, #F59E0B); color: #111; box-shadow: 0 10px 24px rgba(245, 158, 11, 0.25); }}
    input, select {{ width: 100%; padding: 13px 14px; border-radius: 10px; border: 1px solid rgba(255,255,255,0.16); background: #0A110F; color: #fff; font-size: 15px; margin-bottom: 10px; }}
    .table-wrap {{ overflow-x: auto; border: 1px solid var(--border); border-radius: 12px; margin-top: 14px; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 13.5px; }}
    th, td {{ padding: 10px 12px; text-align: left; border-bottom: 1px solid rgba(52,211,153,0.12); vertical-align: top; }}
    th {{ background: rgba(16,185,129,0.12); color: var(--mint); font-weight: 700; }}
    tr:last-child td {{ border-bottom: 0; }}
    footer {{ margin-top: 52px; padding-top: 22px; border-top: 1px solid rgba(255,255,255,0.1); color: var(--muted); font-size: 13px; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 12px; }}
    footer a {{ color: var(--mint); text-decoration: none; margin-right: 16px; }}
  </style>
  <script src="analytics.js"></script>
</head>
<body>
  <div class="wrap">
    <nav class="nav">
      <a class="brand" href="./">
        <img src="app-icon.png" alt="WeighPass App Icon" />
        <div>
          <div class="brand-t">WeighPass</div>
          <div class="brand-s">DOT ENGLISH &amp; CDL TEST PREP</div>
        </div>
      </a>
      <div style="display:flex;gap:10px;flex-wrap:wrap;">
        <a class="btn" href="./elp-check/">Free 60-Sec Check →</a>
        <a class="btn btn-amber" href="{IOS_URL}" target="_blank" rel="noopener">Get iOS App →</a>
      </div>
    </nav>

    <div class="badge">2026 FMCSA OOS RULE · 49 CFR § 391.11(b)(2) · NO TRANSLATORS ALLOWED</div>
    <h1>Pass Every <span>DOT English Stop</span> &amp; <em>CDL Air Brakes</em> Oral.</h1>
    <p class="lead">
      Practice live spoken English DOT Trooper stops across 20 US weigh stations, glowing FHWA MUTCD &amp; LED highway signs, and the interactive 4-step CDL Air Brakes PSI test hands-free in your cab—with instant post-stop coaching in your native language.
    </p>
    <div style="display:flex;gap:12px;flex-wrap:wrap;margin:0 0 22px;">
      <a class="btn btn-amber" href="./elp-check/">Take Free 60-Sec DOT English Check (5 Languages · Android &amp; iPhone) →</a>
      <a class="btn" href="{IOS_URL}" target="_blank" rel="noopener">Download WeighPass on iOS App Store</a>
    </div>

    <div class="lang-strip">
      <a class="lang-pill" href="./elp-check/es/">🇪🇸 Español · Spanish Check →</a>
      <a class="lang-pill" href="./elp-check/pa/">🇮🇳 ਪੰਜਾਬੀ · Punjabi Check →</a>
      <a class="lang-pill" href="./elp-check/ru/">🇷🇺 Русский · Russian Check →</a>
      <a class="lang-pill" href="./elp-check/zh/">🇨🇳 中文 · Chinese Check →</a>
      <a class="lang-pill" href="./elp-check/">🇺🇸 English Check →</a>
    </div>

    <div class="card">
      <div style="font-size:12px;font-weight:800;color:var(--mint);letter-spacing:0.06em;">LIVE 8-SECOND STAGE-2 SIGN CHECK DEMO</div>
      <div class="vms" id="vmsBox">
        SEVERE CROSSWINDS 60+ MPH<br/>
        CLOSED TO LIGHT &amp;<br/>
        HIGH PROFILE TRAILERS
      </div>
      <p style="color:#CBD5E1;font-size:14px;margin-bottom:14px;">
        <strong>Inspector asks:</strong> "Driver, put your phone down—no translation app allowed. Tell me in English what this overhead board means and what you must do if your 53' dry van is empty."
      </p>
      <button class="btn" onclick="playChirpAndReveal()">🔊 Hear P25 Radio Chirp &amp; 100-Point Answer</button>
      <p id="modelAns" style="display:none;margin-top:14px;padding:14px;background:rgba(16,185,129,0.16);border:1px solid rgba(52,211,153,0.4);border-radius:12px;font-weight:600;color:#ECFDF5;">
        ✅ "Officer, extreme 60 mph crosswinds ahead—the highway is closed to empty or light high-profile trailers due to blowover risk, so I must exit now and park until the restriction is lifted."
      </p>
    </div>

    <div class="grid">
      <div class="card" style="margin-bottom:0;">
        <h3 style="color:var(--mint);margin-bottom:8px;">1. Live DOT Officer Stop</h3>
        <p style="color:var(--muted);font-size:14px;">Answer real Level I/II weigh-station questions across 20 US corridors (I-35 Laredo, I-80 Donner, I-10 Banning) on your Bill of Lading, Hazmat placards, and ELD 11h/14h/70h clocks.</p>
      </div>
      <div class="card" style="margin-bottom:0;">
        <h3 style="color:var(--yellow);margin-bottom:8px;">2. MUTCD &amp; LED Highway Signs</h3>
        <p style="color:var(--muted);font-size:14px;">Timed oral drills on Runaway Truck Ramps, 7% Mountain Grades, Low Clearance Bridges, Snow Chain Laws, and Hazmat Tunnels—graded on both meaning and required action.</p>
      </div>
      <div class="card" style="margin-bottom:0;">
        <h3 style="color:var(--crimson);margin-bottom:8px;">3. 4-Step Air Brakes PSI Lab</h3>
        <p style="color:var(--muted);font-size:14px;">Interactive dual-needle PSI gauge verifying ≤4 PSI/min applied leak, ≥60 PSI low-air buzzer, and 20–45 PSI spring brake valve pop-out plus 6-zone CDL Class A Pre-Trip.</p>
      </div>
    </div>

    <section class="card" id="stations">
      <h2 style="margin-bottom:8px;">20 U.S. Weigh Stations &amp; Freight Corridors Covered ({len(stations)} Facilities)</h2>
      <p style="color:var(--muted);font-size:14px;">Realistic inspector questioning modeled directly after major CVSA Level I/II Ports of Entry, border commercial zones, and mountain chain-up corridors.</p>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Inspection Facility</th>
              <th>Highway / MP</th>
              <th>State</th>
              <th>Corridor Profile</th>
              <th>Primary Enforcement Focus</th>
            </tr>
          </thead>
          <tbody>
{chr(10).join(station_rows)}
          </tbody>
        </table>
      </div>
    </section>

    <section class="card" id="faq">
      <h2 style="margin-bottom:12px;">2026 FMCSA DOT English &amp; CDL Air Brakes FAQ</h2>
{chr(10).join(faq_details)}
    </section>

    <div class="card" id="waitlist">
      <h2 style="margin-bottom:8px;">Start Practicing Free on iPhone &amp; Android</h2>
      <p style="color:var(--muted);font-size:14px;margin-bottom:14px;">Take the browser self-check immediately or leave your email for Fleet/Android Web Pass updates.</p>
      <form onsubmit="submitLead(event)">
        <input type="email" id="email" placeholder="Your email address" required />
        <select id="lang">
          <option value="es">Post-Stop Coaching: Español (Spanish)</option>
          <option value="pa">Post-Stop Coaching: ਪੰਜਾਬੀ (Punjabi)</option>
          <option value="ru">Post-Stop Coaching: Русский (Russian)</option>
          <option value="zh">Post-Stop Coaching: 中文 (Chinese)</option>
          <option value="en">Post-Stop Coaching: English</option>
        </select>
        <button type="submit" class="btn btn-amber" style="width:100%;">Get App Store Download &amp; Founding Pass Link →</button>
      </form>
      <p id="msg" style="margin-top:10px;color:var(--mint);font-weight:700;"></p>
    </div>

    <footer>
      <div>WeighPass is an independent educational training simulator and is not affiliated with USDOT, FMCSA, CVSA, FHWA, or any state DMV.</div>
      <div>
        <a href="./elp-check/">EN Check</a>
        <a href="./elp-check/es/">ES</a>
        <a href="./elp-check/pa/">PA</a>
        <a href="./elp-check/ru/">RU</a>
        <a href="./elp-check/zh/">ZH</a>
        <a href="privacy.html">Privacy Policy</a>
        <a href="terms.html">Terms of Use (EULA)</a>
        <a href="support.html">Driver Support</a>
      </div>
    </footer>
  </div>

  <script>
    function playChirpAndReveal() {{
      try {{
        const ctx = new (window.AudioContext || window.webkitAudioContext)();
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.frequency.setValueAtTime(1560, ctx.currentTime);
        osc.frequency.setValueAtTime(1820, ctx.currentTime + 0.05);
        gain.gain.setValueAtTime(0.12, ctx.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.12);
        osc.connect(gain); gain.connect(ctx.destination);
        osc.start(); osc.stop(ctx.currentTime + 0.12);
      }} catch {{}}
      document.getElementById("modelAns").style.display = "block";
      if (window.WeighPassTrack) {{
        window.WeighPassTrack("web_demo_revealed", {{ page: "home" }});
      }}
    }}
    async function submitLead(e) {{
      e.preventDefault();
      if (window.WeighPassTrack) {{
        window.WeighPassTrack("web_waitlist_submitted", {{
          lang: document.getElementById("lang").value
        }});
      }}
      document.getElementById("msg").textContent = "You're on the list! Use our 60-sec web check above or open WeighPass on iPhone.";
    }}
  </script>
</body>
</html>
"""
    (SITE_DIR / "index.html").write_text(root_html, encoding="utf-8")


def build_multilingual_elp_pages(ui_strings: dict[str, dict[str, str]]) -> list[str]:
    urls: list[str] = []
    hreflang_block = hreflang_links_html()

    for spec in LANG_SPECS:
        code = spec["code"]
        s = ui_strings[code]
        is_root = spec["subpath"] == ""
        rel_assets = "./" if is_root else "../"
        rel_home = "../" if is_root else "../../"
        canonical = f"{DOMAIN}/elp-check/{spec['subpath']}"
        urls.append(canonical)

        lang_nav_links = []
        for other in LANG_SPECS:
            o_rel = f"{rel_home}elp-check/{other['subpath']}"
            curr = ' aria-current="page"' if other["code"] == code else ""
            lang_nav_links.append(
                f'        <a class="lang-seo-pill" href="{o_rel}"{curr}>{esc(other["native_label"])}</a>'
            )

        faq_items = []
        faq_schema = []
        for idx, (q, a) in enumerate(spec["faqs"]):
            open_attr = " open" if idx == 0 else ""
            faq_items.append(
                f"""        <details class="faq-item"{open_attr}>
          <summary>{esc(q)}</summary>
          <p>{esc(a)}</p>
        </details>"""
            )
            faq_schema.append(
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            )

        ld_graph = json.dumps(
            {
                "@context": "https://schema.org",
                "@graph": [
                    {
                        "@type": "WebApplication",
                        "name": spec["title"],
                        "url": canonical,
                        "inLanguage": spec["hreflang"],
                        "applicationCategory": "EducationalApplication",
                        "operatingSystem": "Android, iOS, Web",
                        "description": spec["desc"],
                        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                    },
                    {
                        "@type": "BreadcrumbList",
                        "itemListElement": [
                            {"@type": "ListItem", "position": 1, "name": "WeighPass", "item": f"{DOMAIN}/"},
                            {"@type": "ListItem", "position": 2, "name": spec["native_label"], "item": canonical},
                        ],
                    },
                    {"@type": "FAQPage", "mainEntity": faq_schema},
                ],
            },
            ensure_ascii=False,
            indent=2,
        )

        page_html = f"""<!doctype html>
<html lang="{esc(spec['html_lang'])}">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{esc(spec['title'])}</title>
  <meta name="description" content="{esc(spec['desc'])}" />
  <meta name="robots" content="index, follow, max-image-preview:large" />
  <meta name="theme-color" content="#0c0a0d" />
  <meta name="apple-itunes-app" content="app-id=6841892409" />
  <link rel="canonical" href="{esc(canonical)}" />
{hreflang_block}
  <link rel="icon" type="image/png" href="{rel_home}apple-touch-icon.png" />
  <link rel="apple-touch-icon" href="{rel_home}apple-touch-icon.png" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="WeighPass" />
  <meta property="og:url" content="{esc(canonical)}" />
  <meta property="og:title" content="{esc(spec['title'])}" />
  <meta property="og:description" content="{esc(spec['desc'])}" />
  <meta property="og:image" content="{DOMAIN}/og-card.png" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{esc(spec['title'])}" />
  <meta name="twitter:description" content="{esc(spec['desc'])}" />
  <meta name="twitter:image" content="{DOMAIN}/og-card.png" />
  <script type="application/ld+json">
{ld_graph}
  </script>
  <link rel="stylesheet" href="{rel_assets}styles.css" />
  <script src="{rel_home}analytics.js"></script>
</head>
<body>
  <div class="wrap">
    <header class="topbar">
      <a class="brand" href="{rel_home}">
        <img src="{rel_home}app-icon.png" alt="WeighPass App Icon" />
        <div>
          <div class="brand-name">WeighPass</div>
          <div class="brand-sub">DOT ENGLISH &amp; CDL READINESS</div>
        </div>
      </a>
      <a class="btn btn-dark" href="{IOS_URL}" target="_blank" rel="noopener">
        iPhone App Store →
      </a>
    </header>

    <div class="lang-bar" id="langBar" aria-label="Choose Native Language"></div>

    <section class="card hero" id="heroSection">
      <div class="eyebrow" id="heroEyebrow">{esc(s['eyebrow'])}</div>
      <h1 id="heroTitle">{esc(s['heroTitle'])}</h1>
      <p class="lead" id="heroSub">{esc(s['heroSub'])}</p>
      <button type="button" class="btn btn-amber" id="startBtn">{esc(s['startBtn'])}</button>
    </section>

    <section class="card hidden" id="quizSection">
      <div class="progress-row">
        <span id="stageLabel"></span>
        <span id="stationLabel"></span>
      </div>
      <div class="progress-track"><div class="progress-fill" id="progressFill"></div></div>
      <div class="eyebrow" id="badgePill" style="margin-bottom:10px;"></div>

      <div id="visualCard"></div>

      <div class="trooper-box">
        <div style="font-size:12px;color:var(--amber-bright);font-weight:800;margin-bottom:4px;">DOT INSPECTOR / EXAMINER:</div>
        <div id="promptText"></div>
      </div>

      <button type="button" class="btn btn-dark" id="listenBtn">{esc(s['listenBtn'])}</button>

      <div class="options-list" id="optionsList"></div>
      <div class="coach-box hidden" id="coachBox"></div>

      <div style="margin-top:16px;">
        <button type="button" class="btn btn-amber hidden" id="nextBtn" style="width:100%;">{esc(s['nextBtn'])}</button>
      </div>
    </section>

    <section class="card hidden" id="resultsSection">
      <div id="verdictBanner"></div>
      <div style="display:flex;gap:10px;flex-wrap:wrap;margin-bottom:16px;">
        <a class="btn btn-green" id="whatsappBtn" href="#" target="_blank" rel="noopener">{esc(s['whatsappBtn'])}</a>
        <button type="button" class="btn btn-dark" id="copyShareBtn">{esc(s['copyShareBtn'])}</button>
        <button type="button" class="btn btn-amber" id="retakeBtn">{esc(s['retakeBtn'])}</button>
      </div>
      <div id="copyFeedback" style="font-size:13px;color:var(--amber-bright);margin-bottom:12px;"></div>
      <div id="resultFeedback"></div>
    </section>

    <section class="card" id="pricingCards">
      <div class="eyebrow" id="webPassBadge">{esc(s['webPassBadge'])}</div>
      <h2 style="margin:0 0 8px;font-size:26px;" id="webPassTitle">{esc(s['webPassTitle'])}</h2>
      <div class="pricing-grid">
        <div class="price-card">
          <h3 style="margin:0;" id="pass90Title">{esc(s['pass90Title'])}</h3>
          <div class="price-val mono" id="pass90Price">{esc(s['pass90Price'])}</div>
          <p style="font-size:14px;color:var(--muted);margin:0 0 14px;" id="pass90Note">{esc(s['pass90Note'])}</p>
          <button type="button" class="btn btn-amber" id="pass90Btn" style="width:100%;">{esc(s['pass90Cta'])}</button>
        </div>
        <div class="price-card">
          <h3 style="margin:0;" id="fleetTitle">{esc(s['fleetTitle'])}</h3>
          <div class="price-val mono" id="fleetPrice">{esc(s['fleetPrice'])}</div>
          <p style="font-size:14px;color:var(--muted);margin:0 0 14px;" id="fleetNote">{esc(s['fleetNote'])}</p>
          <button type="button" class="btn btn-green" id="fleet10Btn" style="width:100%;">{esc(s['fleetCta'])}</button>
        </div>
      </div>

      <div style="margin-top:18px;">
        <button type="button" class="btn btn-dark" id="toggleInvoiceBtn" style="width:100%;">{esc(s['invoiceToggle'])}</button>
      </div>
    </section>

    <section class="card hidden" id="invoiceCard">
      <div id="invoiceForm">
        <h3 style="margin:0 0 12px;">49 CFR § 391.11(b)(2) Employer Compliance Invoice</h3>
        <input type="text" id="invCompany" placeholder="Carrier / Fleet / CDL School Name" />
        <input type="text" id="invUsdot" placeholder="USDOT # (optional)" />
        <input type="text" id="invDriver" placeholder="Driver Full Name" />
        <select id="invPlan">
          <option value="pass90">90-Day Individual Compliance Pass — $39.99 USD</option>
          <option value="fleet10">10-Driver Fleet / CDL School Pack — $199.00 USD</option>
        </select>
        <button type="button" class="btn btn-amber" id="genInvoiceBtn" style="width:100%;">{esc(s['invoiceBtn'])}</button>
      </div>
      <div id="invoiceSheet" class="invoice-sheet hidden"></div>
    </section>

    <section class="card no-print" id="seoInfoCard">
      <h2 style="margin:0 0 8px;font-size:21px;">{esc(spec['faq_heading'])}</h2>
      <p style="font-size:14px;color:var(--ink-2);margin:0 0 14px;">{esc(spec['reg_summary'])}</p>
      <div class="faq-list">
{chr(10).join(faq_items)}
      </div>
      <nav class="lang-seo-nav" aria-label="Language Editions" style="margin-top:16px;">
{chr(10).join(lang_nav_links)}
      </nav>
    </section>

    <footer class="seo-footer-links no-print">
      <div>WeighPass · 49 CFR § 391.11(b)(2) Roadside Readiness</div>
      <div>
        <a href="{rel_home}">Home &amp; 20 Weigh Stations</a>
        <a href="{rel_home}privacy.html">Privacy</a>
        <a href="{rel_home}terms.html">Terms</a>
        <a href="{rel_home}support.html">Support</a>
      </div>
    </footer>
  </div>

  <div class="modal-backdrop" id="checkoutModal" role="dialog" aria-modal="true">
    <div class="modal">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
        <strong style="color:var(--amber-bright);">WEIGHPASS PRO · INSTANT IPHONE &amp; FLEET ACCESS</strong>
        <button type="button" class="btn btn-dark" id="checkoutCloseBtn" style="min-height:38px;padding:6px 12px;">✕</button>
      </div>
      <h3 style="margin:0 0 8px;" id="checkoutPlanTitle"></h3>
      <p style="font-size:14px;color:var(--ink-2);margin:0 0 14px;">
        On iPhone? Unlock WeighPass Pro immediately on the App Store (all 20 US weigh stations + AI Trooper voice stops). Need Android Web Pass or a 10-Driver Fleet / CDL School invoice? Request direct activation below:
      </p>
      <a class="btn btn-amber" id="checkoutIosLink" href="{IOS_URL}" target="_blank" rel="noopener" style="width:100%;margin-bottom:14px;">
        Unlock Instantly on iPhone App Store →
      </a>
      <form id="androidReserveForm">
        <input type="email" id="reserveEmail" placeholder="Driver or Safety Manager Email (Android / Fleet)" required />
        <input type="text" id="reserveCompany" placeholder="Carrier Name or Android Device (optional)" />
        <button type="submit" class="btn btn-green" style="width:100%;">Request Android / Fleet Access &amp; Invoice →</button>
      </form>
      <div id="androidReserveMsg" style="margin-top:10px;font-size:13.5px;color:#fde68a;"></div>
    </div>
  </div>

  <script>window.WEIGHPASS_DEFAULT_LANG = "{esc(code)}";</script>
  <script src="{rel_assets}data/weighpass-elp-data.js"></script>
  <script src="{rel_assets}config.js"></script>
  <script src="{rel_assets}elp-engine.js"></script>
  <script src="{rel_assets}app.js"></script>
</body>
</html>
"""
        out_dir = SITE_DIR / "elp-check" / spec["subpath"]
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(page_html, encoding="utf-8")
    return urls


def upgrade_legal_pages() -> list[str]:
    meta = {
        "privacy.html": {
            "title": "Privacy Policy — WeighPass",
            "desc": "How WeighPass handles on-device speech recognition, opt-in AI Trooper simulation, and one-tap local data deletion.",
        },
        "terms.html": {
            "title": "Terms of Use (EULA) — WeighPass",
            "desc": "WeighPass educational simulation disclaimer, Fair-Use AI voice pass terms, and Apple Standard EULA details.",
        },
        "support.html": {
            "title": "Driver Support — WeighPass",
            "desc": "Contact WeighPass support, restore App Store purchases, or test cab Bluetooth audio for DOT ELP & CDL training.",
        },
    }
    nav_bar = '<p style="margin-bottom:24px;"><a href="./" style="color:#34d399;text-decoration:none;margin-right:16px;">← WeighPass Home</a><a href="./elp-check/" style="color:#fbbf24;text-decoration:none;">Free 60-Sec DOT Check →</a></p>'
    urls = []
    for fname, info in meta.items():
        path = SITE_DIR / fname
        text = path.read_text(encoding="utf-8")
        canonical = f"{DOMAIN}/{fname}"
        urls.append(canonical)
        new_head = (
            f'<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{esc(info["title"])}</title>'
            f'<meta name="description" content="{esc(info["desc"])}">'
            f'<meta name="robots" content="index, follow">'
            f'<link rel="canonical" href="{esc(canonical)}">'
            f'<link rel="icon" type="image/png" href="apple-touch-icon.png">'
            f'<script src="analytics.js"></script>'
        )
        text = text.replace(text[text.index("<head>") : text.index("<style>")], new_head)
        if nav_bar not in text:
            text = text.replace("<body>\n", f"<body>\n{nav_bar}\n", 1)
        path.write_text(text, encoding="utf-8")
    return urls


def write_meta_files(elp_urls: list[str], legal_urls: list[str]) -> None:
    (SITE_DIR / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n",
        encoding="utf-8",
    )

    hreflang_tags = "\n".join(
        [
            f'    <xhtml:link rel="alternate" hreflang="{s["hreflang"]}" href="{DOMAIN}/elp-check/{s["subpath"]}"/>'
            for s in LANG_SPECS
        ]
        + [f'    <xhtml:link rel="alternate" hreflang="x-default" href="{DOMAIN}/elp-check/"/>']
    )

    entries = [
        f"""  <url>
    <loc>{DOMAIN}/</loc>
    <lastmod>{TODAY}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>"""
    ]
    for idx, u in enumerate(elp_urls):
        prio = "0.9" if idx == 0 else "0.85"
        entries.append(
            f"""  <url>
    <loc>{u}</loc>
{hreflang_tags}
    <lastmod>{TODAY}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>{prio}</priority>
  </url>"""
        )
    for u in legal_urls:
        entries.append(
            f"""  <url>
    <loc>{u}</loc>
    <lastmod>{TODAY}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.4</priority>
  </url>"""
        )

    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(entries)
        + "\n</urlset>\n"
    )
    (SITE_DIR / "sitemap.xml").write_text(sitemap, encoding="utf-8")

    llms = f"""# WeighPass — 2026 DOT Roadside English (49 CFR § 391.11) & CDL Air Brakes Trainer

> Bilingual/multilingual roadside inspection readiness for commercial truck drivers on iOS, Android Chrome, and carrier fleets across 20 major U.S. weigh stations.

- Home & 20 U.S. Weigh Stations: {DOMAIN}/
- Free 60-Second Self-Check (English): {DOMAIN}/elp-check/
- Español (Spanish): {DOMAIN}/elp-check/es/
- ਪੰਜਾਬੀ (Punjabi): {DOMAIN}/elp-check/pa/
- Русский (Russian): {DOMAIN}/elp-check/ru/
- 中文 (Chinese): {DOMAIN}/elp-check/zh/
- iOS App Store: {IOS_URL}

## Core Features
- Live DOT Trooper voice inspection scenarios (BOL, Hazmat shipping papers, ELD 11h/14h/70h rules)
- Glowing MUTCD & Variable Message Sign oral drills
- Interactive CDL Class A/B 4-step Air Brakes PSI leak, buzzer (≥60 PSI), and spring-brake pop-out (20–45 PSI) lab
- Printable 49 CFR § 391.11(b)(2) employer compliance training invoice for Android & fleet reimbursement
"""
    (SITE_DIR / "llms.txt").write_text(llms, encoding="utf-8")


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    stations: list[dict] = data["stations"]
    ui_strings = load_ui_strings()

    build_root_index(stations)
    elp_urls = build_multilingual_elp_pages(ui_strings)
    legal_urls = upgrade_legal_pages()
    write_meta_files(elp_urls, legal_urls)
    print(f"Built WeighPass SEO pages: root + {len(elp_urls)} ELP languages + {len(legal_urls)} legal pages ({len(stations)} stations)")


if __name__ == "__main__":
    main()
