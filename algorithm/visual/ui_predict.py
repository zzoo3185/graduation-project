"""
AI文本检测模型 - 预测界面
使用 Streamlit 构建的文本预测UI
"""
import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path
import sys
import os
import time
import json

# 页面配置
st.set_page_config(
    page_title="AI文本检测 - 智能预测",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS样式
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@300;400;500;700&family=JetBrains+Mono:wght@400;500&display=swap');
    
    /* 全局样式 - 使用浅色背景 */
    .stApp {
        background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 50%, #f1f5f9 100%);
    }
    
    /* 侧边栏样式 */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e293b 0%, #334155 100%);
    }
    
    section[data-testid="stSidebar"] .stMarkdown {
        color: #f1f5f9 !important;
    }
    
    section[data-testid="stSidebar"] label {
        color: #e2e8f0 !important;
    }
    
    /* 标题样式 */
    .main-title {
        font-family: 'Noto Sans SC', sans-serif;
        font-size: 2.8rem;
        font-weight: 700;
        background: linear-gradient(135deg, #6366f1, #8b5cf6, #a855f7);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        padding: 1rem 0;
        margin-bottom: 0.5rem;
    }
    
    .sub-title {
        font-family: 'Noto Sans SC', sans-serif;
        text-align: center;
        color: #475569;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    
    /* 主区域文字颜色 */
    .stMarkdown, .stMarkdown p, .stMarkdown span {
        color: #1e293b !important;
    }
    
    h1, h2, h3, h4 {
        color: #1e293b !important;
    }
    
    /* 结果卡片 */
    .result-card {
        background: white;
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem 0;
        border: 2px solid transparent;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
    }
    
    .result-card.human {
        border-color: #10b981;
        background: linear-gradient(145deg, #ffffff, #ecfdf5);
    }
    
    .result-card.ai {
        border-color: #ef4444;
        background: linear-gradient(145deg, #ffffff, #fef2f2);
    }
    
    .result-label {
        font-family: 'Noto Sans SC', sans-serif;
        font-size: 1.8rem;
        font-weight: 700;
        margin-bottom: 1rem;
    }
    
    .result-label.human {
        color: #059669;
    }
    
    .result-label.ai {
        color: #dc2626;
    }
    
    /* 概率条 */
    .prob-bar-container {
        background: #e2e8f0;
        border-radius: 10px;
        height: 24px;
        overflow: hidden;
        margin: 0.5rem 0;
    }
    
    .prob-bar {
        height: 100%;
        border-radius: 10px;
        transition: width 0.5s ease;
    }
    
    .prob-bar.human {
        background: linear-gradient(90deg, #10b981, #34d399);
    }
    
    .prob-bar.ai {
        background: linear-gradient(90deg, #ef4444, #f87171);
    }
    
    /* 文本区域样式 */
    .stTextArea textarea {
        background: white !important;
        border: 2px solid #cbd5e1 !important;
        border-radius: 12px !important;
        color: #1e293b !important;
        font-family: 'Noto Sans SC', sans-serif !important;
        font-size: 1rem !important;
    }
    
    .stTextArea textarea:focus {
        border-color: #6366f1 !important;
        box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.2) !important;
    }
    
    .stTextArea textarea::placeholder {
        color: #94a3b8 !important;
    }
    
    /* 按钮样式 */
    .stButton > button {
        background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.75rem 2rem !important;
        font-size: 1.1rem !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 24px rgba(99, 102, 241, 0.4) !important;
    }
    
    /* 分隔线 */
    .divider {
        height: 2px;
        background: linear-gradient(90deg, transparent, #6366f1, transparent);
        margin: 2rem 0;
    }
    
    /* 模型选择卡片 - 侧边栏 */
    .model-card {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        padding: 1rem;
        border: 1px solid rgba(99, 102, 241, 0.3);
        margin-bottom: 0.5rem;
    }
    
    .model-card p {
        color: #cbd5e1 !important;
    }
    
    /* 历史记录 - 侧边栏 */
    .history-item {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 8px;
        padding: 0.75rem;
        margin: 0.5rem 0;
        border-left: 3px solid #6366f1;
    }
    
    .history-item span, .history-item p {
        color: #e2e8f0 !important;
    }
    
    /* 信息框样式 */
    .stAlert {
        background: white !important;
        color: #1e293b !important;
    }
    
    /* 数据框样式 */
    .stDataFrame {
        background: white;
    }
    
    /* 文件上传器 */
    .stFileUploader {
        background: white;
        border-radius: 12px;
        padding: 1rem;
    }
    
    /* 选择框 */
    .stSelectbox > div > div {
        background: white !important;
        color: #1e293b !important;
    }
    
    /* 隐藏Streamlit默认元素 */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stDeployButton {display: none;}
</style>
""", unsafe_allow_html=True)


def get_project_root():
    """获取项目根目录"""
    current_file = Path(__file__).resolve()
    for parent in current_file.parents:
        if (parent / "config" / "algorithm.json").exists():
            return parent
        if parent.name == "algorithm" and (parent / "config").exists():
            return parent
    return current_file.parent.parent


def add_project_paths():
    """添加项目路径到sys.path"""
    project_root = get_project_root()
    paths_to_add = [
        str(project_root),
        str(project_root / "train" / "script"),
        str(project_root / "template" / "train" / "script"),
        str(project_root / "tools"),
    ]
    for path in paths_to_add:
        if path not in sys.path and Path(path).exists():
            sys.path.insert(0, path)


@st.cache_resource
def load_bert_model(model_dir: Path):
    """加载BERT模型"""
    try:
        import torch
        from transformers import BertTokenizer, BertForSequenceClassification
        
        model = BertForSequenceClassification.from_pretrained(str(model_dir))
        tokenizer = BertTokenizer.from_pretrained(str(model_dir))
        
        device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        model = model.to(device)
        model.eval()
        
        return {
            'model': model,
            'tokenizer': tokenizer,
            'device': device,
            'type': 'bert'
        }
    except Exception as e:
        st.error(f"加载BERT模型失败: {e}")
        return None


@st.cache_resource
def load_tfidf_model(models_dir: Path):
    """加载TF-IDF模型"""
    try:
        import joblib
        
        model_path = models_dir / "tfidf_lr_model.joblib"
        vectorizer_path = models_dir / "tfidf_lr_vectorizer.joblib"
        
        if not model_path.exists() or not vectorizer_path.exists():
            return None
        
        model = joblib.load(model_path)
        vectorizer = joblib.load(vectorizer_path)
        
        return {
            'model': model,
            'vectorizer': vectorizer,
            'type': 'tfidf'
        }
    except Exception as e:
        st.error(f"加载TF-IDF模型失败: {e}")
        return None


def predict_bert(model_data, text, max_length=128):
    """使用BERT模型预测"""
    import torch
    
    model = model_data['model']
    tokenizer = model_data['tokenizer']
    device = model_data['device']
    
    encoding = tokenizer.encode_plus(
        text,
        add_special_tokens=True,
        max_length=max_length,
        padding='max_length',
        truncation=True,
        return_attention_mask=True,
        return_tensors='pt'
    )
    
    input_ids = encoding['input_ids'].to(device)
    attention_mask = encoding['attention_mask'].to(device)
    
    with torch.no_grad():
        outputs = model(input_ids=input_ids, attention_mask=attention_mask)
        logits = outputs.logits
        probabilities = torch.softmax(logits, dim=1)
        prediction = torch.argmax(logits, dim=1).item()
    
    proba = probabilities[0].cpu().numpy()
    
    return {
        'prediction': 'AI生成' if prediction == 1 else '人类撰写',
        'label': int(prediction),
        'probability': {
            'human': float(proba[0]),
            'ai': float(proba[1])
        }
    }


def predict_tfidf(model_data, text):
    """使用TF-IDF模型预测"""
    model = model_data['model']
    vectorizer = model_data['vectorizer']
    
    text_tfidf = vectorizer.transform([text])
    prediction = model.predict(text_tfidf)[0]
    proba = model.predict_proba(text_tfidf)[0]
    
    return {
        'prediction': 'AI生成' if prediction == 1 else '人类撰写',
        'label': int(prediction),
        'probability': {
            'human': float(proba[0]),
            'ai': float(proba[1])
        }
    }


def save_to_history(result, input_text, model_name):
    """保存预测结果到历史记录数据库"""
    try:
        from history_api import save_prediction_history
        
        # 构建结果字符串
        prediction_label = result['prediction']
        ai_prob = result['probability']['ai'] * 100
        human_prob = result['probability']['human'] * 100
        
        result_str = f"{prediction_label} (AI: {ai_prob:.2f}%, 人类: {human_prob:.2f}%)"
        
        # 构建详细注释
        comment = f"模型: {model_name} | 判断: {prediction_label}"
        
        # 保存到数据库
        success = save_prediction_history(
            input_data=input_text,
            result=result_str,
            comment=comment
        )
        
        return success
    except ImportError:
        st.warning("⚠️ 历史记录API未安装，跳过保存")
        return False
    except Exception as e:
        st.warning(f"⚠️ 保存历史记录失败: {e}")
        return False


def render_result(result, model_name):
    """渲染预测结果"""
    is_ai = result['label'] == 1
    
    ai_prob = result['probability']['ai']
    human_prob = result['probability']['human']
    
    # 使用 Streamlit 原生组件显示结果
    if is_ai:
        st.error("🤖 **AI生成文本**")
    else:
        st.success("👤 **人类撰写文本**")
    
    st.caption(f"使用 **{model_name}** 模型分析")
    
    st.markdown("---")
    
    # 显示概率
    st.markdown("#### 📊 检测概率")
    
    # 人类撰写概率
    st.markdown(f"**👤 人类撰写**: {human_prob*100:.2f}%")
    st.progress(human_prob)
    
    # AI生成概率
    st.markdown(f"**🤖 AI生成**: {ai_prob*100:.2f}%")
    st.progress(ai_prob)


def main():
    # 添加项目路径
    add_project_paths()
    
    # 获取项目路径
    project_root = get_project_root()
    models_dir = project_root / "train" / "models"
    
    # 如果在 template 目录下，使用 template 的 models 目录
    if not models_dir.exists():
        template_models = project_root / "template" / "train" / "models"
        if template_models.exists():
            models_dir = template_models
    
    # 标题
    st.markdown('<h1 class="main-title">🔮 AI文本智能检测</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-title">检测文本是由AI生成还是人类撰写</p>', unsafe_allow_html=True)
    
    # 初始化session state
    if 'history' not in st.session_state:
        st.session_state.history = []
    if 'input_text' not in st.session_state:
        st.session_state.input_text = ""
    if 'current_result' not in st.session_state:
        st.session_state.current_result = None
    if 'save_to_db' not in st.session_state:
        st.session_state.save_to_db = True
    
    # 侧边栏 - 模型选择和设置
    with st.sidebar:
        st.markdown("### ⚙️ 模型设置")
        
        # 检测可用模型
        available_models = {}
        
        # 检查 BERT 模型
        bert_model_dir = models_dir / "bert_classifier_model"
        if bert_model_dir.exists():
            available_models['BERT Classifier'] = {
                'type': 'bert',
                'path': bert_model_dir,
                'description': '基于BERT的深度学习模型，准确率高'
            }
        
        # 检查 TF-IDF 模型
        tfidf_model_path = models_dir / "tfidf_lr_model.joblib"
        if tfidf_model_path.exists():
            available_models['TF-IDF + LR'] = {
                'type': 'tfidf',
                'path': models_dir,
                'description': '基于TF-IDF的传统机器学习模型，速度快'
            }
        
        if not available_models:
            st.error("❌ 未找到可用模型")
            st.info("请先训练模型后再使用预测功能")
            st.code(f"模型目录: {models_dir}")
            return
        
        # 模型选择
        selected_model_name = st.selectbox(
            "选择预测模型",
            list(available_models.keys()),
            index=0
        )
        
        selected_model_info = available_models[selected_model_name]
        
        st.markdown(f"""
        <div class="model-card">
            <p style="color: #94a3b8; font-size: 0.9rem; margin: 0;">
                {selected_model_info['description']}
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # 高级设置
        with st.expander("🔧 高级设置"):
            if selected_model_info['type'] == 'bert':
                max_length = st.slider("最大序列长度", 64, 512, 128, 32)
            else:
                max_length = 128
            
            show_confidence = st.checkbox("显示置信度详情", value=True)
            
            st.session_state.save_to_db = st.checkbox(
                "保存到历史记录数据库", 
                value=st.session_state.save_to_db,
                help="将预测结果保存到数据库中"
            )
        
        st.markdown("---")
        
        # 历史记录
        st.markdown("### 📜 预测历史")
        if st.session_state.history:
            for i, item in enumerate(reversed(st.session_state.history[-5:])):
                result_icon = "🤖" if item['label'] == 1 else "👤"
                text_preview = item['text'][:30] + "..." if len(item['text']) > 30 else item['text']
                prob = item['probability']['ai'] * 100 if item['label'] == 1 else item['probability']['human'] * 100
                
                st.markdown(f"""
                <div class="history-item">
                    <span style="color: #f1f5f9;">{result_icon} {item['prediction']}</span>
                    <span style="color: #6366f1; font-size: 0.8rem;"> ({prob:.1f}%)</span>
                    <p style="color: #64748b; font-size: 0.8rem; margin: 0.25rem 0 0 0;">
                        {text_preview}
                    </p>
                </div>
                """, unsafe_allow_html=True)
            
            if st.button("🗑️ 清空历史"):
                st.session_state.history = []
                st.rerun()
        else:
            st.info("暂无预测历史")
    
    # 主区域 - 文本输入和预测
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### ✍️ 输入文本")
        
        # 示例文本按钮（放在文本框上方）
        col_btn1, col_btn2, col_btn3 = st.columns(3)
        with col_btn1:
            if st.button("📝 示例: 人类文本"):
                st.session_state.input_text = """今天天气真好，阳光明媚，我和朋友去公园散步。看到很多小朋友在放风筝，有的风筝飞得特别高，感觉心情也跟着飞扬起来了。"""
        with col_btn2:
            if st.button("🤖 示例: AI文本"):
                st.session_state.input_text = """人工智能技术的发展正在深刻改变我们的生活方式。从智能手机助手到自动驾驶汽车，AI应用已经渗透到我们日常生活的方方面面。这项技术不仅提高了生产效率，还为医疗、教育等领域带来了革命性的变化。"""
        with col_btn3:
            if st.button("🗑️ 清空文本"):
                st.session_state.input_text = ""
        
        # 文本输入区域 - 使用 session_state 中的值
        input_text = st.text_area(
            "请输入要检测的文本",
            value=st.session_state.input_text,
            height=200,
            placeholder="在此粘贴或输入您想要检测的文本...\n\n支持中文和英文文本。",
            label_visibility="collapsed",
            key="text_input"
        )
        
        # 更新 session_state（保持文本框和状态同步）
        st.session_state.input_text = input_text
        
        # 文本统计
        if input_text:
            char_count = len(input_text)
            word_count = len(input_text.split())
            st.markdown(f"""
            <p style="color: #475569; font-size: 0.85rem;">
                📊 字符数: {char_count} | 词数(空格分隔): {word_count}
            </p>
            """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("### 🎯 预测结果")
        
        # 预测按钮
        predict_clicked = st.button("🔍 开始检测", use_container_width=True, type="primary")
        
        if predict_clicked and input_text.strip():
            with st.spinner("🔄 正在分析文本..."):
                # 加载模型
                if selected_model_info['type'] == 'bert':
                    model_data = load_bert_model(selected_model_info['path'])
                    if model_data:
                        start_time = time.time()
                        result = predict_bert(model_data, input_text, max_length)
                        elapsed_time = time.time() - start_time
                else:
                    model_data = load_tfidf_model(selected_model_info['path'])
                    if model_data:
                        start_time = time.time()
                        result = predict_tfidf(model_data, input_text)
                        elapsed_time = time.time() - start_time
                
                if model_data:
                    # 保存结果到 session_state
                    result['text'] = input_text
                    result['model'] = selected_model_name
                    result['elapsed_time'] = elapsed_time
                    st.session_state.current_result = result
                    st.session_state.history.append(result)
                    
                    # 保存到数据库（如果启用）
                    if st.session_state.save_to_db:
                        save_success = save_to_history(result, input_text, selected_model_name)
                        if save_success:
                            st.success("✅ 已保存到历史记录数据库", icon="💾")
                else:
                    st.error("❌ 模型加载失败")
                    st.session_state.current_result = None
        
        elif predict_clicked:
            st.warning("⚠️ 请先输入文本")
            st.session_state.current_result = None
        
        # 在 spinner 外部渲染结果
        if st.session_state.current_result:
            result = st.session_state.current_result
            render_result(result, result['model'])
            
            # 显示耗时
            st.markdown(f"""
            <p style="color: #475569; font-size: 0.85rem; text-align: center;">
                ⏱️ 分析耗时: {result['elapsed_time']*1000:.1f} ms
            </p>
            """, unsafe_allow_html=True)
    
    # 分隔线
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # 批量预测功能
    st.markdown("## 📁 批量预测")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        uploaded_file = st.file_uploader(
            "上传CSV文件进行批量预测",
            type=['csv'],
            help="CSV文件需包含一列文本数据"
        )
        
        if uploaded_file:
            try:
                df = pd.read_csv(uploaded_file)
                st.success(f"✅ 成功加载 {len(df)} 条数据")
                
                # 选择文本列
                text_column = st.selectbox(
                    "选择文本列",
                    df.columns.tolist()
                )
                
                # 预览数据
                st.markdown("**数据预览:**")
                st.dataframe(df.head(5), use_container_width=True)
                
                # 批量保存选项
                save_batch = st.checkbox(
                    "保存批量预测结果到数据库", 
                    value=False,
                    help="将批量预测的每条结果都保存到数据库（可能较慢）"
                )
                
                if st.button("🚀 开始批量预测", use_container_width=True):
                    with st.spinner("🔄 正在批量预测..."):
                        # 加载模型
                        if selected_model_info['type'] == 'bert':
                            model_data = load_bert_model(selected_model_info['path'])
                        else:
                            model_data = load_tfidf_model(selected_model_info['path'])
                        
                        if model_data:
                            results = []
                            full_results = []  # 保存完整结果用于数据库
                            progress_bar = st.progress(0)
                            
                            texts = df[text_column].astype(str).tolist()
                            
                            for i, text in enumerate(texts):
                                if selected_model_info['type'] == 'bert':
                                    result = predict_bert(model_data, text, max_length)
                                else:
                                    result = predict_tfidf(model_data, text)
                                
                                # 保存到显示列表
                                results.append({
                                    '文本': text[:100] + '...' if len(text) > 100 else text,
                                    '预测结果': result['prediction'],
                                    '人类概率': f"{result['probability']['human']*100:.2f}%",
                                    'AI概率': f"{result['probability']['ai']*100:.2f}%"
                                })
                                
                                # 保存完整结果
                                full_results.append({
                                    'text': text,
                                    'result': result
                                })
                                
                                progress_bar.progress((i + 1) / len(texts))
                            
                            # 显示结果
                            results_df = pd.DataFrame(results)
                            st.success(f"✅ 批量预测完成!")
                            
                            # 统计
                            ai_count = sum(1 for r in results if r['预测结果'] == 'AI生成')
                            human_count = len(results) - ai_count
                            
                            col_stat1, col_stat2 = st.columns(2)
                            with col_stat1:
                                st.metric("🤖 AI生成", ai_count, f"{ai_count/len(results)*100:.1f}%")
                            with col_stat2:
                                st.metric("👤 人类撰写", human_count, f"{human_count/len(results)*100:.1f}%")
                            
                            st.dataframe(results_df, use_container_width=True)
                            
                            # 保存到数据库
                            if save_batch and st.session_state.save_to_db:
                                with st.spinner("💾 正在保存到数据库..."):
                                    saved_count = 0
                                    for item in full_results:
                                        success = save_to_history(
                                            item['result'], 
                                            item['text'], 
                                            selected_model_name
                                        )
                                        if success:
                                            saved_count += 1
                                    
                                    if saved_count > 0:
                                        st.success(f"✅ 已保存 {saved_count}/{len(full_results)} 条记录到数据库", icon="💾")
                            
                            # 下载结果
                            csv = results_df.to_csv(index=False, encoding='utf-8-sig')
                            st.download_button(
                                label="📥 下载预测结果",
                                data=csv,
                                file_name="prediction_results.csv",
                                mime="text/csv"
                            )
                        else:
                            st.error("❌ 模型加载失败")
            except Exception as e:
                st.error(f"❌ 文件读取失败: {e}")
    
    with col2:
        st.markdown("""
        ### 📖 使用说明
        
        1. **单文本检测**: 在左侧文本框输入文本，点击"开始检测"按钮
        2. **批量检测**: 上传包含文本的CSV文件，选择文本列后点击"开始批量预测"
        
        ### 🎯 模型说明
        
        - **BERT Classifier**: 基于预训练BERT的深度学习模型
          - 优点: 准确率高，对复杂语义理解更好
          - 缺点: 预测速度较慢
        
        - **TF-IDF + LR**: 基于TF-IDF特征的逻辑回归模型
          - 优点: 预测速度快，资源消耗少
          - 缺点: 准确率相对较低
        
        ### ⚠️ 注意事项
        
        - 检测结果仅供参考，不能作为判断文本来源的唯一依据
        - 建议使用至少50字以上的文本获得更准确的结果
        - 混合文本(人类编辑AI生成的内容)可能导致不准确的结果
        """)
    
    # 页脚
    st.markdown("---")
    st.markdown(
        "<p style='text-align: center; color: #475569;'>AI文本检测系统 | 智能预测 v1.0</p>",
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()
