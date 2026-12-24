import json
import re
from datetime import datetime, timezone, timedelta

JST = timezone(timedelta(hours=9))
import streamlit as st
import streamlit.components.v1 as components

# ------------------------------------------------------------------------------
# 教員用設定：Google Classroom の起動URL
# ※ 特定のクラスや課題ページを直接開きたい場合は、下のURLを書き換えてください。
# ------------------------------------------------------------------------------
GOOGLE_CLASSROOM_URL = "https://classroom.google.com/"

# ------------------------------------------------------------------------------
# Page Config (Must be first Streamlit command)
# ------------------------------------------------------------------------------
st.set_page_config(
    page_title="生活支援技術｜社会関係とICFの「参加」",
    page_icon="🤝",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ------------------------------------------------------------------------------
# Forced Light Mode & High-Contrast Mobile CSS
# ------------------------------------------------------------------------------
st.markdown(
    """
<style>
:root {
    color-scheme: light !important;
}
html, body, [data-testid="stAppViewContainer"], [data-testid="stHeader"], .main, .block-container {
    background-color: #FFFFFF !important;
    color: #111111 !important;
}
p, span, div, label, li, h1, h2, h3, h4, h5, h6 {
    color: #111111 !important;
}
/* App Header (High Contrast White Text on Deep Teal) */
.app-header {
    background-color: #0F4C5C !important;
    color: #FFFFFF !important;
    padding: 18px 20px !important;
    border-radius: 12px !important;
    margin-bottom: 12px !important;
    border-bottom: 4px solid #E36414 !important;
}
.app-header, .app-header div, .app-header h2, .app-header span, .app-header ruby {
    color: #FFFFFF !important;
}
.app-header .app-header-sub {
    font-size: 0.92rem !important;
    color: #E0F2FE !important;
    margin-bottom: 6px !important;
}
.app-header .app-header-sub ruby {
    color: #E0F2FE !important;
}
.app-header rt {
    color: #E0F2FE !important;
    font-weight: 500 !important;
}

/* Ruby styling */
ruby {
    ruby-align: center;
}
rt {
    font-size: 0.62em !important;
    color: #334155 !important;
    font-weight: 500 !important;
}
/* Inputs & Textareas */
input, textarea, [data-baseweb="input"] input, [data-baseweb="textarea"] textarea {
    background-color: #FFFFFF !important;
    color: #111111 !important;
    -webkit-text-fill-color: #111111 !important;
    border: 1.5px solid #64748B !important;
    border-radius: 8px !important;
}
/* Selectbox & Radio high contrast */
[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #111111 !important;
    border: 1.5px solid #64748B !important;
}
[data-baseweb="popover"], [data-baseweb="menu"], ul[role="listbox"], ul[role="listbox"] li {
    background-color: #FFFFFF !important;
    color: #111111 !important;
}
div[role="radiogroup"] label {
    background-color: #F8FAFC !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 8px !important;
    padding: 8px 12px !important;
    margin-bottom: 6px !important;
    color: #111111 !important;
}
/* Standard Buttons */
.stButton > button, .stDownloadButton > button {
    background-color: #0F4C5C !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
    padding: 0.55rem 1.1rem !important;
}
.stButton > button p, .stDownloadButton > button p,
.stButton > button span, .stDownloadButton > button span {
    color: #FFFFFF !important;
}
.stButton > button:hover, .stDownloadButton > button:hover {
    background-color: #0B3A47 !important;
}
/* Google Classroom Launch Button (High Visibility Green) */
[data-testid="stLinkButton"] a, .gc-launch-btn {
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    width: 100% !important;
    background-color: #1E8E3E !important;
    color: #FFFFFF !important;
    border: 2px solid #137333 !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    font-size: 1.02rem !important;
    padding: 0.65rem 1.1rem !important;
    text-decoration: none !important;
    box-shadow: 0 2px 5px rgba(0, 0, 0, 0.14) !important;
    box-sizing: border-box !important;
}
[data-testid="stLinkButton"] a p, [data-testid="stLinkButton"] a span,
.gc-launch-btn span, .gc-launch-btn ruby, .gc-launch-btn rt {
    color: #FFFFFF !important;
}
.gc-launch-btn rt {
    color: #DCFCE7 !important;
}
[data-testid="stLinkButton"] a:hover, .gc-launch-btn:hover {
    background-color: #137333 !important;
    color: #FFFFFF !important;
}
/* Tabs */
button[data-baseweb="tab"] {
    background-color: #F1F5F9 !important;
    color: #1E293B !important;
    border-radius: 8px 8px 0 0 !important;
    padding: 8px 12px !important;
    font-weight: 700 !important;
}
button[data-baseweb="tab"][aria-selected="true"] {
    background-color: #0F4C5C !important;
    color: #FFFFFF !important;
}
button[data-baseweb="tab"][aria-selected="true"] p {
    color: #FFFFFF !important;
}
/* Cards */
.card-box {
    background-color: #F8FAFC;
    border: 1.5px solid #CBD5E1;
    border-left: 6px solid #0F4C5C;
    border-radius: 10px;
    padding: 14px 16px;
    margin-bottom: 14px;
    line-height: 1.9;
}
.card-orange {
    background-color: #FFF7ED;
    border: 1.5px solid #FDBA74;
    border-left: 6px solid #E36414;
    border-radius: 10px;
    padding: 14px 16px;
    margin-bottom: 14px;
    line-height: 1.9;
}
.term-card {
    background-color: #FFFFFF;
    border: 1.5px solid #CBD5E1;
    border-radius: 10px;
    padding: 14px 16px;
    margin-bottom: 12px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    line-height: 1.85;
}
.badge-cat {
    display: inline-block;
    background-color: #E0F2FE;
    color: #0F4C5C !important;
    font-size: 0.8rem;
    font-weight: 700;
    padding: 2px 8px;
    border-radius: 999px;
    margin-bottom: 6px;
}
.status-bar {
    background-color: #ECFDF5;
    border: 1px solid #6EE7B7;
    color: #065F46 !important;
    border-radius: 8px;
    padding: 8px 12px;
    font-size: 0.9rem;
    margin-bottom: 10px;
}
.status-bar span, .status-bar rt {
    color: #065F46 !important;
}
.gc-bar {
    background-color: #F0FDF4;
    border: 1.5px solid #86EFAC;
    border-radius: 10px;
    padding: 10px 12px;
    margin-bottom: 14px;
}
/* Alerts high contrast */
[data-testid="stAlert"] {
    background-color: #FEF3C7 !important;
    border: 1.5px solid #D97706 !important;
    color: #111111 !important;
}
[data-testid="stAlert"] p, [data-testid="stAlert"] div {
    color: #111111 !important;
}
</style>
""",
    unsafe_allow_html=True,
)

# ------------------------------------------------------------------------------
# Ruby Helper
# ------------------------------------------------------------------------------
RUBY_PATTERN = re.compile(r"\[([^|\]]+)\|([^\]]+)\]")

def r(text: str) -> str:
    """Convert [漢字|かな] into <ruby>漢字<rt>かな</rt></ruby>."""
    return RUBY_PATTERN.sub(r"<ruby>\1<rt>\2</rt></ruby>", text)

def r_md(text: str):
    st.markdown(r(text), unsafe_allow_html=True)

def render_classroom_button(label_markup: str, note_markup: str = ""):
    """画面内にルビ付きの Google Classroom 起動ボタンを表示する"""
    note_html = (
        f'<div style="font-size:0.82rem; color:#166534 !important; text-align:center; margin-top:6px; line-height:1.6;">{r(note_markup)}</div>'
        if note_markup
        else ""
    )
    st.markdown(
        f"""
        <div class="gc-bar">
            <a class="gc-launch-btn" href="{GOOGLE_CLASSROOM_URL}" target="_blank" rel="noopener noreferrer">
                🏫&nbsp;{r(label_markup)}
            </a>
            {note_html}
        </div>
        """,
        unsafe_allow_html=True,
    )

# ------------------------------------------------------------------------------
# LocalStorage Auto-Save Manager (Persists even after browser/tab is closed)
# ------------------------------------------------------------------------------
STORAGE_KEY = "icf_participation_app_draft_v1"

try:
    from streamlit_local_storage import LocalStorage
    localS = LocalStorage()
    HAS_LS = True
except Exception:
    localS = None
    HAS_LS = False

FIELD_DEFAULTS = {
    "student_class": "選択してください",
    "student_id": "",
    "student_name": "",
    "ws_strength": "",
    "ws_restriction": "",
    "ws_physical_env": "",
    "ws_human_env": "",
    "ws_system_env": "",
    "case_q1": None,
    "case_q2": None,
    "case_q3": None,
    "sum_q1": None,
    "sum_q2": None,
    "sum_q3": None,
    "sum_q4": None,
    "sum_q5": None,
    "ref_learned": "",
    "ref_practice": "",
    "ref_question": "",
}

# Initialize session_state keys once
for k, v in FIELD_DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

if "ls_restored" not in st.session_state:
    st.session_state["ls_restored"] = False
if "last_saved_at" not in st.session_state:
    st.session_state["last_saved_at"] = ""
if "user_edited" not in st.session_state:
    st.session_state["user_edited"] = False

# Restore saved draft from browser localStorage before rendering widgets
if HAS_LS and not st.session_state["ls_restored"] and not st.session_state["user_edited"]:
    try:
        saved_raw = localS.getItem(STORAGE_KEY)
        if saved_raw:
            saved_data = json.loads(saved_raw) if isinstance(saved_raw, str) else saved_raw
            if isinstance(saved_data, dict):
                for k in FIELD_DEFAULTS.keys():
                    if k in saved_data:
                        st.session_state[k] = saved_data[k]
                st.session_state["last_saved_at"] = saved_data.get("_saved_at", "復元済み")
                st.session_state["ls_restored"] = True
                st.rerun()
    except Exception:
        pass

def save_draft():
    """Automatically save all fields to browser localStorage."""
    st.session_state["user_edited"] = True
    now_str = datetime.now(JST).strftime("%H:%M:%S")
    st.session_state["last_saved_at"] = now_str
    payload = {k: st.session_state.get(k, FIELD_DEFAULTS[k]) for k in FIELD_DEFAULTS.keys()}
    payload["_saved_at"] = now_str
    if HAS_LS:
        try:
            localS.setItem(STORAGE_KEY, json.dumps(payload, ensure_ascii=False))
        except Exception:
            pass

def clear_all_drafts():
    for k, v in FIELD_DEFAULTS.items():
        st.session_state[k] = v
    st.session_state["last_saved_at"] = ""
    st.session_state["ls_restored"] = True
    st.session_state["user_edited"] = True
    if HAS_LS:
        try:
            localS.deleteItem(STORAGE_KEY)
        except Exception:
            pass

# ------------------------------------------------------------------------------
# App Header
# ------------------------------------------------------------------------------
st.markdown(
    f"""
    <div class="app-header">
        <div class="app-header-sub">
            {r("[生活支援技術|せいかつしえんぎじゅつ]（90[分|ふん][座学|ざがく]）")}
        </div>
        <h2 style="margin:0; font-size:1.45rem; line-height:1.6;">
            {r("[社会関係|しゃかいかんけい]とICFの「[参加|さんか]」[学習|がくしゅう]アプリ")}
        </h2>
    </div>
    """,
    unsafe_allow_html=True,
)

# Auto-save status indicator
if st.session_state["last_saved_at"]:
    status_txt = f"[自動保存|じどうほぞん]ON（[最終保存|さいしゅうほぞん]：{st.session_state['last_saved_at']}）— [画面|がめん]を[閉|と]じても[入力内容|にゅうりょくないよう]は[残|のこ]ります。"
else:
    status_txt = "[自動保存|じどうほぞん]ON — [入力|にゅうりょく]するとブラウザに[自動|じどう]で[保存|ほぞん]されます（[画面|がめん]を[閉|と]じても[復元|ふくげん][可能|かのう]）。"

st.markdown(f'<div class="status-bar">💾 {r(status_txt)}</div>', unsafe_allow_html=True)

# Always-accessible Google Classroom Launch Button (Top of App)
render_classroom_button(
    "Google Classroom を[起動|きどう]する",
    "[資料確認|しりょうかくにん]や[課題提出|かだいていしゅつ]のとき、ここからいつでもGoogle Classroomを[開|ひら]けます（[入力内容|にゅうりょくないよう]は[自動保存|じどうほぞん]されます）。",
)

# Common Student Info
with st.expander("👤 学生情報（がくせいじょうほう）を入力する", expanded=True):
    col1, col2, col3 = st.columns([1, 1.2, 1.3])
    with col1:
        st.selectbox(
            "クラス",
            ["選択してください", "26A", "26B", "27A", "27B"],
            key="student_class",
            on_change=save_draft,
        )
    with col2:
        st.text_input(
            "学籍番号（がくせきばんごう）",
            placeholder="例：926xxxx",
            key="student_id",
            on_change=save_draft,
        )
    with col3:
        st.text_input(
            "氏名・ニックネーム（しめい）",
            placeholder="例：タロウ",
            key="student_name",
            on_change=save_draft,
        )

# ------------------------------------------------------------------------------
# Main Tabs (5 Features)
# ------------------------------------------------------------------------------
tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "📝 事例ワーク",
        "🔍 事例小テスト",
        "✅ まとめテスト",
        "💬 振り返り・提出",
        "📖 専門用語単語帳",
    ]
)

