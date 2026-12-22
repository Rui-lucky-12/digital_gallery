# -*- coding: utf-8 -*-
"""
数字创意主题展厅（绿色竹韵国风版）
====================================

运行方法：
    streamlit run app.py

功能：
1. 绿色竹子国风主题、书法标题、竹叶暗纹详情框
2. 类别多选筛选 + 关键词搜索
3. 卡片墙展示，点击“查看详情”进入独立详情页
4. 收藏数据写入 likes.json，刷新后保留
5. 数据面板：指标、柱状图、占比进度条
"""

import json
from pathlib import Path

import pandas as pd
import streamlit as st

from data import CATEGORIES, EXHIBITS

# ----------------------------------------------------------------------
# 路径配置
# ----------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "images"
LIKES_FILE = BASE_DIR / "likes.json"

st.set_page_config(
    page_title="数字创意主题展厅",
    page_icon="🎋",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------------------------------------------------
# 绿色竹韵国风样式
# ----------------------------------------------------------------------
BAMBOO_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Ma+Shan+Zheng&family=Noto+Serif+SC:wght@400;600;700&display=swap');

:root {
    --bamboo-deep: #2f4a35;
    --bamboo: #4f7a4f;
    --bamboo-light: #6b9b5f;
    --bamboo-pale: #eef3e6;
    --paper: #f7f3e8;
    --gold: #b99a5b;
}

.stApp {
    background-color: var(--paper);
    background-image:
        radial-gradient(circle at 8% 8%, rgba(107,155,95,.18) 0%, transparent 28%),
        radial-gradient(circle at 92% 18%, rgba(185,154,91,.10) 0%, transparent 25%),
        radial-gradient(circle at 12% 88%, rgba(107,155,95,.14) 0%, transparent 30%);
    color: #344234;
    font-family: "Noto Serif SC", "Songti SC", "SimSun", serif;
}

/* 书法主标题 */
.hero-title {
    text-align: center;
    font-family: "Ma Shan Zheng", "STXingkai", "STKaiti", "KaiTi", cursive;
    font-size: clamp(42px, 6vw, 68px);
    line-height: 1.2;
    letter-spacing: 10px;
    margin: 18px 0 8px;
    background: linear-gradient(180deg, #6b9b5f 0%, #2f4a35 100%);
    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent;
    text-shadow: 0 5px 16px rgba(47,74,53,.16);
    position: relative;
}

.hero-title::after {
    content: "";
    display: block;
    width: 150px;
    height: 3px;
    margin: 14px auto 0;
    border-radius: 999px;
    background: linear-gradient(90deg, transparent, var(--gold), transparent);
}

.hero-subtitle {
    text-align: center;
    color: #6f8671;
    letter-spacing: 5px;
    font-size: 16px;
    margin-bottom: 28px;
}

.hero-intro {
    max-width: 980px;
    margin: 0 auto 24px;
    padding: 22px 28px;
    border-left: 5px solid var(--bamboo-light);
    border-radius: 16px;
    background: rgba(255,255,255,.68);
    box-shadow: 0 10px 30px rgba(47,74,53,.09);
    line-height: 2;
    color: #435243;
}

/* 侧边栏 */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #eef3e6 0%, #e5eddc 100%);
    border-right: 1px solid #cdd9c3;
}
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: var(--bamboo-deep);
    letter-spacing: 3px;
}

