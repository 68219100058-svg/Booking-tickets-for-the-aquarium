# สามารถเปลี่ยนชื่อไฟล์ได้ ตรงคำว่า testapp แต่ต้องตรงกับด้านล่าง
import streamlit as st

# ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="AQUARIUM BOOKING",
    page_icon="🐠"
)

# กำหนดราคาบัตร
prices = {
    "เด็ก": 100,
    "ผู้ใหญ่": 200,
    "VIP": 350
}

# แสดงหัวข้อเว็บไซต์
st.title("🐠 AQUARIUM BOOKING")
st.write("ระบบจองบัตรเข้าชมพิพิธภัณฑ์สัตว์น้ำ")

st.divider()

# แสดงประเภทบัตร
st.subheader("ประเภทบัตรเข้าชม")
col1, col2, col3 = st.columns(3)

with col1:
    st.info("เด็ก")
    st.write("100 บาท")

with col2:
    st.info("ผู้ใหญ่")
    st.write("200 บาท")

with col3:
    st.info("VIP")
    st.write("350 บาท")

st.divider()

# แบบฟอร์มจองบัตร
st.subheader("แบบฟอร์มจองบัตร")
name = st.text_input("ชื่อผู้จอง")
ticket = st.selectbox(
    "เลือกประเภทบัตร",
    ["เด็ก", "ผู้ใหญ่", "VIP"]
)

quantity = st.number_input(
    "จำนวนบัตร",
    min_value=1,
    max_value=10,
    value=1
)

# คำนวณราคาบัตร
price = prices[ticket]
total = price * quantity

st.write("ราคาต่อบัตร: ", price, "บาท")
st.write("จำนวน: ", quantity, "ใบ")
st.subheader(f"ยอดรวม {total:,} บาท")

st.divider()

# การยืนยันการจอง
if st.button("ยืนยันการจอง"):
    if name.strip() == "":
        st.error("กรุณากรอกชื่อผู้จอง")
    else:
        st.success("จองบัตรเข้าชมพิพิธภัณฑ์สัตว์น้ำเรียบร้อยแล้ว!")

        st.subheader("สรุปการจอง")

        st.write("ชื่อผู้จอง:", name)
        st.write("ประเภทบัตร:", ticket)
        st.write("จำนวน:", quantity, "ใบ")
        st.write("ราคาต่อบัตร:", price, "บาท")

        st.success(f"ยอดชำระ {total:,} บาท")

st.caption("AQUARIUM BOOKING")