# ==============================================================================
# TAB 1: Case Study Worksheet
# ==============================================================================
with tab1:
    r_md("### 1. [事例検討|じれいけんとう]ワークシート")
    st.markdown(
        f"""
        <div class="card-orange">
            <strong>{r("【[事例|じれい]：Aさん（78[歳|さい]・[男性|だんせい]）】")}</strong><br>
            {r("・[妻|つま]（75[歳|さい]）と2[人|にん][暮|く]らし。[半年|はんとし][前|まえ]に[脳梗塞|のうこうそく]を[発症|はっしょう]し、[左片麻痺|ひだりかたまひ]がある。")}<br>
            {r("・[会話|かいわ]や[認知機能|にんちきのう]は[良好|りょうこう]。[杖|つえ]で[屋内|おくない]は[歩|ある]けるが、[屋外|おくがい]の[長距離|ちょうきょり]は[不安|ふあん]。[玄関|げんかん]に30cmの[段差|だんさ]がある。")}<br>
            {r("・[元|もと][町内会長|ちょうないかいちょう]で[世話好|せわず]き。[毎週水曜日|まいしゅうすいようび]の[公民館|こうみんかん]の[囲碁|いご]クラブが[生|い]きがいだった。")}<br>
            {r("・[退院後|たいいんご]は「[迷惑|めいわく]をかけたくない」と[外出|がいしゅつ]を[遠慮|えんりょ]し、[家|いえ]でテレビばかり[見|み]て[笑顔|えがお]が[減|へ]った。")}<br>
            {r("・[妻|つま]は「[外|そと]に[出|で]てほしいが、[転倒|てんとう]が[心配|しんぱい]」と[話|はな]している。")}
        </div>
        """,
        unsafe_allow_html=True,
    )

    r_md("**Q1. Aさんの「[強|つよ]み（できること・[好|す]きなこと・[人間関係|にんげんかんけい]）」を[書|か]こう**")
    st.text_area(
        "Q1入力欄",
        label_visibility="collapsed",
        height=90,
        placeholder="例：会話や認知機能が良好、屋内は杖で歩ける、囲碁が好き、地域に仲間がいる…",
        key="ws_strength",
        on_change=save_draft,
    )

    r_md("**Q2. Aさんの「[参加|さんか]の[制約|せいやく]（[困|こま]っていること・[減|へ]ったつながり）」を[書|か]こう**")
    st.text_area(
        "Q2入力欄",
        label_visibility="collapsed",
        height=90,
        placeholder="例：囲碁クラブに行けなくなった、外出を遠慮して閉じこもりがちになっている…",
        key="ws_restriction",
        on_change=save_draft,
    )

    r_md("#### Aさんの「[参加|さんか]」を[広|ひろ]げる[支援案|しえんあん]（3つの[環境因子|かんきょういんし]）")

    r_md("**Q3. 【[物的環境|ぶってきかんきょう]】（[福祉用具|ふくしようぐ]・[住宅改修|じゅうたくかいしゅう]など）**")
    st.text_area(
        "Q3入力欄",
        label_visibility="collapsed",
        height=85,
        placeholder="例：玄関に手すりや踏み台を設置する、屋外用の杖や車いすを検討する…",
        key="ws_physical_env",
        on_change=save_draft,
    )

    r_md("**Q4. 【[人的環境|じんてきかんきょう]】（[家族|かぞく]・[仲間|なかま]・[介護職|かいごしょく]の[関|かか]わり）**")
    st.text_area(
        "Q4入力欄",
        label_visibility="collapsed",
        height=85,
        placeholder="例：囲碁仲間に送迎や自宅対局を相談する、妻の不安を聞いて一緒に安全対策を考える…",
        key="ws_human_env",
        on_change=save_draft,
    )

    r_md("**Q5. 【[制度的環境|せいどてきかんきょう]】（[介護保険|かいごほけん]・[地域|ちいき]サービスなど）**")
    st.text_area(
        "Q5入力欄",
        label_visibility="collapsed",
        height=85,
        placeholder="例：囲碁ができる通所介護（デイサービス）を利用する、移動支援サービスを調べる…",
        key="ws_system_env",
        on_change=save_draft,
    )

