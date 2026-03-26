import streamlit as st
st.title('Chon do uong')
with st.form('Order: '):
    drink = ('Truyen thong', 'Matcha', 'Trai cay')
    opts_d = st.selectbox('Chon do uong', drink)
    prices = {'Truyen thong': 20000, 'Matcha': 25000, 'Trai cay': 30000}
    price = prices[opts_d]
    opts_s = st.selectbox('Chon duong: ', ('Nau', 'Trang', 'Khong duong'))
    opts_t = st.selectbox('Chon thach: ', ('Rau cau', 'Nha dam', 'Khong'))
    slg = st.slider('So luong: ', 1, 10)
    total = price * slg
    bill = {'Loai do uong': opts_d,
            'Loai duong': opts_s,
            'Loai thach': opts_t,
            'So luong': slg,
            'Tong': f'{total} dong'}
    sub = st.form_submit_button('Xac nhan')
    if sub:
        st.divider()
        c1, c2 = st.columns(2)
        with c1:
            st.write('Ban da chon: ')
            for x, y in bill.items():
                st.write(x, y)
        with c2:
            p = f'''Dong vai nha pha che chuyen nghiep, nhan xet 50 - 100 tu ve gu cua khach
            Khach chon do uong {opts_d}, loai duong {opts_s}, loai thach {opts_t}.
            Dung thuat ngu than thien voi khach hang'''
            try:
                r = model.generate_content(p)
                st.info(r.text)
            except Exception as e: st.error('Loi AI: ' + str(e))
print_bill =  st.checkbox('In hoa don')
if sub and print_bill:
    ans = ''
    for x in bill:
        ans += str(x) + ' ' + str(bill[x]) + '\n'
        st.download_button('In hoa don', ans, 'Hoadon.txt')
