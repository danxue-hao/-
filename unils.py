from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

def generate_script(subject, video_length, creativity, api_key):
    # 标题提示词
    title_template = ChatPromptTemplate.from_messages([
        ("human", "请为'{subject}'这个主题的短视频生成一个吸引人的标题")
    ])
    # 脚本提示词
    script_template = ChatPromptTemplate.from_messages([
        ("human",
         """你是一位短视频博主，围绕给定标题写短视频脚本。
视频标题：{title}
视频时长：{duration}分钟
要求：
1. 结构严格分成【开头，中间，结尾】三段；
2. 开头3秒抓住观众眼球，中间讲清晰干货，结尾引导点赞互动；
3. 语言轻松接地气，符合年轻人观看习惯。""")
    ])

    # 智谱GLM配置
    model = ChatOpenAI(
        openai_api_key=api_key,
        openai_api_base="https://open.bigmodel.cn/api/paas/v4/",
        model="glm-4",
        temperature=creativity,
        timeout=120
    )

    title_chain = title_template | model
    script_chain = script_template | model

    title = title_chain.invoke({"subject": subject}).content
    script = script_chain.invoke({
        "title": title,
        "duration": video_length
    }).content

    return "", title, script