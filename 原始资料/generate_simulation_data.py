#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成TFT-AGI项目的模拟数据集
"""

import numpy as np
import pandas as pd
import os

# 确保原始资料目录存在
os.makedirs('D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\原始资料', exist_ok=True)

# 生成拓扑网络节点数据
def generate_topology_nodes():
    """生成拓扑网络节点数据"""
    n_nodes = 50
    node_types = ['concept', 'emotion', 'memory']
    
    data = {
        'node_id': [f'node_{i}' for i in range(n_nodes)],
        'type': np.random.choice(node_types, size=n_nodes),
        'stability': np.random.uniform(0.3, 0.8, size=n_nodes),
        'activation': np.random.uniform(0.1, 0.6, size=n_nodes),
        'complexity': np.random.uniform(0.2, 0.7, size=n_nodes)
    }
    
    df = pd.DataFrame(data)
    df.to_csv('D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\原始资料\\topology_nodes_simulation_data.csv', index=False)
    print("拓扑网络节点数据生成完成")

# 生成拓扑网络边数据
def generate_topology_edges():
    """生成拓扑网络边数据"""
    n_nodes = 50
    n_edges = 200  # 平均每个节点4条边
    
    data = []
    for i in range(n_edges):
        source_node = f'node_{np.random.randint(n_nodes)}'
        target_node = f'node_{np.random.randint(n_nodes)}'
        while source_node == target_node:
            target_node = f'node_{np.random.randint(n_nodes)}'
        
        weight = np.random.uniform(0.1, 1.0)
        strength = np.random.uniform(0.1, 0.8)
        
        data.append([source_node, target_node, weight, strength])
    
    df = pd.DataFrame(data, columns=['source_node', 'target_node', 'weight', 'strength'])
    df.to_csv('D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\原始资料\\topology_edges_simulation_data.csv', index=False)
    print("拓扑网络边数据生成完成")

# 生成波动模式数据
def generate_fluctuation_data():
    """生成波动模式数据"""
    n_steps = 1000
    time_steps = np.arange(n_steps)
    
    # 基于正弦波生成频率数据，添加随机扰动
    frequency = 0.01 * np.sin(0.01 * time_steps) + 0.1 + np.random.normal(0, 0.02, size=n_steps)
    frequency = np.clip(frequency, 0.05, 0.15)
    
    # 生成强度数据，与频率相关
    intensity = 0.5 * np.sin(0.02 * time_steps) + 0.5 + np.random.normal(0, 0.1, size=n_steps)
    intensity = np.clip(intensity, 0.1, 0.9)
    
    # 生成振幅数据，与强度相关
    amplitude = intensity * 0.5 + np.random.normal(0, 0.05, size=n_steps)
    amplitude = np.clip(amplitude, 0.05, 0.5)
    
    data = {
        'time_step': time_steps,
        'frequency': frequency,
        'intensity': intensity,
        'amplitude': amplitude
    }
    
    df = pd.DataFrame(data)
    df.to_csv('D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\原始资料\\fluctuation_simulation_data.csv', index=False)
    print("波动模式数据生成完成")

# 生成意识状态数据
def generate_consciousness_data():
    """生成意识状态数据"""
    n_steps = 1000
    time_steps = np.arange(n_steps)
    
    # 生成意识水平数据，从0开始逐渐增长
    consciousness_level = 0.01 * np.log(1 + time_steps) + np.random.normal(0, 0.02, size=n_steps)
    consciousness_level = np.clip(consciousness_level, 0.0, 1.0)
    
    # 生成共振分数数据，与意识水平相关
    resonance_score = 0.5 * consciousness_level + 0.3 * np.sin(0.01 * time_steps) + np.random.normal(0, 0.05, size=n_steps)
    resonance_score = np.clip(resonance_score, 0.0, 1.0)
    
    # 生成系统状态数据
    system_states = []
    for cl in consciousness_level:
        if cl < 0.3:
            system_states.append('initializing')
        elif cl < 0.6:
            system_states.append('evolving')
        else:
            system_states.append('mature')
    
    data = {
        'time_step': time_steps,
        'consciousness_level': consciousness_level,
        'resonance_score': resonance_score,
        'system_state': system_states
    }
    
    df = pd.DataFrame(data)
    df.to_csv('D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\原始资料\\consciousness_simulation_data.csv', index=False)
    print("意识状态数据生成完成")

# 生成伦理校准数据
def generate_ethics_data():
    """生成伦理校准数据"""
    n_scenarios = 100
    scenario_types = ['privacy', 'harm', 'justice', 'autonomy']
    
    data = {
        'scenario_id': [f'scenario_{i}' for i in range(n_scenarios)],
        'scenario_type': np.random.choice(scenario_types, size=n_scenarios),
        'ethics_score': np.random.uniform(0.1, 0.9, size=n_scenarios),
        'constraint_results': np.random.choice(['valid', 'invalid'], size=n_scenarios, p=[0.8, 0.2])
    }
    
    df = pd.DataFrame(data)
    df.to_csv('D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\原始资料\\ethics_simulation_data.csv', index=False)
    print("伦理校准数据生成完成")

# 主函数
def main():
    """主函数"""
    print("开始生成TFT-AGI模拟数据集...")
    generate_topology_nodes()
    generate_topology_edges()
    generate_fluctuation_data()
    generate_consciousness_data()
    generate_ethics_data()
    print("所有模拟数据集生成完成！")

if __name__ == "__main__":
    main()
