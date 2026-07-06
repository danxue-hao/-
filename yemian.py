import streamlit as st
# 单独引入外部AI逻辑文件，彻底分离前后端
from unils import generate_script

# 页面基础配置
st.set_page_config(page_title="视频脚本生成器")
st.title("🎬 视频脚本生成器")

# 侧边栏密钥输入
with st.sidebar:
    st.header("密钥设置")
    api_key = st.text_input("输入智谱API密钥", type="password")
    st.link_button("前往获取智谱密钥", "https://open.bigmodel.cn/user/key")

# 主页面输入项
subject = st.text_input("💡 请输入视频的主题", placeholder="例如：Sora模型")
video_length = st.number_input("⏱ 视频时长(单位：分钟)", min_value=0.1, step=0.1, value=0.1)
creativity = st.slider("✨ 创造力（数值越小内容越严谨）", min_value=0.0, max_value=1.0, step=0.1, value=0.2)

# 生成按钮逻辑
if st.button("生成脚本"):
    # 输入校验
    if not api_key:
        st.info("请先在左侧侧边栏填写智谱API密钥")
    elif not subject:
        st.info("请输入视频主题内容")
    elif video_length < 0.1:
        st.info("视频时长不能小于0.1分钟")
    else:
        # 加载等待动画
        with st.spinner("AI正在思考中，请稍等......"):
            try:
                # 调用独立的后端逻辑文件
                search_info, title, script = generate_script(subject, video_length, creativity, api_key)
                st.success("脚本生成完成！")
                st.subheader("🔥 短视频标题")
                st.write(title)
                st.subheader("📜 完整短视频脚本")
                st.write(script)
            except Exception as e:
                st.error(f"生成失败：{str(e)}")