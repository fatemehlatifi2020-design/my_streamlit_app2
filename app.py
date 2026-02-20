
import streamlit as st
import pandas as pd
import numpy as npx
st.title("خانه")
st.write("به وبسایت رسمی دانشگاه خوش آمدید ")
st.sidebar.title("منو")
page=st.sidebar.selectbox("صفحه مورد نظر خود را انتخاب کنید",(("خانه"),("اساتید "),("کارمندان"),("دانشجویان")))
if page=="خانه":
    st.title("روز دانشجو مبارک")
    st.write("اخبار دانشگاه ")
elif page=="اساتید":
    st.title("نام استاد")
    st.write("دکترمحسنی:دکترای مهندسی عمران","دکتر محمدی: دکترای مهندسی برق", "دکتر شریفی: دکترای مهندسی عمران")
elif page=="کارمندان":
    st.title("نام کارمند")
    st.write("خانم اکبری: کارشناس آی تی",
              "آقای امیری:مسیول کتابخانه",
                "خانم مظلوم :واحد مالی", 
                "آقای فرخنده:کارشناس آموزش")
     
elif page=="دانشجویان":
    st.number_input("شماره دانشجویی:",min_value=400101, max_value=440999)