# ==============================================================================
# TAB 2: Case Study Mini-Quiz (3 Questions)
# ==============================================================================
CASE_QUIZ = [
    {
        "key": "case_q1",
        "q": "【[問|とい]1】Aさんの[事例|じれい]の[中|なか]で、ICFの「[参加|さんか]」にあたるものはどれですか？",
        "options": [
            "1. 左片麻痺（ひだりかたまひ）がある",
            "2. 杖（つえ）を使って屋内（おくない）を歩（ある）く",
            "3. 毎週水曜日（まいしゅうすいようび）に公民館（こうみんかん）の囲碁（いご）クラブで仲間（なかま）と楽（たの）しむ",
            "4. 玄関（げんかん）に30cmの段差（だんさ）がある",
        ],
        "ans": 2,
        "exp": "[正解|せいかい]は3です。1は「[心身機能|しんしんきのう]」、2は「[活動|かつどう]」、4は「[環境因子|かんきょういんし]」です。[仲間|なかま]と[囲碁|いご]を[楽|たの]しむという[社会|しゃかい]とのつながりが「[参加|さんか]」です。",
    },
    {
        "key": "case_q2",
        "q": "【[問|とい]2】Aさんが「[迷惑|めいわく]をかけたくない」と[外出|がいしゅつ]を[遠慮|えんりょ]している[状況|じょうきょう]への[介護福祉士|かいごふくしし]の[対応|たいおう]として、[最|もっと]も[適切|てきせつ]なものはどれですか？",
        "options": [
            "1. 転倒（てんとう）すると危（あぶ）ないので、家（いえ）でテレビを見（み）るよう勧（すす）める",
            "2. Aさんの「迷惑（めいわく）をかけたくない」気持（きも）ちを受（う）け止（と）め、安全（あんぜん）に囲碁（いご）を続（つづ）ける方法（ほうほう）を一緒（いっしょ）に考（かんが）える",
            "3. 妻（つま）に毎日（まいにち）公民館（こうみんかん）まで送迎（そうげい）するよう頼（たの）む",
            "4. 囲碁（いご）はあきらめて、新（あたら）しい屋内（おくない）の趣味（しゅみ）を強制（きょうせい）する",
        ],
        "ans": 1,
        "exp": "[正解|せいかい]は2です。[利用者|りようしゃ]の[気持|きも]ちに[寄|よ]り[添|そ]い、[自己決定|じこけってい]を[尊重|そんちょう]しながら、[環境|かんきょう]を[工夫|くふう]して[社会参加|しゃかいさんか]を[支|ささ]えるのが[介護福祉士|かいごふくしし]の[役割|やくわり]です。",
    },
    {
        "key": "case_q3",
        "q": "【[問|とい]3】Aさんの[玄関|げんかん]に[手|て]すりや[踏|ふ]み[台|だい]を[設置|せっち]することは、ICFのどの[要素|ようそ]へのアプローチですか？",
        "options": [
            "1. 健康状態（けんこうじょうたい）",
            "2. 個人因子（こじんいんし）",
            "3. 環境因子（かんきょういんし）・物的環境（ぶってきかんきょう）",
            "4. 心身機能（しんしんきのう）",
        ],
        "ans": 2,
        "exp": "[正解|せいかい]は3です。[手|て]すりや[踏|ふ]み[台|だい]などの[住宅改修|じゅうたくかいしゅう]や[福祉用具|ふくしようぐ]は「[環境因子|かんきょういんし]（[物的環境|ぶってきかんきょう]）」にあたります。",
    },
]

