#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
重新生成评估摘要图表（不需要重新训练）
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl

# 设置中文字体
mpl.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
mpl.rcParams['axes.unicode_minus'] = False

def read_metrics(csv_path):
    """从CSV文件读取评估指标"""
    df = pd.read_csv(csv_path)
    # CSV是单行格式，列名即指标名
    return {
        'accuracy': df['accuracy'].values[0],
        'precision': df['precision'].values[0],
        'recall': df['recall'].values[0],
        'f1_score': df['f1_score'].values[0]
    }

def plot_evaluation_summary_tfidf():
    """为TF-IDF模型重新生成评估摘要图"""
    metrics_path = r"H:\real\BB03158\algorithm\template\runs\eval\tfidf_lr_metrics.csv"
    output_path = r"H:\real\BB03158\algorithm\template\runs\eval\tfidf_lr_evaluation_summary.png"

    print("📊 生成 TF-IDF 评估摘要图...")

    metrics = read_metrics(metrics_path)

    fig, axes = plt.subplots(2, 2, figsize=(16, 12))

    # 子图1: 性能指标雷达图
    metrics_names = ['准确率', '精确率', '召回率', 'F1分数']
    metrics_values = [
        metrics['accuracy'],
        metrics['precision'],
        metrics['recall'],
        metrics['f1_score']
    ]

    angles = np.linspace(0, 2 * np.pi, len(metrics_names), endpoint=False).tolist()
    radar_values = metrics_values + metrics_values[:1]
    angles += angles[:1]

    ax = plt.subplot(2, 2, 1, projection='polar')
    ax.plot(angles, radar_values, 'o-', linewidth=2, color='#3498db')
    ax.fill(angles, radar_values, alpha=0.25, color='#3498db')
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(metrics_names, fontsize=11)
    ax.set_ylim(0, 1)
    ax.set_title('性能指标雷达图', fontsize=13, fontweight='bold', pad=20)
    ax.grid(True)

    # 子图2: 性能指标柱状图
    ax = axes[0, 1]
    colors = ['#3498db', '#2ecc71', '#f39c12', '#e74c3c']
    bars = ax.bar(metrics_names, metrics_values, color=colors, alpha=0.7, edgecolor='black')
    ax.set_ylabel('分数', fontsize=12)
    ax.set_title('性能指标对比', fontsize=13, fontweight='bold')
    ax.set_ylim(0, 1.1)
    ax.grid(True, alpha=0.3, axis='y')

    for bar, value in zip(bars, metrics_values):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
               f'{value:.4f}',
               ha='center', va='bottom', fontsize=10, fontweight='bold')

    # 子图3: 模型信息
    ax = axes[1, 0]
    ax.axis('off')
    info_text = f"""
    🤖 TF-IDF + 逻辑回归模型

    📊 性能指标:
    • 准确率: {metrics['accuracy']:.4f}
    • 精确率: {metrics['precision']:.4f}
    • 召回率: {metrics['recall']:.4f}
    • F1分数: {metrics['f1_score']:.4f}

    ⚙️  模型参数:
    • 最大特征数: 5000
    • N-gram范围: (1, 2)
    • 正则化参数 C: 1.0
    """
    ax.text(0.1, 0.5, info_text, transform=ax.transAxes,
           fontsize=12, verticalalignment='center',
           bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

    # 子图4: 性能总结
    ax = axes[1, 1]
    ax.axis('off')

    if metrics['accuracy'] >= 0.9:
        performance_level = "优秀 ⭐⭐⭐⭐⭐"
    elif metrics['accuracy'] >= 0.8:
        performance_level = "良好 ⭐⭐⭐⭐"
    elif metrics['accuracy'] >= 0.7:
        performance_level = "中等 ⭐⭐⭐"
    else:
        performance_level = "需改进 ⭐⭐"

    summary_text = f"""
    📈 模型评估总结

    性能等级: {performance_level}

    优势:
    • 模型训练快速
    • 内存占用小
    • 推理速度快

    适用场景:
    • 实时检测系统
    • 资源受限环境
    • 快速原型验证
    """
    ax.text(0.1, 0.5, summary_text, transform=ax.transAxes,
           fontsize=12, verticalalignment='center',
           bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.5))

    plt.suptitle('TF-IDF + 逻辑回归 - 综合评估报告',
                fontsize=16, fontweight='bold', y=0.98)
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"   ✅ TF-IDF 评估摘要: {output_path}")

