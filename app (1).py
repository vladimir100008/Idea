# ╔══════════════════════════════════════════════════════════╗
# ║                   HYPEMIND v1.0                         ║
# ║        Viral Trend Intelligence Platform                ║
# ╚══════════════════════════════════════════════════════════╝
#
# Деплой на Streamlit Cloud (бесплатно, 1 клик):
#   1. Залейте этот файл на GitHub (новый репозиторий)
#   2. Зайдите на share.streamlit.io → New app → выберите репозиторий
#   3. Готово — публичный URL через 2 минуты
#
# Локальный запуск:
#   pip install streamlit pytrends praw google-api-python-client requests
#   streamlit run app.py
#
# API ключи — через Streamlit Secrets (share.streamlit.io → Settings → Secrets):
#   YOUTUBE_API_KEY = "..."
#   REDDIT_CLIENT_ID = "..."
#   REDDIT_CLIENT_SECRET = "..."
#   ANTHROPIC_API_KEY = "..."   # для вкладок Рентген и Генератор

import streamlit as st
import requests
import json
import time
from datetime import datetime

# ── Page config ────────────────────────────────────────────
st.set_page_config(
    page_title="HypeMind",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Global CSS ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: #0d0d0f;
    color: #e8e6e1;
}

.stApp { background: #0d0d0f; }

/* Hide default Streamlit elements */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2rem 2rem 4rem; max-width: 1100px; }

/* Logo / Hero */
.hm-logo {
    font-family: 'Syne', sans-serif;
    font-size: 2.4rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    background: linear-gradient(135deg, #ff6b35 0%, #f7c59f 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0;
}
.hm-sub {
    font-size: 0.85rem;
    color: #666;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    margin-bottom: 2rem;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: #161618;
    border-radius: 12px;
    padding: 4px;
    gap: 4px;
    border: 1px solid #222;
}
.stTabs [data-baseweb="tab"] {
    background: transparent;
    border-radius: 8px;
    color: #777;
    font-family: 'DM Sans', sans-serif;
    font-size: 0.9rem;
    padding: 8px 20px;
    border: none;
}
.stTabs [aria-selected="true"] {
    background: #ff6b35 !important;
    color: #fff !important;
}
.stTabs [data-baseweb="tab-panel"] { padding-top: 1.5rem; }

/* Input fields */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    background: #161618 !important;
    border: 1px solid #2a2a2e !important;
    border-radius: 10px !important;
    color: #e8e6e1 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 1rem !important;
    padding: 12px 16px !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #ff6b35 !important;
    box-shadow: 0 0 0 2px rgba(255,107,53,0.15) !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #ff6b35, #e8522a) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    letter-spacing: 0.04em !important;
    padding: 12px 28px !important;
    transition: all 0.2s !important;
    width: 100% !important;
}
.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 8px 24px rgba(255,107,53,0.35) !important;
}