with tab2:
    r_md("### 2. [事例検討|じれいけんとう]・[確認|かくにん][小|しょう]テスト（全3[問|もん]）")
    case_score = 0
    case_answered = 0
    for item in CASE_QUIZ:
        st.markdown(f'<div class="card-box">{r(item["q"])}</div>', unsafe_allow_html=True)
        idx = item["options"].index(st.session_state[item["key"]]) if st.session_state[item["key"]] in item["options"] else None
        choice = st.radio(
            f"選択_{item['key']}",
            item["options"],
            index=idx,
            key=item["key"],
            on_change=save_draft,
            label_visibility="collapsed",
        )
        if choice is not None:
            case_answered += 1
            if item["options"].index(choice) == item["ans"]:
                case_score += 1
                st.success("⭕ 正解（せいかい）！")
            else:
                st.error("❌ もう一度確認（もういちどかくにん）しよう")
            st.markdown(f'<div style="background:#F8FAFC; padding:10px 12px; border-radius:8px; margin-bottom:14px; line-height:1.8;">💡 {r(item["exp"])}</div>', unsafe_allow_html=True)

    if case_answered == len(CASE_QUIZ):
        st.info(f"事例小テスト結果（けっか）： {case_score} / {len(CASE_QUIZ)} 問正解（もんせいかい）")

