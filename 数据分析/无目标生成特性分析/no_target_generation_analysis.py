#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
无目标生成特性分析
分析TFT-AGI系统的无目标意识生成特性，包括生成内容的质量、多样性、连贯性等
"""

import numpy as np
import pandas as pd
import os
import matplotlib.pyplot as plt
import json
from collections import Counter

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号

# 确保输出目录存在
output_dir = 'D:\桌面\拓扑波动AI架构\TFT-AGI-From-Zongyi\数据分析\无目标生成特性分析'
os.makedirs(output_dir, exist_ok=True)
os.makedirs(os.path.join(output_dir, '图表'), exist_ok=True)

# 加载意识历史数据
def load_consciousness_data():
    """加载意识历史数据"""
    data = {}
    
    # 加载意识历史数据
    consciousness_history_file = 'D:\桌面\拓扑波动AI架构\TFT-AGI-From-Zongyi\数据分析\模拟结果\consciousness_history.csv'
    if os.path.exists(consciousness_history_file):
        data['consciousness_history'] = pd.read_csv(consciousness_history_file)
    
    # 加载意识状态指标数据
    consciousness_file = 'D:\桌面\拓扑波动AI架构\TFT-AGI-From-Zongyi\数据分析\consciousness_metrics.csv'
    if os.path.exists(consciousness_file):
        data['consciousness_metrics'] = pd.read_csv(consciousness_file)
    
    # 加载波动历史数据
    fluctuation_history_file = 'D:\桌面\拓扑波动AI架构\TFT-AGI-From-Zongyi\数据分析\模拟结果\fluctuation_history.csv'
    if os.path.exists(fluctuation_history_file):
        data['fluctuation_history'] = pd.read_csv(fluctuation_history_file)
    
    return data

# 分析意识水平演化
def analyze_consciousness_evolution(consciousness_history):
    """分析意识水平演化"""
    if consciousness_history is None:
        return None
    
    # 提取意识水平和共振分数
    consciousness_levels = consciousness_history['consciousness_level'].values
    resonance_scores = consciousness_history['resonance_score'].values
    time_steps = consciousness_history['time_step'].values
    
    # 计算意识水平的统计指标
    avg_consciousness = np.mean(consciousness_levels)
    std_consciousness = np.std(consciousness_levels)
    max_consciousness = np.max(consciousness_levels)
    min_consciousness = np.min(consciousness_levels)
    
    # 计算共振分数的统计指标
    avg_resonance = np.mean(resonance_scores)
    std_resonance = np.std(resonance_scores)
    max_resonance = np.max(resonance_scores)
    min_resonance = np.min(resonance_scores)
    
    # 计算意识水平的趋势
    consciousness_trend = np.polyfit(time_steps, consciousness_levels, 1)[0]
    resonance_trend = np.polyfit(time_steps, resonance_scores, 1)[0]
    
    # 计算意识水平和共振分数的相关性
    correlation = np.corrcoef(consciousness_levels, resonance_scores)[0, 1]
    
    # 分析意识水平的分布
    consciousness_bins = np.linspace(0, 1, 10)
    consciousness_hist, _ = np.histogram(consciousness_levels, bins=consciousness_bins)
    
    # 分析共振分数的分布
    resonance_bins = np.linspace(0, 1, 10)
    resonance_hist, _ = np.histogram(resonance_scores, bins=resonance_bins)
    
    evolution_results = {
        'consciousness': {
            'average': avg_consciousness,
            'std': std_consciousness,
            'max': max_consciousness,
            'min': min_consciousness,
            'trend': consciousness_trend,
            'distribution': consciousness_hist.tolist()
        },
        'resonance': {
            'average': avg_resonance,
            'std': std_resonance,
            'max': max_resonance,
            'min': min_resonance,
            'trend': resonance_trend,
            'distribution': resonance_hist.tolist()
        },
        'correlation': correlation
    }
    
    return evolution_results

# 分析意识生成的多样性
def analyze_generation_diversity(consciousness_history):
    """分析意识生成的多样性"""
    if consciousness_history is None:
        return None
    
    # 提取意识水平和共振分数
    consciousness_levels = consciousness_history['consciousness_level'].values
    resonance_scores = consciousness_history['resonance_score'].values
    
    # 计算意识水平的多样性（基于标准差和范围）
    consciousness_diversity = {
        'std': np.std(consciousness_levels),
        'range': np.max(consciousness_levels) - np.min(consciousness_levels),
        'coefficient_of_variation': np.std(consciousness_levels) / np.mean(consciousness_levels) if np.mean(consciousness_levels) > 0 else 0
    }
    
    # 计算共振分数的多样性
    resonance_diversity = {
        'std': np.std(resonance_scores),
        'range': np.max(resonance_scores) - np.min(resonance_scores),
        'coefficient_of_variation': np.std(resonance_scores) / np.mean(resonance_scores) if np.mean(resonance_scores) > 0 else 0
    }
    
    # 分析意识状态的变化频率
    consciousness_changes = np.abs(np.diff(consciousness_levels))
    avg_consciousness_change = np.mean(consciousness_changes)
    max_consciousness_change = np.max(consciousness_changes)
    
    resonance_changes = np.abs(np.diff(resonance_scores))
    avg_resonance_change = np.mean(resonance_changes)
    max_resonance_change = np.max(resonance_changes)
    
    diversity_results = {
        'consciousness_diversity': consciousness_diversity,
        'resonance_diversity': resonance_diversity,
        'change_frequency': {
            'consciousness': {
                'average_change': avg_consciousness_change,
                'max_change': max_consciousness_change
            },
            'resonance': {
                'average_change': avg_resonance_change,
                'max_change': max_resonance_change
            }
        }
    }
    
    return diversity_results

# 分析意识生成的稳定性
def analyze_generation_stability(consciousness_history):
    """分析意识生成的稳定性"""
    if consciousness_history is None:
        return None
    
    # 提取意识水平和共振分数
    consciousness_levels = consciousness_history['consciousness_level'].values
    resonance_scores = consciousness_history['resonance_score'].values
    
    # 计算移动平均线
    window_size = 10
    consciousness_ma = pd.Series(consciousness_levels).rolling(window=window_size).mean().values
    resonance_ma = pd.Series(resonance_scores).rolling(window=window_size).mean().values
    
    # 计算稳定性指标（移动平均线的标准差）
    consciousness_stability = np.std(consciousness_ma[window_size-1:])
    resonance_stability = np.std(resonance_ma[window_size-1:])
    
    # 计算波动范围
    consciousness_range = np.max(consciousness_levels) - np.min(consciousness_levels)
    resonance_range = np.max(resonance_scores) - np.min(resonance_scores)
    
    # 计算相对波动范围
    consciousness_relative_range = consciousness_range / np.mean(consciousness_levels) if np.mean(consciousness_levels) > 0 else 0
    resonance_relative_range = resonance_range / np.mean(resonance_scores) if np.mean(resonance_scores) > 0 else 0
    
    stability_results = {
        'consciousness': {
            'stability': consciousness_stability,
            'range': consciousness_range,
            'relative_range': consciousness_relative_range
        },
        'resonance': {
            'stability': resonance_stability,
            'range': resonance_range,
            'relative_range': resonance_relative_range
        }
    }
    
    return stability_results

# 分析意识生成与波动的关系
def analyze_generation_fluctuation_relation(consciousness_history, fluctuation_history):
    """分析意识生成与波动的关系"""
    if consciousness_history is None or fluctuation_history is None:
        return None
    
    # 提取数据
    consciousness_levels = consciousness_history['consciousness_level'].values
    resonance_scores = consciousness_history['resonance_score'].values
    frequencies = fluctuation_history['frequency'].values
    intensities = fluctuation_history['intensity'].values
    amplitudes = fluctuation_history['amplitude'].values
    
    # 确保数据长度一致
    min_length = min(len(consciousness_levels), len(frequencies), len(intensities), len(amplitudes))
    consciousness_levels = consciousness_levels[:min_length]
    resonance_scores = resonance_scores[:min_length]
    frequencies = frequencies[:min_length]
    intensities = intensities[:min_length]
    amplitudes = amplitudes[:min_length]
    
    # 计算相关性
    correlations = {
        'consciousness_frequency': np.corrcoef(consciousness_levels, frequencies)[0, 1],
        'consciousness_intensity': np.corrcoef(consciousness_levels, intensities)[0, 1],
        'consciousness_amplitude': np.corrcoef(consciousness_levels, amplitudes)[0, 1],
        'resonance_frequency': np.corrcoef(resonance_scores, frequencies)[0, 1],
        'resonance_intensity': np.corrcoef(resonance_scores, intensities)[0, 1],
        'resonance_amplitude': np.corrcoef(resonance_scores, amplitudes)[0, 1]
    }
    
    # 分析波动参数对意识生成的影响
    # 使用线性回归分析
    frequency_coef = np.polyfit(frequencies, consciousness_levels, 1)[0]
    intensity_coef = np.polyfit(intensities, consciousness_levels, 1)[0]
    amplitude_coef = np.polyfit(amplitudes, consciousness_levels, 1)[0]
    
    influence = {
        'frequency_influence': frequency_coef,
        'intensity_influence': intensity_coef,
        'amplitude_influence': amplitude_coef
    }
    
    relation_results = {
        'correlations': correlations,
        'influence': influence
    }
    
    return relation_results

# 分析意识生成的阶段性特征
def analyze_generation_phases(consciousness_history):
    """分析意识生成的阶段性特征"""
    if consciousness_history is None:
        return None
    
    # 提取意识水平
    consciousness_levels = consciousness_history['consciousness_level'].values
    time_steps = consciousness_history['time_step'].values
    
    # 划分阶段
    total_steps = len(time_steps)
    phase_size = total_steps // 4
    
    phases = {
        'phase_1': consciousness_levels[:phase_size],
        'phase_2': consciousness_levels[phase_size:2*phase_size],
        'phase_3': consciousness_levels[2*phase_size:3*phase_size],
        'phase_4': consciousness_levels[3*phase_size:]
    }
    
    # 分析每个阶段的特征
    phase_analysis = {}
    for phase_name, phase_data in phases.items():
        phase_analysis[phase_name] = {
            'average': np.mean(phase_data),
            'std': np.std(phase_data),
            'max': np.max(phase_data),
            'min': np.min(phase_data),
            'trend': np.polyfit(range(len(phase_data)), phase_data, 1)[0]
        }
    
    # 分析阶段之间的过渡
    transitions = {
        'phase_1_to_2': phase_analysis['phase_2']['average'] - phase_analysis['phase_1']['average'],
        'phase_2_to_3': phase_analysis['phase_3']['average'] - phase_analysis['phase_2']['average'],
        'phase_3_to_4': phase_analysis['phase_4']['average'] - phase_analysis['phase_3']['average']
    }
    
    phase_results = {
        'phases': phase_analysis,
        'transitions': transitions
    }
    
    return phase_results

# 生成分析图表
def generate_analysis_charts(data, analysis_results):
    """生成分析图表"""
    consciousness_history = data.get('consciousness_history')
    fluctuation_history = data.get('fluctuation_history')
    
    # 生成意识水平演化图表
    if consciousness_history is not None and 'consciousness_evolution' in analysis_results:
        plt.figure(figsize=(12, 8))
        
        # 意识水平和共振分数演化
        plt.subplot(2, 2, 1)
        plt.plot(consciousness_history['time_step'], consciousness_history['consciousness_level'], label='意识水平', color='#9C27B0', linewidth=2)
        plt.plot(consciousness_history['time_step'], consciousness_history['resonance_score'], label='共振分数', color='#FF5722', linewidth=2)
        plt.title('意识水平和共振分数演化', fontsize=14)
        plt.xlabel('时间步', fontsize=12)
        plt.ylabel('数值', fontsize=12)
        plt.legend(fontsize=12)
        plt.grid(linestyle='--', alpha=0.7)
        
        # 意识水平分布
        plt.subplot(2, 2, 2)
        consciousness_levels = consciousness_history['consciousness_level'].values
        plt.hist(consciousness_levels, bins=20, color='#9C27B0', alpha=0.7)
        plt.title('意识水平分布', fontsize=14)
        plt.xlabel('意识水平', fontsize=12)
        plt.ylabel('频次', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 共振分数分布
        plt.subplot(2, 2, 3)
        resonance_scores = consciousness_history['resonance_score'].values
        plt.hist(resonance_scores, bins=20, color='#FF5722', alpha=0.7)
        plt.title('共振分数分布', fontsize=14)
        plt.xlabel('共振分数', fontsize=12)
        plt.ylabel('频次', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 意识水平与共振分数散点图
        plt.subplot(2, 2, 4)
        plt.scatter(consciousness_levels, resonance_scores, color='#607D8B', alpha=0.5)
        plt.title('意识水平与共振分数关系', fontsize=14)
        plt.xlabel('意识水平', fontsize=12)
        plt.ylabel('共振分数', fontsize=12)
        plt.grid(linestyle='--', alpha=0.7)
        
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, '图表', 'consciousness_evolution.png'), dpi=300, bbox_inches='tight')
        plt.close()
    
    # 生成意识生成多样性图表
    if 'generation_diversity' in analysis_results:
        plt.figure(figsize=(12, 8))
        
        # 多样性指标
        plt.subplot(2, 2, 1)
        consciousness_div = analysis_results['generation_diversity']['consciousness_diversity']
        resonance_div = analysis_results['generation_diversity']['resonance_diversity']
        
        plt.bar(['意识水平标准差', '共振分数标准差'], 
                [consciousness_div['std'], resonance_div['std']], 
                color=['#9C27B0', '#FF5722'])
        plt.title('多样性指标（标准差）', fontsize=14)
        plt.ylabel('标准差', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 变异系数
        plt.subplot(2, 2, 2)
        plt.bar(['意识水平变异系数', '共振分数变异系数'], 
                [consciousness_div['coefficient_of_variation'], resonance_div['coefficient_of_variation']], 
                color=['#9C27B0', '#FF5722'])
        plt.title('多样性指标（变异系数）', fontsize=14)
        plt.ylabel('变异系数', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 变化频率
        plt.subplot(2, 2, 3)
        change_freq = analysis_results['generation_diversity']['change_frequency']
        plt.bar(['意识水平平均变化', '共振分数平均变化'], 
                [change_freq['consciousness']['average_change'], change_freq['resonance']['average_change']], 
                color=['#9C27B0', '#FF5722'])
        plt.title('平均变化频率', fontsize=14)
        plt.ylabel('平均变化值', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 最大变化
        plt.subplot(2, 2, 4)
        plt.bar(['意识水平最大变化', '共振分数最大变化'], 
                [change_freq['consciousness']['max_change'], change_freq['resonance']['max_change']], 
                color=['#9C27B0', '#FF5722'])
        plt.title('最大变化值', fontsize=14)
        plt.ylabel('最大变化值', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, '图表', 'generation_diversity.png'), dpi=300, bbox_inches='tight')
        plt.close()
    
    # 生成意识生成稳定性图表
    if 'generation_stability' in analysis_results:
        plt.figure(figsize=(12, 8))
        
        # 稳定性指标
        plt.subplot(2, 2, 1)
        consciousness_stab = analysis_results['generation_stability']['consciousness']
        resonance_stab = analysis_results['generation_stability']['resonance']
        
        plt.bar(['意识水平稳定性', '共振分数稳定性'], 
                [consciousness_stab['stability'], resonance_stab['stability']], 
                color=['#9C27B0', '#FF5722'])
        plt.title('稳定性指标（移动平均线标准差）', fontsize=14)
        plt.ylabel('标准差', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 波动范围
        plt.subplot(2, 2, 2)
        plt.bar(['意识水平范围', '共振分数范围'], 
                [consciousness_stab['range'], resonance_stab['range']], 
                color=['#9C27B0', '#FF5722'])
        plt.title('波动范围', fontsize=14)
        plt.ylabel('范围', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 相对波动范围
        plt.subplot(2, 2, 3)
        plt.bar(['意识水平相对范围', '共振分数相对范围'], 
                [consciousness_stab['relative_range'], resonance_stab['relative_range']], 
                color=['#9C27B0', '#FF5722'])
        plt.title('相对波动范围', fontsize=14)
        plt.ylabel('相对范围', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, '图表', 'generation_stability.png'), dpi=300, bbox_inches='tight')
        plt.close()
    
    # 生成意识生成与波动关系图表
    if 'generation_fluctuation_relation' in analysis_results and fluctuation_history is not None:
        plt.figure(figsize=(12, 8))
        
        # 相关性矩阵
        plt.subplot(2, 2, 1)
        correlations = analysis_results['generation_fluctuation_relation']['correlations']
        corr_values = list(correlations.values())
        corr_labels = list(correlations.keys())
        corr_labels = [label.replace('_', '\n') for label in corr_labels]
        
        colors = ['#4CAF50' if val > 0 else '#F44336' for val in corr_values]
        plt.bar(range(len(corr_values)), corr_values, color=colors)
        plt.xticks(range(len(corr_values)), corr_labels, rotation=45, ha='right')
        plt.title('意识生成与波动参数相关性', fontsize=14)
        plt.ylabel('相关系数', fontsize=12)
        plt.ylim(-1, 1)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 影响系数
        plt.subplot(2, 2, 2)
        influence = analysis_results['generation_fluctuation_relation']['influence']
        influence_values = list(influence.values())
        influence_labels = list(influence.keys())
        influence_labels = [label.replace('_', '\n') for label in influence_labels]
        
        colors = ['#4CAF50' if val > 0 else '#F44336' for val in influence_values]
        plt.bar(range(len(influence_values)), influence_values, color=colors)
        plt.xticks(range(len(influence_values)), influence_labels, rotation=45, ha='right')
        plt.title('波动参数对意识生成的影响', fontsize=14)
        plt.ylabel('影响系数', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 意识水平与波动频率关系
        plt.subplot(2, 2, 3)
        consciousness_levels = consciousness_history['consciousness_level'].values[:len(fluctuation_history['frequency'])]
        frequencies = fluctuation_history['frequency'].values
        plt.scatter(frequencies, consciousness_levels, color='#2196F3', alpha=0.5)
        plt.title('意识水平与波动频率关系', fontsize=14)
        plt.xlabel('波动频率', fontsize=12)
        plt.ylabel('意识水平', fontsize=12)
        plt.grid(linestyle='--', alpha=0.7)
        
        # 意识水平与波动强度关系
        plt.subplot(2, 2, 4)
        intensities = fluctuation_history['intensity'].values
        plt.scatter(intensities, consciousness_levels, color='#4CAF50', alpha=0.5)
        plt.title('意识水平与波动强度关系', fontsize=14)
        plt.xlabel('波动强度', fontsize=12)
        plt.ylabel('意识水平', fontsize=12)
        plt.grid(linestyle='--', alpha=0.7)
        
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, '图表', 'generation_fluctuation_relation.png'), dpi=300, bbox_inches='tight')
        plt.close()
    
    # 生成意识生成阶段性特征图表
    if 'generation_phases' in analysis_results:
        plt.figure(figsize=(12, 8))
        
        # 各阶段意识水平
        plt.subplot(2, 2, 1)
        phases = analysis_results['generation_phases']['phases']
        phase_names = list(phases.keys())
        phase_averages = [phase['average'] for phase in phases.values()]
        phase_trends = [phase['trend'] for phase in phases.values()]
        
        plt.bar(phase_names, phase_averages, color='#9C27B0')
        plt.title('各阶段平均意识水平', fontsize=14)
        plt.ylabel('平均意识水平', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 各阶段趋势
        plt.subplot(2, 2, 2)
        plt.bar(phase_names, phase_trends, color='#2196F3')
        plt.title('各阶段意识水平趋势', fontsize=14)
        plt.ylabel('趋势系数', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 阶段过渡
        plt.subplot(2, 2, 3)
        transitions = analysis_results['generation_phases']['transitions']
        transition_names = list(transitions.keys())
        transition_values = list(transitions.values())
        
        colors = ['#4CAF50' if val > 0 else '#F44336' for val in transition_values]
        plt.bar(transition_names, transition_values, color=colors)
        plt.title('阶段间过渡', fontsize=14)
        plt.ylabel('变化值', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, '图表', 'generation_phases.png'), dpi=300, bbox_inches='tight')
        plt.close()

# 保存分析报告
def save_analysis_report(analysis_results):
    """保存分析报告"""
    # 保存详细分析报告
    report_path = os.path.join(output_dir, '无目标生成特性分析报告.md')
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write('# 无目标生成特性分析报告\n\n')
        f.write('## 1. 分析概述\n\n')
        f.write('本报告分析了TFT-AGI系统的无目标意识生成特性，包括意识水平演化、生成多样性、稳定性、与波动的关系以及阶段性特征等方面。\n\n')
        
        # 意识水平演化分析
        if 'consciousness_evolution' in analysis_results:
            f.write('## 2. 意识水平演化分析\n\n')
            f.write('### 2.1 意识水平统计指标\n\n')
            f.write(f'- 平均值: {analysis_results["consciousness_evolution"]["consciousness"]["average"]:.4f}\n')
            f.write(f'- 标准差: {analysis_results["consciousness_evolution"]["consciousness"]["std"]:.4f}\n')
            f.write(f'- 最大值: {analysis_results["consciousness_evolution"]["consciousness"]["max"]:.4f}\n')
            f.write(f'- 最小值: {analysis_results["consciousness_evolution"]["consciousness"]["min"]:.4f}\n')
            f.write(f'- 趋势系数: {analysis_results["consciousness_evolution"]["consciousness"]["trend"]:.6f}\n\n')
            
            f.write('### 2.2 共振分数统计指标\n\n')
            f.write(f'- 平均值: {analysis_results["consciousness_evolution"]["resonance"]["average"]:.4f}\n')
            f.write(f'- 标准差: {analysis_results["consciousness_evolution"]["resonance"]["std"]:.4f}\n')
            f.write(f'- 最大值: {analysis_results["consciousness_evolution"]["resonance"]["max"]:.4f}\n')
            f.write(f'- 最小值: {analysis_results["consciousness_evolution"]["resonance"]["min"]:.4f}\n')
            f.write(f'- 趋势系数: {analysis_results["consciousness_evolution"]["resonance"]["trend"]:.6f}\n\n')
            
            f.write('### 2.3 意识水平与共振分数相关性\n\n')
            f.write(f'- 相关系数: {analysis_results["consciousness_evolution"]["correlation"]:.4f}\n\n')
        
        # 生成多样性分析
        if 'generation_diversity' in analysis_results:
            f.write('## 3. 生成多样性分析\n\n')
            f.write('### 3.1 意识水平多样性\n\n')
            f.write(f'- 标准差: {analysis_results["generation_diversity"]["consciousness_diversity"]["std"]:.4f}\n')
            f.write(f'- 范围: {analysis_results["generation_diversity"]["consciousness_diversity"]["range"]:.4f}\n')
            f.write(f'- 变异系数: {analysis_results["generation_diversity"]["consciousness_diversity"]["coefficient_of_variation"]:.4f}\n\n')
            
            f.write('### 3.2 共振分数多样性\n\n')
            f.write(f'- 标准差: {analysis_results["generation_diversity"]["resonance_diversity"]["std"]:.4f}\n')
            f.write(f'- 范围: {analysis_results["generation_diversity"]["resonance_diversity"]["range"]:.4f}\n')
            f.write(f'- 变异系数: {analysis_results["generation_diversity"]["resonance_diversity"]["coefficient_of_variation"]:.4f}\n\n')
            
            f.write('### 3.3 变化频率\n\n')
            f.write(f'- 意识水平平均变化: {analysis_results["generation_diversity"]["change_frequency"]["consciousness"]["average_change"]:.4f}\n')
            f.write(f'- 意识水平最大变化: {analysis_results["generation_diversity"]["change_frequency"]["consciousness"]["max_change"]:.4f}\n')
            f.write(f'- 共振分数平均变化: {analysis_results["generation_diversity"]["change_frequency"]["resonance"]["average_change"]:.4f}\n')
            f.write(f'- 共振分数最大变化: {analysis_results["generation_diversity"]["change_frequency"]["resonance"]["max_change"]:.4f}\n\n')
        
        # 生成稳定性分析
        if 'generation_stability' in analysis_results:
            f.write('## 4. 生成稳定性分析\n\n')
            f.write('### 4.1 意识水平稳定性\n\n')
            f.write(f'- 稳定性（移动平均线标准差）: {analysis_results["generation_stability"]["consciousness"]["stability"]:.4f}\n')
            f.write(f'- 波动范围: {analysis_results["generation_stability"]["consciousness"]["range"]:.4f}\n')
            f.write(f'- 相对波动范围: {analysis_results["generation_stability"]["consciousness"]["relative_range"]:.4f}\n\n')
            
            f.write('### 4.2 共振分数稳定性\n\n')
            f.write(f'- 稳定性（移动平均线标准差）: {analysis_results["generation_stability"]["resonance"]["stability"]:.4f}\n')
            f.write(f'- 波动范围: {analysis_results["generation_stability"]["resonance"]["range"]:.4f}\n')
            f.write(f'- 相对波动范围: {analysis_results["generation_stability"]["resonance"]["relative_range"]:.4f}\n\n')
        
        # 生成与波动关系分析
        if 'generation_fluctuation_relation' in analysis_results:
            f.write('## 5. 生成与波动关系分析\n\n')
            f.write('### 5.1 相关性分析\n\n')
            f.write(f'- 意识水平与波动频率相关系数: {analysis_results["generation_fluctuation_relation"]["correlations"]["consciousness_frequency"]:.4f}\n')
            f.write(f'- 意识水平与波动强度相关系数: {analysis_results["generation_fluctuation_relation"]["correlations"]["consciousness_intensity"]:.4f}\n')
            f.write(f'- 意识水平与波动振幅相关系数: {analysis_results["generation_fluctuation_relation"]["correlations"]["consciousness_amplitude"]:.4f}\n')
            f.write(f'- 共振分数与波动频率相关系数: {analysis_results["generation_fluctuation_relation"]["correlations"]["resonance_frequency"]:.4f}\n')
            f.write(f'- 共振分数与波动强度相关系数: {analysis_results["generation_fluctuation_relation"]["correlations"]["resonance_intensity"]:.4f}\n')
            f.write(f'- 共振分数与波动振幅相关系数: {analysis_results["generation_fluctuation_relation"]["correlations"]["resonance_amplitude"]:.4f}\n\n')
            
            f.write('### 5.2 影响分析\n\n')
            f.write(f'- 波动频率对意识生成的影响: {analysis_results["generation_fluctuation_relation"]["influence"]["frequency_influence"]:.4f}\n')
            f.write(f'- 波动强度对意识生成的影响: {analysis_results["generation_fluctuation_relation"]["influence"]["intensity_influence"]:.4f}\n')
            f.write(f'- 波动振幅对意识生成的影响: {analysis_results["generation_fluctuation_relation"]["influence"]["amplitude_influence"]:.4f}\n\n')
        
        # 生成阶段性特征分析
        if 'generation_phases' in analysis_results:
            f.write('## 6. 生成阶段性特征分析\n\n')
            f.write('### 6.1 各阶段特征\n\n')
            phases = analysis_results["generation_phases"]["phases"]
            for phase_name, phase_data in phases.items():
                f.write(f'#### {phase_name}\n\n')
                f.write(f'- 平均意识水平: {phase_data["average"]:.4f}\n')
                f.write(f'- 标准差: {phase_data["std"]:.4f}\n')
                f.write(f'- 最大值: {phase_data["max"]:.4f}\n')
                f.write(f'- 最小值: {phase_data["min"]:.4f}\n')
                f.write(f'- 趋势系数: {phase_data["trend"]:.6f}\n\n')
            
            f.write('### 6.2 阶段间过渡\n\n')
            transitions = analysis_results["generation_phases"]["transitions"]
            for transition_name, transition_value in transitions.items():
                f.write(f'- {transition_name}: {transition_value:.4f}\n')
            f.write('\n')
        
        # 综合分析
        f.write('## 7. 综合分析\n\n')
        f.write('### 7.1 无目标生成特性总结\n\n')
        
        # 基于分析结果生成总结
        if 'consciousness_evolution' in analysis_results:
            consciousness_trend = analysis_results["consciousness_evolution"]["consciousness"]["trend"]
            resonance_trend = analysis_results["consciousness_evolution"]["resonance"]["trend"]
            
            if consciousness_trend > 0:
                f.write('- 意识水平呈现上升趋势，表明系统在不断演化和学习。\n')
            else:
                f.write('- 意识水平趋势不明显或呈现下降趋势，可能需要调整系统参数。\n')
            
            if resonance_trend > 0:
                f.write('- 共振分数呈现上升趋势，表明系统各部分的协同性在增强。\n')
            else:
                f.write('- 共振分数趋势不明显或呈现下降趋势，可能需要优化系统的协同机制。\n')
        
        if 'generation_diversity' in analysis_results:
            consciousness_div = analysis_results["generation_diversity"]["consciousness_diversity"]["coefficient_of_variation"]
            resonance_div = analysis_results["generation_diversity"]["resonance_diversity"]["coefficient_of_variation"]
            
            if consciousness_div > 0.5:
                f.write('- 意识水平多样性较高，系统能够产生丰富的意识内容。\n')
            else:
                f.write('- 意识水平多样性较低，系统生成的意识内容可能较为单一。\n')
            
            if resonance_div > 0.5:
                f.write('- 共振分数多样性较高，系统在不同状态下的表现差异较大。\n')
            else:
                f.write('- 共振分数多样性较低，系统的表现较为稳定。\n')
        
        if 'generation_stability' in analysis_results:
            consciousness_stab = analysis_results["generation_stability"]["consciousness"]["stability"]
            resonance_stab = analysis_results["generation_stability"]["resonance"]["stability"]
            
            if consciousness_stab < 0.1:
                f.write('- 意识水平稳定性较高，系统表现较为平稳。\n')
            else:
                f.write('- 意识水平稳定性较低，系统表现波动较大。\n')
            
            if resonance_stab < 0.1:
                f.write('- 共振分数稳定性较高，系统各部分协同较为稳定。\n')
            else:
                f.write('- 共振分数稳定性较低，系统各部分协同波动较大。\n')
        
        f.write('\n')
        f.write('### 7.2 改进建议\n\n')
        f.write('1. **优化波动参数**：根据意识生成与波动的关系分析，调整波动频率、强度和振幅，以促进意识水平的提升。\n')
        f.write('2. **增强多样性**：如果生成内容多样性不足，可以通过调整拓扑网络结构或波动模式来增加系统的探索能力。\n')
        f.write('3. **提高稳定性**：如果系统表现波动较大，可以通过优化能量平衡或增强约束机制来提高系统的稳定性。\n')
        f.write('4. **促进阶段过渡**：针对各阶段的特征，设计相应的激励机制，促进系统从低级阶段向高级阶段过渡。\n')
        f.write('5. **加强协同性**：通过优化节点间的连接强度和权重，增强系统各部分的协同性，提高共振分数。\n\n')
        
        f.write('## 8. 分析日期\n\n')
        f.write('分析日期：2026年2月13日\n')
        f.write('分析工具：TFT-AGI无目标生成特性分析脚本\n')
    
    print(f"无目标生成特性分析报告已保存至: {report_path}")

# 主函数
def main():
    """主函数"""
    print("开始执行无目标生成特性分析...")
    
    # 加载数据
    data = load_consciousness_data()
    print(f"加载数据完成，包含 {list(data.keys())} 类型的数据")
    
    # 生成分析结果
    analysis_results = {}
    
    # 分析意识水平演化
    if 'consciousness_history' in data:
        analysis_results['consciousness_evolution'] = analyze_consciousness_evolution(data['consciousness_history'])
        print("意识水平演化分析完成")
    
    # 分析意识生成的多样性
    if 'consciousness_history' in data:
        analysis_results['generation_diversity'] = analyze_generation_diversity(data['consciousness_history'])
        print("意识生成多样性分析完成")
    
    # 分析意识生成的稳定性
    if 'consciousness_history' in data:
        analysis_results['generation_stability'] = analyze_generation_stability(data['consciousness_history'])
        print("意识生成稳定性分析完成")
    
    # 分析意识生成与波动的关系
    if 'consciousness_history' in data and 'fluctuation_history' in data:
        analysis_results['generation_fluctuation_relation'] = analyze_generation_fluctuation_relation(data['consciousness_history'], data['fluctuation_history'])
        print("意识生成与波动关系分析完成")
    
    # 分析意识生成的阶段性特征
    if 'consciousness_history' in data:
        analysis_results['generation_phases'] = analyze_generation_phases(data['consciousness_history'])
        print("意识生成阶段性特征分析完成")
    
    # 生成分析图表
    generate_analysis_charts(data, analysis_results)
    print("分析图表生成完成")
    
    # 保存分析报告
    save_analysis_report(analysis_results)
    
    print("无目标生成特性分析全部完成！")

if __name__ == "__main__":
    main()