/* Cards */
.hm-card {
    background: #161618;
    border: 1px solid #222;
    border-radius: 14px;
    padding: 1.25rem 1.4rem;
    margin-bottom: 0.75rem;
    position: relative;
    overflow: hidden;
    transition: border-color 0.2s;
}
.hm-card:hover { border-color: #333; }
.hm-card-accent {
    position: absolute;
    left: 0; top: 0; bottom: 0;
    width: 3px;
    background: linear-gradient(180deg, #ff6b35, #f7c59f);
    border-radius: 3px 0 0 3px;
}
.hm-card-rank {
    font-family: 'Syne', sans-serif;
    font-size: 0.7rem;
    font-weight: 700;
    color: #ff6b35;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 4px;
}
.hm-card-title {
    font-family: 'DM Sans', sans-serif;
    font-size: 1rem;
    font-weight: 500;
    color: #e8e6e1;
    margin-bottom: 8px;
    line-height: 1.4;
}
.hm-card-meta {
    display: flex;
    gap: 12px;
    flex-wrap: wrap;
    align-items: center;
}
.hm-pill {
    font-size: 0.72rem;
    padding: 3px 10px;
    border-radius: 20px;
    font-weight: 500;
}
.hm-pill-views { background: #1a1f2e; color: #6b9fff; }
.hm-pill-vi    { background: #1f1a0f; color: #ff6b35; }
.hm-pill-src   { background: #1a1f1a; color: #6bcc8a; }

/* Virality bar */
.vi-wrap { display: flex; align-items: center; gap: 8px; margin-top: 10px; }
.vi-label { font-size: 0.72rem; color: #555; min-width: 72px; }
.vi-track { flex: 1; height: 5px; background: #222; border-radius: 3px; overflow: hidden; }
.vi-fill  { height: 100%; border-radius: 3px; background: linear-gradient(90deg, #ff6b35, #f7c59f); }
.vi-score { font-size: 0.72rem; color: #ff6b35; font-weight: 700; min-width: 32px; text-align: right; }

/* Section header */
.hm-section {
    font-family: 'Syne', sans-serif;
    font-size: 0.68rem;
    font-weight: 700;
    color: #444;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    margin: 1.5rem 0 0.75rem;
}

/* Idea cards */
.hm-idea {
    background: #161618;
    border: 1px solid #222;
    border-radius: 14px;
    padding: 1.25rem 1.4rem;
    margin-bottom: 0.75rem;
}
.hm-idea-num {
    font-family: 'Syne', sans-serif;
    font-size: 2rem;
    font-weight: 800;
    color: #222;
    float: right;
    line-height: 1;
}
.hm-idea-tag {
    font-size: 0.68rem;
    color: #ff6b35;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-bottom: 6px;
}
.hm-idea-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.05rem;
    font-weight: 700;
    color: #e8e6e1;
    margin-bottom: 8px;
}
.hm-idea-body { font-size: 0.88rem; color: #888; line-height: 1.7; }

/* Xray blocks */
.hm-xray {
    background: #161618;
    border: 1px solid #222;
    border-radius: 14px;
    padding: 1.25rem 1.4rem;
    margin-bottom: 0.75rem;
}
.hm-xray-label {
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    margin-bottom: 8px;
}
.hm-xray-hook  .hm-xray-label { color: #ff6b35; }
.hm-xray-body  .hm-xray-label { color: #6b9fff; }
.hm-xray-cta   .hm-xray-label { color: #6bcc8a; }
.hm-xray-text { font-size: 0.92rem; color: #bbb; line-height: 1.7; }

/* Empty state */
.hm-empty {
    text-align: center;
    padding: 3rem 1rem;
    color: #333;
}
.hm-empty-icon { font-size: 2.5rem; margin-bottom: 0.75rem; }
.hm-empty-text { font-size: 0.9rem; }

/* Metric row */
.hm-metrics { display: flex; gap: 10px; margin-bottom: 1.5rem; flex-wrap: wrap; }
.hm-metric {
    background: #161618;
    border: 1px solid #222;
    border-radius: 10px;
    padding: 12px 18px;
    flex: 1;
    min-width: 100px;
}
.hm-metric-label { font-size: 0.68rem; color: #555; letter-spacing: 0.08em; text-transform: uppercase; }
.hm-metric-value { font-family: 'Syne', sans-serif; font-size: 1.4rem; font-weight: 700; color: #e8e6e1; }

/* Link style */
a.hm-link { color: #ff6b35; text-decoration: none; font-size: 0.82rem; }
a.hm-link:hover { text-decoration: underline; }

/* Spinner override */
.stSpinner > div { border-top-color: #ff6b35 !important; }
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════
# HELPERS — API calls
# ══════════════════════════════════════════════════════════

def get_secret(key, default=""):
    try:
        return st.secrets[key]
    except Exception:
        return default


def fetch_youtube(query: str, limit: int = 5) -> list[dict]:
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
            vid = it["id"]["videoId"]
            sn  = it["snippet"]
            # stats
            st_url = "https://www.googleapis.com/youtube/v3/videos"
            st_p   = dict(part="statistics", id=vid, key=api_key)
            st_r   = requests.get(st_url, params=st_p, timeout=6).json()
            stats  = st_r["items"][0]["statistics"] if st_r.get("items") else {}
            views  = int(stats.get("viewCount", 0))
            likes  = int(stats.get("likeCount", 0))
            comms  = int(stats.get("commentCount", 0))
            results.append({
                "source":     "YouTube",
                "title":      sn["title"],
                "url":        f"https://youtube.com/watch?v={vid}",
                "views":      views,
                "engagement": views + likes * 10 + comms * 20,
                "channel":    sn.get("channelTitle", ""),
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


def fetch_reddit(query: str, limit: int = 5) -> list[dict]:
    cid = get_secret("REDDIT_CLIENT_ID")
    cs  = get_secret("REDDIT_CLIENT_SECRET")
    if not cid:
        return []
    try:
        import praw
        reddit = praw.Reddit(client_id=cid, client_secret=cs,
                             user_agent="HypeMind/1.0")
        posts = []
        for p in reddit.subreddit("all").search(query, sort="hot", limit=limit):
            posts.append({
                "source":     "Reddit",
                "title":      p.title,
                "url":        f"https://reddit.com{p.permalink}",
                "views":      p.score,
                "engagement": p.score + p.num_comments * 3,
                "channel":    p.subreddit_name_prefixed,
            })
        return posts
    except Exception:
        return []


def calc_virality(items: list[dict]) -> list[dict]:
    if not items:
        return []
    max_eng = max(x["engagement"] for x in items) or 1
    for x in items:
        x["vi"] = round(x["engagement"] / max_eng * 100, 1)
    items.sort(key=lambda x: x["vi"], reverse=True)
    return items


def claude_api(prompt: str, system: str = "") -> str:
    api_key = get_secret("ANTHROPIC_API_KEY")
    if not api_key:
        return "⚠️ Добавьте ANTHROPIC_API_KEY в Streamlit Secrets для работы этой функции."
    headers = {
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
    }
    body = {
        "model": "claude-haiku-4-5-20251001",
        "max_tokens": 1024,
        "system": system or "Ты эксперт по вирусному контенту. Отвечай чётко и по делу.",
        "messages": [{"role": "user", "content": prompt}],
    }
    try:
        r = requests.post("https://api.anthropic.com/v1/messages",
                          headers=headers, json=body, timeout=30)
        data = r.json()
        return data["content"][0]["text"]
    except Exception as e:
        return f"Ошибка API: {e}"


# ══════════════════════════════════════════════════════════
# UI COMPONENTS
# ══════════════════════════════════════════════════════════

def render_trend_card(item: dict, rank: int):
    views_fmt = f"{item['views']/1_000_000:.1f}M" if item["views"] >= 1_000_000 else \
                f"{item['views']//1000}K" if item["views"] >= 1000 else str(item["views"])
    vi = item.get("vi", 0)
    fill_w = int(vi)
    st.markdown(f"""
    <div class="hm-card">
      <div class="hm-card-accent"></div>
      <div class="hm-card-rank">#{rank} &nbsp;·&nbsp; {item['source']}</div>
      <div class="hm-card-title">{item['title'][:120]}</div>
      <div class="hm-card-meta">
        <span class="hm-pill hm-pill-views">👁 {views_fmt}</span>
        <span class="hm-pill hm-pill-src">📌 {item['channel'][:28]}</span>
        <span class="hm-pill hm-pill-vi">⚡ VI {vi}</span>
      </div>
      <div class="vi-wrap">
        <span class="vi-label">Виральность</span>
        <div class="vi-track"><div class="vi-fill" style="width:{fill_w}%"></div></div>
        <span class="vi-score">{vi}</span>
      </div>
      <div style="margin-top:10px;">
        <a class="hm-link" href="{item['url']}" target="_blank">↗ Открыть</a>
      </div>
    </div>
    """, unsafe_allow_html=True)


def render_xray(hook: str, body: str, cta: str):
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
    </div>
    """, unsafe_allow_html=True)


def render_idea(num: int, tag: str, title: str, body: str):
    st.markdown(f"""
    <div class="hm-idea">
      <div class="hm-idea-num">0{num}</div>
      <div class="hm-idea-tag">{tag}</div>
      <div class="hm-idea-title">{title}</div>
      <div class="hm-idea-body">{body}</div>
    </div>
    """, unsafe_allow_html=True)


def empty_state(icon: str, text: str):
    st.markdown(f"""
    <div class="hm-empty">
      <div class="hm-empty-icon">{icon}</div>
      <div class="hm-empty-text">{text}</div>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════
# MAIN APP
# ══════════════════════════════════════════════════════════

# Header
st.markdown('<div class="hm-logo">HypeMind ⚡</div>', unsafe_allow_html=True)
st.markdown('<div class="hm-sub">Viral Intelligence Platform</div>', unsafe_allow_html=True)

# Tabs
tab1, tab2, tab3 = st.tabs(["📡  Радар", "🔬  Рентген", "✨  Генератор"])


# ──────────────────────────────────────────────────────────
# TAB 1 — RADAR
# ──────────────────────────────────────────────────────────
with tab1:
    st.markdown('<div class="hm-section">Введите тему — получите топ трендов</div>',
                unsafe_allow_html=True)

    col_inp, col_btn = st.columns([5, 1])
    with col_inp:
        radar_query = st.text_input("", placeholder="AI, fitness, crypto, productivity...",
                                    label_visibility="collapsed", key="radar_q")
    with col_btn:
        radar_go = st.button("Сканировать", key="radar_btn")

    if radar_go and radar_query:
        with st.spinner("Сканирую YouTube, Reddit, Google Trends..."):
            yt_items    = fetch_youtube(radar_query, 5)
            reddit_items = fetch_reddit(radar_query, 3)
            gt_score    = fetch_google_trends(radar_query)
            all_items   = calc_virality(yt_items + reddit_items)

        # Metrics row
        total_views = sum(x["views"] for x in yt_items)
        views_fmt = f"{total_views/1_000_000:.0f}M" if total_views >= 1_000_000 else \
                    f"{total_views//1000}K"
        st.markdown(f"""
        <div class="hm-metrics">
          <div class="hm-metric">
            <div class="hm-metric-label">Google Trends</div>
            <div class="hm-metric-value">{gt_score}</div>
          </div>
          <div class="hm-metric">
            <div class="hm-metric-label">Видео найдено</div>
            <div class="hm-metric-value">{len(all_items)}</div>
          </div>
          <div class="hm-metric">
            <div class="hm-metric-label">Суммарный охват</div>
            <div class="hm-metric-value">{views_fmt}</div>
          </div>
          <div class="hm-metric">
            <div class="hm-metric-label">Обновлено</div>
            <div class="hm-metric-value" style="font-size:1rem">{datetime.now().strftime('%H:%M')}</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="hm-section">Топ результатов</div>', unsafe_allow_html=True)

        if all_items:
            for i, item in enumerate(all_items[:8], 1):
                render_trend_card(item, i)
        else:
            empty_state("📡", "Нет данных. Проверьте API-ключи в Secrets.")

    elif not radar_query:
        empty_state("🔍", "Введите тему и нажмите «Сканировать»")


# ──────────────────────────────────────────────────────────
# TAB 2 — X-RAY
# ──────────────────────────────────────────────────────────
with tab2:
    st.markdown('<div class="hm-section">Вставьте текст или описание ролика</div>',
                unsafe_allow_html=True)

    xray_input = st.text_area("", height=160,
                               placeholder="Вставьте заголовок, описание видео, или краткое содержание ролика...",
                               label_visibility="collapsed", key="xray_in")
    xray_go = st.button("🔬 Разобрать структуру", key="xray_btn")

    if xray_go and xray_input:
        with st.spinner("Анализирую структуру..."):
            system = """Ты эксперт по вирусному видеоконтенту.
Проанализируй текст и раздели его на 3 части:
HOOK: что цепляет зрителя в первые 3 секунды
BODY: основная ценность/история/информация
CTA: призыв к действию или эмоциональный финал

Отвечай СТРОГО в формате JSON:
{"hook": "...", "body": "...", "cta": "..."}
Не добавляй ничего кроме JSON."""

            raw = claude_api(xray_input, system)
            try:
                # Clean up possible markdown fences
                clean = raw.strip().replace("```json", "").replace("```", "").strip()
                data = json.loads(clean)
                st.markdown('<div class="hm-section">Структура ролика</div>',
                            unsafe_allow_html=True)
                render_xray(data.get("hook", "—"),
                            data.get("body", "—"),
                            data.get("cta", "—"))
            except Exception:
                # Fallback — show raw
                st.markdown('<div class="hm-section">Анализ</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="hm-card"><div class="hm-card-title">{raw}</div></div>',
                            unsafe_allow_html=True)
    elif not xray_input:
        empty_state("🔬", "Вставьте текст и нажмите «Разобрать структуру»")


# ──────────────────────────────────────────────────────────
# TAB 3 — GENERATOR
# ──────────────────────────────────────────────────────────
with tab3:
    st.markdown('<div class="hm-section">Генератор виральных сценариев</div>',
                unsafe_allow_html=True)

    col_a, col_b = st.columns(2)
    with col_a:
        gen_niche = st.text_input("Ваша ниша", placeholder="AI, fitness, бизнес...",
                                  key="gen_niche")
    with col_b:
        gen_format = st.selectbox("Формат", ["Short (до 60 сек)", "Reels (15–30 сек)",
                                              "YouTube (5–10 мин)", "TikTok (1–3 мин)"],
                                  key="gen_fmt")

    gen_context = st.text_input("Дополнительный контекст (необязательно)",
                                placeholder="текущий тренд, ваша аудитория, стиль...",
                                key="gen_ctx")

    gen_go = st.button("✨ Создать 3 сценария", key="gen_btn")

    if gen_go:
        if not gen_niche:
            st.warning("Укажите вашу нишу")
        else:
            with st.spinner("Генерирую виральные идеи..."):
                system = """Ты топ-креатор и эксперт по вирусному контенту.
Создай 3 уникальных сценария для видео.
Отвечай СТРОГО в формате JSON (массив из 3 объектов):
[
  {"tag": "короткий тег", "title": "цепляющее название", "body": "2-3 предложения: хук + структура + почему это завируется"},
  {...},
  {...}
]
Без markdown, только чистый JSON."""

                prompt = (f"Ниша: {gen_niche}\n"
                          f"Формат: {gen_format}\n"
                          f"Контекст: {gen_context or 'нет'}\n\n"
                          f"Придумай 3 виральных сценария, учитывая актуальные тренды.")

                raw = claude_api(prompt, system)
                try:
                    clean = raw.strip().replace("```json", "").replace("```", "").strip()
                    ideas = json.loads(clean)
                    st.markdown('<div class="hm-section">Ваши 3 виральных сценария</div>',
                                unsafe_allow_html=True)
                    for i, idea in enumerate(ideas[:3], 1):
                        render_idea(i,
                                    idea.get("tag", gen_niche),
                                    idea.get("title", "—"),
                                    idea.get("body", "—"))
                except Exception:
                    st.markdown('<div class="hm-section">Результат</div>',
                                unsafe_allow_html=True)
                    st.markdown(f'<div class="hm-card"><div class="hm-card-title">{raw}</div></div>',
                                unsafe_allow_html=True)
    else:
        empty_state("✨", "Заполните поля и нажмите «Создать 3 сценария»")


# ── Footer ─────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; padding:2rem 0 0; color:#333; font-size:0.75rem;">
  HypeMind v1.0 · Powered by YouTube API · Reddit API · Claude AI
</div>
""", unsafe_allow_html=True)
