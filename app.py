import streamlit as st
import math

def main():
    st.set_page_config(page_title="ระบบคำนวณค่าบริการ", layout="wide")
    
    st.title("คิดค่าบริการงานติดตั้งอุปกรณ์ ธุรกิจเสริม")
    st.divider()

    # --- 1. ค่าแรงพนักงาน ---
    st.header("ค่าแรงพนักงาน")
    staff_data = [
        {"level": "พชง.3", "rate": 87.77},
        {"level": "พชง.4", "rate": 103.48},
        {"level": "พชง.5", "rate": 125.30},
        {"level": "พชง.6", "rate": 164.19},
    ]
    
    total_wage = 0
    cols_header = st.columns([2, 2, 2, 2, 2])
    cols_header[0].write("**ระดับ**")
    cols_header[1].write("**ราคา/ชม**")
    cols_header[2].write("**ชั่วโมง**")
    cols_header[3].write("**จำนวนคน**")
    cols_header[4].write("**รวม**")

    for staff in staff_data:
        c1, c2, c3, c4, c5 = st.columns([2, 2, 2, 2, 2])
        c1.text(staff["level"])
        c2.text(f"{staff['rate']:.2f}")
        hr = c3.number_input("ชั่วโมง", value=1, key=f"hr_{staff['level']}", label_visibility="collapsed")
        qty = c4.number_input("จำนวนคน", value=0, key=f"qty_{staff['level']}", label_visibility="collapsed")
        
        row_wage = staff['rate'] * hr * qty
        total_wage += row_wage
        c5.text(f"{row_wage:,.2f}")

    st.divider()

    # --- 2. ค่าปลดสับ ---
    st.header("ค่าปลดสับ")
    col_s1, col_s2, col_s3 = st.columns([4, 4, 2])
    switch_rate = col_s1.number_input("ราคาต่อครั้ง", value=570.0)
    switch_count = col_s2.number_input("จำนวนครั้ง", value=0)
    total_switch = switch_rate * switch_count
    col_s3.metric("รวมค่าปลดสับ", f"{total_switch:,.2f}")
    st.divider()

    # --- 3. รายการอุปกรณ์ ---
    st.header("รายการอุปกรณ์")
    items = [
        {"name": "Bird Spikes", "price": 325.0, "qty": 3},
        {"name": "LIGHTNING ARRESTER COVERS", "price": 110.0, "qty": 3},
        {"name": "DROPOUT FUSE CUTOUT COVERS", "price": 670.0, "qty": 3},
        {"name": "TRANSFORMER BUSHING COVERS", "price": 294.0, "qty": 3},
    ]
    
    total_items = 0
    item_cols_h = st.columns([4, 2, 2, 2])
    item_cols_h[0].write("**รายการ**")
    item_cols_h[1].write("**ราคา/หน่วย**")
    item_cols_h[2].write("**จำนวน**")
    item_cols_h[3].write("**รวม**")

    for i, item in enumerate(items):
        ic1, ic2, ic3, ic4 = st.columns([4, 2, 2, 2])
        ic1.text_input("ชื่อ", item["name"], key=f"iname_{i}", label_visibility="collapsed")
        p = ic2.number_input("ราคา", item["price"], key=f"iprice_{i}", label_visibility="collapsed")
        q = ic3.number_input("จำนวน", item["qty"], key=f"iqty_{i}", label_visibility="collapsed")
        row_item_total = p * q
        total_items += row_item_total
        ic4.text(f"{row_item_total:,.2f}")

    st.divider()

    # --- 4. ส่วนสรุปผล (ปรับปรุงใหม่) ---
    raw_total = total_wage + total_switch + total_items
    
    # สูตรปัดเศษขึ้นให้เป็นหลักร้อยเต็ม (เช่น 5210 -> 5300)
    final_billed = math.ceil(raw_total / 100) * 100 if raw_total > 0 else 0
    
    st.subheader("📊 สรุปงบประมาณ")
    
    # แสดงราคาคำนวณจริงแบบตัวเล็ก
    st.write(f"ราคารวมคำนวณจริง: {raw_total:,.2f} บาท")
    
    # แสดงราคาที่ปัดเศษแล้วแบบตัวหนาและชัดเจน
    st.info(f"### ราคาที่เสนอผู้ใช้ไฟ (ปัดเศษหลักร้อย): {final_billed:,.0f} บาท")

if __name__ == "__main__":
    main()