def plot_evaluation_summary_bert():
    """为BERT模型重新生成评估摘要图"""
    metrics_path = r"H:\real\BB03158\algorithm\template\runs\eval\bert_classifier_metrics.csv"
    output_path = r"H:\real\BB03158\algorithm\template\runs\eval\bert_classifier_evaluation_summary.png"

    print("📊 生成 BERT 评估摘要图...")

    metrics = read_metrics(metrics_path)

    fig, axes = plt.subplots(2, 2, figsize=(16, 12))

    # 子图1: 性能指标雷达图
    metrics_names = ['准确率', '精确率', '召回率', 'F1分数']
    metrics_values = [
        metrics['accuracy'],
        metrics['precision'],
        metrics['recall'],
        metrics['f1_score']
    ]

    angles = np.linspace(0, 2 * np.pi, len(metrics_names), endpoint=False).tolist()
    radar_values = metrics_values + metrics_values[:1]
    angles += angles[:1]

    ax = plt.subplot(2, 2, 1, projection='polar')
    ax.plot(angles, radar_values, 'o-', linewidth=2, color='#9b59b6')
    ax.fill(angles, radar_values, alpha=0.25, color='#9b59b6')
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(metrics_names, fontsize=11)
    ax.set_ylim(0, 1)
    ax.set_title('性能指标雷达图', fontsize=13, fontweight='bold', pad=20)
    ax.grid(True)

    # 子图2: 性能指标柱状图
    ax = axes[0, 1]
    colors = ['#9b59b6', '#3498db', '#2ecc71', '#f39c12']
    bars = ax.bar(metrics_names, metrics_values, color=colors, alpha=0.7, edgecolor='black')
    ax.set_ylabel('分数', fontsize=12)
    ax.set_title('性能指标对比', fontsize=13, fontweight='bold')
    ax.set_ylim(0, 1.1)
    ax.grid(True, alpha=0.3, axis='y')

    for bar, value in zip(bars, metrics_values):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
               f'{value:.4f}',
               ha='center', va='bottom', fontsize=10, fontweight='bold')

    # 子图3: 模型信息
    ax = axes[1, 0]
    ax.axis('off')
    info_text = f"""
    🤖 BERT 分类器

    📊 性能指标:
    • 准确率: {metrics['accuracy']:.4f}
    • 精确率: {metrics['precision']:.4f}
    • 召回率: {metrics['recall']:.4f}
    • F1分数: {metrics['f1_score']:.4f}

    ⚙️  模型参数:
    • 预训练模型: bert-base-chinese
    • 最大序列长度: 512
    • 批次大小: 16
    """
    ax.text(0.1, 0.5, info_text, transform=ax.transAxes,
           fontsize=12, verticalalignment='center',
           bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

    # 子图4: 性能总结
    ax = axes[1, 1]
    ax.axis('off')

    if metrics['accuracy'] >= 0.9:
        performance_level = "优秀 ⭐⭐⭐⭐⭐"
    elif metrics['accuracy'] >= 0.8:
        performance_level = "良好 ⭐⭐⭐⭐"
    elif metrics['accuracy'] >= 0.7:
        performance_level = "中等 ⭐⭐⭐"
    else:
        performance_level = "需改进 ⭐⭐"

    summary_text = f"""
    📈 模型评估总结

    性能等级: {performance_level}

    优势:
    • 深度语义理解
    • 上下文感知能力强
    • 泛化性能优异

    适用场景:
    • 高精度要求场景
    • 复杂文本判断
    • 生产环境部署
    """
    ax.text(0.1, 0.5, summary_text, transform=ax.transAxes,
           fontsize=12, verticalalignment='center',
           bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.5))

    plt.suptitle('BERT 分类器 - 综合评估报告',
                fontsize=16, fontweight='bold', y=0.98)
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"   ✅ BERT 评估摘要: {output_path}")

if __name__ == "__main__":
    print("=" * 70)
    print("📊 重新生成评估摘要图表")
    print("=" * 70)
    print()

    plot_evaluation_summary_tfidf()
    plot_evaluation_summary_bert()

    print()
    print("=" * 70)
    print("✅ 所有图表生成完成！")
    print("=" * 70)