# ==============================================================================
# TAB 3: Lesson Summary Quiz (5 Questions)
# ==============================================================================
SUMMARY_QUIZ = [
    {
        "key": "sum_q1",
        "q": "【[問|とい]1】ICF（[国際生活機能分類|こくさいせいかつきのうぶんるい]）の[特徴|とくちょう]として、[正|ただ]しいものはどれですか？",
        "options": [
            "1. 病気（びょうき）や障害（しょうがい）のマイナス面（めん）だけに注目（ちゅうもく）する",
            "2. 障害（しょうがい）のある人（ひと）だけを対象（たいしょう）にしている",
            "3. 「できること（プラス面（めん））」にも着目（ちゃくもく）し、6つの要素（ようそ）が相互（そうご）に影響（えいきょう）し合（あ）うと考（かんが）える",
            "4. 環境（かんきょう）は生活機能（せいかつきのう）に影響（えいきょう）しないと考（かんが）える",
        ],
        "ans": 2,
        "exp": "[正解|せいかい]は3です。ICFはすべての[人|ひと]を[対象|たいしょう]とし、プラス[面|めん]（[生活機能|せいかつきのう]）と6つの[要素|ようそ]の[相互作用|そうごさよう]を[重視|じゅうし]します。",
    },
    {
        "key": "sum_q2",
        "q": "【[問|とい]2】ICFの「[参加|さんか]」の[説明|せつめい]として、[最|もっと]も[適切|てきせつ]なものはどれですか？",
        "options": [
            "1. 腕（うで）や足（あし）の筋力（きんりょく）のこと",
            "2. 食事（しょくじ）や着替（きが）えなどの個人（こじん）の動作（どうさ）のこと",
            "3. 仕事（しごと）・趣味（しゅみ）・地域活動（ちいきかつどう）・家族（かぞく）の役割（やくわり）など、社会（しゃかい）や人（ひと）との関（かか）わりのこと",
            "4. 本人（ほんにん）の年齢（ねんれい）や性格（せいかく）のこと",
        ],
        "ans": 2,
        "exp": "[正解|せいかい]は3です。1は[心身機能|しんしんきのう]、2は[活動|かつどう]、4は[個人因子|こじんいんし]です。",
    },
    {
        "key": "sum_q3",
        "q": "【[問|とい]3】[人|ひと]とのつながりが[減|へ]り、[閉|と]じこもりや[孤立|こりつ]が[進|すす]む[状態|じょうたい]を[何|なん]と[言|い]いますか？",
        "options": [
            "1. 社会的（しゃかいてき）フレイル",
            "2. 自己決定（じこけってい）",
            "3. ノーマライゼーション",
            "4. リハビリテーション",
        ],
        "ans": 0,
        "exp": "[正解|せいかい]は1です。[社会|しゃかい]とのつながりが[弱|よわ]くなる「[社会的|しゃかいてき]フレイル」は、[身体|しんたい]や[認知機能|にんちきのう]の[低下|ていか]の[入口|いりぐち]になります。",
    },
    {
        "key": "sum_q4",
        "q": "【[問|とい]4】[次|つぎ]のうち、ICFの「[人的環境|じんてきかんきょう]」にあたるものはどれですか？",
        "options": [
            "1. 車（くるま）いすや手（て）すり",
            "2. 介護保険制度（かいごほけんせいど）",
            "3. 家族（かぞく）・友人（ゆうじん）・介護福祉士（かいごふくしし）・地域（ちいき）のボランティア",
            "4. 本人（ほんにん）の生活歴（せいかつれき）",
        ],
        "ans": 2,
        "exp": "[正解|せいかい]は3です。1は[物的環境|ぶってきかんきょう]、2は[制度的環境|せいどてきかんきょう]、4は[個人因子|こじんいんし]です。",
    },
    {
        "key": "sum_q5",
        "q": "【[問|とい]5】ICFの[相互作用|そうごさよう]モデルから[見|み]た、「[参加|さんか]」を[支援|しえん]する[効果|こうか]として[正|ただ]しいものはどれですか？",
        "options": [
            "1. 「参加（さんか）」が増えても、「心身機能（しんしんきのう）」や「活動（かつどう）」は変（か）わらない",
            "2. 「友人（ゆうじん）に会（あ）いたい」という参加（さんか）の目標（もくひょう）ができると、歩行訓練（ほこうくんれん）などの意欲（いよく）が高（たか）まり、活動（かつどう）や心身機能（しんしんきのう）にもよい影響（えいきょう）がある",
            "3. まず心身機能（しんしんきのう）が完全（かんぜん）に治（なお）ってからでないと、参加（さんか）の支援（しえん）はできない",
            "4. 参加（さんか）の支援（しえん）は、家族（かぞく）だけが行（おこな）うべきである",
        ],
        "ans": 1,
        "exp": "[正解|せいかい]は2です。[心身機能|しんしんきのう]に[障害|しょうがい]が[残|のこ]っていても、[参加|さんか]の[目標|もくひょう]を[持|も]つことで[活動|かつどう]や[意欲|いよく]が[高|たか]まるのがICFの[相互作用|そうごさよう]の[大切|たいせつ]なポイントです。",
    },
]

with tab3:
    r_md("### 3. [授業|じゅぎょう]のまとめ[小|しょう]テスト（全5[問|もん]）")
    sum_score = 0
    sum_answered = 0
    for item in SUMMARY_QUIZ:
        st.markdown(f'<div class="card-box">{r(item["q"])}</div>', unsafe_allow_html=True)
        idx = item["options"].index(st.session_state[item["key"]]) if st.session_state[item["key"]] in item["options"] else None
        choice = st.radio(
            f"選択_{item['key']}",
            item["options"],
            index=idx,
            key=item["key"],
            on_change=save_draft,
            label_visibility="collapsed",
        )
        if choice is not None:
            sum_answered += 1
            if item["options"].index(choice) == item["ans"]:
                sum_score += 1
                st.success("⭕ 正解（せいかい）！")
            else:
                st.error("❌ もう一度確認（もういちどかくにん）しよう")
            st.markdown(f'<div style="background:#F8FAFC; padding:10px 12px; border-radius:8px; margin-bottom:14px; line-height:1.8;">💡 {r(item["exp"])}</div>', unsafe_allow_html=True)

    if sum_answered == len(SUMMARY_QUIZ):
        st.success(f"🎉 まとめ小テスト結果（けっか）： {sum_score} / {len(SUMMARY_QUIZ)} 問正解（もんせいかい）！")

