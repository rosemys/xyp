import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

# ===================== 1. 全局配置与样式 =====================
# 页面基础设置（匹配浅色系风格）
st.set_page_config(
    page_title="广西职业师范学院综合信息平台",
    page_icon="🏫",
    layout="wide",
    initial_sidebar_state="expanded"  # 低版本用侧边栏导航
)

# 全局样式：浅白背景+深灰文字+灰色按钮
st.markdown("""
    <style>
    /* 全局样式 */
    .stApp {
        background-color: #ffffff;
        color: #333333;
    }
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
        max-width: 1200px !important;
    }
    /* 侧边栏样式（匹配最后一张图片的按钮风格） */
    .css-1d391kg {
        background-color: #f8f9fa !important;
        border-right: 1px solid #e9ecef !important;
    }
    .css-1v0mbdj {
        padding: 0.5rem 0 !important;
    }
    /* 卡片样式（统一容器风格） */
    .card {
        background-color: #ffffff;
        border: 1px solid #e9ecef;
        border-radius: 8px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    /* 标题样式 */
    h1, h2, h3, h4 {
        color: #212529;
        margin-bottom: 1rem;
        font-weight: 600;
    }
    /* 灰色按钮样式（统一所有按钮） */
    .stButton > button {
        background-color: #6c757d !important;
        color: white !important;
        border-radius: 4px !important;
        border: none !important;
        padding: 0.5rem 1rem !important;
        width: 100% !important;  /* 侧边栏按钮占满宽度 */
    }
    .stButton > button:hover {
        background-color: #5a6268 !important;
        color: white !important;
    }
    /* 表格样式 */
    table {
        width: 100%;
        border-collapse: collapse;
        margin: 1rem 0;
    }
    th, td {
        padding: 0.8rem;
        text-align: left;
        border-bottom: 1px solid #e9ecef;
    }
    th {
        color: #495057;
        background-color: #f8f9fa;
    }
    /* 进度条样式 */
    .progress-bar {
        background-color: #e9ecef;
        padding: 0.3rem;
        border-radius: 4px;
        margin: 0.5rem 0;
    }
    /* 状态标签 */
    .status-success { color: #28a745; font-weight: bold; }
    .status-processing { color: #ffc107; font-weight: bold; }
    .status-pending { color: #dc3545; font-weight: bold; }
    /* 音乐/视频组件样式 */
    .stAudio, .stVideo {
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# ===================== 2. 数据初始化（六个功能模块） =====================
## 2.1 数字档案数据（文档1）
drama_data = [
    ["2025-11-01", "入青云", '<span class="status-success">已完成</span>', "★★★★★"],
    ["2025-11-05", "一笑随歌", '<span class="status-processing">进行中</span>', "★★★☆"],
    ["2025-12-12", "现在就出发3", '<span class="status-pending">未完成</span>', "★★★★☆"]
]

## 2.2 南宁美食地图数据（文档2）
stores_data = {
    "店铺名称": ["麦当劳", "必胜客", "五叔烧烤靓粥", "甘家界柠檬鸭", "螺公堂"],
    "美食类型": ["快餐", "西式简餐", "烧烤粥品", "桂菜特色", "螺蛳粉"],
    "评分": [4.0, 4.5, 4.2, 4.3, 4.4],
    "人均消费(元)": [35, 89, 18, 45, 22],
    "纬度": [22.837925, 22.838048, 22.838192, 22.837628, 22.837984],
    "经度": [108.264443, 108.262904, 108.263869, 108.263215, 108.262566]
}
df_stores = pd.DataFrame(stores_data)

# 美食价格走势数据
months = ["1月", "2月", "3月", "4月", "5月", "6月", "7月", "8月", "9月", "10月", "11月", "12月"]
price_trend_data = {
    "月份": months,
    "快餐": [32 + i*0.5 for i in range(12)],
    "西式简餐": [85 + i*0.8 for i in range(12)],
    "烧烤粥品": [16 + i*0.3 for i in range(12)],
    "桂菜特色": [42 + i*0.6 for i in range(12)],
    "螺蛳粉": [20 + i*0.4 for i in range(12)]
}
df_price = pd.DataFrame(price_trend_data)

# 用餐高峰时段数据
peak_hours = ["10:00", "12:00", "14:00", "16:00", "18:00", "20:00"]
peak_data = {
    "时段": peak_hours,
    "客流量": [80, 100, 60, 70, 95, 85]
}
df_peak = pd.DataFrame(peak_data)

## 2.3 动物图鉴数据（文档3）
image_data = [
    {
        'url': 'https://wangxhub.com/wp-content/uploads/2023/07/bird.jpg',
        'text': '红黑鸟'
    },
    {
        'url': 'https://www.allaboutbirds.org/guide/assets/og/75712701-1200px.jpg',
        'text': '彩虹鸟'
    },
    {
        'url': 'https://www.baltana.com/files/wallpapers-2/Cute-Cat-Images-07756.jpg',
        'text': '猫'
    },
]

## 2.4 简易音乐播放器数据（文档4）
music_arr = [
    {
        'url': 'https://music.163.com/song/media/outer/url?id=437802725.mp3',
        'title': '四季',
        'singer': '张国荣',
        'duration': '4:12',
        'cover': 'https://p2.music.126.net/6y-UleORITEDbvrOLV0Q8A==/5639395138885805.jpg'
    },
    {
        'url': 'https://music.163.com/song/media/outer/url?id=1303464858.mp3',
        'title': '于是',
        'singer': '郑润泽',
        'duration': '3:52',
        'cover': 'https://p1.music.126.net/PEGvmO3OqgGOkx4m9qxAJA==/109951163478499713.jpg?param=130y130'
    },
    {
        'url': 'https://music.163.com/song/media/outer/url?id=1360512113.mp3',
        'title': '记得',
        'singer': '张惠妹',
        'duration': '4:46',
        'cover': 'https://p1.music.126.net/Qq_aPcN5Ny64uHaQzq2nnQ==/109951172084712681.jpg?param=130y130'
    }
]

## 2.5 视频中心数据（文档5）
video_arr = [
    {
        'url': 'https://www.w3school.com.cn/example/html5/mov_bbb.mp4',
        'title': '动画片-第1集'
    },
    {
        'url': 'https://www.w3schools.com/html/movie.mp4',
        'title': '动画片-第2集'
    },
    {
        'url': 'https://media.w3.org/2010/05/sintel/trailer.mp4',
        'title': '动画片-第3集'
    }
]

## 2.6 个人简历生成器数据（文档6）
default_skills = ['python', 'c语言', 'ps', 'word', 'ppt', 'excel']
degrees = ['小学', '初中', '高中', '专科', '本科', '硕士', '博士']
languages = ['中文', '英语', '俄语', '西班牙语', '印地语', '日语']

# ===================== 3. 会话状态初始化（确保页面切换数据不丢失） =====================
if 'current_page' not in st.session_state:
    st.session_state['current_page'] = "学校首页"  # 默认首页
if 'img_ind' not in st.session_state:
    st.session_state['img_ind'] = 0  # 动物图鉴图片索引
if 'music_ind' not in st.session_state:
    st.session_state['music_ind'] = 0  # 音乐播放器歌曲索引
if 'video_ind' not in st.session_state:
    st.session_state['video_ind'] = 0  # 视频中心视频索引
if 'resume_data' not in st.session_state:
    st.session_state['resume_data'] = {}  # 简历数据存储

# ===================== 4. 页面切换函数 =====================
def switch_page(page_name):
    st.session_state['current_page'] = page_name

# ===================== 5. 六个功能模块实现 =====================
## 5.1 功能0：学校首页（参考最后一张图片）
def home_page():
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.title("🏫 广西职业师范学院")
    st.markdown("<h3 style='color:#6c757d;'>公办全日制普通本科学校</h3>", unsafe_allow_html=True)
    st.markdown("---")
    
    # 学校简介（与最后一张图片内容一致）
    st.header("📚 学校概况")
    st.markdown("""
    广西职业师范学院坐落于广西首府南宁市风景秀丽的邕江之滨、相思湖畔，是自治区人民政府直属、自治区教育厅主管的公办全日制普通本科学校，致力于培养区域经济社会发展所需要的高素质应用型、技术技能型人才和职业教育师资。
    """)
    
    st.header("📜 历史沿革")
    st.markdown("""
    学校随广西的解放而诞生，其前身为创建于1951年5月的广西省行政干部训练班。其后，适应不同历史时期广西经济建设需要，学校历经广西人民革命大学、广西行政干部学校、广西经济干部学校、广西经济管理干部学院等历史沿革，并于2019年6月经教育部批准设置为"广西职业师范学院"。
    """)
    
    st.header("🏆 办学成果")
    col1, col2, col3 = st.columns(3, gap="medium")
    with col1:
        st.markdown("""
        <div style='text-align:center; padding: 1rem; border: 1px solid #e9ecef; border-radius: 8px;'>
            <p style='font-size: 1.8rem; color:#6c757d;'>16项</p>
            <p style='color:#495057;'>国家级、自治区级教学成果奖</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div style='text-align:center; padding: 1rem; border: 1px solid #e9ecef; border-radius: 8px;'>
            <p style='font-size: 1.8rem; color:#6c757d;'>285项</p>
            <p style='color:#495057;'>厅级及以上纵向科研项目</p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div style='text-align:center; padding: 1rem; border: 1px solid #e9ecef; border-radius: 8px;'>
            <p style='font-size: 1.8rem; color:#6c757d;'>33个</p>
            <p style='color:#495057;'>普通本科专业</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.header("👨🏫 师资力量")
    st.markdown("""
    学校拥有一支师德师风优良、学术水平较高、教学经验丰富的专兼职师资队伍，其中取得硕士、博士学位教师427人，拥有包含自治区教学名师、模范教师、优秀专家、高校思想政治教育卓越教师等在内的高水平教师团队。
    """)
    st.markdown("</div>", unsafe_allow_html=True)

## 5.2 功能1：数字档案（文档1）
def digital_archive():
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.title("📊 芒果热播剧 - 流量档案")
    st.markdown("---")
    
    # 基础信息
    st.header("🍌 基础信息")
    st.markdown("""
    <div style='font-size: 0.95rem; line-height: 1.8;'>
    - 管理ID: NO-2023-001<br>
    - 注册时间: 2023-01-01 | 状态: ♈ 正常<br>
    - 出勤情况: ✅ 安全出勤
    </div>
    """, unsafe_allow_html=True)
    
    # 流量矩阵
    st.header("🍓 流量矩阵")
    col1, col2, col3 = st.columns(3, gap="small")
    with col1:
        st.metric(label="TV渠道", value="80%", delta="+2%")
    with col2:
        st.metric(label="移动端", value="54%", delta="+2%")
    with col3:
        st.metric(label="自媒体", value="68%", delta="+27%")
    
    # 爆剧进度
    st.header("🥭 芒果TV爆剧进度")
    st.markdown("""
    <div class='progress-bar'>
        <div style='width: 80%; background: linear-gradient(90deg, #6c757d, #495057); height: 8px; border-radius: 4px;'></div>
    </div>
    <p style='color:#495057; margin-top: 0.3rem;'>80% 完成</p>
    """, unsafe_allow_html=True)
    
    # 上线日期表格
    st.header("📅 上线日期规划")
    st.markdown(f"""
    <table>
        <thead>
            <tr>
                <<th>日期</</th>
                <<th>剧名</</th>
                <<th>进度</</th>
                <<th>流量评级</</th>
            </tr>
        </thead>
        <tbody>
            {''.join([f'<tr><td>{row[0]}</td><td>{row[1]}</td><td>{row[2]}</td><td>{row[3]}</td></tr>' for row in drama_data])}
        </tbody>
    </table>
    """, unsafe_allow_html=True)
    
    # 最新数据成果
    st.header("💻 最新数据成果")
    code_content = '''
def user_verify():
    if request.values.get("verify"):
        explet = "ACCESS GRANTED"
        st.write(explet)
    '''
    st.code(code_content, language="python")
    
    # 系统状态
    st.markdown("""
    <div style='color:#6c757d; font-size: 0.9rem; margin-top: 1rem;'>
    😜 SYSTEM MESSAGE: 下一个热播剧正在准备中<br>
    🤭 WARNING: 请防沉迷观看<br>
    🥭 TIMESTAMP: 2025-12-18 15:45:48<br>
    系统状态: 😎 在线 | 数据状态: 🔒 已加密
    </div>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

## 5.3 功能2：南宁美食地图（文档2）
def nanning_food():
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.title("🍜 南宁美食地图")
    st.markdown("<p style='color:#6c757d;'>探索广西南宁最受欢迎的美食地点（模拟数据）</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    # 美食地图
    st.header("📍 美食店铺分布")
    st.map(
        df_stores[["纬度", "经度"]].rename(columns={"纬度": "lat", "经度": "lon"}),
        zoom=14,
        use_container_width=True,
        size=12
    )
    
    # 餐厅评分排行
    st.header("⭐ 餐厅评分排行")
    st.bar_chart(
        df_stores.set_index("店铺名称")["评分"],
        use_container_width=True,
        color="#6c757d"
    )
    
    # 美食类型价格走势
    st.header("💰 美食类型价格走势（12个月）")
    st.line_chart(
        df_price.set_index("月份"),
        use_container_width=True
    )
    
    # 用餐高峰时段
    st.header("⏰ 用餐高峰时段客流量")
    st.area_chart(
        df_peak.set_index("时段"),
        use_container_width=True,
        color="#6c757d"
    )
    
    # 餐厅详细信息表
    st.header("📋 餐厅详细信息")
    st.dataframe(
        df_stores[["店铺名称", "美食类型", "评分", "人均消费(元)"]],
        use_container_width=True,
        hide_index=True
    )
    st.markdown("</div>", unsafe_allow_html=True)

## 5.4 功能3：动物图鉴（文档3）
def animal_gallery():
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.title("🦜 动物图鉴")
    st.markdown("<p style='color:#6c757d;'>浏览精选动物图片</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    # 当前图片显示
    current_img = image_data[st.session_state['img_ind']]
    st.image(current_img['url'], caption=current_img['text'], use_column_width=True)
    
    # 切换按钮
    col1, col2 = st.columns(2, gap="medium")
    with col1:
        def prev_img():
            st.session_state['img_ind'] = (st.session_state['img_ind'] - 1) % len(image_data)
        st.button("上一张", on_click=prev_img, use_container_width=True)
    
    with col2:
        def next_img():
            st.session_state['img_ind'] = (st.session_state['img_ind'] + 1) % len(image_data)
        st.button("下一张", on_click=next_img, use_container_width=True)
    
    # 图片列表快速导航
    st.header("🖼️ 图片列表")
    cols = st.columns(len(image_data), gap="small")
    for i, img in enumerate(image_data):
        with cols[i]:
            st.button(
                img['text'],
                on_click=lambda x=i: st.session_state.update({'img_ind': x}),
                use_container_width=True
            )
    st.markdown("</div>", unsafe_allow_html=True)

## 5.5 功能4：简易音乐播放器（文档4）
def music_player():
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.title("🎶 简易音乐播放器")
    st.markdown("<p style='color:#6c757d;'>支持播放/暂停、上一首/下一首切换</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    # 切换歌曲函数
    def prev_song():
        st.session_state['music_ind'] = (st.session_state['music_ind'] - 1) % len(music_arr)
    
    def next_song():
        st.session_state['music_ind'] = (st.session_state['music_ind'] + 1) % len(music_arr)
    
    # 当前歌曲信息
    current_music = music_arr[st.session_state['music_ind']]
    col_cover, col_info = st.columns([1, 3], gap="medium")
    with col_cover:
        st.image(current_music['cover'], caption="专辑封面", width=150)
    
    with col_info:
        st.subheader(current_music['title'])
        st.write(f"🎤 歌手: {current_music['singer']}")
        st.write(f"⏱️ 时长: {current_music['duration']}")
    
    # 切歌按钮
    col_prev, col_next = st.columns(2, gap="medium")
    with col_prev:
        st.button("◀️ 上一首", on_click=prev_song, use_container_width=True)
    
    with col_next:
        st.button("▶️ 下一首", on_click=next_song, use_container_width=True)
    
    # 音频播放组件
    st.audio(current_music['url'], format="audio/mp3", start_time=0)
    
    # 使用说明
    with st.expander("ℹ️ 使用说明", expanded=False):
        st.write("1. 播放/暂停：点击音频组件的播放/暂停按钮")
        st.write("2. 切换歌曲：点击'上一首'/'下一首'按钮")
        st.write("3. 歌曲列表：当前支持3首歌曲循环切换")
    st.markdown("</div>", unsafe_allow_html=True)

## 5.6 功能5：视频中心（文档5）
def video_center():
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.title("📺 视频中心")
    st.markdown("<p style='color:#6c757d;'>观看动画片合集，支持选集播放</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    # 切换视频函数
    def play_video(idx):
        st.session_state['video_ind'] = idx
    
    # 当前视频播放
    current_video = video_arr[st.session_state['video_ind']]
    st.subheader(current_video['title'])
    st.video(current_video['url'], format="video/mp4", start_time=0)
    
    # 选集按钮
    st.header("📽️ 选集播放")
    cols = st.columns(len(video_arr), gap="small")
    for i, video in enumerate(video_arr):
        with cols[i]:
            st.button(
                f"第{i+1}集",
                on_click=play_video,
                args=[i],
                use_container_width=True,
                key=f"video_btn_{i}"
            )
    
    # 视频信息
    st.markdown(f"""
    <div style='color:#6c757d; font-size: 0.9rem; margin-top: 1rem;'>
    📅 更新时间: 2025-12-22<br>
    📊 视频格式: MP4<br>
    ⚠️ 提示: 视频加载速度取决于网络环境
    </div>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

## 5.7 功能6：个人简历生成器（文档6）
def resume_builder():
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.title("📄 个人简历生成器")
    st.markdown("<p style='color:#6c757d;'>填写信息后实时预览简历，支持保存数据</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    # 左右分栏：表单（左）+ 预览（右）
    col_form, col_preview = st.columns([1, 1.5], gap="large")
    
    with col_form:
        st.header("🔍 填写个人信息")
        # 表单组件
        user_name = st.text_input("姓名", value=st.session_state['resume_data'].get('name', ''))
        user_position = st.text_input("应聘职位", value=st.session_state['resume_data'].get('position', ''))
        user_phone = st.text_input("手机号", value=st.session_state['resume_data'].get('phone', ''))
        user_email = st.text_input("邮箱", value=st.session_state['resume_data'].get('email', ''))
        user_birth = st.date_input("出生年月", value=st.session_state['resume_data'].get('birth', None))
        user_gender = st.radio("性别", ['男', '女'], index=0 if st.session_state['resume_data'].get('gender', '男') == '男' else 1)
        user_edu = st.selectbox("学历", degrees, index=degrees.index(st.session_state['resume_data'].get('edu', '本科')))
        user_lang = st.selectbox("语言能力", languages, index=languages.index(st.session_state['resume_data'].get('lang', '中文')))
        user_skills = st.multiselect("专业技能", default_skills, default=st.session_state['resume_data'].get('skills', []))
        user_exp = st.slider("工作经验（年）", 0, 30, value=st.session_state['resume_data'].get('exp', 0))
        user_salary = st.slider("期望薪资（万/年）", 5, 100, value=st.session_state['resume_data'].get('salary', 20))
        user_intro = st.text_area("个人简介", value=st.session_state['resume_data'].get('intro', '暂无简介'), height=120)
        
        # 保存简历数据
        if st.button("💾 保存简历信息", use_container_width=True):
            st.session_state['resume_data'] = {
                'name': user_name, 'position': user_position, 'phone': user_phone,
                'email': user_email, 'birth': user_birth, 'gender': user_gender,
                'edu': user_edu, 'lang': user_lang, 'skills': user_skills,
                'exp': user_exp, 'salary': user_salary, 'intro': user_intro
            }
            st.success("简历信息保存成功！")
    
    with col_preview:
        st.header("📋 简历实时预览")
        # 预览内容格式化
        preview_content = f"""
        <div style='line-height: 1.8; font-size: 0.95rem;'>
            <p><strong>姓名：</strong>{user_name if user_name else '未填写'}</p>
            <p><strong>应聘职位：</strong>{user_position if user_position else '未填写'}</p>
            <p><strong>性别：</strong>{user_gender}</p>
            <p><strong>出生年月：</strong>{user_birth.strftime('%Y-%m-%d') if user_birth else '未填写'}</p>
            <p><strong>学历：</strong>{user_edu}</p>
            <p><strong>语言能力：</strong>{user_lang}</p>
            <p><strong>手机号：</strong>{user_phone if user_phone else '未填写'}</p>
            <p><strong>邮箱：</strong>{user_email if user_email else '未填写'}</p>
            <p><strong>工作经验：</strong>{user_exp}年</p>
            <p><strong>期望薪资：</strong>{user_salary}万/年</p>
            <p><strong>专业技能：</strong>{', '.join(user_skills) if user_skills else '暂无'}</p>
            <p><strong>个人简介：</strong>{user_intro if user_intro else '暂无简介'}</p>
        </div>
        """
        st.markdown(preview_content, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# ===================== 6. 侧边栏导航（兼容低版本Streamlit） =====================
with st.sidebar:
    st.markdown("<h3 style='color:#212529; text-align:center;'>功能导航</h3>", unsafe_allow_html=True)
    st.button("学校首页", on_click=switch_page, args=["学校首页"], use_container_width=True)
    st.button("数字档案", on_click=switch_page, args=["数字档案"], use_container_width=True)
    st.button("南宁美食地图", on_click=switch_page, args=["南宁美食地图"], use_container_width=True)
    st.button("动物图鉴", on_click=switch_page, args=["动物图鉴"], use_container_width=True)
    st.button("音乐播放器", on_click=switch_page, args=["音乐播放器"], use_container_width=True)
    st.button("视频中心", on_click=switch_page, args=["视频中心"], use_container_width=True)
    st.button("简历生成器", on_click=switch_page, args=["简历生成器"], use_container_width=True)
    
    st.markdown("---")
    st.markdown("<p style='color:#6c757d; text-align:center;'>© 2025 广西职业师范学院</p>", unsafe_allow_html=True)

# ===================== 7. 页面渲染控制 =====================
current_page = st.session_state['current_page']
if current_page == "学校首页":
    home_page()
elif current_page == "数字档案":
    digital_archive()
elif current_page == "南宁美食地图":
    nanning_food()
elif current_page == "动物图鉴":
    animal_gallery()
elif current_page == "音乐播放器":
    music_player()
elif current_page == "视频中心":
    video_center()
elif current_page == "简历生成器":
    resume_builder()

# ===================== 8. 页脚信息 =====================
st.markdown("---")
st.markdown("<p style='text-align:center; color:#6c757d; font-size: 0.9rem;'>数据为模拟数据，仅供演示使用</p>", unsafe_allow_html=True)
