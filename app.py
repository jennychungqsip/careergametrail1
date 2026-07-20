import streamlit as st

# ==========================================
# 1. 遊戲資料設定 (Game Data)
# ==========================================
STAGES = [
    {
        "title": "第一階段：出發前的準備 (測試拖延症程度)",
        "scenario": "距離旅行出發還有三個月，你們剛剛得知這個消息。身為團隊的一份子，你第一時間會做什麼？\n\n*(請小組討論並選擇最符合你們團隊作風的選項)*",
        "options": [
            "A (未雨綢繆型)：立刻上網搜尋目的地資料，並建立一個共享文件，列出必去景點。",
            "B (穩紮穩打型)：先在行事曆標記日期，打算一個月後再來慢慢和同學討論。",
            "C (死線戰士型)：覺得時間還早，等到出發前一週再來看看大家有什麼想法。",
            "D (隨波逐流型)：什麼都不做，等老師或組長分配任務給我再說。"
        ],
        "reflection": "**🧭 生涯規劃反思 (教師引導)：**\n個人的時間管理與主動性，會直接影響團隊（或自己未來）的起步優勢。提早準備的人（A）能獲得更多資訊與機會；習慣拖延或被動的人（C、D）在職涯初期容易錯失良機。"
    },
    {
        "title": "第二階段：規劃行程 (策略與時間管理)",
        "scenario": "現在你們有5天的時間，請決定你們這趟旅行的「規劃策略」。這將決定你們的行程表樣貌。",
        "options": [
            "A (極致密碼戰)：將每天的行程排滿滿，從早上7點到晚上11點，精確到每半小時，確保不浪費一分一毫。",
            "B (彈性留白法)：每天只安排兩個核心景點（上午一個、下午一個），保留充足的自由活動時間應對突發狀況。",
            "C (極限省錢流)：只挑選免費景點和最便宜的交通方式，不考慮景點之間的距離，把錢全存下來備用。",
            "D (佛系盲遊派)：完全不排行程，只訂好第一天的住宿，剩下的到了當地再擲骰子或看心情決定。"
        ],
        "reflection": "**🧭 生涯規劃反思 (教師引導)：**\n規劃需要「現實感」與「彈性」。過度僵化（A）在遇到挫折時容易崩潰；完全不規劃（D）則容易浪費青春。最好的生涯規劃（B）是有明確目標，但也保留探索與轉圜的空間。"
    },
    {
        "title": "第三階段：訂購機票 (決策與風險評估)",
        "scenario": "準備購買機票了，市場上票價隨時在變動，你們小組要選擇哪一種購票方案？",
        "options": [
            "A (早鳥不可退改票)：提前半年買到最便宜的機票，但規定「絕對不能更改日期或退票」。",
            "B (一般彈性票)：多花 20% 的預算買票，但享有一次免費改期或退票的權利，以防萬一。",
            "C (賭徒晚鳥票)：不先買，決定等到出發前三天再上網搶清倉特價票。",
            "D (隱藏陷阱廉航)：選擇表面上便宜到誇張的機票，結帳後才發現行李、選位都要加收高額費用。"
        ],
        "reflection": "**🧭 生涯規劃反思 (教師引導)：**\n這對應到升學與求職的「決策成本」。有時候為了省時省力而不看清楚條件（D），反而付出更大代價；而買保險（B）就像是培養第二專長，雖然當下要付出額外努力，但能提高未來的容錯率。"
    },
    {
        "title": "第四階段：搭飛機 (危機處理與應變能力)",
        "scenario": "出發當天，你們搭乘的機場巴士在高速公路上遇到嚴重車禍大塞車，眼看距離登機只剩 1.5 小時，你們該怎麼辦？",
        "options": [
            "A (啟動備案)：因為在規劃時有先查過替代路線，立刻帶領全組下車，步行轉乘機場快線捷運，順利趕上。",
            "B (花錢消災)：全組陷入恐慌，最後決定攔下路邊的計程車並支付極高昂的趕路費，花光了旅費的一半。",
            "C (原地放棄)：覺得肯定來不及了，在車上互相指責，最後錯過班機，只能花錢重買隔天的票。",
            "D (分散風險)：意見不合，一半的人去搭捷運，一半留在巴士上等。結果只有一半順利登機，團隊分裂。"
        ],
        "reflection": "**🧭 生涯規劃反思 (教師引導)：**\n計劃永遠趕不上變化（如產業變遷、考試失利）。擁有「B計劃（備案）」並保持冷靜（A），是生涯發展中至關重要的抗壓性與解難能力。"
    },
    {
        "title": "第五階段：抵達景點 (目標執行與心態調整)",
        "scenario": "你們終於抵達了這趟旅行中「最期待的夢幻景點」，卻發現門口貼著告示：「今日內部整修，無預警休館一天」。",
        "options": [
            "A (靈活轉念)：立刻拿出備用清單，轉往附近另一個評價不錯的文化街區探索，意外收穫美好回憶。",
            "B (尋求資源)：主動用破英文詢問當地商家或路人，請他們推薦在地人才知道的私房景點。",
            "C (死磕到底)：覺得不甘心，全組坐在關閉的大門口等了一整天，幻想下午會突然開門。",
            "D (負面逃避)：覺得這趟旅行毀了，心情大受打擊，全組決定回飯店睡覺滑手機。"
        ],
        "reflection": "**🧭 生涯規劃反思 (教師引導)：**\n在追求夢想的路上，我們可能會遇到「此路不通」的情況。懂得靈活轉向（A）或善用網絡尋求幫助（B），才能在生涯旅途中持續前進，而不是停在原地自怨自艾。"
    }
]