# ==============================================================================
# TAB 4: Reflection Sheet & Submission
# ==============================================================================
with tab4:
    r_md("### 4. [振|ふ]り[返|かえ]りシート ＆ [提出|ていしゅつ]")

    r_md("**① [今日|きょう]の[授業|じゅぎょう]で[一番|いちばん][印象|いんしょう]に[残|のこ]ったこと・[学|まな]んだこと**")
    st.text_area(
        "振り返り1",
        label_visibility="collapsed",
        height=95,
        placeholder="例：「活動」と「参加」の違いがわかった。介助だけでなく社会とのつながりを支えることが大切だと感じた。",
        key="ref_learned",
        on_change=save_draft,
    )

    r_md("**② [介護実習|かいごじっしゅう]や[現場|げんば]で[活|い]かしたい[視点|してん]・[声|こえ]かけ**")
    st.text_area(
        "振り返り2",
        label_visibility="collapsed",
        height=95,
        placeholder="例：利用者さんの昔の趣味や役割を聞いて、できることを参加につなげる声かけをしたい。",
        key="ref_practice",
        on_change=save_draft,
    )

    r_md("**③ [難|むずか]しかったこと・[質問|しつもん]（なければ「特になし」）**")
    st.text_area(
        "振り返り3",
        label_visibility="collapsed",
        height=80,
        placeholder="例：制度的環境の具体的なサービスをもっと知りたい。",
        key="ref_question",
        on_change=save_draft,
    )

    st.divider()
    r_md("#### 📤 [提出|ていしゅつ]ステップ（①コピー → ②Google Classroomを[起動|きどう]）")

    # Validation check
    missing = []
    if st.session_state["student_class"] == "選択してください":
        missing.append("クラス")
    if not st.session_state["student_id"].strip():
        missing.append("学籍番号")
    if not st.session_state["student_name"].strip():
        missing.append("氏名・ニックネーム")

    if missing:
        st.warning(f"未入力（みにゅうりょく）の項目（こうもく）があります： {', '.join(missing)}")

    # Build submission text
    submission_text = f"""【生活支援技術｜社会関係とICFの「参加」 提出課題】
クラス：{st.session_state['student_class']}
学籍番号：{st.session_state['student_id']}
氏名：{st.session_state['student_name']}
提出日時：{datetime.now(JST).strftime('%Y-%m-%d %H:%M')}

■ 1. 事例検討ワークシート（Aさん）
[Q1 強み]
{st.session_state['ws_strength'] or '（未入力）'}

[Q2 参加の制約]
{st.session_state['ws_restriction'] or '（未入力）'}

[Q3 物的環境]
{st.session_state['ws_physical_env'] or '（未入力）'}

[Q4 人的環境]
{st.session_state['ws_human_env'] or '（未入力）'}

[Q5 制度的環境]
{st.session_state['ws_system_env'] or '（未入力）'}

■ 2. 小テスト結果
事例小テスト：{case_score} / {len(CASE_QUIZ)} 点
まとめ小テスト：{sum_score} / {len(SUMMARY_QUIZ)} 点

■ 3. 振り返りシート
[① 学んだこと]
{st.session_state['ref_learned'] or '（未入力）'}

[② 現場で活かしたいこと]
{st.session_state['ref_practice'] or '（未入力）'}

[③ 難しかったこと・質問]
{st.session_state['ref_question'] or '（未入力）'}
"""

    st.text_area("提出用プレビュー（確認用）", value=submission_text, height=220, disabled=True)

    # Step 1: Prominent Japanese Copy Button (JS Clipboard API)
    escaped_text = json.dumps(submission_text)
    components.html(
        f"""
        <div style="font-family: sans-serif;">
            <button id="copyBtn" onclick="copyText()" style="
                width: 100%;
                background-color: #E36414;
                color: #FFFFFF;
                border: none;
                border-radius: 10px;
                padding: 14px 18px;
                font-size: 17px;
                font-weight: 700;
                cursor: pointer;
                box-shadow: 0 2px 5px rgba(0,0,0,0.15);
            ">
                📋 ① 提出用テキストをコピーする（貼付け提出用）
            </button>
            <div id="copyMsg" style="margin-top:8px; font-size:14px; font-weight:700; color:#065F46; text-align:center;"></div>
        </div>
        <script>
            function copyText() {{
                const text = {escaped_text};
                navigator.clipboard.writeText(text).then(function() {{
                    document.getElementById("copyMsg").innerText = "✅ コピーしました！下の緑色のボタンから Google Classroom を起動して貼り付けてください。";
                }}).catch(function() {{
                    const ta = document.createElement("textarea");
                    ta.value = text;
                    document.body.appendChild(ta);
                    ta.select();
                    document.execCommand("copy");
                    document.body.removeChild(ta);
                    document.getElementById("copyMsg").innerText = "✅ コピーしました！";
                }});
            }}
        </script>
        """,
        height=95,
    )

    # Step 2: Prominent Google Classroom Launch Button right below copy button
    render_classroom_button(
        "② Google Classroom を[起動|きどう]して[提出|ていしゅつ]する",
        "コピーした[文章|ぶんしょう]を[課題|かだい]に[貼|は]り[付|つ]けて[提出|ていしゅつ]してください。",
    )

    # Backup TXT download button
    fname = f"ICF参加_{st.session_state['student_class']}_{st.session_state['student_id'] or 'id'}.txt"
    st.download_button(
        "📄 TXTファイルで保存（ほぞん）する（バックアップ用）",
        data=submission_text.encode("utf-8"),
        file_name=fname,
        mime="text/plain",
        use_container_width=True,
    )

    st.divider()
    with st.expander("⚠️ 入力をすべてリセットする（やり直すとき）"):
        r_md("[保存|ほぞん]された[内容|ないよう]をすべて[消去|しょうきょ]します。")
        if st.button("入力をリセットする", type="secondary"):
            clear_all_drafts()
            st.rerun()

