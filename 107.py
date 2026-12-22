import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="Karaoke Booking System",
    page_icon="🎤"
)

#กำหนดราคาตั๋ว
prices = {
    "Standard":300,
    "VIP":450,
    "Premium":900
}

#แสดงหัวข้อเว็บไซต์
st.title("🎤Karaoke Booking System")
st.write("ระบบจองห้องคาราโอเกะ")

st.divider()

#แสดงประเภท
st.subheader("ประเภท")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("Standard")
  st.write("300 บาท")

with col2:
  st.info("VIP")
  st.write("450 บาท")

with col3:
  st.info("Premium")
  st.write("900 บาท")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("แบบฟอร์มจอง")
name = st.text_input("ชื่อผู้จอง")
ticket = st.selectbox(
    "เลือกประเภท",
    ["Standard","VIP","Premium"]
)
quantity = st.number_input(
    "จำนวนคน",
    min_value =1,
    max_value =10,
    value =1
)

#คำนวณราคา
price = prices[ticket]
total = price * quantity

st.write("ราคาต่อตั๋ว: ",price,"บาท")
st.write("จำนวน: ",quantity,"คน")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันการจอง
if st.button("ยืนยันการจอง"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้จอง")
  else:
    st.success("จองเรียบร้อยแล้ว!")

    st.subheader("สรุปการจอง")

    st.write("ชื่อผู้จอง:",name)
    st.write("ประเภทห้อง:",ticket)
    st.write("จำนวน:",quantity,"ห้อง")
    st.write("ราคาต่อคน:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("Karaoke Booking System")
