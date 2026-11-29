import streamlit as st
import pandas as pd

# ตั้งค่าหน้าเว็บ
st.set_page_config(page_title="ประกาศที่นั่งสอบปลายภาค DMR302", page_icon="🌍", layout="centered")

# ปรับแต่งฟอนต์ Angsana New / Sarabun สไตล์เอกสารทางการที่โดดเด่น
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Sarabun:wght@400;600;700&display=swap');
    
    html, body, [class*="css"], div, span, p, h1, h2, h3, h4, input, button {
        font-family: 'Angsana New', 'Sarabun', sans-serif !important;
    }
    
    .header-box {
        background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
        color: white;
        padding: 28px 20px;
        border-radius: 16px;
        text-align: center;
        box-shadow: 0px 6px 18px rgba(0,0,0,0.18);
        margin-bottom: 20px;
        border-bottom: 5px solid #e09f3e;
    }
    
    .header-box h1 {
        color: #ffffff !important;
        font-size: 35px !important;
        font-weight: 700 !important;
        margin-bottom: 4px !important;
        line-height: 1.2 !important;
    }
    
    .header-box h3 {
        color: #ffea9f !important;
        font-size: 27px !important;
        font-weight: 600 !important;
        margin-top: 0px !important;
        margin-bottom: 6px !important;
    }

    .header-box p {
        color: #f0f4f8 !important;
        font-size: 22px !important;
        margin: 0 !important;
    }
    
    .info-card {
        background-color: #f4f7f9;
        border-left: 6px solid #203a43;
        padding: 14px 20px;
        border-radius: 10px;
        margin-bottom: 20px;
        color: #0f2027;
        font-size: 23px !important;
        line-height: 1.4 !important;
    }

    .stTextInput label p {
        font-size: 25px !important;
        font-weight: 700 !important;
        color: #0f2027 !important;
    }
    .stTextInput input {
        font-size: 24px !important;
    }
    [data-testid="stMetricValue"] {
        font-size: 30px !important;
        font-weight: 700 !important;
        color: #203a43 !important;
    }
    [data-testid="stMetricLabel"] p {
        font-size: 21px !important;
        font-weight: 600 !important;
    }
    .stAlert p {
        font-size: 22px !important;
        line-height: 1.3 !important;
    }
    </style>
""", unsafe_allow_html=True)

# ส่วนหัวข้อประกาศ
st.markdown("""
    <div class="header-box">
        <h1>🌍 ประกาศรายชื่อผู้มีสิทธิ์สอบและเลขที่นั่งสอบปลายภาค</h1>
        <h3>รายวิชา DMR302 Global Marketing and Consumer Culture</h3>
        <p>(การตลาดโลกและวัฒนธรรมผู้บริโภค)  |  ภาคเรียนที่ 1 ปีการศึกษา 2569</p>
    </div>
""", unsafe_allow_html=True)

# กล่องคำแนะนำ
st.markdown("""
    <div class="info-card">
        💡 <b>คำชี้แจง:</b> กรุณากรอกรหัสนักศึกษาด้านล่าง เพื่อตรวจสอบวัน-เวลาสอบ ห้องสอบ และลำดับที่นั่งสอบส่วนบุคคล
    </div>
""", unsafe_allow_html=True)

# Sheet ID สำหรับรายวิชา DMR302
GOOGLE_SHEET_ID = "1WiRhxVlPU6pq-3q2RAJVNnuQsKGQ5Csc1bcOj79Nyqw"
SHEET_URL = f"https://docs.google.com/spreadsheets/d/{GOOGLE_SHEET_ID}/export?format=csv"

@st.cache_data(ttl=10)
def load_data():
    try:
        return pd.read_csv(SHEET_URL, dtype=str)
    except Exception as e:
        return None

df = load_data()

student_id = st.text_input("🔑 กรอกรหัสนักศึกษาของคุณ:", placeholder="เช่น 6405070")

if student_id:
    if df is not None and not df.empty:
        search_id = str(student_id).strip()
        
        # คอลัมน์ A (Index 0) คือ รหัสนักศึกษา
        df.iloc[:, 0] = df.iloc[:, 0].astype(str).str.strip()
        
        student_row = df[df.iloc[:, 0] == search_id]
        
        if not student_row.empty:
            row = student_row.iloc[0]
            
            # ดึงข้อมูลตามลำดับคอลัมน์ A-G ของตาราง DMR302
            student_name = str(row.iloc[1]).strip() if pd.notna(row.iloc[1]) else "-" # B: ชื่อ-นามสกุล
            sec = str(row.iloc[2]).strip() if pd.notna(row.iloc[2]) else "-"          # C: SEC.
            exam_date = str(row.iloc[3]).strip() if pd.notna(row.iloc[3]) else "-"    # D: วันที่สอบ
            exam_time = str(row.iloc[4]).strip() if pd.notna(row.iloc[4]) else "-"    # E: เวลาสอบ
            exam_room = str(row.iloc[5]).strip() if pd.notna(row.iloc[5]) else "-"    # F: ห้องสอบ
            seat_no = str(row.iloc[6]).strip() if pd.notna(row.iloc[6]) else "-"      # G: ลำดับที่นั่ง
            
            st.success(f"🔓 **พบข้อมูลผู้มีสิทธิ์เข้าสอบ:** {student_name} (SEC. {sec})")
            st.divider()
            
            # แถวที่ 1: ห้องสอบ และ ลำดับที่นั่ง
            col1, col2 = st.columns(2)
            with col1:
                st.metric(label="🏫 ห้องสอบ", value=f"{exam_room}")
            with col2:
                st.metric(label="🪑 ลำดับที่นั่งสอบ", value=f"{seat_no}")
            
            # แถวที่ 2: วันที่สอบ และ เวลาสอบ
            col3, col4 = st.columns(2)
            with col3:
                st.metric(label="📅 วันที่สอบ", value=f"{exam_date}")
            with col4:
                st.metric(label="⏰ เวลาสอบ", value=f"{exam_time}")
            
            st.warning("⚠️ **ข้อปฏิบัติในการเข้าสอบ:** กรุณาแต่งกายด้วยชุดนักศึกษาถูกต้องตามระเบียบมหาวิทยาลัย และแสดงบัตรนักศึกษาหรือบัตรประชาชนก่อนเข้าห้องสอบ")
        else:
            st.error(f"❌ ไม่พบรหัสนักศึกษา '{search_id}' ในรายชื่อผู้มีสิทธิ์สอบปลายภาควิชา DMR302")
    else:
        st.error("⚠️ ไม่สามารถเชื่อมต่อฐานข้อมูลได้ กรุณาตรวจสอบการตั้งค่าแชร์ Google Sheet ให้เป็น 'ทุกคนที่มีลิงก์'")
else:
    st.caption("ℹ️ ป้อนรหัสนักศึกษาของคุณในช่องด้านบน เพื่อค้นหาห้องสอบและเลขที่นั่งสอบ")