# ==============================================================================
# TAB 5: Glossary / Vocabulary Book with Accurate On/Kun Ruby
# ==============================================================================
VOCAB_LIST = [
    {
        "cat": "ICFの基本",
        "term": "[国際生活機能分類|こくさいせいかつきのうぶんるい]（ICF）",
        "reading": "こくさいせいかつきのうぶんるい",
        "yomi_note": "音読み：国際・生活・機能・分類",
        "meaning": "WHOが[作|つく]った、[人|ひと]の「[生|い]きることの[全体像|ぜんたいぞう]」を[表|あらわ]す[考|かんが]え[方|かた]。できること（プラス[面|めん]）にも[着目|ちゃくもく]する。",
        "example": "ICFの[視点|してん]で、[利用者|りようしゃ]のできることを[探|さが]す。",
    },
    {
        "cat": "ICFの基本",
        "term": "[参加|さんか]",
        "reading": "さんか",
        "yomi_note": "音読み：参加",
        "meaning": "[仕事|しごと]・[趣味|しゅみ]・[地域活動|ちいきかつどう]・[家族|かぞく]の[役割|やくわり]など、[社会|しゃかい]や[人|ひと]と[関|かか]わること。",
        "example": "[囲碁|いご]クラブに[通|かよ]うことは[大切|たいせつ]な「[参加|さんか]」である。",
    },
    {
        "cat": "ICFの基本",
        "term": "[活動|かつどう]",
        "reading": "かつどう",
        "yomi_note": "音読み：活動",
        "meaning": "[歩|ある]く・[食|た]べる・[着替|きが]えるなど、[個人|こじん]が[行|おこな]う[生活行為|せいかつこうい]。",
        "example": "[杖|つえ]を[使|つか]って[歩|ある]くことは「[活動|かつどう]」にあたる。",
    },
    {
        "cat": "ICFの基本",
        "term": "[心身機能|しんしんきのう]・[身体構造|しんたいこうぞう]",
        "reading": "しんしんきのう・しんたいこうぞう",
        "yomi_note": "音読み：心身・機能・身体・構造",
        "meaning": "[手足|てあし]の[動|うご]き・[視力|しりょく]・[記憶|きおく]などの[体|からだ]や[心|こころ]の[働|はたら]き（[機能|きのう]）と、[器官|きかん]や[部位|ぶい]（[構造|こうぞう]）。",
        "example": "[左片麻痺|ひだりかたまひ]は[心身機能|しんしんきのう]の[障害|しょうがい]にあたる。",
    },
    {
        "cat": "ICFの基本",
        "term": "[環境因子|かんきょういんし]",
        "reading": "かんきょういんし",
        "yomi_note": "音読み：環境・因子",
        "meaning": "[人|ひと]の[生活|せいかつ]に[影響|えいきょう]する[物的|ぶってき]・[人的|じんてき]・[制度的|せいどてき]な[周囲|しゅうい]の[条件|じょうけん]。",
        "example": "[手|て]すりの[設置|せっち]や[家族|かぞく]の[協力|きょうりょく]は[環境因子|かんきょういんし]である。",
    },
    {
        "cat": "ICFの基本",
        "term": "[個人因子|こじんいんし]",
        "reading": "こじんいんし",
        "yomi_note": "音読み：個人・因子",
        "meaning": "[年齢|ねんれい]・[性別|せいべつ]・[性格|せいかく]・[価値観|かちかん]・[生活歴|せいかつれき]など、その[人|ひと][固有|こゆう]の[特徴|とくちょう]。",
        "example": "「[世話好|せわず]きで[人|ひと]と[話|はな]すのが[好|す]き」は[個人因子|こじんいんし]である。",
    },
    {
        "cat": "ICFの基本",
        "term": "[相互作用|そうごさよう]",
        "reading": "そうごさよう",
        "yomi_note": "音読み：相互・作用",
        "meaning": "ICFの6つの[要素|ようそ]が、お[互|たが]いに[影響|えいきょう]し[合|あ]うこと。",
        "example": "[参加|さんか]が[増|ふ]えると、[相互作用|そうごさよう]で[心身機能|しんしんきのう]も[良|よ]くなる。",
    },
    {
        "cat": "社会関係",
        "term": "[社会関係|しゃかいかんけい]",
        "reading": "しゃかいかんけい",
        "yomi_note": "音読み：社会・関係",
        "meaning": "[家族|かぞく]・[友人|ゆうじん]・[地域|ちいき]の[人|ひと]など、[人|ひと]と[人|ひと]とのつながりや[関|かか]わり[合|あ]い。",
        "example": "[社会関係|しゃかいかんけい]を[保|たも]つことで[生|い]きがいが[生|う]まれる。",
    },
    {
        "cat": "社会関係",
        "term": "[役割|やくわり]",
        "reading": "やくわり",
        "yomi_note": "重箱読み：役（音：やく）＋割（訓：わり）",
        "meaning": "[家族|かぞく]や[地域|ちいき]の[中|なか]で、その[人|ひと]が[果|は]たす[仕事|しごと]や[立場|たちば]。",
        "example": "[施設|しせつ]で[洗濯物|せんたくもの]をたたむ[役割|やくわり]を[持|も]つ。",
    },
    {
        "cat": "社会関係",
        "term": "[生|い]きがい",
        "reading": "いきがい",
        "yomi_note": "訓読み：生（い）きる",
        "meaning": "[生|い]きている[喜|よろこ]びや、[毎日|まいにち]の[楽|たの]しみ・[張|は]り[合|あ]い。",
        "example": "[孫|まご]と[電話|でんわ]することが[生|い]きがいになっている。",
    },
    {
        "cat": "社会関係",
        "term": "[社会的|しゃかいてき]フレイル",
        "reading": "しゃかいてきふれいる",
        "yomi_note": "音読み：社会的",
        "meaning": "[外出|がいしゅつ]や[人|ひと]との[交流|こうりゅう]が[減|へ]り、[社会|しゃかい]とのつながりが[弱|よわ]くなる[状態|じょうたい]。",
        "example": "[社会的|しゃかいてき]フレイルを[防|ふせ]ぐために[地域|ちいき]サロンに[参加|さんか]する。",
    },
    {
        "cat": "社会関係",
        "term": "[閉|と]じこもり",
        "reading": "とじこもり",
        "yomi_note": "訓読み：閉（と）じる",
        "meaning": "[家|いえ]の[中|なか]でばかり[過|す]ごし、ほとんど[外出|がいしゅつ]しない[状態|じょうたい]。",
        "example": "[閉|と]じこもりが[続|つづ]くと[筋力|きんりょく]や[認知機能|にんちきのう]が[低下|ていか]しやすい。",
    },
    {
        "cat": "社会関係",
        "term": "[孤立|こりつ]・[孤独感|こどくかん]",
        "reading": "こりつ・こどくかん",
        "yomi_note": "音読み：孤立・孤独感",
        "meaning": "[周囲|しゅうい]とのつながりがない[状態|じょうたい]（[孤立|こりつ]）と、[一人|ひとり]ぼっちだと[感|かん]じる[寂|さび]しさ（[孤独感|こどくかん]）。",
        "example": "[地域|ちいき]の[見守|みまも]りで[高齢者|こうれいしゃ]の[孤立|こりつ]を[防|ふせ]ぐ。",
    },
    {
        "cat": "支援と環境",
        "term": "[物的環境|ぶってきかんきょう]",
        "reading": "ぶってきかんきょう",
        "yomi_note": "音読み：物的・環境",
        "meaning": "[福祉用具|ふくしようぐ]・[手|て]すり・[段差|だんさ]・[交通機関|こうつうきかん]など、[形|かたち]のある[道具|どうぐ]や[設備|せつび]。",
        "example": "[玄関|げんかん]に[手|て]すりをつけて[物的環境|ぶってきかんきょう]を[整|ととの]える。",
    },
    {
        "cat": "支援と環境",
        "term": "[人的環境|じんてきかんきょう]",
        "reading": "じんてきかんきょう",
        "yomi_note": "音読み：人的・環境",
        "meaning": "[家族|かぞく]・[友人|ゆうじん]・[介護福祉士|かいごふくしし]・ボランティアなど、[周囲|しゅうい]の[人|ひと]の[存在|そんざい]や[態度|たいど]。",
        "example": "[優|やさ]しい[声|こえ]かけをする[介護職|かいごしょく]はよい[人的環境|じんてきかんきょう]である。",
    },
    {
        "cat": "支援と環境",
        "term": "[制度的環境|せいどてきかんきょう]",
        "reading": "せいどてきかんきょう",
        "yomi_note": "音読み：制度的・環境",
        "meaning": "[介護保険|かいごほけん]や[自治体|じちたい]の[福祉|ふくし]サービスなどの[法律|ほうりつ]や[仕組|しく]み。",
        "example": "[通所介護|つうしょかいご]は[介護保険|かいごほけん]の[制度的環境|せいどてきかんきょう]のひとつ。",
    },
    {
        "cat": "支援と環境",
        "term": "[参加制約|さんかせいやく]",
        "reading": "さんかせいやく",
        "yomi_note": "音読み：参加・制約",
        "meaning": "[病気|びょうき]や[環境|かんきょう]の[壁|かべ]によって、[社会参加|しゃかいさんか]が[難|むずか]しくなっている[状態|じょうたい]。",
        "example": "[段差|だんさ]のせいで[外出|がいしゅつ]できないのは[参加制約|さんかせいやく]につながっている。",
    },
    {
        "cat": "事例の用語",
        "term": "[左片麻痺|ひだりかたまひ]",
        "reading": "ひだりかたまひ",
        "yomi_note": "混種読み：左・片（訓：ひだり・かた）＋麻痺（音：まひ）",
        "meaning": "[脳梗塞|のうこうそく]などの[後遺症|こういしょう]で、[体|からだ]の[左半分|ひだりはんぶん]が[動|うご]きにくくなる[状態|じょうたい]。",
        "example": "[左片麻痺|ひだりかたまひ]があるため、[右手|みぎて]で[杖|つえ]を[持|も]って[歩|ある]く。",
    },
    {
        "cat": "事例の用語",
        "term": "[通所介護|つうしょかいご]（デイサービス）",
        "reading": "つうしょかいご",
        "yomi_note": "音読み：通所・介護",
        "meaning": "[自宅|じたく]から[施設|しせつ]に[通|かよ]い、[食事|しょくじ]・[入浴|にゅうよく]・レクリエーション・[交流|こうりゅう]を[行|おこな]うサービス。",
        "example": "[通所介護|つうしょかいご]で[囲碁|いご]の[相手|あいて]を[見|み]つける。",
    },
    {
        "cat": "介護の理念",
        "term": "[自己決定|じこけってい]",
        "reading": "じこけってい",
        "yomi_note": "音読み：自己・決定",
        "meaning": "[利用者|りようしゃ][本人|ほんにん]が[自分|じぶん]の[生活|せいかつ]や[行動|こうどう]を[自分|じぶん]で[選|えら]んで[決|き]めること。",
        "example": "[介護職|かいごしょく]は[利用者|りようしゃ]の[自己決定|じこけってい]を[尊重|そんちょう]する。",
    },
]

