# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 20:44:50 2026

@author: Lenovo
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

st.title("📊 تحلیل آماری حوادث شغلی")

# ساخت داده (همون کد قبلی)
np.random.seed(42)
n = 200
df = pd.DataFrame({
    'تاریخ': [datetime(2023,1,1) + timedelta(days=np.random.randint(0,365)) for _ in range(n)],
    'دپارتمان': np.random.choice(['تولید','تعمیرات','انبار','اداری','حمل و نقل'], n),
    'نوع حادثه': np.random.choice(['سقوط','بریدگی','سوختگی','لغزیدن','برق گرفتگی'], n),
    'شدت': np.random.choice(['جزئی','متوسط','شدید'], n),
    'علت': np.random.choice(['بی احتیاطی','نقص تجهیزات','عدم استفاده PPE','آموزش ناکافی'], n),
})

# نمایش لیست (جدول)
st.subheader("📋 لیست حوادث ثبت شده")
st.dataframe(df)

# فرم فیلتر
st.subheader("🔍 فیلتر")
dept = st.selectbox("دپارتمان را انتخاب کن:", df['دپارتمان'].unique())
filtered = df[df['دپارتمان'] == dept]
st.write(f"تعداد حوادث در {dept}: **{len(filtered)}**")

# نمودار
st.subheader("📊 نمودار")
st.bar_chart(df['دپارتمان'].value_counts())