"""
AI文本检测模型 - 数据与评估结果展示
使用 Streamlit 构建的可视化界面
"""
import streamlit as st
import pandas as pd
from pathlib import Path

# 页面配置
st.set_page_config(
    page_title="AI文本检测 - 模型评估",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS样式
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@300;400;500;700&family=JetBrains+Mono:wght@400;500&display=swap');
    
    /* 主题色彩 */
    :root {
        --primary: #6366f1;
        --primary-light: #818cf8;
        --secondary: #10b981;
        --accent: #f59e0b;
    }
    
    /* 全局样式 - 浅色背景 */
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
    
    /* 主区域文字颜色 */
    .stMarkdown, .stMarkdown p, .stMarkdown span {
        color: #1e293b !important;
    }
    
    h1, h2, h3, h4 {
        color: #1e293b !important;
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
        color: #475569 !important;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    
    /* 指标卡片 */
    .metric-card {
        background: white;
        border-radius: 16px;
        padding: 1.5rem;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 24px rgba(0, 0, 0, 0.08);
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-4px);
        border-color: rgba(99, 102, 241, 0.5);
        box-shadow: 0 8px 32px rgba(99, 102, 241, 0.15);
    }
    
    .metric-value {
        font-family: 'JetBrains Mono', monospace;
        font-size: 2.2rem;
        font-weight: 700;
        color: #6366f1;
    }
    
    .metric-label {
        font-family: 'Noto Sans SC', sans-serif;
        color: #64748b !important;
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* 模型标签 */
    .model-tag-bert {
        background: linear-gradient(135deg, #6366f1, #8b5cf6);
        color: white;
        padding: 0.5rem 1.2rem;
        border-radius: 20px;
        font-weight: 600;
        display: inline-block;
        margin-bottom: 1rem;
    }
    
    .model-tag-tfidf {
        background: linear-gradient(135deg, #10b981, #34d399);
        color: white;
        padding: 0.5rem 1.2rem;
        border-radius: 20px;
        font-weight: 600;
        display: inline-block;
        margin-bottom: 1rem;
    }
    
    /* 分隔线 */
    .divider {
        height: 2px;
        background: linear-gradient(90deg, transparent, #6366f1, transparent);
        margin: 2rem 0;
    }
    
    /* 图片容器 */
    .image-container {
        background: white;
        border-radius: 12px;
        padding: 1rem;
        border: 1px solid #e2e8f0;
    }
    
    /* 选项卡样式 */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: white;
        padding: 0.5rem;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: transparent;
        border-radius: 8px;
        color: #64748b;
        padding: 0.5rem 1.5rem;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #6366f1, #8b5cf6);
        color: white !important;
    }
    
    /* 数据框样式 */
    .stDataFrame {
        background: white;
        border-radius: 12px;
    }
    
    /* 信息框样式 */
    .stAlert {
        background: white !important;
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
    # 向上查找直到找到 config 目录
    for parent in current_file.parents:
        if (parent / "config" / "algorithm.json").exists():
            return parent
        if parent.name == "algorithm" and (parent / "config").exists():
            return parent
    # 默认返回 visual 的父目录
    return current_file.parent.parent


def load_metrics(eval_dir: Path):
    """加载模型指标"""
    metrics = {}
    
    # 遍历目录查找所有 metrics.csv 文件
    if eval_dir.exists():
        for csv_file in eval_dir.glob("*_metrics.csv"):
            model_name = csv_file.stem.replace("_metrics", "")
            df = pd.read_csv(csv_file)
            metrics[model_name] = df.iloc[0].to_dict()
    
    return metrics


def get_available_images(eval_dir: Path):
    """获取可用的图片文件"""
    images = {}
    
    image_types = {
        'evaluation_summary': '评估汇总',
        'confusion_matrix': '混淆矩阵',
        'roc_curve': 'ROC曲线',
        'probability_distribution': '概率分布',
        'training_curves': '训练曲线',
        'feature_importance': '特征重要性'
    }
    
    if eval_dir.exists():
        # 获取所有模型名称
        model_names = set()
        for png_file in eval_dir.glob("*.png"):
            for img_type in image_types.keys():
                if img_type in png_file.stem:
                    model_name = png_file.stem.replace(f"_{img_type}", "")
                    model_names.add(model_name)
        
        # 为每个模型获取图片
        for model in model_names:
            images[model] = {}
            for img_type, img_name in image_types.items():
                img_path = eval_dir / f"{model}_{img_type}.png"
                if img_path.exists():
                    images[model][img_type] = {
                        'path': img_path,
                        'name': img_name
                    }
    
    return images


def render_metric_card(value, label, color="#6366f1"):
    """渲染指标卡片"""
    if isinstance(value, float):
        if value < 1:
            display_value = f"{value * 100:.2f}%"
        else:
            display_value = f"{value:.2f}s"
    else:
        display_value = str(value)
    
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value" style="color: {color};">{display_value}</div>
        <div class="metric-label">{label}</div>
    </div>
    """, unsafe_allow_html=True)


def get_model_display_name(model_key):
    """获取模型显示名称"""
    name_mapping = {
        'bert_classifier': 'BERT Classifier',
        'tfidf_lr': 'TF-IDF + LR',
        'tfidf_logistic_regression': 'TF-IDF + LR'
    }
    return name_mapping.get(model_key, model_key)


def get_model_color(model_key, variant='primary'):
    """获取模型对应的颜色"""
    colors = {
        'bert_classifier': {
            'primary': '#6366f1',
            'secondary': '#8b5cf6',
            'tertiary': '#a78bfa',
            'quaternary': '#c4b5fd'
        },
        'tfidf_lr': {
            'primary': '#10b981',
            'secondary': '#34d399',
            'tertiary': '#6ee7b7',
            'quaternary': '#a7f3d0'
        }
    }
    default_colors = {
        'primary': '#f59e0b',
        'secondary': '#fbbf24',
        'tertiary': '#fcd34d',
        'quaternary': '#fde68a'
    }
    return colors.get(model_key, default_colors).get(variant, '#6366f1')


def main():
    # 获取项目路径
    project_root = get_project_root()
    eval_dir = project_root / "runs" / "eval"
    
    # 检查 eval_dir 是否有指标文件，如果没有则使用 template
    has_metrics = False
    if eval_dir.exists():
        # 检查是否有 CSV 文件
        csv_files = list(eval_dir.glob("*_metrics.csv"))
        has_metrics = len(csv_files) > 0
    
    # 如果没有指标文件，使用 template 目录
    if not has_metrics:
        template_eval = project_root / "template" / "runs" / "eval"
        if template_eval.exists():
            eval_dir = template_eval
    
    # 标题
    st.markdown('<h1 class="main-title">🤖 AI文本检测模型评估</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-title">模型性能分析与可视化展示</p>', unsafe_allow_html=True)
    
    # 加载数据
    metrics = load_metrics(eval_dir)
    images = get_available_images(eval_dir)
    
    # 获取可用模型列表
    available_models = list(metrics.keys()) if metrics else []
    model_display_names = [get_model_display_name(m) for m in available_models]
    
    # 侧边栏
    with st.sidebar:
        st.markdown("### 📁 数据目录")
        st.code(str(eval_dir), language=None)
        
        st.markdown("---")
        st.markdown("### 🎯 模型选择")
        if available_models:
            selected_display_names = st.multiselect(
                "选择要展示的模型",
                model_display_names,
                default=model_display_names
            )
            # 转换回模型key
            selected_models = [available_models[model_display_names.index(n)] for n in selected_display_names]
        else:
            selected_models = []
            st.warning("未找到可用模型")
        
        st.markdown("---")
        st.markdown("### 📊 图表类型")
        chart_types = st.multiselect(
            "选择要展示的图表",
            ["评估汇总", "混淆矩阵", "ROC曲线", "概率分布", "训练曲线", "特征重要性"],
            default=["评估汇总", "混淆矩阵", "ROC曲线"]
        )
    
    # 检查目录是否存在
    if not eval_dir.exists():
        st.error(f"❌ 评估目录不存在: {eval_dir}")
        st.info("请先运行模型训练和评估，生成评估结果文件。")
        return
    
    if not metrics:
        st.warning("⚠️ 未找到模型指标文件")
        return
    
    # 分隔线
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # ========== 指标对比部分 ==========
    st.markdown("## 📈 模型性能指标对比")
    
    # 根据选中的模型数量创建列布局
    if selected_models:
        cols = st.columns(len(selected_models))
        
        for idx, model_key in enumerate(selected_models):
            if model_key in metrics:
                with cols[idx]:
                    display_name = get_model_display_name(model_key)
                    color = get_model_color(model_key)
                    
                    st.markdown(
                        f'<div style="background: linear-gradient(135deg, {color}, {get_model_color(model_key, "secondary")}); '
                        f'color: white; padding: 0.5rem 1.2rem; border-radius: 20px; font-weight: 600; '
                        f'display: inline-block; margin-bottom: 1rem;">🧠 {display_name}</div>',
                        unsafe_allow_html=True
                    )
                    
                    m = metrics[model_key]
                    c1, c2 = st.columns(2)
                    with c1:
                        render_metric_card(m.get('accuracy', 0), "准确率", get_model_color(model_key, 'primary'))
                        st.markdown("<br>", unsafe_allow_html=True)
                        render_metric_card(m.get('recall', 0), "召回率", get_model_color(model_key, 'tertiary'))
                    with c2:
                        render_metric_card(m.get('precision', 0), "精确率", get_model_color(model_key, 'secondary'))
                        st.markdown("<br>", unsafe_allow_html=True)
                        render_metric_card(m.get('f1_score', 0), "F1分数", get_model_color(model_key, 'quaternary'))
                    
                    st.markdown("<br>", unsafe_allow_html=True)
                    training_time = m.get('training_time', 0)
                    if training_time > 60:
                        st.info(f"⏱️ 训练时间: **{training_time:.2f}** 秒 ({training_time/60:.1f} 分钟)")
                    else:
                        st.info(f"⏱️ 训练时间: **{training_time:.2f}** 秒")
    
    # 分隔线
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # ========== 指标对比表格 ==========
    st.markdown("## 📋 详细指标对比表")
    
    comparison_data = []
    for model_key in selected_models:
        if model_key in metrics:
            m = metrics[model_key]
            comparison_data.append({
                '模型': get_model_display_name(model_key),
                '准确率': f"{m.get('accuracy', 0)*100:.2f}%",
                '精确率': f"{m.get('precision', 0)*100:.2f}%",
                '召回率': f"{m.get('recall', 0)*100:.2f}%",
                'F1分数': f"{m.get('f1_score', 0)*100:.2f}%",
                '训练时间': f"{m.get('training_time', 0):.2f}s"
            })
    
    if comparison_data:
        df_comparison = pd.DataFrame(comparison_data)
        st.dataframe(
            df_comparison,
            use_container_width=True,
            hide_index=True
        )
    
    # 分隔线
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # ========== 可视化图表部分 ==========
    st.markdown("## 🎨 可视化图表")
    
    # 图表类型映射
    chart_type_mapping = {
        "评估汇总": "evaluation_summary",
        "混淆矩阵": "confusion_matrix",
        "ROC曲线": "roc_curve",
        "概率分布": "probability_distribution",
        "训练曲线": "training_curves",
        "特征重要性": "feature_importance"
    }
    
    # 使用选项卡展示不同类型的图表
    if chart_types and selected_models:
        tabs = st.tabs(chart_types)
        
        for i, chart_name in enumerate(chart_types):
            with tabs[i]:
                chart_key = chart_type_mapping.get(chart_name)
                cols = st.columns(len(selected_models))
                
                for idx, model_key in enumerate(selected_models):
                    with cols[idx]:
                        st.markdown(f"#### 🧠 {get_model_display_name(model_key)}")
                        if chart_key in images.get(model_key, {}):
                            img_info = images[model_key][chart_key]
                            st.image(str(img_info['path']), use_container_width=True)
                        else:
                            st.info(f"暂无 {chart_name} 图表")
    
    # 分隔线
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # ========== 模型分析总结 ==========
    st.markdown("## 💡 模型分析总结")
    
    if len(selected_models) >= 2 and all(m in metrics for m in selected_models):
        # 找出各项指标最佳的模型
        best_accuracy = max(selected_models, key=lambda m: metrics[m].get('accuracy', 0))
        best_f1 = max(selected_models, key=lambda m: metrics[m].get('f1_score', 0))
        fastest = min(selected_models, key=lambda m: metrics[m].get('training_time', float('inf')))
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("### 🏆 最佳准确率")
            st.success(f"**{get_model_display_name(best_accuracy)}**\n\n{metrics[best_accuracy].get('accuracy', 0)*100:.2f}%")
        
        with col2:
            st.markdown("### ⚡ 最快训练")
            st.success(f"**{get_model_display_name(fastest)}**\n\n{metrics[fastest].get('training_time', 0):.2f}s")
        
        with col3:
            st.markdown("### 🎯 最佳F1")
            st.success(f"**{get_model_display_name(best_f1)}**\n\n{metrics[best_f1].get('f1_score', 0)*100:.2f}%")
        
        # 详细分析
        st.markdown("### 📝 分析建议")
        
        # 计算准确率差异
        accuracies = [(m, metrics[m].get('accuracy', 0)) for m in selected_models]
        accuracies.sort(key=lambda x: x[1], reverse=True)
        
        analysis_lines = ["**模型对比分析：**\n"]
        for i, (m, acc) in enumerate(accuracies):
            rank = "🥇" if i == 0 else "🥈" if i == 1 else "🥉" if i == 2 else f"{i+1}."
            analysis_lines.append(f"- {rank} **{get_model_display_name(m)}**: 准确率 {acc*100:.2f}%, F1 {metrics[m].get('f1_score', 0)*100:.2f}%")
        
        analysis_lines.append("\n**使用建议：**")
        analysis_lines.append(f"- 如果追求 **最高精度**，推荐使用 **{get_model_display_name(best_accuracy)}**")
        analysis_lines.append(f"- 如果需要 **快速部署** 或资源有限，推荐使用 **{get_model_display_name(fastest)}**")
        
        st.markdown("\n".join(analysis_lines))
    
    elif len(selected_models) == 1:
        model_key = selected_models[0]
        m = metrics[model_key]
        st.info(f"""
        **{get_model_display_name(model_key)} 模型性能：**
        - 准确率: {m.get('accuracy', 0)*100:.2f}%
        - 精确率: {m.get('precision', 0)*100:.2f}%
        - 召回率: {m.get('recall', 0)*100:.2f}%
        - F1分数: {m.get('f1_score', 0)*100:.2f}%
        - 训练时间: {m.get('training_time', 0):.2f}s
        """)
    
    # 页脚
    st.markdown("---")
    st.markdown(
        "<p style='text-align: center; color: #475569;'>AI文本检测系统 | 模型评估展示 v1.0</p>",
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()
