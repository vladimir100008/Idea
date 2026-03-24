# ╔══════════════════════════════════════════════════════════╗
# ║                   HYPEMIND v1.1                         ║
# ║     Groq (бесплатно) + YouTube API + Google Trends      ║
# ╚══════════════════════════════════════════════════════════╝
#
# Secrets (share.streamlit.io → Manage app → Settings → Secrets):
#   GROQ_API_KEY = "gsk_..."
#   YOUTUBE_API_KEY = "AIza..."

import streamlit as st
import requests
import json
from datetime import datetime

st.set_page_config(page_title="HypeMind", page_icon="⚡", layout="wide",
                   initial_sidebar_state="collapsed")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=DM+Sans:wght@300;400;500&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; background-color: #0d0d0f; color: #e8e6e1; }
.stApp { background: #0d0d0f; }
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2rem 2rem 4rem; max-width: 1100px; }
.hm-logo { font-family: 'Syne', sans-serif; font-size: 2.4rem; font-weight: 800; letter-spacing: -0.02em; background: linear-gradient(135deg, #ff6b35 0%, #f7c59f 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
.hm-sub { font-size: 0.85rem; color: #666; letter-spacing: 0.15em; text-transform: uppercase; margin-bottom: 2rem; }
.stTabs [data-baseweb="tab-list"] { background: #161618; border-radius: 12px; padding: 4px; gap: 4px; border: 1px solid #222; }
.stTabs [data-baseweb="tab"] { background: transparent; border-radius: 8px; color: #777; font-family: 'DM Sans', sans-serif; font-size: 0.9rem; padding: 8px 20px; border: none; }
.stTabs [aria-selected="true"] { background: #ff6b35 !important; color: #fff !important; }
.stTabs [data-baseweb="tab-panel"] { padding-top: 1.5rem; }
.stTextInput > div > div > input, .stTextArea > div > div > textarea { background: #161618 !important; border: 1px solid #2a2a2e !important; border-radius: 10px !important; color: #e8e6e1 !important; font-family: 'DM Sans', sans-serif !important; font-size: 1rem !important; padding: 12px 16px !important; }
.stTextInput > div > div > input:focus, .stTextArea > div > div > textarea:focus { border-color: #ff6b35 !important; box-shadow: 0 0 0 2px rgba(255,107,53,0.15) !important; }
.stButton > button { background: linear-gradient(135deg, #ff6b35, #e8522a) !important; color: #fff !important; border: none !important; border-radius: 10px !important; font-family: 'Syne', sans-serif !important; font-weight: 700 !important; font-size: 0.95rem !important; padding: 12px 28px !important; width: 100% !important; }
.stButton > button:hover { transform: translateY(-1px) !important; box-shadow: 0 8px 24px rgba(255,107,53,0.35) !important; }
.hm-card { background: #161618; border: 1px solid #222; border-radius: 14px; padding: 1.25rem 1.4rem; margin-bottom: 0.75rem; position: relative; overflow: hidden; }
.hm-card-accent { position: absolute; left: 0; top: 0; bottom: 0; width: 3px; background: linear-gradient(180deg, #ff6b35, #f7c59f); border-radius: 3px 0 0 3px; }
.hm-card-rank { font-family: 'Syne', sans-serif; font-size: 0.7rem; font-weight: 700; color: #ff6b35; letter-spacing: 0.12em; text-transform: uppercase; margin-bottom: 4px; }
.hm-card-title { font-family: 'DM Sans', sans-serif; font-size: 1rem; font-weight: 500; color: #e8e6e1; margin-bottom: 8px; line-height: 1.4; }
.hm-card-meta { display: flex; gap: 12px; flex-wrap: wrap; align-items: center; }
.hm-pill { font-size: 0.72rem; padding: 3px 10px; border-radius: 20px; font-weight: 500; }
.hm-pill-views { background: #1a1f2e; color: #6b9fff; }
.hm-pill-vi { background: #1f1a0f; color: #ff6b35; }
.hm-pill-src { background: #1a1f1a; color: #6bcc8a; }
.vi-wrap { display: flex; align-items: center; gap: 8px; margin-top: 10px; }
.vi-label { font-size: 0.72rem; color: #555; min-width: 72px; }
.vi-track { flex: 1; height: 5px; background: #222; border-radius: 3px; overflow: hidden; }
.vi-fill { height: 100%; border-radius: 3px; background: linear-gradient(90deg, #ff6b35, #f7c59f); }
.vi-score { font-size: 0.72rem; color: #ff6b35; font-weight: 700; min-width: 32px; text-align: right; }
.hm-section { font-family: 'Syne', sans-serif; font-size: 0.68rem; font-weight: 700; color: #444; letter-spacing: 0.18em; text-transform: uppercase; margin: 1.5rem 0 0.75rem; }
.hm-xray { background: #161618; border: 1px solid #222; border-radius: 14px; padding: 1.25rem 1.4rem; margin-bottom: 0.75rem; }
.hm-xray-label { font-size: 0.68rem; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase; margin-bottom: 8px; }
.hm-xray-hook .hm-xray-label { color: #ff6b35; }
.hm-xray-body .hm-xray-label { color: #6b9fff; }
.hm-xray-cta .hm-xray-label { color: #6bcc8a; }
.hm-xray-text { font-size: 0.92rem; color: #bbb; line-height: 1.7; }
.hm-idea { background: #161618; border: 1px solid #222; border-radius: 14px; padding: 1.25rem 1.4rem; margin-bottom: 0.75rem; }
.hm-idea-num { font-family: 'Syne', sans-serif; font-size: 2rem; font-weight: 800; color: #222; float: right; line-height: 1; }
.hm-idea-tag { font-size: 0.68rem; color: #ff6b35; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; margin-bottom: 6px; }
.hm-idea-title { font-family: 'Syne', sans-serif; font-size: 1.05rem; font-weight: 700; color: #e8e6e1; margin-bottom: 8px; }
.hm-idea-body { font-size: 0.88rem; color: #888; line-height: 1.7; }
.hm-metrics { display: flex; gap: 10px; margin-bottom: 1.5rem; flex-wrap: wrap; }
.hm-metric { background: #161618; border: 1px solid #222; border-radius: 10px; padding: 12px 18px; flex: 1; min-width: 100px; }
.hm-metric-label { font-size: 0.68rem; color: #555; letter-spacing: 0.08em; text-transform: uppercase; }
.hm-metric-value { font-family: 'Syne', sans-serif; font-size: 1.4rem; font-weight: 700; color: #e8e6e1; }
.hm-empty { text-align: center; padding: 3rem 1rem; color: #333; }
.hm-empty-icon { font-size: 2.5rem; margin-bottom: 0.75rem; }
.hm-empty-text { font-size: 0.9rem; }
a.hm-link { color: #ff6b35; text-decoration: none; font-size: 0.82rem; }
.stSpinner > div { border-top-color: #ff6b35 !important; }
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════
# HELPERS
# ══════════════════════════════════════════════════════════

def get_secret(key, default=""):
    try:
        return st.secrets[key]
    except Exception:
        return default


def groq_api(prompt: str, system: str = "") -> str:
    api_key = get_secret("GROQ_API_KEY")
    if not api_key:
        return "⚠️ Добавьте GROQ_API_KEY в Streamlit Secrets."
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    body = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {"role": "system", "content": system or "Ты эксперт по вирусному контенту. Отвечай чётко."},
            {"role": "user", "content": prompt},
        ],
        "max_tokens": 1024,
        "temperature": 0.7,
    }
    try:
        r = requests.post("https://api.groq.com/openai/v1/chat/completions",
                          headers=headers, json=body, timeout=30)
        return r.json()["choices"][0]["message"]["content"]
    except Exception as e:
        return f"Ошибка Groq API: {e}"


def fetch_youtube(query: str, limit: int = 5) -> list:
    api_key = get_secret("YOUTUBE_API_KEY")
    if not api_key:
        return []
    try:
        url = "https://www.googleapis.com/youtube/v3/search"
        params = dict(q=query, part="snippet", type="video",
                      order="viewCount", maxResults=limit, key=api_key)
        items = requests.get(url, params=params, timeout=8).json().get("items", [])
        results = []
        for it in items:
            vid  = it["id"]["videoId"]
            sn   = it["snippet"]
            st_r = requests.get("https://www.googleapis.com/youtube/v3/videos",
                                params=dict(part="statistics", id=vid, key=api_key),
                                timeout=6).json()
            stats = st_r["items"][0]["statistics"] if st_r.get("items") else {}
            views = int(stats.get("viewCount", 0))
            likes = int(stats.get("likeCount", 0))
            comms = int(stats.get("commentCount", 0))
            results.append({
                "source": "YouTube", "title": sn["title"],
                "url": f"https://youtube.com/watch?v={vid}",
                "views": views, "channel": sn.get("channelTitle", ""),
                "engagement": views + likes * 10 + comms * 20,
            })
        return results
    except Exception:
        return []


def fetch_google_trends(query: str) -> float:
    try:
        from pytrends.request import TrendReq
        pt = TrendReq(hl="en-US", tz=360, timeout=(8, 20), retries=2, backoff_factor=0.5)
        pt.build_payload([query], timeframe="now 7-d")
        df = pt.interest_over_time()
        if df.empty or query not in df.columns:
            return 0.0
        return round(float(df[query].mean()), 1)
    except Exception:
        return 0.0


def calc_virality(items: list) -> list:
    if not items:
        return []
    mx = max(x["engagement"] for x in items) or 1
    for x in items:
        x["vi"] = round(x["engagement"] / mx * 100, 1)
    return sorted(items, key=lambda x: x["vi"], reverse=True)


# ══════════════════════════════════════════════════════════
# UI COMPONENTS
# ══════════════════════════════════════════════════════════

def render_card(item, rank):
    v = item["views"]
    vf = f"{v/1_000_000:.1f}M" if v >= 1_000_000 else f"{v//1000}K" if v >= 1000 else str(v)
    vi = item.get("vi", 0)
    st.markdown(f"""
    <div class="hm-card">
      <div class="hm-card-accent"></div>
      <div class="hm-card-rank">#{rank} · {item['source']}</div>
      <div class="hm-card-title">{item['title'][:120]}</div>
      <div class="hm-card-meta">
        <span class="hm-pill hm-pill-views">👁 {vf}</span>
        <span class="hm-pill hm-pill-src">📌 {item['channel'][:28]}</span>
        <span class="hm-pill hm-pill-vi">⚡ VI {vi}</span>
      </div>
      <div class="vi-wrap">
        <span class="vi-label">Виральность</span>
        <div class="vi-track"><div class="vi-fill" style="width:{int(vi)}%"></div></div>
        <span class="vi-score">{vi}</span>
      </div>
      <div style="margin-top:10px;">
        <a class="hm-link" href="{item['url']}" target="_blank">↗ Открыть</a>
      </div>
    </div>""", unsafe_allow_html=True)


def render_xray(hook, body, cta):
    st.markdown(f"""
    <div class="hm-xray hm-xray-hook">
      <div class="hm-xray-label">🎣 Хук — первые 3 секунды</div>
      <div class="hm-xray-text">{hook}</div>
    </div>
    <div class="hm-xray hm-xray-body">
      <div class="hm-xray-label">🧠 Тело — основная ценность</div>
      <div class="hm-xray-text">{body}</div>
    </div>
    <div class="hm-xray hm-xray-cta">
      <div class="hm-xray-label">🚀 CTA — призыв к действию</div>
      <div class="hm-xray-text">{cta}</div>
    </div>""", unsafe_allow_html=True)


def render_idea(num, tag, title, body):
    st.markdown(f"""
    <div class="hm-idea">
      <div class="hm-idea-num">0{num}</div>
      <div class="hm-idea-tag">{tag}</div>
      <div class="hm-idea-title">{title}</div>
      <div class="hm-idea-body">{body}</div>
    </div>""", unsafe_allow_html=True)


def empty_state(icon, text):
    st.markdown(f"""
    <div class="hm-empty">
      <div class="hm-empty-icon">{icon}</div>
      <div class="hm-empty-text">{text}</div>
    </div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════

st.markdown('<div class="hm-logo">HypeMind ⚡</div>', unsafe_allow_html=True)
st.markdown('<div class="hm-sub">Viral Intelligence Platform · Groq AI · Free</div>',
            unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["📡  Радар", "🔬  Рентген", "✨  Генератор"])

# ── TAB 1: RADAR ───────────────────────────────────────────
with tab1:
    st.markdown('<div class="hm-section">Введите тему — получите топ трендов</div>',
                unsafe_allow_html=True)
    col1, col2 = st.columns([5, 1])
    with col1:
        q = st.text_input("", placeholder="AI, fitness, психология...",
                          label_visibility="collapsed", key="rq")
    with col2:
        go = st.button("Сканировать", key="rb")

    if go and q:
        with st.spinner("Сканирую YouTube и Google Trends..."):
            items = fetch_youtube(q, 5)
            gt    = fetch_google_trends(q)
            items = calc_virality(items)

        total = sum(x["views"] for x in items)
        tf = f"{total/1_000_000:.0f}M" if total >= 1_000_000 else f"{total//1000}K"
        st.markdown(f"""
        <div class="hm-metrics">
          <div class="hm-metric"><div class="hm-metric-label">Google Trends</div>
            <div class="hm-metric-value">{gt}</div></div>
          <div class="hm-metric"><div class="hm-metric-label">Видео найдено</div>
            <div class="hm-metric-value">{len(items)}</div></div>
          <div class="hm-metric"><div class="hm-metric-label">Суммарный охват</div>
            <div class="hm-metric-value">{tf}</div></div>
          <div class="hm-metric"><div class="hm-metric-label">Обновлено</div>
            <div class="hm-metric-value" style="font-size:1rem">{datetime.now().strftime('%H:%M')}</div></div>
        </div>""", unsafe_allow_html=True)

        st.markdown('<div class="hm-section">Топ результатов</div>', unsafe_allow_html=True)
        if items:
            for i, item in enumerate(items[:8], 1):
                render_card(item, i)
        else:
            empty_state("📡", "Нет данных. Проверьте YOUTUBE_API_KEY в Secrets.")
    elif not q:
        empty_state("🔍", "Введите тему и нажмите «Сканировать»")


# ── TAB 2: X-RAY ───────────────────────────────────────────
with tab2:
    st.markdown('<div class="hm-section">Вставьте текст или описание ролика</div>',
                unsafe_allow_html=True)
    xray_in = st.text_area("", height=160,
                            placeholder="Вставьте заголовок, описание или сценарий видео...",
                            label_visibility="collapsed", key="xi")
    xgo = st.button("🔬 Разобрать структуру", key="xb")

    if xgo and xray_in:
        with st.spinner("Анализирую через Groq LLaMA..."):
            system = """Ты эксперт по вирусному видеоконтенту.
Проанализируй текст и раздели на 3 части.
Отвечай СТРОГО в формате JSON без markdown:
{"hook": "...", "body": "...", "cta": "..."}"""
            raw = groq_api(xray_in, system)
            try:
                clean = raw.strip().replace("```json","").replace("```","").strip()
                data  = json.loads(clean)
                st.markdown('<div class="hm-section">Структура ролика</div>',
                            unsafe_allow_html=True)
                render_xray(data.get("hook","—"), data.get("body","—"), data.get("cta","—"))
            except Exception:
                st.markdown('<div class="hm-section">Анализ</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="hm-card"><div class="hm-card-title">{raw}</div></div>',
                            unsafe_allow_html=True)
    elif not xray_in:
        empty_state("🔬", "Вставьте текст и нажмите «Разобрать структуру»")


# ── TAB 3: GENERATOR ───────────────────────────────────────
with tab3:
    st.markdown('<div class="hm-section">Генератор виральных сценариев</div>',
                unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        niche = st.text_input("Ваша ниша", placeholder="психология, AI, фитнес...", key="gn")
    with c2:
        fmt = st.selectbox("Формат", ["Short (до 60 сек)", "Reels (15–30 сек)",
                                       "YouTube (5–10 мин)", "TikTok (1–3 мин)"], key="gf")
    ctx = st.text_input("Доп. контекст (необязательно)",
                        placeholder="ваша аудитория, стиль, тренд...", key="gc")
    ggo = st.button("✨ Создать 3 сценария", key="gb")

    if ggo:
        if not niche:
            st.warning("Укажите вашу нишу")
        else:
            with st.spinner("Генерирую через Groq LLaMA 70B..."):
                system = """Ты топ-креатор и эксперт по вирусному контенту.
Создай 3 уникальных сценария для видео.
Отвечай СТРОГО в формате JSON (массив из 3 объектов) без markdown:
[{"tag":"тег","title":"название","body":"2-3 предложения: хук + структура + почему завируется"},
 {"tag":"...","title":"...","body":"..."},
 {"tag":"...","title":"...","body":"..."}]"""
                prompt = f"Ниша: {niche}\nФормат: {fmt}\nКонтекст: {ctx or 'нет'}"
                raw = groq_api(prompt, system)
                try:
                    clean = raw.strip().replace("```json","").replace("```","").strip()
                    ideas = json.loads(clean)
                    st.markdown('<div class="hm-section">Ваши 3 виральных сценария</div>',
                                unsafe_allow_html=True)
                    for i, idea in enumerate(ideas[:3], 1):
                        render_idea(i, idea.get("tag", niche),
                                    idea.get("title","—"), idea.get("body","—"))
                except Exception:
                    st.markdown(f'<div class="hm-card"><div class="hm-card-title">{raw}</div></div>',
                                unsafe_allow_html=True)
    else:
        empty_state("✨", "Заполните поля и нажмите «Создать 3 сценария»")


st.markdown("""
<div style="text-align:center;padding:2rem 0 0;color:#333;font-size:0.75rem;">
  HypeMind v1.1 · YouTube API · Groq LLaMA 3.3 70B · Free
</div>""", unsafe_allow_html=True)