with tab5:
    r_md("### 5. [専門用語|せんもんようご]・ルビ[付|つ]き[単語帳|たんごちょう]（20[語|ご]）")
    c_f1, c_f2 = st.columns([1.2, 1.8])
    with c_f1:
        cat_sel = st.selectbox(
            "カテゴリで絞り込む（しぼりこむ）",
            ["すべて", "ICFの基本", "社会関係", "支援と環境", "事例の用語", "介護の理念"],
        )
    with c_f2:
        kw = st.text_input("キーワード検索（けんさく）", placeholder="例：参加、環境、まひ")

    hide_meaning = st.toggle("🃏 暗記モード（あんきモード）：意味（いみ）を隠（かく）す", value=False)

    filtered = [
        v for v in VOCAB_LIST
        if (cat_sel == "すべて" or v["cat"] == cat_sel)
        and (not kw.strip() or kw.strip() in v["term"] or kw.strip() in v["reading"] or kw.strip() in v["meaning"])
    ]

    r_md(f"[表示中|ひょうじちゅう]：{len(filtered)} [語|ご]")

    for idx, v in enumerate(filtered):
        if hide_meaning:
            st.markdown(
                f"""
                <div class="term-card">
                    <span class="badge-cat">{v['cat']}</span><br>
                    <div style="font-size:1.25rem; font-weight:700; color:#0F4C5C !important;">{r(v['term'])}</div>
                    <div style="font-size:0.85rem; color:#475569 !important;">🔤 {v['yomi_note']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            with st.expander("意味（いみ）と例文（れいぶん）を見（み）る"):
                r_md(f"**[意味|いみ]**：{v['meaning']}")
                r_md(f"**[例文|れいぶん]**：{v['example']}")
        else:
            st.markdown(
                f"""
                <div class="term-card">
                    <span class="badge-cat">{v['cat']}</span><br>
                    <div style="font-size:1.25rem; font-weight:700; color:#0F4C5C !important; margin-bottom:4px;">{r(v['term'])}</div>
                    <div style="font-size:0.85rem; color:#475569 !important; margin-bottom:6px;">🔤 {v['yomi_note']}</div>
                    <div><strong>{r('[意味|いみ]')}：</strong>{r(v['meaning'])}</div>
                    <div style="margin-top:4px;"><strong>{r('[例文|れいぶん]')}：</strong>{r(v['example'])}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
