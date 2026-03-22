#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI文本检测训练脚本
使用你的数据集训练模型
"""

import sys
import os

# 添加路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# ============================================================
# 配置区域 - 请根据实际情况修改
# ============================================================

# 数据集路径
CSV_PATH = "dataset/data/source/37610f0a-22d6-4592-8686-07a6b8993e19.csv"

# 数据列配置
TEXT_COLUMN = "answer"  # 使用answer列作为文本
LABEL_COLUMN = "label"  # label列（0=人类，1=AI）

# ============================================================
# 训练配置
# ============================================================

def train_tfidf_lr():
    """训练 TF-IDF + 逻辑回归模型"""
    print("\n" + "="*70)
    print("🚀 训练模型 1/2: TF-IDF + 逻辑回归")
    print("="*70)

    from template.train.script.tfidf_logistic_regression import Trainer

    trainer = Trainer(
        csv_path=CSV_PATH,
        text_column=TEXT_COLUMN,
        label_column=LABEL_COLUMN,
        test_size=0.2,
        val_size=0.1,
        random_state=42,
        max_features=5000,      # TF-IDF最大特征数
        ngram_range=(1, 2),     # 使用1-gram和2-gram
        min_df=2,               # 最小文档频率
        max_df=0.8,             # 最大文档频率
        save_split_data=True,
    )

    results = trainer.run(
        C=1.0,          # 正则化参数
        max_iter=1000,  # 最大迭代次数
        solver='lbfgs'  # 优化算法
    )

    print("\n✅ TF-IDF + 逻辑回归训练完成！")
    return results


def train_bert():
    """训练 BERT 模型"""
    print("\n" + "="*70)
    print("🚀 训练模型 2/2: BERT 微调")
    print("="*70)

    from template.train.script.bert_classifier import Trainer

    # BERT模型选择（根据你的数据选择合适的模型）
    # 如果你的数据是中文，使用 'bert-base-chinese'
    # 如果是英文，使用 'bert-base-uncased'
    MODEL_NAME = 'bert-base-chinese'  # 中文BERT

    trainer = Trainer(
        csv_path=CSV_PATH,
        text_column=TEXT_COLUMN,
        label_column=LABEL_COLUMN,
        test_size=0.2,
        val_size=0.1,
        random_state=42,
        max_length=256,        # BERT最大序列长度（根据你的文本长度调整）
        batch_size=16,         # 批次大小（根据显存调整）
        model_name=MODEL_NAME,
        save_split_data=True,
    )

    results = trainer.run(
        epochs=3,              # 训练轮数（建议3-5轮）
        learning_rate=2e-5,    # 学习率
        warmup_steps=100       # 预热步数
    )

    print("\n✅ BERT 模型训练完成！")
    return results


def run_comparison():
    """运行模型对比分析"""
    print("\n" + "="*70)
    print("📊 生成模型对比分析报告")
    print("="*70)

    from template.train.script.model_comparison import ModelComparator

    comparator = ModelComparator()
    comparator.run()

    print("\n✅ 对比分析完成！")


def main():
    """主函数"""
    print("\n" + "="*70)
    print("🤖 AI文本检测模型训练系统")
    print("="*70)

    print(f"\n📂 数据集: {CSV_PATH}")
    print(f"📝 文本列: {TEXT_COLUMN}")
    print(f"🏷️  标签列: {LABEL_COLUMN}")

    # 检查数据集是否存在
    if not os.path.exists(CSV_PATH):
        print(f"\n❌ 错误: 找不到数据集文件 {CSV_PATH}")
        print(f"   请确认路径是否正确！")
        return

    # 询问用户训练哪个模型
    print("\n" + "="*70)
    print("请选择训练模式:")
    print("="*70)
    print("1. 仅训练 TF-IDF + 逻辑回归 (快速，约1-5分钟)")
    print("2. 仅训练 BERT (较慢，需要GPU，约30-60分钟)")
    print("3. 训练两个模型 (推荐)")
    print("4. 仅生成对比分析报告 (需要先训练过模型)")
    print("="*70)

    choice = input("\n请输入选项 (1/2/3/4): ").strip()

    if choice == '1':
        # 只训练TF-IDF
        train_tfidf_lr()

    elif choice == '2':
        # 只训练BERT
        train_bert()

    elif choice == '3':
        # 训练两个模型
        print("\n⏰ 开始训练，这可能需要较长时间...")

        # 训练TF-IDF
        train_tfidf_lr()

        # 训练BERT
        train_bert()

        # 生成对比报告
        run_comparison()

    elif choice == '4':
        # 只生成对比报告
        run_comparison()

    else:
        print("❌ 无效的选项！")
        return

    # 显示结果位置
    print("\n" + "="*70)
    print("🎉 训练完成！")
    print("="*70)
    print("\n📁 结果文件位置:")
    print(f"   • 模型文件: train/models/")
    print(f"   • 评估图表: runs/eval/")
    print(f"   • 对比分析: runs/analysis/")
    print("\n💡 提示:")
    print("   • 查看所有图表和报告")
    print("   • 可以使用训练好的模型进行预测")
    print("="*70)


if __name__ == "__main__":
    main()
