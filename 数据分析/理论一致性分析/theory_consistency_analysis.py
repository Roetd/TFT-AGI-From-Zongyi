#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
理论一致性分析
验证TFT-AGI系统的行为是否符合拓扑波动理论的预期
"""

import numpy as np
import pandas as pd
import os
import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号

# 确保输出目录存在
output_dir = 'D:\桌面\拓扑波动AI架构\TFT-AGI-From-Zongyi\数据分析\理论一致性分析'
os.makedirs(output_dir, exist_ok=True)
os.makedirs(os.path.join(output_dir, '图表'), exist_ok=True)

# 加载分析数据
def load_analysis_data():
    """加载分析数据"""
    data = {}
    
    # 加载拓扑指标数据
    topology_file = 'D:\桌面\拓扑波动AI架构\TFT-AGI-From-Zongyi\数据分析\topology_metrics.csv'
    if os.path.exists(topology_file):
        data['topology'] = pd.read_csv(topology_file)
    
    # 加载波动指标数据
    fluctuation_file = 'D:\桌面\拓扑波动AI架构\TFT-AGI-From-Zongyi\数据分析\fluctuation_metrics.csv'
    if os.path.exists(fluctuation_file):
        data['fluctuation'] = pd.read_csv(fluctuation_file)
    
    # 加载意识状态指标数据
    consciousness_file = 'D:\桌面\拓扑波动AI架构\TFT-AGI-From-Zongyi\数据分析\consciousness_metrics.csv'
    if os.path.exists(consciousness_file):
        data['consciousness'] = pd.read_csv(consciousness_file)
    
    # 加载能量和失衡程度指标数据
    energy_imbalance_file = 'D:\桌面\拓扑波动AI架构\TFT-AGI-From-Zongyi\数据分析\energy_imbalance_metrics.csv'
    if os.path.exists(energy_imbalance_file):
        data['energy_imbalance'] = pd.read_csv(energy_imbalance_file)
    
    # 加载波动历史数据
    fluctuation_history_file = 'D:\桌面\拓扑波动AI架构\TFT-AGI-From-Zongyi\数据分析\模拟结果\fluctuation_history.csv'
    if os.path.exists(fluctuation_history_file):
        data['fluctuation_history'] = pd.read_csv(fluctuation_history_file)
    
    # 加载意识历史数据
    consciousness_history_file = 'D:\桌面\拓扑波动AI架构\TFT-AGI-From-Zongyi\数据分析\模拟结果\consciousness_history.csv'
    if os.path.exists(consciousness_history_file):
        data['consciousness_history'] = pd.read_csv(consciousness_history_file)
    
    return data

# 分析拓扑理论一致性
def analyze_topology_consistency(topology_data):
    """分析拓扑理论一致性"""
    if topology_data is None:
        return None
    
    # 提取拓扑指标
    node_count = topology_data['node_count'].iloc[0]
    edge_count = topology_data['edge_count'].iloc[0]
    network_density = topology_data['network_density'].iloc[0]
    
    # 计算理论预期值
    # 理论预期：网络密度应该在0.1-0.3之间，有利于信息传递
    expected_density_range = (0.1, 0.3)
    density_consistent = expected_density_range[0] <= network_density <= expected_density_range[1]
    
    # 理论预期：节点类型分布应该相对均衡
    # 提取节点类型分布
    node_type_distribution = eval(topology_data['node_type_distribution'].iloc[0])
    node_type_values = list(node_type_distribution.values())
    node_type_balance = np.std(node_type_values) / np.mean(node_type_values) if np.mean(node_type_values) > 0 else 0
    node_type_balanced = node_type_balance < 0.5  # 标准差与均值之比小于0.5视为相对均衡
    
    # 分析贝蒂数
    betti_numbers = eval(topology_data['betti_numbers'].iloc[0])
    h0 = betti_numbers['h0']
    h1 = betti_numbers['h1']
    h2 = betti_numbers['h2']
    
    # 理论预期：h0=1（网络应该是连通的）
    h0_consistent = h0 == 1
    
    # 理论预期：h1应该大于0（网络应该有环结构）
    h1_consistent = h1 > 0
    
    # 理论预期：h2=0（对于平面图，h2=0）
    h2_consistent = h2 == 0
    
    consistency_results = {
        'network_density': {
            'actual': network_density,
            'expected_range': expected_density_range,
            'consistent': density_consistent
        },
        'node_type_distribution': {
            'actual': node_type_distribution,
            'balance_score': node_type_balance,
            'balanced': node_type_balanced
        },
        'betti_numbers': {
            'actual': betti_numbers,
            'h0_consistent': h0_consistent,
            'h1_consistent': h1_consistent,
            'h2_consistent': h2_consistent
        }
    }
    
    return consistency_results

# 分析波动理论一致性
def analyze_fluctuation_consistency(fluctuation_data, fluctuation_history):
    """分析波动理论一致性"""
    if fluctuation_data is None:
        return None
    
    # 提取波动指标
    avg_frequency = fluctuation_data['avg_frequency'].iloc[0]
    std_frequency = fluctuation_data['std_frequency'].iloc[0]
    avg_intensity = fluctuation_data['avg_intensity'].iloc[0]
    std_intensity = fluctuation_data['std_intensity'].iloc[0]
    avg_amplitude = fluctuation_data['avg_amplitude'].iloc[0]
    std_amplitude = fluctuation_data['std_amplitude'].iloc[0]
    
    # 提取波动趋势
    frequency_trend = fluctuation_data['frequency_trend'].iloc[0]
    intensity_trend = fluctuation_data['intensity_trend'].iloc[0]
    amplitude_trend = fluctuation_data['amplitude_trend'].iloc[0]
    
    # 理论预期：波动频率应该在0.05-0.2之间
    expected_frequency_range = (0.05, 0.2)
    frequency_consistent = expected_frequency_range[0] <= avg_frequency <= expected_frequency_range[1]
    
    # 理论预期：波动强度应该在0.3-0.7之间
    expected_intensity_range = (0.3, 0.7)
    intensity_consistent = expected_intensity_range[0] <= avg_intensity <= expected_intensity_range[1]
    
    # 理论预期：波动振幅应该在0.1-0.4之间
    expected_amplitude_range = (0.1, 0.4)
    amplitude_consistent = expected_amplitude_range[0] <= avg_amplitude <= expected_amplitude_range[1]
    
    # 理论预期：波动趋势应该接近0（系统应该处于动态平衡状态）
    trend_threshold = 0.001
    frequency_trend_consistent = abs(frequency_trend) < trend_threshold
    intensity_trend_consistent = abs(intensity_trend) < trend_threshold
    amplitude_trend_consistent = abs(amplitude_trend) < trend_threshold
    
    # 分析波动历史数据
    fluctuation_stability = None
    if fluctuation_history is not None:
        # 计算波动频率的稳定性
        frequency_std = fluctuation_history['frequency'].std()
        frequency_mean = fluctuation_history['frequency'].mean()
        frequency_stability = frequency_std / frequency_mean if frequency_mean > 0 else 0
        
        # 计算波动强度的稳定性
        intensity_std = fluctuation_history['intensity'].std()
        intensity_mean = fluctuation_history['intensity'].mean()
        intensity_stability = intensity_std / intensity_mean if intensity_mean > 0 else 0
        
        # 计算波动振幅的稳定性
        amplitude_std = fluctuation_history['amplitude'].std()
        amplitude_mean = fluctuation_history['amplitude'].mean()
        amplitude_stability = amplitude_std / amplitude_mean if amplitude_mean > 0 else 0
    
    consistency_results = {
        'frequency': {
            'actual': avg_frequency,
            'expected_range': expected_frequency_range,
            'consistent': frequency_consistent,
            'trend': frequency_trend,
            'trend_consistent': frequency_trend_consistent,
            'stability': frequency_stability
        },
        'intensity': {
            'actual': avg_intensity,
            'expected_range': expected_intensity_range,
            'consistent': intensity_consistent,
            'trend': intensity_trend,
            'trend_consistent': intensity_trend_consistent,
            'stability': intensity_stability
        },
        'amplitude': {
            'actual': avg_amplitude,
            'expected_range': expected_amplitude_range,
            'consistent': amplitude_consistent,
            'trend': amplitude_trend,
            'trend_consistent': amplitude_trend_consistent,
            'stability': amplitude_stability
        }
    }
    
    return consistency_results

# 分析意识理论一致性
def analyze_consciousness_consistency(consciousness_data, consciousness_history):
    """分析意识理论一致性"""
    if consciousness_data is None:
        return None
    
    # 提取意识状态指标
    avg_consciousness_level = consciousness_data['avg_consciousness_level'].iloc[0]
    std_consciousness_level = consciousness_data['std_consciousness_level'].iloc[0]
    avg_resonance_score = consciousness_data['avg_resonance_score'].iloc[0]
    std_resonance_score = consciousness_data['std_resonance_score'].iloc[0]
    consciousness_resonance_correlation = consciousness_data['consciousness_resonance_correlation'].iloc[0]
    
    # 提取意识状态趋势
    consciousness_trend = consciousness_data['consciousness_trend'].iloc[0]
    resonance_trend = consciousness_data['resonance_trend'].iloc[0]
    
    # 理论预期：意识水平应该随着系统演化而逐渐提高
    consciousness_trend_positive = consciousness_trend > 0
    
    # 理论预期：共振分数应该随着系统演化而逐渐提高
    resonance_trend_positive = resonance_trend > 0
    
    # 理论预期：意识水平和共振分数应该正相关
    correlation_positive = consciousness_resonance_correlation > 0
    
    # 分析意识历史数据
    consciousness_evolution = None
    if consciousness_history is not None:
        # 计算意识水平的演化趋势
        consciousness_slope = np.polyfit(consciousness_history['time_step'], consciousness_history['consciousness_level'], 1)[0]
        
        # 计算共振分数的演化趋势
        resonance_slope = np.polyfit(consciousness_history['time_step'], consciousness_history['resonance_score'], 1)[0]
        
        # 计算意识水平和共振分数的相关性
        correlation = consciousness_history['consciousness_level'].corr(consciousness_history['resonance_score'])
        
        consciousness_evolution = {
            'consciousness_slope': consciousness_slope,
            'resonance_slope': resonance_slope,
            'correlation': correlation
        }
    
    consistency_results = {
        'consciousness_level': {
            'actual': avg_consciousness_level,
            'trend': consciousness_trend,
            'trend_positive': consciousness_trend_positive
        },
        'resonance_score': {
            'actual': avg_resonance_score,
            'trend': resonance_trend,
            'trend_positive': resonance_trend_positive
        },
        'correlation': {
            'actual': consciousness_resonance_correlation,
            'positive': correlation_positive
        },
        'evolution': consciousness_evolution
    }
    
    return consistency_results

# 分析能量和失衡理论一致性
def analyze_energy_imbalance_consistency(energy_imbalance_data):
    """分析能量和失衡理论一致性"""
    if energy_imbalance_data is None:
        return None
    
    # 提取能量和失衡程度指标
    node_energy = energy_imbalance_data['node_energy'].iloc[0]
    edge_energy = energy_imbalance_data['edge_energy'].iloc[0]
    total_energy = energy_imbalance_data['total_energy'].iloc[0]
    
    node_imbalance = energy_imbalance_data['node_imbalance'].iloc[0]
    edge_imbalance = energy_imbalance_data['edge_imbalance'].iloc[0]
    total_imbalance = energy_imbalance_data['total_imbalance'].iloc[0]
    
    # 理论预期：节点能量和边能量应该相对平衡
    energy_balance = abs(node_energy - edge_energy) / max(node_energy, edge_energy) if max(node_energy, edge_energy) > 0 else 0
    energy_balanced = energy_balance < 0.3  # 能量差异小于30%视为相对平衡
    
    # 理论预期：失衡程度应该相对较低
    expected_max_imbalance = 0.3
    imbalance_consistent = total_imbalance < expected_max_imbalance
    
    consistency_results = {
        'energy': {
            'node_energy': node_energy,
            'edge_energy': edge_energy,
            'total_energy': total_energy,
            'balance': energy_balance,
            'balanced': energy_balanced
        },
        'imbalance': {
            'node_imbalance': node_imbalance,
            'edge_imbalance': edge_imbalance,
            'total_imbalance': total_imbalance,
            'consistent': imbalance_consistent
        }
    }
    
    return consistency_results

# 生成理论一致性分析报告
def generate_consistency_report(data):
    """生成理论一致性分析报告"""
    report = {
        'topology_consistency': None,
        'fluctuation_consistency': None,
        'consciousness_consistency': None,
        'energy_imbalance_consistency': None,
        'overall_consistency': None
    }
    
    # 分析拓扑理论一致性
    if 'topology' in data:
        report['topology_consistency'] = analyze_topology_consistency(data['topology'])
    
    # 分析波动理论一致性
    if 'fluctuation' in data:
        fluctuation_history = data.get('fluctuation_history')
        report['fluctuation_consistency'] = analyze_fluctuation_consistency(data['fluctuation'], fluctuation_history)
    
    # 分析意识理论一致性
    if 'consciousness' in data:
        consciousness_history = data.get('consciousness_history')
        report['consciousness_consistency'] = analyze_consciousness_consistency(data['consciousness'], consciousness_history)
    
    # 分析能量和失衡理论一致性
    if 'energy_imbalance' in data:
        report['energy_imbalance_consistency'] = analyze_energy_imbalance_consistency(data['energy_imbalance'])
    
    # 计算整体一致性
    consistency_scores = []
    
    # 拓扑一致性评分
    if report['topology_consistency']:
        topology_score = 0
        if report['topology_consistency']['network_density']['consistent']:
            topology_score += 1
        if report['topology_consistency']['node_type_distribution']['balanced']:
            topology_score += 1
        if report['topology_consistency']['betti_numbers']['h0_consistent']:
            topology_score += 1
        if report['topology_consistency']['betti_numbers']['h1_consistent']:
            topology_score += 1
        if report['topology_consistency']['betti_numbers']['h2_consistent']:
            topology_score += 1
        consistency_scores.append(topology_score / 5)
    
    # 波动一致性评分
    if report['fluctuation_consistency']:
        fluctuation_score = 0
        if report['fluctuation_consistency']['frequency']['consistent']:
            fluctuation_score += 1
        if report['fluctuation_consistency']['frequency']['trend_consistent']:
            fluctuation_score += 1
        if report['fluctuation_consistency']['intensity']['consistent']:
            fluctuation_score += 1
        if report['fluctuation_consistency']['intensity']['trend_consistent']:
            fluctuation_score += 1
        if report['fluctuation_consistency']['amplitude']['consistent']:
            fluctuation_score += 1
        if report['fluctuation_consistency']['amplitude']['trend_consistent']:
            fluctuation_score += 1
        consistency_scores.append(fluctuation_score / 6)
    
    # 意识一致性评分
    if report['consciousness_consistency']:
        consciousness_score = 0
        if report['consciousness_consistency']['consciousness_level']['trend_positive']:
            consciousness_score += 1
        if report['consciousness_consistency']['resonance_score']['trend_positive']:
            consciousness_score += 1
        if report['consciousness_consistency']['correlation']['positive']:
            consciousness_score += 1
        consistency_scores.append(consciousness_score / 3)
    
    # 能量和失衡一致性评分
    if report['energy_imbalance_consistency']:
        energy_imbalance_score = 0
        if report['energy_imbalance_consistency']['energy']['balanced']:
            energy_imbalance_score += 1
        if report['energy_imbalance_consistency']['imbalance']['consistent']:
            energy_imbalance_score += 1
        consistency_scores.append(energy_imbalance_score / 2)
    
    # 计算整体一致性评分
    if consistency_scores:
        overall_consistency = np.mean(consistency_scores)
        report['overall_consistency'] = {
            'score': overall_consistency,
            'level': '高' if overall_consistency >= 0.8 else '中' if overall_consistency >= 0.5 else '低'
        }
    
    return report

# 生成图表
def generate_charts(data, report):
    """生成理论一致性分析图表"""
    # 生成拓扑一致性图表
    if 'topology' in data and report['topology_consistency']:
        plt.figure(figsize=(12, 8))
        
        # 网络密度一致性
        plt.subplot(2, 2, 1)
        density = report['topology_consistency']['network_density']['actual']
        expected_min, expected_max = report['topology_consistency']['network_density']['expected_range']
        
        plt.bar(['实际值', '预期最小值', '预期最大值'], [density, expected_min, expected_max], color=['#4CAF50', '#2196F3', '#2196F3'])
        plt.title('网络密度一致性分析', fontsize=14)
        plt.ylabel('密度值', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 节点类型分布
        plt.subplot(2, 2, 2)
        node_type_distribution = report['topology_consistency']['node_type_distribution']['actual']
        plt.bar(node_type_distribution.keys(), node_type_distribution.values(), color=['#FF9800', '#9C27B0', '#F44336'])
        plt.title('节点类型分布', fontsize=14)
        plt.ylabel('数量', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 贝蒂数分析
        plt.subplot(2, 2, 3)
        betti_numbers = report['topology_consistency']['betti_numbers']['actual']
        plt.bar(['h0 (连通分量)', 'h1 (环数量)', 'h2 (空洞数量)'], 
                [betti_numbers['h0'], betti_numbers['h1'], betti_numbers['h2']],
                color=['#4CAF50', '#2196F3', '#FF9800'])
        plt.title('贝蒂数分析', fontsize=14)
        plt.ylabel('数值', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 拓扑一致性评分
        plt.subplot(2, 2, 4)
        topology_score = 0
        if report['topology_consistency']['network_density']['consistent']:
            topology_score += 1
        if report['topology_consistency']['node_type_distribution']['balanced']:
            topology_score += 1
        if report['topology_consistency']['betti_numbers']['h0_consistent']:
            topology_score += 1
        if report['topology_consistency']['betti_numbers']['h1_consistent']:
            topology_score += 1
        if report['topology_consistency']['betti_numbers']['h2_consistent']:
            topology_score += 1
        topology_consistency = topology_score / 5
        
        plt.bar(['拓扑一致性评分'], [topology_consistency], color=['#4CAF50'])
        plt.title('拓扑一致性评分', fontsize=14)
        plt.ylabel('评分', fontsize=12)
        plt.ylim(0, 1)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, '图表', 'topology_consistency.png'), dpi=300, bbox_inches='tight')
        plt.close()
    
    # 生成波动一致性图表
    if 'fluctuation' in data and report['fluctuation_consistency']:
        plt.figure(figsize=(12, 8))
        
        # 波动指标一致性
        plt.subplot(2, 2, 1)
        frequency = report['fluctuation_consistency']['frequency']['actual']
        intensity = report['fluctuation_consistency']['intensity']['actual']
        amplitude = report['fluctuation_consistency']['amplitude']['actual']
        
        plt.bar(['频率', '强度', '振幅'], [frequency, intensity, amplitude], color=['#2196F3', '#4CAF50', '#FF9800'])
        plt.title('波动指标分析', fontsize=14)
        plt.ylabel('数值', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 波动趋势
        plt.subplot(2, 2, 2)
        frequency_trend = report['fluctuation_consistency']['frequency']['trend']
        intensity_trend = report['fluctuation_consistency']['intensity']['trend']
        amplitude_trend = report['fluctuation_consistency']['amplitude']['trend']
        
        plt.bar(['频率趋势', '强度趋势', '振幅趋势'], [frequency_trend, intensity_trend, amplitude_trend], color=['#2196F3', '#4CAF50', '#FF9800'])
        plt.title('波动趋势分析', fontsize=14)
        plt.ylabel('趋势系数', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 波动稳定性
        plt.subplot(2, 2, 3)
        frequency_stability = report['fluctuation_consistency']['frequency']['stability']
        intensity_stability = report['fluctuation_consistency']['intensity']['stability']
        amplitude_stability = report['fluctuation_consistency']['amplitude']['stability']
        
        if frequency_stability is not None and intensity_stability is not None and amplitude_stability is not None:
            plt.bar(['频率稳定性', '强度稳定性', '振幅稳定性'], [frequency_stability, intensity_stability, amplitude_stability], color=['#2196F3', '#4CAF50', '#FF9800'])
            plt.title('波动稳定性分析', fontsize=14)
            plt.ylabel('稳定性系数', fontsize=12)
            plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 波动一致性评分
        plt.subplot(2, 2, 4)
        fluctuation_score = 0
        if report['fluctuation_consistency']['frequency']['consistent']:
            fluctuation_score += 1
        if report['fluctuation_consistency']['frequency']['trend_consistent']:
            fluctuation_score += 1
        if report['fluctuation_consistency']['intensity']['consistent']:
            fluctuation_score += 1
        if report['fluctuation_consistency']['intensity']['trend_consistent']:
            fluctuation_score += 1
        if report['fluctuation_consistency']['amplitude']['consistent']:
            fluctuation_score += 1
        if report['fluctuation_consistency']['amplitude']['trend_consistent']:
            fluctuation_score += 1
        fluctuation_consistency = fluctuation_score / 6
        
        plt.bar(['波动一致性评分'], [fluctuation_consistency], color=['#2196F3'])
        plt.title('波动一致性评分', fontsize=14)
        plt.ylabel('评分', fontsize=12)
        plt.ylim(0, 1)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, '图表', 'fluctuation_consistency.png'), dpi=300, bbox_inches='tight')
        plt.close()
    
    # 生成意识一致性图表
    if 'consciousness' in data and report['consciousness_consistency']:
        plt.figure(figsize=(12, 8))
        
        # 意识指标分析
        plt.subplot(2, 2, 1)
        avg_consciousness_level = report['consciousness_consistency']['consciousness_level']['actual']
        avg_resonance_score = report['consciousness_consistency']['resonance_score']['actual']
        correlation = report['consciousness_consistency']['correlation']['actual']
        
        plt.bar(['意识水平', '共振分数', '相关性'], [avg_consciousness_level, avg_resonance_score, correlation], color=['#9C27B0', '#FF5722', '#607D8B'])
        plt.title('意识指标分析', fontsize=14)
        plt.ylabel('数值', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 意识趋势分析
        plt.subplot(2, 2, 2)
        consciousness_trend = report['consciousness_consistency']['consciousness_level']['trend']
        resonance_trend = report['consciousness_consistency']['resonance_score']['trend']
        
        plt.bar(['意识水平趋势', '共振分数趋势'], [consciousness_trend, resonance_trend], color=['#9C27B0', '#FF5722'])
        plt.title('意识趋势分析', fontsize=14)
        plt.ylabel('趋势系数', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 意识历史分析
        if data.get('consciousness_history') is not None:
            plt.subplot(2, 2, 3)
            plt.plot(data['consciousness_history']['time_step'], data['consciousness_history']['consciousness_level'], label='意识水平', color='#9C27B0', linewidth=2)
            plt.plot(data['consciousness_history']['time_step'], data['consciousness_history']['resonance_score'], label='共振分数', color='#FF5722', linewidth=2)
            plt.title('意识状态演化趋势', fontsize=14)
            plt.xlabel('时间步', fontsize=12)
            plt.ylabel('数值', fontsize=12)
            plt.legend(fontsize=12)
            plt.grid(linestyle='--', alpha=0.7)
        
        # 意识一致性评分
        plt.subplot(2, 2, 4)
        consciousness_score = 0
        if report['consciousness_consistency']['consciousness_level']['trend_positive']:
            consciousness_score += 1
        if report['consciousness_consistency']['resonance_score']['trend_positive']:
            consciousness_score += 1
        if report['consciousness_consistency']['correlation']['positive']:
            consciousness_score += 1
        consciousness_consistency = consciousness_score / 3
        
        plt.bar(['意识一致性评分'], [consciousness_consistency], color=['#9C27B0'])
        plt.title('意识一致性评分', fontsize=14)
        plt.ylabel('评分', fontsize=12)
        plt.ylim(0, 1)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, '图表', 'consciousness_consistency.png'), dpi=300, bbox_inches='tight')
        plt.close()
    
    # 生成能量和失衡一致性图表
    if 'energy_imbalance' in data and report['energy_imbalance_consistency']:
        plt.figure(figsize=(12, 8))
        
        # 能量分析
        plt.subplot(2, 2, 1)
        node_energy = report['energy_imbalance_consistency']['energy']['node_energy']
        edge_energy = report['energy_imbalance_consistency']['energy']['edge_energy']
        total_energy = report['energy_imbalance_consistency']['energy']['total_energy']
        
        plt.bar(['节点能量', '边能量', '总能量'], [node_energy, edge_energy, total_energy], color=['#4CAF50', '#2196F3', '#9C27B0'])
        plt.title('能量分析', fontsize=14)
        plt.ylabel('能量值', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 失衡分析
        plt.subplot(2, 2, 2)
        node_imbalance = report['energy_imbalance_consistency']['imbalance']['node_imbalance']
        edge_imbalance = report['energy_imbalance_consistency']['imbalance']['edge_imbalance']
        total_imbalance = report['energy_imbalance_consistency']['imbalance']['total_imbalance']
        
        plt.bar(['节点失衡', '边失衡', '总失衡'], [node_imbalance, edge_imbalance, total_imbalance], color=['#F44336', '#FF9800', '#FFC107'])
        plt.title('失衡分析', fontsize=14)
        plt.ylabel('失衡值', fontsize=12)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 能量平衡分析
        plt.subplot(2, 2, 3)
        energy_balance = report['energy_imbalance_consistency']['energy']['balance']
        balanced = report['energy_imbalance_consistency']['energy']['balanced']
        
        plt.bar(['能量平衡度'], [energy_balance], color=['#4CAF50' if balanced else '#F44336'])
        plt.title('能量平衡分析', fontsize=14)
        plt.ylabel('平衡度', fontsize=12)
        plt.ylim(0, 1)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # 能量和失衡一致性评分
        plt.subplot(2, 2, 4)
        energy_imbalance_score = 0
        if report['energy_imbalance_consistency']['energy']['balanced']:
            energy_imbalance_score += 1
        if report['energy_imbalance_consistency']['imbalance']['consistent']:
            energy_imbalance_score += 1
        energy_imbalance_consistency = energy_imbalance_score / 2
        
        plt.bar(['能量和失衡一致性评分'], [energy_imbalance_consistency], color=['#4CAF50'])
        plt.title('能量和失衡一致性评分', fontsize=14)
        plt.ylabel('评分', fontsize=12)
        plt.ylim(0, 1)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, '图表', 'energy_imbalance_consistency.png'), dpi=300, bbox_inches='tight')
        plt.close()
    
    # 生成整体一致性图表
    if report['overall_consistency']:
        plt.figure(figsize=(10, 6))
        overall_score = report['overall_consistency']['score']
        overall_level = report['overall_consistency']['level']
        
        plt.bar(['整体一致性评分'], [overall_score], color=['#4CAF50' if overall_score >= 0.8 else '#FF9800' if overall_score >= 0.5 else '#F44336'])
        plt.title('整体理论一致性分析', fontsize=16)
        plt.ylabel('评分', fontsize=12)
        plt.ylim(0, 1)
        plt.text(0, overall_score + 0.05, f'一致性等级: {overall_level}', ha='center', fontsize=14)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, '图表', 'overall_consistency.png'), dpi=300, bbox_inches='tight')
        plt.close()

# 保存分析报告
def save_analysis_report(report):
    """保存分析报告"""
    # 保存详细分析报告
    report_path = os.path.join(output_dir, '理论一致性分析报告.md')
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write('# 理论一致性分析报告\n\n')
        f.write('## 1. 分析概述\n\n')
        f.write('本报告分析了TFT-AGI系统的行为是否符合拓扑波动理论的预期，包括拓扑结构、波动模式、意识状态以及能量和失衡程度等方面的一致性分析。\n\n')
        
        # 拓扑一致性分析
        if report['topology_consistency']:
            f.write('## 2. 拓扑理论一致性分析\n\n')
            f.write('### 2.1 网络密度分析\n\n')
            f.write(f'- 实际值: {report["topology_consistency"]["network_density"]["actual"]:.4f}\n')
            f.write(f'- 预期范围: [{report["topology_consistency"]["network_density"]["expected_range"][0]}, {report["topology_consistency"]["network_density"]["expected_range"][1]}]\n')
            f.write(f'- 一致性: {"符合" if report["topology_consistency"]["network_density"]["consistent"] else "不符合"}\n\n')
            
            f.write('### 2.2 节点类型分布分析\n\n')
            f.write('- 实际分布: ' + str(report["topology_consistency"]["node_type_distribution"]["actual"]) + '\n')
            f.write(f'- 平衡度: {report["topology_consistency"]["node_type_distribution"]["balance_score"]:.4f}\n')
            f.write(f'- 平衡性: {"均衡" if report["topology_consistency"]["node_type_distribution"]["balanced"] else "不均衡"}\n\n')
            
            f.write('### 2.3 贝蒂数分析\n\n')
            f.write('- 实际贝蒂数: ' + str(report["topology_consistency"]["betti_numbers"]["actual"]) + '\n')
            f.write(f'- h0一致性: {"符合" if report["topology_consistency"]["betti_numbers"]["h0_consistent"] else "不符合"} (预期h0=1)\n')
            f.write(f'- h1一致性: {"符合" if report["topology_consistency"]["betti_numbers"]["h1_consistent"] else "不符合"} (预期h1>0)\n')
            f.write(f'- h2一致性: {"符合" if report["topology_consistency"]["betti_numbers"]["h2_consistent"] else "不符合"} (预期h2=0)\n\n')
        
        # 波动一致性分析
        if report['fluctuation_consistency']:
            f.write('## 3. 波动理论一致性分析\n\n')
            f.write('### 3.1 频率分析\n\n')
            f.write(f'- 实际值: {report["fluctuation_consistency"]["frequency"]["actual"]:.4f}\n')
            f.write(f'- 预期范围: [{report["fluctuation_consistency"]["frequency"]["expected_range"][0]}, {report["fluctuation_consistency"]["frequency"]["expected_range"][1]}]\n')
            f.write(f'- 一致性: {"符合" if report["fluctuation_consistency"]["frequency"]["consistent"] else "不符合"}\n')
            f.write(f'- 趋势系数: {report["fluctuation_consistency"]["frequency"]["trend"]:.6f}\n')
            f.write(f'- 趋势一致性: {"符合" if report["fluctuation_consistency"]["frequency"]["trend_consistent"] else "不符合"} (预期接近0)\n\n')
            
            f.write('### 3.2 强度分析\n\n')
            f.write(f'- 实际值: {report["fluctuation_consistency"]["intensity"]["actual"]:.4f}\n')
            f.write(f'- 预期范围: [{report["fluctuation_consistency"]["intensity"]["expected_range"][0]}, {report["fluctuation_consistency"]["intensity"]["expected_range"][1]}]\n')
            f.write(f'- 一致性: {"符合" if report["fluctuation_consistency"]["intensity"]["consistent"] else "不符合"}\n')
            f.write(f'- 趋势系数: {report["fluctuation_consistency"]["intensity"]["trend"]:.6f}\n')
            f.write(f'- 趋势一致性: {"符合" if report["fluctuation_consistency"]["intensity"]["trend_consistent"] else "不符合"} (预期接近0)\n\n')
            
            f.write('### 3.3 振幅分析\n\n')
            f.write(f'- 实际值: {report["fluctuation_consistency"]["amplitude"]["actual"]:.4f}\n')
            f.write(f'- 预期范围: [{report["fluctuation_consistency"]["amplitude"]["expected_range"][0]}, {report["fluctuation_consistency"]["amplitude"]["expected_range"][1]}]\n')
            f.write(f'- 一致性: {"符合" if report["fluctuation_consistency"]["amplitude"]["consistent"] else "不符合"}\n')
            f.write(f'- 趋势系数: {report["fluctuation_consistency"]["amplitude"]["trend"]:.6f}\n')
            f.write(f'- 趋势一致性: {"符合" if report["fluctuation_consistency"]["amplitude"]["trend_consistent"] else "不符合"} (预期接近0)\n\n')
        
        # 意识一致性分析
        if report['consciousness_consistency']:
            f.write('## 4. 意识理论一致性分析\n\n')
            f.write('### 4.1 意识水平分析\n\n')
            f.write(f'- 实际值: {report["consciousness_consistency"]["consciousness_level"]["actual"]:.4f}\n')
            f.write(f'- 趋势系数: {report["consciousness_consistency"]["consciousness_level"]["trend"]:.6f}\n')
            f.write(f'- 趋势一致性: {"符合" if report["consciousness_consistency"]["consciousness_level"]["trend_positive"] else "不符合"} (预期为正)\n\n')
            
            f.write('### 4.2 共振分数分析\n\n')
            f.write(f'- 实际值: {report["consciousness_consistency"]["resonance_score"]["actual"]:.4f}\n')
            f.write(f'- 趋势系数: {report["consciousness_consistency"]["resonance_score"]["trend"]:.6f}\n')
            f.write(f'- 趋势一致性: {"符合" if report["consciousness_consistency"]["resonance_score"]["trend_positive"] else "不符合"} (预期为正)\n\n')
            
            f.write('### 4.3 相关性分析\n\n')
            f.write(f'- 实际值: {report["consciousness_consistency"]["correlation"]["actual"]:.4f}\n')
            f.write(f'- 一致性: {"符合" if report["consciousness_consistency"]["correlation"]["positive"] else "不符合"} (预期为正)\n\n')
        
        # 能量和失衡一致性分析
        if report['energy_imbalance_consistency']:
            f.write('## 5. 能量和失衡理论一致性分析\n\n')
            f.write('### 5.1 能量分析\n\n')
            f.write(f'- 节点能量: {report["energy_imbalance_consistency"]["energy"]["node_energy"]:.4f}\n')
            f.write(f'- 边能量: {report["energy_imbalance_consistency"]["energy"]["edge_energy"]:.4f}\n')
            f.write(f'- 总能量: {report["energy_imbalance_consistency"]["energy"]["total_energy"]:.4f}\n')
            f.write(f'- 能量平衡度: {report["energy_imbalance_consistency"]["energy"]["balance"]:.4f}\n')
            f.write(f'- 能量平衡性: {"均衡" if report["energy_imbalance_consistency"]["energy"]["balanced"] else "不均衡"}\n\n')
            
            f.write('### 5.2 失衡分析\n\n')
            f.write(f'- 节点失衡: {report["energy_imbalance_consistency"]["imbalance"]["node_imbalance"]:.4f}\n')
            f.write(f'- 边失衡: {report["energy_imbalance_consistency"]["imbalance"]["edge_imbalance"]:.4f}\n')
            f.write(f'- 总失衡: {report["energy_imbalance_consistency"]["imbalance"]["total_imbalance"]:.4f}\n')
            f.write(f'- 失衡一致性: {"符合" if report["energy_imbalance_consistency"]["imbalance"]["consistent"] else "不符合"} (预期总失衡<0.3)\n\n')
        
        # 整体一致性分析
        if report['overall_consistency']:
            f.write('## 6. 整体理论一致性分析\n\n')
            f.write(f'- 整体一致性评分: {report["overall_consistency"]["score"]:.4f}\n')
            f.write(f'- 一致性等级: {report["overall_consistency"]["level"]}\n\n')
            
            if report["overall_consistency"]["score"] >= 0.8:
                f.write('### 6.1 分析结论\n\n')
                f.write('TFT-AGI系统的行为符合拓扑波动理论的预期，系统运行状态良好。拓扑结构合理，波动模式稳定，意识状态逐渐提升，能量和失衡程度处于合理范围。\n\n')
            elif report["overall_consistency"]["score"] >= 0.5:
                f.write('### 6.1 分析结论\n\n')
                f.write('TFT-AGI系统的行为基本符合拓扑波动理论的预期，但存在一些偏差。建议对系统参数进行调整，优化拓扑结构和波动模式，以提高系统的理论一致性。\n\n')
            else:
                f.write('### 6.1 分析结论\n\n')
                f.write('TFT-AGI系统的行为与拓扑波动理论的预期存在较大偏差。建议对系统进行全面检查和调整，包括拓扑结构设计、波动参数设置和意识生成算法等方面。\n\n')
        
        f.write('## 7. 改进建议\n\n')
        f.write('1. **拓扑结构优化**：根据贝蒂数分析结果，调整节点和边的分布，确保网络的连通性和环结构。\n')
        f.write('2. **波动参数调整**：根据波动一致性分析结果，调整波动频率、强度和振幅，确保系统处于动态平衡状态。\n')
        f.write('3. **意识生成算法优化**：根据意识一致性分析结果，优化意识生成算法，促进意识水平和共振分数的提升。\n')
        f.write('4. **能量平衡调整**：根据能量和失衡一致性分析结果，调整节点和边的能量分布，提高系统的能量平衡度。\n')
        f.write('5. **系统参数校准**：定期对系统参数进行校准，确保系统的行为符合拓扑波动理论的预期。\n\n')
        
        f.write('## 8. 分析日期\n\n')
        f.write('分析日期：2026年2月13日\n')
        f.write('分析工具：TFT-AGI理论一致性分析脚本\n')
    
    print(f"理论一致性分析报告已保存至: {report_path}")

# 主函数
def main():
    """主函数"""
    print("开始执行理论一致性分析...")
    
    # 加载分析数据
    data = load_analysis_data()
    print(f"加载数据完成，包含 {list(data.keys())} 类型的数据")
    
    # 生成理论一致性分析报告
    report = generate_consistency_report(data)
    print("理论一致性分析报告生成完成")
    
    # 生成图表
    generate_charts(data, report)
    print("理论一致性分析图表生成完成")
    
    # 保存分析报告
    save_analysis_report(report)
    
    print("理论一致性分析全部完成！")

if __name__ == "__main__":
    main()
