import streamlit as st

st.title("🎉 恭喜！我的第一个 Python 网页诞生了！")
st.write("我是完全不懂代码的小白，但我成功搭建了环境！")

# 做一个互动滑块
age = st.slider("你的心理年龄是几岁？", 0, 100, 18)
st.write(f"哇，原来你今年 {age} 岁！")

# 做一个放烟花的按钮
if st.button("点我庆祝一下"):
    st.balloons()