# ==========================================
# 2. 初始化狀態管理 (Session State)
# ==========================================
if 'stage_index' not in st.session_state:
    st.session_state.stage_index = -1  # -1 代表歡迎畫面
if 'team_choices' not in st.session_state:
    st.session_state.team_choices = []
if 'current_choice' not in st.session_state:
    st.session_state.current_choice = None
if 'show_reflection' not in st.session_state:
    st.session_state.show_reflection = False

# ==========================================
# 3. 頁面功能函數
# ==========================================
def start_game():
    st.session_state.stage_index = 0
    st.session_state.team_choices = []
    st.session_state.show_reflection = False

def confirm_choice():
    if st.session_state.current_choice:
        st.session_state.show_reflection = True
        # 紀錄選擇 (只取開頭的 A, B, C, D)
        choice_letter = st.session_state.current_choice[0]
        if len(st.session_state.team_choices) == st.session_state.stage_index:
            st.session_state.team_choices.append(choice_letter)

def next_stage():
    st.session_state.stage_index += 1
    st.session_state.show_reflection = False
    st.session_state.current_choice = None

def restart_game():
    st.session_state.stage_index = -1
    st.session_state.team_choices = []
    st.session_state.show_reflection = False
    st.session_state.current_choice = None

# ==========================================
# 4. 主畫面佈局
# ==========================================
st.set_page_config(page_title="人生旅見：極限啟航", page_icon="✈️", layout="centered")

st.title("✈️ 人生旅見：極限啟航")
st.markdown("---")

# 歡迎畫面
if st.session_state.stage_index == -1:
    st.subheader("歡迎來到生涯規劃虛擬互動遊戲！")
    st.write("在這裡，你們小組將共同經歷一場為期 5 天的海外旅行。")
    st.write("每一個決定都將影響你們的旅程，請小組成員共同討論後做出選擇。教師將在每個階段帶領大家進行反思。")
    st.button("🚀 小組準備完畢，開始旅程！", on_click=start_game, type="primary")

# 遊戲結束畫面
elif st.session_state.stage_index >= len(STAGES):
    st.success("🎉 恭喜你們完成了這趟「極限啟航」之旅！")
    st.subheader("📝 你們小組的旅程決策紀錄：")
    
    # 顯示總結表格
    for i, choice in enumerate(st.session_state.team_choices):
        st.write(f"**第 {i+1} 階段：** 選擇了選項 **{choice}**")
        
    st.markdown("---")
    st.info("💡 **教師總結時間**：\n請教師引導學生回顧這 5 個階段的選擇，探討這些決策模式若套用在現實的『升學選擇』或『職涯發展』中，會帶來什麼樣的結果？")
    st.button("🔄 重新開始遊戲", on_click=restart_game)

# 遊戲進行中畫面 (階段 1-5)
else:
    current_stage = STAGES[st.session_state.stage_index]
    
    # 側邊欄顯示進度
    with st.sidebar:
        st.subheader("📍 旅程進度")
        st.progress((st.session_state.stage_index) / len(STAGES))
        st.write(f"目前階段：{st.session_state.stage_index + 1} / {len(STAGES)}")
    
    # 顯示情境
    st.header(current_stage["title"])
    st.write(current_stage["scenario"])
    
    # 讓學生選擇
    st.radio(
        "請選擇你們小組的決定：", 
        current_stage["options"], 
        key="current_choice",
        disabled=st.session_state.show_reflection # 選擇確認後鎖定選項
    )
    
    st.markdown("---")
    
    # 確認與反思邏輯
    if not st.session_state.show_reflection:
        st.button("✅ 確認選擇", on_click=confirm_choice, type="primary")
    else:
        # 顯示教師反思
        with st.expander("👀 教師解說與生涯反思 (點擊展開)", expanded=True):
            st.write(current_stage["reflection"])
        
        # 前往下一關
        button_text = "前往下一階段 ➡️" if st.session_state.stage_index < len(STAGES) - 1 else "查看最終旅程報告 📊"
        st.button(button_text, on_click=next_stage, type="primary")