/* 卡片 */
.bamboo-card {
    height: 100%;
    padding: 16px;
    border-radius: 20px;
    background: linear-gradient(160deg, rgba(255,255,255,.96), rgba(247,245,237,.96));
    border: 1px solid #dce4d3;
    box-shadow: 0 12px 30px rgba(47,74,53,.10);
    transition: transform .28s ease, box-shadow .28s ease, border-color .28s ease;
    position: relative;
    overflow: hidden;
}
.bamboo-card::before {
    content: "";
    position: absolute;
    left: 0; top: 0; bottom: 0;
    width: 5px;
    background: linear-gradient(180deg, #6b9b5f, #a9c489);
}
.bamboo-card:hover {
    transform: translateY(-6px);
    border-color: #a9c489;
    box-shadow: 0 20px 42px rgba(47,74,53,.18);
}
.card-name {
    color: var(--bamboo-deep);
    font-size: 23px;
    font-weight: 700;
    letter-spacing: 2px;
    margin: 12px 0 6px;
}
.card-meta {
    color: #6f8671;
    font-size: 13px;
    letter-spacing: 1px;
    margin-bottom: 10px;
}
.card-desc {
    color: #4d5c4d;
    line-height: 1.85;
    font-size: 14px;
    margin-bottom: 14px;
}

/* 按钮 */
.stButton > button {
    border-radius: 12px;
    letter-spacing: 2px;
    border: 1px solid rgba(79,122,79,.35);
    transition: all .25s ease;
}
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #4f7a4f, #6b9b5f);
    color: #fffaf0;
    box-shadow: 0 7px 18px rgba(79,122,79,.28);
}
.stButton > button[kind="primary"]:hover {
    background: linear-gradient(135deg, #3f6a3f, #5b8b4f);
    transform: translateY(-2px);
}

/* 详情页竹叶暗纹边框 */
.detail-bamboo-frame {
    position: relative;
    padding: 38px 42px 34px;
    border-radius: 28px;
    background:
        linear-gradient(160deg, rgba(255,250,240,.97), rgba(242,246,234,.97)),
        url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240' viewBox='0 0 240 240'><g fill='none' stroke='%234f7a4f' stroke-width='1.2' opacity='0.10'><path d='M10 50 Q35 25 60 50 T110 50'/><path d='M130 70 Q155 45 180 70 T230 70'/><path d='M20 110 Q45 85 70 110 T120 110'/><path d='M140 130 Q165 105 190 130 T240 130'/><path d='M30 170 Q55 145 80 170 T130 170'/><path d='M150 190 Q175 165 200 190 T240 190'/></g></svg>");
    background-size: 220px 220px;
    background-repeat: repeat;
    border: 2px solid rgba(107,155,95,.42);
    box-shadow: 0 24px 60px rgba(47,74,53,.20);
    margin-top: 18px;
}
.detail-bamboo-frame::before,
.detail-bamboo-frame::after {
    content: "🎋";
    position: absolute;
    font-size: 34px;
    opacity: .58;
}
.detail-bamboo-frame::before { top: 16px; left: 20px; }
.detail-bamboo-frame::after { bottom: 16px; right: 20px; transform: rotate(180deg); }

.detail-title {
    font-family: "Ma Shan Zheng", "STXingkai", "STKaiti", "KaiTi", cursive;
    color: var(--bamboo-deep);
    font-size: 46px;
    letter-spacing: 7px;
    margin-bottom: 8px;
}
.detail-meta {
    color: #6f8671;
    letter-spacing: 2px;
    margin-bottom: 22px;
}
.detail-text {
    background: rgba(255,255,255,.72);
    border-left: 5px solid var(--bamboo-light);
    border-radius: 14px;
    padding: 22px 26px;
    line-height: 2.05;
    color: #3f4f3f;
    box-shadow: 0 8px 24px rgba(47,74,53,.08);
}
.detail-image {
    border-radius: 20px;
    box-shadow: 0 16px 38px rgba(47,74,53,.20);
}

/* 数据面板 */
[data-testid="stMetric"] {
    background: linear-gradient(160deg, #ffffff, #f2f6ea);
    border: 1px solid #dce4d3;
    border-radius: 16px;
    padding: 18px;
    box-shadow: 0 8px 22px rgba(47,74,53,.09);
}
[data-testid="stMetricValue"] {
    color: var(--bamboo);
}

hr {
    border: none;
    border-top: 1px dashed #b9d19a;
    margin: 34px 0;
}
</style>
"""

st.markdown(BAMBOO_CSS, unsafe_allow_html=True)


# ----------------------------------------------------------------------
# 收藏数据
# ----------------------------------------------------------------------
def load_likes():
    default_data = {"counts": {}, "collected": []}
    if not LIKES_FILE.exists():
        return default_data
    try:
        with open(LIKES_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        data.setdefault("counts", {})
        data.setdefault("collected", [])
        return data
    except (json.JSONDecodeError, OSError):
        return default_data


def save_likes(data):
    with open(LIKES_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def toggle_favorite(exhibit_id):
    data = load_likes()
    if exhibit_id in data["collected"]:
        data["collected"].remove(exhibit_id)
        data["counts"][exhibit_id] = max(0, data["counts"].get(exhibit_id, 0) - 1)
    else:
        data["collected"].append(exhibit_id)
        data["counts"][exhibit_id] = data["counts"].get(exhibit_id, 0) + 1
    save_likes(data)


# ----------------------------------------------------------------------
# 筛选
# ----------------------------------------------------------------------
def filter_exhibits(selected_categories, keyword):
    keyword = keyword.strip().lower()
    result = []
    for item in EXHIBITS:
        category_ok = item["category"] in selected_categories
        search_text = (item["name"] + item["description"]).lower()
        keyword_ok = (keyword == "") or (keyword in search_text)
        if category_ok and keyword_ok:
            result.append(item)
    return result


# ----------------------------------------------------------------------
# 页面跳转
# ----------------------------------------------------------------------
def open_detail(exhibit_id):
    st.session_state.page = "detail"
    st.session_state.selected_id = exhibit_id


def back_home():
    st.session_state.page = "home"
    st.session_state.selected_id = None


# ----------------------------------------------------------------------
# 首页
# ----------------------------------------------------------------------
def render_hero():
    cover_path = IMAGE_DIR / "cover.png"
    if cover_path.exists():
        st.image(str(cover_path), use_container_width=True)

    st.markdown(
        "<div class='hero-title'>数字创意主题展厅</div>",
        unsafe_allow_html=True,
    )
    st.markdown(
        "<div class='hero-subtitle'>青竹雅韵 · 东方艺境</div>",
        unsafe_allow_html=True,
    )
    st.markdown(
        "<div class='hero-intro'>"
        "竹影婆娑，宣纸淡淡。本展厅以青竹绿与米白雅色重构观展氛围，"
        "将数字插画、三维渲染、动态视觉与 AI 创意置于含蓄雅致的东方空间中。"
        "点击作品卡片上的“查看详情”，即可进入独立详情页，静赏作品全貌与创作意境。"
        "</div>",
        unsafe_allow_html=True,
    )


def render_sidebar():
    st.sidebar.markdown("## 🎋 展厅导航")
    selected_categories = st.sidebar.multiselect(
        "选择类别（可多选）",
        options=CATEGORIES,
        default=CATEGORIES,
    )
    keyword = st.sidebar.text_input(
        "搜索作品名称或创作说明",
        value="",
        placeholder="例如：山水、敦煌、铜鱼",
    )
    st.sidebar.markdown("---")
    st.sidebar.markdown(
        "**操作提示**\n\n"
        "1. 勾选/取消类别可筛选作品\n"
        "2. 输入关键词可实时搜索\n"
        "3. 点击“查看详情”进入独立详情页\n"
        "4. 点击“收藏”可记录喜欢的作品"
    )
    return selected_categories, keyword


def render_cards(items):
    st.markdown("## 🎋 展品卡片墙")
    if not items:
        st.warning("没有符合条件的展品，请调整类别或关键词。")
        return

    columns_per_row = 3
    for start in range(0, len(items), columns_per_row):
        row_items = items[start:start + columns_per_row]
        columns = st.columns(columns_per_row)

        for col, item in zip(columns, row_items):
            with col:
                image_path = IMAGE_DIR / item["image"]
                st.markdown("<div class='bamboo-card'>", unsafe_allow_html=True)
                if image_path.exists():
                    st.image(str(image_path), use_container_width=True)
                else:
                    st.info(f"图片缺失：{item['image']}")

                st.markdown(
                    f"<div class='card-name'>{item['name']}</div>",
                    unsafe_allow_html=True,
                )
                st.markdown(
                    f"<div class='card-meta'>{item['category']} · 作者：{item['author']}</div>",
                    unsafe_allow_html=True,
                )
                short_desc = item["description"][:58]
                if len(item["description"]) > 58:
                    short_desc += "……"
                st.markdown(
                    f"<div class='card-desc'>{short_desc}</div>",
                    unsafe_allow_html=True,
                )

                likes = load_likes()
                count = likes["counts"].get(item["id"], 0)
                is_collected = item["id"] in likes["collected"]
                favorite_label = "★ 已收藏" if is_collected else "☆ 收藏"

                button_col1, button_col2 = st.columns(2)
                with button_col1:
                    st.button(
                        "查看详情 →",
                        key=f"detail_{item['id']}",
                        on_click=open_detail,
                        args=(item["id"],),
                        use_container_width=True,
                        type="primary",
                    )
                with button_col2:
                    st.button(
                        favorite_label,
                        key=f"favorite_{item['id']}",
                        on_click=toggle_favorite,
                        args=(item["id"],),
                        use_container_width=True,
                    )

                st.caption(f"收藏数：{count}")
                st.markdown("</div>", unsafe_allow_html=True)


def render_stats(items):
    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown("## 📊 展厅数据")

    total = len(items)
    metric_col1, metric_col2, metric_col3 = st.columns(3)
    metric_col1.metric("当前筛选展品数", total)
    metric_col2.metric("展品总数", len(EXHIBITS))
    metric_col3.metric("类别总数", len(CATEGORIES))

    if total == 0:
        st.info("当前没有可统计的展品，请先调整筛选条件。")
        return

    counts = {}
    for item in items:
        counts[item["category"]] = counts.get(item["category"], 0) + 1

    st.markdown("**各类别展品数量（柱状图）**")
    chart_df = pd.DataFrame(
        {"类别": list(counts.keys()), "数量": list(counts.values())}
    )
    st.bar_chart(chart_df.set_index("类别"), color="#6b9b5f")

    st.markdown("**各类别占比（进度条）**")
    for category, number in counts.items():
        percent = round(number / total * 100, 1)
        st.progress(
            number / total,
            text=f"{category}：{number} 件，占 {percent}%",
        )


def render_footer():
    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown("## 结语")
    st.markdown(
        "从一张静态插画，到三维空间、动态影像与 AI 协同创作，"
        "数字技术正在不断拓展艺术的边界。"
        "本展厅的每一件作品，都是一次“技术与审美”的尝试。"
        "欢迎继续筛选、搜索与收藏，发现你最喜欢的那一件。"
    )


# ----------------------------------------------------------------------
# 独立详情页
# ----------------------------------------------------------------------
def render_detail_page():
    selected_id = st.session_state.get("selected_id")
    selected_item = None
    for item in EXHIBITS:
        if item["id"] == selected_id:
            selected_item = item
            break

    if selected_item is None:
        back_home()
        return

    st.button("← 返回展厅", key="back_home_button", on_click=back_home, type="primary")

    st.markdown("<div class='detail-bamboo-frame'>", unsafe_allow_html=True)
    st.markdown(
        f"<div class='detail-title'>{selected_item['name']}</div>",
        unsafe_allow_html=True,
    )
    st.markdown(
        f"<div class='detail-meta'>类别：{selected_item['category']}"
        f"　|　创作工具：{selected_item['tool']}"
        f"　|　作者：{selected_item['author']}</div>",
        unsafe_allow_html=True,
    )

    image_path = IMAGE_DIR / selected_item["image"]
    if image_path.exists():
        st.image(str(image_path), use_container_width=True)
    else:
        st.info(f"图片缺失：{selected_item['image']}")

    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown("### 📜 创作说明")
    st.markdown(
        f"<div class='detail-text'>{selected_item['description']}</div>",
        unsafe_allow_html=True,
    )

    st.markdown("<hr>", unsafe_allow_html=True)
    left_col, right_col = st.columns([1.2, 1])

    likes = load_likes()
    count = likes["counts"].get(selected_item["id"], 0)
    is_collected = selected_item["id"] in likes["collected"]

    with left_col:
        st.markdown("#### 作品信息")
        info_df = pd.DataFrame(
            {
                "项目": ["作品编号", "类别", "创作工具", "作者", "收藏数"],
                "内容": [
                    str(selected_item["id"]),
                    selected_item["category"],
                    selected_item["tool"],
                    selected_item["author"],
                    str(count),
                ],
            }
        )
        st.dataframe(info_df, hide_index=True, use_container_width=True)

    with right_col:
        st.markdown("#### 收藏状态")
        if is_collected:
            st.success("★ 已收藏此作品")
        else:
            st.info("☆ 尚未收藏")

        st.button(
            "★ 取消收藏" if is_collected else "☆ 收藏此作品",
            key=f"detail_favorite_{selected_item['id']}",
            on_click=toggle_favorite,
            args=(selected_item["id"],),
            use_container_width=True,
        )

    st.markdown("</div>", unsafe_allow_html=True)


# ----------------------------------------------------------------------
# 主流程
# ----------------------------------------------------------------------
def main():
    if "page" not in st.session_state:
        st.session_state.page = "home"
    if "selected_id" not in st.session_state:
        st.session_state.selected_id = None

    if st.session_state.page == "detail":
        render_detail_page()
        return

    render_hero()
    selected_categories, keyword = render_sidebar()
    items = filter_exhibits(selected_categories, keyword)
    render_cards(items)
    render_stats(items)
    render_footer()


if __name__ == "__main__":
    main()
