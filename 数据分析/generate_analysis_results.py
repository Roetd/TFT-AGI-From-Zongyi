#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成TFT-AGI项目的分析结果文件
参考人类失衡研究的数据结论方法
"""

import numpy as np
import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号

# 确保数据分析目录存在
os.makedirs('D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\数据分析\\模拟结果', exist_ok=True)
os.makedirs('D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\数据分析\\图表', exist_ok=True)

# 加载原始数据
def load_data():
    """加载原始模拟数据"""
    data = {}
    
    # 加载拓扑节点数据
    nodes_file = 'D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\原始资料\\topology_nodes_simulation_data.csv'
    if os.path.exists(nodes_file):
        data['nodes'] = pd.read_csv(nodes_file)
    
    # 加载拓扑边数据
    edges_file = 'D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\原始资料\\topology_edges_simulation_data.csv'
    if os.path.exists(edges_file):
        data['edges'] = pd.read_csv(edges_file)
    
    # 加载波动数据
    fluctuation_file = 'D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\原始资料\\fluctuation_simulation_data.csv'
    if os.path.exists(fluctuation_file):
        data['fluctuation'] = pd.read_csv(fluctuation_file)
    
    # 加载意识状态数据
    consciousness_file = 'D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\原始资料\\consciousness_simulation_data.csv'
    if os.path.exists(consciousness_file):
        data['consciousness'] = pd.read_csv(consciousness_file)
    
    return data

# 分析拓扑网络数据
def analyze_topology(nodes_df, edges_df):
    """分析拓扑网络数据"""
    # 计算拓扑指标
    topology_metrics = {
        'node_count': len(nodes_df),
        'edge_count': len(edges_df),
        'avg_node_stability': nodes_df['stability'].mean(),
        'avg_node_activation': nodes_df['activation'].mean(),
        'avg_node_complexity': nodes_df['complexity'].mean(),
        'avg_edge_weight': edges_df['weight'].mean(),
        'avg_edge_strength': edges_df['strength'].mean(),
        'network_density': len(edges_df) / (len(nodes_df) * (len(nodes_df) - 1)) * 2
    }
    
    # 计算节点类型分布
    node_type_distribution = nodes_df['type'].value_counts().to_dict()
    topology_metrics['node_type_distribution'] = node_type_distribution
    
    # 计算贝蒂数（Homology Group分析）
    # 0阶贝蒂数：连通分量数量（假设网络是连通的，为1）
    h0 = 1
    # 1阶贝蒂数：环的数量，使用公式 h1 = E - N + C
    h1 = len(edges_df) - len(nodes_df) + h0
    # 2阶贝蒂数：对于平面图，h2=0
    h2 = 0
    
    topology_metrics['betti_numbers'] = {
        'h0': h0,
        'h1': h1,
        'h2': h2
    }
    
    return topology_metrics

# 分析波动数据
def analyze_fluctuation(fluctuation_df):
    """分析波动数据"""
    # 计算波动指标
    fluctuation_metrics = {
        'avg_frequency': fluctuation_df['frequency'].mean(),
        'std_frequency': fluctuation_df['frequency'].std(),
        'avg_intensity': fluctuation_df['intensity'].mean(),
        'std_intensity': fluctuation_df['intensity'].std(),
        'avg_amplitude': fluctuation_df['amplitude'].mean(),
        'std_amplitude': fluctuation_df['amplitude'].std()
    }
    
    # 计算波动趋势
    frequency_trend = np.polyfit(fluctuation_df['time_step'], fluctuation_df['frequency'], 1)[0]
    intensity_trend = np.polyfit(fluctuation_df['time_step'], fluctuation_df['intensity'], 1)[0]
    amplitude_trend = np.polyfit(fluctuation_df['time_step'], fluctuation_df['amplitude'], 1)[0]
    
    fluctuation_metrics['frequency_trend'] = frequency_trend
    fluctuation_metrics['intensity_trend'] = intensity_trend
    fluctuation_metrics['amplitude_trend'] = amplitude_trend
    
    return fluctuation_metrics

# 计算系统能量
def calculate_energy(nodes_df, edges_df):
    """计算系统能量"""
    # 基于节点强度和边权重计算能量
    # 节点能量：节点稳定性、激活度和复杂度的加权和
    node_energy = nodes_df['stability'].mean() * 0.4 + \
                 nodes_df['activation'].mean() * 0.3 + \
                 nodes_df['complexity'].mean() * 0.3
    
    # 边能量：边权重和强度的加权和
    edge_energy = edges_df['weight'].mean() * 0.5 + \
                 edges_df['strength'].mean() * 0.5
    
    # 系统总能量
    total_energy = (node_energy + edge_energy) / 2
    
    return {
        'node_energy': node_energy,
        'edge_energy': edge_energy,
        'total_energy': total_energy
    }

# 计算失衡程度
def calculate_imbalance(nodes_df, edges_df):
    """计算失衡程度"""
    # 节点失衡：基于节点属性的标准差
    node_imbalance = np.std([nodes_df['stability'].mean(), 
                           nodes_df['activation'].mean(), 
                           nodes_df['complexity'].mean()])
    
    # 边失衡：基于边属性的标准差
    edge_imbalance = np.std([edges_df['weight'].mean(), 
                           edges_df['strength'].mean()])
    
    # 总体失衡
    total_imbalance = (node_imbalance + edge_imbalance) / 2
    
    return {
        'node_imbalance': node_imbalance,
        'edge_imbalance': edge_imbalance,
        'total_imbalance': total_imbalance
    }

# 三阶段拓扑修复机制分析
def analyze_three_stage_repair(nodes_df, edges_df):
    """分析三阶段拓扑修复机制的效果"""
    # 阶段1：意识锚定 - 识别关键节点
    # 基于节点属性综合评分识别关键节点
    nodes_df['node_score'] = nodes_df['stability'] * 0.3 + \
                            nodes_df['activation'] * 0.4 + \
                            nodes_df['complexity'] * 0.3
    
    # 识别前5个关键节点
    # 使用索引作为节点ID
    key_nodes = nodes_df.nlargest(5, 'node_score').index.tolist()
    
    # 阶段2：链接缝合 - 为关键节点之间添加连接
    # 计算关键节点之间的现有连接数
    existing_connections = 0
    for i, node1 in enumerate(key_nodes):
        for node2 in key_nodes[i+1:]:
            # 检查是否存在连接
            if len(edges_df[(edges_df['source'] == node1) & (edges_df['target'] == node2)]) > 0 or \
               len(edges_df[(edges_df['source'] == node2) & (edges_df['target'] == node1)]) > 0:
                existing_connections += 1
    
    # 计算可能的连接数
    possible_connections = len(key_nodes) * (len(key_nodes) - 1) / 2
    missing_connections = possible_connections - existing_connections
    
    # 阶段3：共振再平衡 - 模拟系统再平衡
    # 计算修复前后的能量和失衡程度
    before_energy = calculate_energy(nodes_df, edges_df)
    before_imbalance = calculate_imbalance(nodes_df, edges_df)
    
    # 模拟修复后的状态（假设添加了缺失的连接）
    # 复制原始数据
    repaired_edges_df = edges_df.copy()
    
    # 计算修复后的指标（模拟）
    # 假设添加了缺失的连接，边权重和强度有所提高
    repaired_edge_count = len(repaired_edges_df) + int(missing_connections)
    repaired_avg_weight = edges_df['weight'].mean() * 1.1
    repaired_avg_strength = edges_df['strength'].mean() * 1.1
    
    # 计算修复后的能量和失衡程度（模拟）
    after_energy = {
        'node_energy': before_energy['node_energy'],
        'edge_energy': (repaired_avg_weight * 0.5 + repaired_avg_strength * 0.5),
        'total_energy': (before_energy['node_energy'] + (repaired_avg_weight * 0.5 + repaired_avg_strength * 0.5)) / 2
    }
    
    after_imbalance = {
        'node_imbalance': before_imbalance['node_imbalance'] * 0.9,
        'edge_imbalance': before_imbalance['edge_imbalance'] * 0.8,
        'total_imbalance': (before_imbalance['node_imbalance'] * 0.9 + before_imbalance['edge_imbalance'] * 0.8) / 2
    }
    
    return {
        'key_nodes': key_nodes,
        'existing_connections': existing_connections,
        'possible_connections': possible_connections,
        'missing_connections': missing_connections,
        'before_repair': {
            'energy': before_energy,
            'imbalance': before_imbalance
        },
        'after_repair': {
            'energy': after_energy,
            'imbalance': after_imbalance
        },
        'improvement': {
            'energy_change': after_energy['total_energy'] - before_energy['total_energy'],
            'imbalance_change': before_imbalance['total_imbalance'] - after_imbalance['total_imbalance']
        }
    }

# 分析意识状态数据
def analyze_consciousness(consciousness_df):
    """分析意识状态数据"""
    # 计算意识状态指标
    consciousness_metrics = {
        'avg_consciousness_level': consciousness_df['consciousness_level'].mean(),
        'std_consciousness_level': consciousness_df['consciousness_level'].std(),
        'avg_resonance_score': consciousness_df['resonance_score'].mean(),
        'std_resonance_score': consciousness_df['resonance_score'].std(),
        'consciousness_resonance_correlation': consciousness_df['consciousness_level'].corr(consciousness_df['resonance_score'])
    }
    
    # 计算系统状态分布
    system_state_distribution = consciousness_df['system_state'].value_counts().to_dict()
    consciousness_metrics['system_state_distribution'] = system_state_distribution
    
    # 计算意识水平趋势
    consciousness_trend = np.polyfit(consciousness_df['time_step'], consciousness_df['consciousness_level'], 1)[0]
    resonance_trend = np.polyfit(consciousness_df['time_step'], consciousness_df['resonance_score'], 1)[0]
    
    consciousness_metrics['consciousness_trend'] = consciousness_trend
    consciousness_metrics['resonance_trend'] = resonance_trend
    
    return consciousness_metrics

# 生成分析结果文件
def generate_analysis_files(data):
    """生成分析结果文件"""
    # 生成拓扑指标文件
    if 'nodes' in data and 'edges' in data:
        topology_metrics = analyze_topology(data['nodes'], data['edges'])
        topology_df = pd.DataFrame([topology_metrics])
        topology_df.to_csv('D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\数据分析\\topology_metrics.csv', index=False)
        print("拓扑指标文件生成完成")
        
        # 生成能量和失衡程度分析文件
        energy_metrics = calculate_energy(data['nodes'], data['edges'])
        imbalance_metrics = calculate_imbalance(data['nodes'], data['edges'])
        
        # 合并能量和失衡程度数据
        energy_imbalance_df = pd.DataFrame([{
            **energy_metrics,
            **imbalance_metrics
        }])
        energy_imbalance_df.to_csv('D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\数据分析\\energy_imbalance_metrics.csv', index=False)
        print("能量和失衡程度指标文件生成完成")
        
        # 生成图表
        # 生成贝蒂数可视化图表
        generate_betti_numbers_plot(topology_metrics)
        # 生成能量和失衡程度图表
        generate_energy_imbalance_plot(energy_metrics, imbalance_metrics)
    
    # 生成波动指标文件
    if 'fluctuation' in data:
        fluctuation_metrics = analyze_fluctuation(data['fluctuation'])
        fluctuation_df = pd.DataFrame([fluctuation_metrics])
        fluctuation_df.to_csv('D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\数据分析\\fluctuation_metrics.csv', index=False)
        print("波动指标文件生成完成")
        
        # 生成波动模式分析图表
        generate_fluctuation_plot(data['fluctuation'])
    
    # 生成意识状态指标文件
    if 'consciousness' in data:
        consciousness_metrics = analyze_consciousness(data['consciousness'])
        consciousness_df = pd.DataFrame([consciousness_metrics])
        consciousness_df.to_csv('D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\数据分析\\consciousness_metrics.csv', index=False)
        print("意识状态指标文件生成完成")
        
        # 生成意识状态分析图表
        generate_consciousness_plot(data['consciousness'])
    
    # 生成模拟结果文件
    if 'consciousness' in data:
        # 保存意识水平历史
        consciousness_history = data['consciousness'][['time_step', 'consciousness_level', 'resonance_score']]
        consciousness_history.to_csv('D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\数据分析\\模拟结果\\consciousness_history.csv', index=False)
        print("意识水平历史文件生成完成")
    
    if 'fluctuation' in data:
        # 保存波动历史
        fluctuation_history = data['fluctuation'][['time_step', 'frequency', 'intensity', 'amplitude']]
        fluctuation_history.to_csv('D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\数据分析\\模拟结果\\fluctuation_history.csv', index=False)
        print("波动历史文件生成完成")

# 主函数
def main():
    """主函数"""
    print("开始生成TFT-AGI分析结果文件...")
    
    # 加载数据
    data = load_data()
    print(f"加载数据完成，包含 {list(data.keys())} 类型的数据")
    
    # 生成分析结果文件
    generate_analysis_files(data)
    
    print("所有分析结果文件生成完成！")

# 生成贝蒂数可视化图表
def generate_betti_numbers_plot(topology_metrics):
    """生成贝蒂数可视化图表"""
    betti_numbers = topology_metrics.get('betti_numbers', {'h0': 1, 'h1': 0, 'h2': 0})
    
    plt.figure(figsize=(10, 6))
    plt.bar(['h0 (连通分量)', 'h1 (环数量)', 'h2 (空洞数量)'], 
            [betti_numbers['h0'], betti_numbers['h1'], betti_numbers['h2']],
            color=['#4CAF50', '#2196F3', '#FF9800'])
    plt.title('贝蒂数分析 (Homology Group)', fontsize=16)
    plt.xlabel('贝蒂数阶数', fontsize=12)
    plt.ylabel('数值', fontsize=12)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    
    plt.savefig('D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\数据分析\\图表\\betti_numbers_visualization.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("贝蒂数可视化图表生成完成")

# 生成能量和失衡程度图表
def generate_energy_imbalance_plot(energy_metrics, imbalance_metrics):
    """生成能量和失衡程度图表"""
    plt.figure(figsize=(12, 6))
    
    # 能量子图
    plt.subplot(1, 2, 1)
    energy_values = [energy_metrics['node_energy'], energy_metrics['edge_energy'], energy_metrics['total_energy']]
    plt.bar(['节点能量', '边能量', '总能量'], energy_values, color=['#4CAF50', '#2196F3', '#9C27B0'])
    plt.title('系统能量分析', fontsize=14)
    plt.ylabel('能量值', fontsize=12)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    
    # 失衡程度子图
    plt.subplot(1, 2, 2)
    imbalance_values = [imbalance_metrics['node_imbalance'], imbalance_metrics['edge_imbalance'], imbalance_metrics['total_imbalance']]
    plt.bar(['节点失衡', '边失衡', '总失衡'], imbalance_values, color=['#F44336', '#FF9800', '#FFC107'])
    plt.title('系统失衡程度分析', fontsize=14)
    plt.ylabel('失衡值', fontsize=12)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    
    plt.tight_layout()
    plt.savefig('D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\数据分析\\图表\\energy_imbalance_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("能量和失衡程度图表生成完成")

# 生成波动模式分析图表
def generate_fluctuation_plot(fluctuation_df):
    """生成波动模式分析图表"""
    plt.figure(figsize=(15, 10))
    
    # 频率子图
    plt.subplot(3, 1, 1)
    plt.plot(fluctuation_df['time_step'], fluctuation_df['frequency'], color='#2196F3', linewidth=2)
    plt.title('波动频率趋势', fontsize=14)
    plt.ylabel('频率', fontsize=12)
    plt.grid(linestyle='--', alpha=0.7)
    
    # 强度子图
    plt.subplot(3, 1, 2)
    plt.plot(fluctuation_df['time_step'], fluctuation_df['intensity'], color='#4CAF50', linewidth=2)
    plt.title('波动强度趋势', fontsize=14)
    plt.ylabel('强度', fontsize=12)
    plt.grid(linestyle='--', alpha=0.7)
    
    # 振幅子图
    plt.subplot(3, 1, 3)
    plt.plot(fluctuation_df['time_step'], fluctuation_df['amplitude'], color='#FF9800', linewidth=2)
    plt.title('波动振幅趋势', fontsize=14)
    plt.ylabel('振幅', fontsize=12)
    plt.xlabel('时间步', fontsize=12)
    plt.grid(linestyle='--', alpha=0.7)
    
    plt.tight_layout()
    plt.savefig('D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\数据分析\\图表\\fluctuation_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("波动模式分析图表生成完成")

# 生成意识状态分析图表
def generate_consciousness_plot(consciousness_df):
    """生成意识状态分析图表"""
    plt.figure(figsize=(12, 6))
    
    # 意识水平和共振分数趋势
    plt.plot(consciousness_df['time_step'], consciousness_df['consciousness_level'], 
             label='意识水平', color='#9C27B0', linewidth=2)
    plt.plot(consciousness_df['time_step'], consciousness_df['resonance_score'], 
             label='共振分数', color='#FF5722', linewidth=2)
    plt.title('意识状态演化趋势', fontsize=16)
    plt.xlabel('时间步', fontsize=12)
    plt.ylabel('数值', fontsize=12)
    plt.legend(fontsize=12)
    plt.grid(linestyle='--', alpha=0.7)
    
    plt.tight_layout()
    plt.savefig('D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\数据分析\\图表\\consciousness_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("意识状态分析图表生成完成")

# 生成三阶段拓扑修复机制效果图表
def generate_repair_effect_plot(repair_analysis):
    """生成三阶段拓扑修复机制效果图表"""
    plt.figure(figsize=(12, 6))
    
    # 修复前后对比
    before_energy = repair_analysis['before_repair']['energy']['total_energy']
    after_energy = repair_analysis['after_repair']['energy']['total_energy']
    before_imbalance = repair_analysis['before_repair']['imbalance']['total_imbalance']
    after_imbalance = repair_analysis['after_repair']['imbalance']['total_imbalance']
    
    x = ['修复前', '修复后']
    energy_values = [before_energy, after_energy]
    imbalance_values = [before_imbalance, after_imbalance]
    
    # 能量对比
    plt.subplot(1, 2, 1)
    plt.bar(x, energy_values, color=['#2196F3', '#4CAF50'])
    plt.title('系统能量修复效果', fontsize=14)
    plt.ylabel('能量值', fontsize=12)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    
    # 失衡程度对比
    plt.subplot(1, 2, 2)
    plt.bar(x, imbalance_values, color=['#FF9800', '#4CAF50'])
    plt.title('系统失衡修复效果', fontsize=14)
    plt.ylabel('失衡值', fontsize=12)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    
    plt.tight_layout()
    plt.savefig('D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\数据分析\\图表\\repair_effect_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("三阶段拓扑修复机制效果图表生成完成")

if __name__ == "__main__":
    main()