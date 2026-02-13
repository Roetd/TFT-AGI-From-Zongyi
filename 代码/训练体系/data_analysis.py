#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据分析模块
参考人类失衡研究的数据处理方法，实现拓扑波动数据的分析和建模
"""

import numpy as np
import pandas as pd
import os
from typing import Dict, List, Tuple
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from scipy import signal
from sklearn.linear_model import LinearRegression

class DataAnalysisModule:
    """数据分析模块类"""
    
    def __init__(self):
        """初始化数据分析模块"""
        self.topology_data = None
        self.fluctuation_data = None
        self.consciousness_data = None
    
    def load_topology_data(self, nodes_file: str = None, edges_file: str = None):
        """加载拓扑网络数据"""
        if nodes_file and edges_file:
            # 从文件加载数据
            self.nodes_df = pd.read_csv(nodes_file)
            self.edges_df = pd.read_csv(edges_file)
        else:
            # 尝试加载默认的模拟数据文件
            default_nodes_file = 'D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\原始资料\\topology_nodes_simulation_data.csv'
            default_edges_file = 'D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\原始资料\\topology_edges_simulation_data.csv'
            
            if os.path.exists(default_nodes_file) and os.path.exists(default_edges_file):
                self.nodes_df = pd.read_csv(default_nodes_file)
                self.edges_df = pd.read_csv(default_edges_file)
            else:
                # 生成模拟数据
                self._generate_topology_simulation_data()
    
    def load_fluctuation_data(self, data_file: str = None):
        """加载波动数据"""
        if data_file:
            # 从文件加载数据
            self.fluctuation_df = pd.read_csv(data_file)
        else:
            # 尝试加载默认的模拟数据文件
            default_file = 'D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\原始资料\\fluctuation_simulation_data.csv'
            
            if os.path.exists(default_file):
                self.fluctuation_df = pd.read_csv(default_file)
            else:
                # 生成模拟数据
                self._generate_fluctuation_simulation_data()
    
    def load_consciousness_data(self, data_file: str = None):
        """加载意识状态数据"""
        if data_file:
            # 从文件加载数据
            self.consciousness_df = pd.read_csv(data_file)
        else:
            # 尝试加载默认的模拟数据文件
            default_file = 'D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\原始资料\\consciousness_simulation_data.csv'
            
            if os.path.exists(default_file):
                self.consciousness_df = pd.read_csv(default_file)
            else:
                # 生成模拟数据
                self._generate_consciousness_simulation_data()
    
    def _generate_topology_simulation_data(self):
        """生成拓扑网络模拟数据"""
        # 生成节点数据
        n_nodes = 50
        nodes_data = {
            'node_id': [f'node_{i}' for i in range(n_nodes)],
            'type': np.random.choice(['concept', 'emotion', 'memory'], size=n_nodes),
            'stability': np.random.uniform(0.1, 1.0, size=n_nodes),
            'activation': np.random.uniform(0.0, 1.0, size=n_nodes),
            'complexity': np.random.uniform(0.1, 0.9, size=n_nodes)
        }
        self.nodes_df = pd.DataFrame(nodes_data)
        
        # 生成边数据
        n_edges = 150
        edges_data = {
            'source': np.random.choice([f'node_{i}' for i in range(n_nodes)], size=n_edges),
            'target': np.random.choice([f'node_{i}' for i in range(n_nodes)], size=n_edges),
            'weight': np.random.uniform(0.1, 1.0, size=n_edges),
            'strength': np.random.uniform(0.1, 1.0, size=n_edges),
            'stability': np.random.uniform(0.1, 1.0, size=n_edges)
        }
        self.edges_df = pd.DataFrame(edges_data)
    
    def _generate_fluctuation_simulation_data(self):
        """生成波动模拟数据"""
        n_time_steps = 1000
        time_steps = np.arange(n_time_steps)
        
        # 生成多种频率的波动
        frequencies = [0.01, 0.05, 0.1]
        amplitudes = [0.8, 0.5, 0.3]
        
        fluctuation_data = {'time': time_steps}
        for i, (freq, amp) in enumerate(zip(frequencies, amplitudes)):
            noise = np.random.normal(0, 0.1, size=n_time_steps)
            fluctuation_data[f'frequency_{i}'] = amp * np.sin(2 * np.pi * freq * time_steps) + noise
        
        self.fluctuation_df = pd.DataFrame(fluctuation_data)
    
    def _generate_consciousness_simulation_data(self):
        """生成意识状态模拟数据"""
        n_time_steps = 1000
        time_steps = np.arange(n_time_steps)
        
        # 生成意识水平数据，从0开始逐渐增长
        consciousness_level = 0.01 * np.log(1 + time_steps) + np.random.normal(0, 0.02, size=n_time_steps)
        consciousness_level = np.clip(consciousness_level, 0.0, 1.0)
        
        # 生成共振分数数据，与意识水平相关
        resonance_score = 0.5 * consciousness_level + 0.3 * np.sin(0.01 * time_steps) + np.random.normal(0, 0.05, size=n_time_steps)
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
        
        consciousness_data = {
            'time_step': time_steps,
            'consciousness_level': consciousness_level,
            'resonance_score': resonance_score,
            'system_state': system_states
        }
        
        self.consciousness_df = pd.DataFrame(consciousness_data)
    
    def analyze_topology_network(self) -> Dict:
        """分析拓扑网络"""
        if self.nodes_df is None or self.edges_df is None:
            self._generate_topology_simulation_data()
        
        analysis_results = {}
        
        # 节点分析
        analysis_results['nodes'] = {
            'count': len(self.nodes_df),
            'type_distribution': self.nodes_df['type'].value_counts().to_dict(),
            'avg_stability': self.nodes_df['stability'].mean(),
            'avg_activation': self.nodes_df['activation'].mean(),
            'avg_complexity': self.nodes_df['complexity'].mean()
        }
        
        # 边分析
        edge_analysis = {
            'count': len(self.edges_df),
            'avg_weight': self.edges_df['weight'].mean(),
            'avg_strength': self.edges_df['strength'].mean()
        }
        
        # 检查是否有stability列
        if 'stability' in self.edges_df.columns:
            edge_analysis['avg_stability'] = self.edges_df['stability'].mean()
        
        analysis_results['edges'] = edge_analysis
        
        # 网络密度
        n_nodes = len(self.nodes_df)
        max_possible_edges = n_nodes * (n_nodes - 1) / 2
        analysis_results['network_density'] = len(self.edges_df) / max_possible_edges
        
        return analysis_results
    
    def analyze_fluctuation_patterns(self) -> Dict:
        """分析波动模式"""
        if self.fluctuation_df is None:
            self._generate_fluctuation_simulation_data()
        
        analysis_results = {}
        
        # 确定时间列和波动列
        if 'time_step' in self.fluctuation_df.columns:
            time_col = 'time_step'
            fluctuation_columns = [col for col in self.fluctuation_df.columns if col not in ['time_step']]
        elif 'time' in self.fluctuation_df.columns:
            time_col = 'time'
            fluctuation_columns = [col for col in self.fluctuation_df.columns if col not in ['time']]
        else:
            fluctuation_columns = self.fluctuation_df.columns.tolist()
        
        # 基本统计
        analysis_results['basic_stats'] = {}
        
        for col in fluctuation_columns:
            analysis_results['basic_stats'][col] = {
                'mean': self.fluctuation_df[col].mean(),
                'std': self.fluctuation_df[col].std(),
                'min': self.fluctuation_df[col].min(),
                'max': self.fluctuation_df[col].max()
            }
        
        # 相关性分析
        if len(fluctuation_columns) > 1:
            correlation_matrix = self.fluctuation_df[fluctuation_columns].corr()
            analysis_results['correlation_matrix'] = correlation_matrix.to_dict()
        
        return analysis_results
    
    def cluster_topology_nodes(self, n_clusters: int = 3) -> Dict:
        """聚类分析拓扑节点"""
        if self.nodes_df is None:
            self._generate_topology_simulation_data()
        
        # 提取特征
        features = self.nodes_df[['stability', 'activation', 'complexity']].values
        
        # 应用K-means聚类
        kmeans = KMeans(n_clusters=n_clusters, random_state=42)
        clusters = kmeans.fit_predict(features)
        
        # 添加聚类结果到数据框
        self.nodes_df['cluster'] = clusters
        
        # 分析聚类结果
        cluster_analysis = {}
        for i in range(n_clusters):
            cluster_nodes = self.nodes_df[self.nodes_df['cluster'] == i]
            cluster_analysis[f'cluster_{i}'] = {
                'size': len(cluster_nodes),
                'avg_stability': cluster_nodes['stability'].mean(),
                'avg_activation': cluster_nodes['activation'].mean(),
                'avg_complexity': cluster_nodes['complexity'].mean(),
                'type_distribution': cluster_nodes['type'].value_counts().to_dict()
            }
        
        return cluster_analysis
    
    def reduce_fluctuation_dimensionality(self) -> Dict:
        """降维分析波动数据"""
        if self.fluctuation_df is None:
            self._generate_fluctuation_simulation_data()
        
        # 提取波动数据
        if 'time_step' in self.fluctuation_df.columns:
            fluctuation_columns = [col for col in self.fluctuation_df.columns if col != 'time_step']
        elif 'time' in self.fluctuation_df.columns:
            fluctuation_columns = [col for col in self.fluctuation_df.columns if col != 'time']
        else:
            fluctuation_columns = self.fluctuation_df.columns.tolist()
        
        fluctuation_data = self.fluctuation_df[fluctuation_columns].values
        
        # 应用PCA
        pca = PCA(n_components=2)
        reduced_data = pca.fit_transform(fluctuation_data)
        
        # 创建降维结果数据框
        if 'time_step' in self.fluctuation_df.columns:
            reduced_df = pd.DataFrame({
                'time_step': self.fluctuation_df['time_step'],
                'PC1': reduced_data[:, 0],
                'PC2': reduced_data[:, 1]
            })
        elif 'time' in self.fluctuation_df.columns:
            reduced_df = pd.DataFrame({
                'time': self.fluctuation_df['time'],
                'PC1': reduced_data[:, 0],
                'PC2': reduced_data[:, 1]
            })
        
        # 分析结果
        analysis_results = {
            'explained_variance': pca.explained_variance_ratio_.tolist(),
            'total_explained_variance': sum(pca.explained_variance_ratio_),
            'components': pca.components_.tolist()
        }
        
        return analysis_results
    
    def analyze_consciousness_state(self) -> Dict:
        """分析意识状态数据"""
        if not hasattr(self, 'consciousness_df') or self.consciousness_df is None:
            self._generate_consciousness_simulation_data()
        
        analysis_results = {}
        
        # 基本统计
        analysis_results['basic_stats'] = {
            'consciousness_level': {
                'mean': self.consciousness_df['consciousness_level'].mean(),
                'std': self.consciousness_df['consciousness_level'].std(),
                'min': self.consciousness_df['consciousness_level'].min(),
                'max': self.consciousness_df['consciousness_level'].max()
            },
            'resonance_score': {
                'mean': self.consciousness_df['resonance_score'].mean(),
                'std': self.consciousness_df['resonance_score'].std(),
                'min': self.consciousness_df['resonance_score'].min(),
                'max': self.consciousness_df['resonance_score'].max()
            }
        }
        
        # 系统状态分布
        analysis_results['system_state_distribution'] = self.consciousness_df['system_state'].value_counts().to_dict()
        
        # 意识水平与共振分数的相关性
        correlation = self.consciousness_df['consciousness_level'].corr(self.consciousness_df['resonance_score'])
        analysis_results['consciousness_resonance_correlation'] = correlation
        
        return analysis_results
    
    def analyze_fluctuation_spectrum(self) -> Dict:
        """分析波动模式的频谱特性"""
        if self.fluctuation_df is None:
            self._generate_fluctuation_simulation_data()
        
        analysis_results = {}
        
        # 确定时间列和波动列
        if 'time_step' in self.fluctuation_df.columns:
            time_col = 'time_step'
            fluctuation_columns = [col for col in self.fluctuation_df.columns if col not in ['time_step']]
        elif 'time' in self.fluctuation_df.columns:
            time_col = 'time'
            fluctuation_columns = [col for col in self.fluctuation_df.columns if col not in ['time']]
        else:
            fluctuation_columns = self.fluctuation_df.columns.tolist()
        
        # 对每个波动列进行频谱分析
        spectrum_analysis = {}
        for col in fluctuation_columns:
            if pd.api.types.is_numeric_dtype(self.fluctuation_df[col]):
                # 获取数据
                data = self.fluctuation_df[col].values
                
                # 计算频谱
                f, Pxx = signal.welch(data, fs=1.0, nperseg=256)
                
                # 找到主要频率
                dominant_freq = f[np.argmax(Pxx)]
                
                # 计算频谱熵
                psd_normalized = Pxx / np.sum(Pxx)
                spectral_entropy = -np.sum(psd_normalized * np.log2(psd_normalized + 1e-10))
                
                spectrum_analysis[col] = {
                    'dominant_frequency': dominant_freq,
                    'spectral_entropy': spectral_entropy,
                    'frequency_range': {'min': f.min(), 'max': f.max()}
                }
        
        analysis_results['spectrum_analysis'] = spectrum_analysis
        
        return analysis_results
    
    def predict_fluctuation_trend(self, steps: int = 100) -> Dict:
        """预测波动模式的趋势"""
        if self.fluctuation_df is None:
            self._generate_fluctuation_simulation_data()
        
        prediction_results = {}
        
        # 确定时间列和波动列
        if 'time_step' in self.fluctuation_df.columns:
            time_col = 'time_step'
            time_data = self.fluctuation_df[time_col].values
            fluctuation_columns = [col for col in self.fluctuation_df.columns if col not in ['time_step']]
        elif 'time' in self.fluctuation_df.columns:
            time_col = 'time'
            time_data = self.fluctuation_df['time'].values
            fluctuation_columns = [col for col in self.fluctuation_df.columns if col not in ['time']]
        else:
            time_data = np.arange(len(self.fluctuation_df))
            fluctuation_columns = self.fluctuation_df.columns.tolist()
        
        # 对每个波动列进行趋势预测
        predictions = {}
        for col in fluctuation_columns:
            if pd.api.types.is_numeric_dtype(self.fluctuation_df[col]):
                # 获取数据
                data = self.fluctuation_df[col].values
                
                # 准备训练数据
                X = time_data.reshape(-1, 1)
                y = data
                
                # 训练线性回归模型
                model = LinearRegression()
                model.fit(X, y)
                
                # 预测未来值
                future_time = np.arange(time_data[-1] + 1, time_data[-1] + steps + 1).reshape(-1, 1)
                future_predictions = model.predict(future_time)
                
                # 计算趋势斜率
                trend_slope = model.coef_[0]
                trend_direction = 'increasing' if trend_slope > 0 else 'decreasing' if trend_slope < 0 else 'stable'
                
                predictions[col] = {
                    'trend_slope': trend_slope,
                    'trend_direction': trend_direction,
                    'future_predictions': future_predictions.tolist(),
                    'future_time_steps': future_time.flatten().tolist(),
                    'r_squared': model.score(X, y)
                }
        
        prediction_results['predictions'] = predictions
        
        return prediction_results
    
    def generate_insights(self) -> Dict:
        """生成综合洞察"""
        insights = {}
        
        # 拓扑网络洞察
        topology_analysis = self.analyze_topology_network()
        network_stability_score = topology_analysis['nodes']['avg_stability']
        if 'avg_stability' in topology_analysis['edges']:
            network_stability_score = (network_stability_score + topology_analysis['edges']['avg_stability']) / 2
        
        insights['topology_insights'] = {
            'network_complexity': 'high' if topology_analysis['network_density'] > 0.1 else 'medium' if topology_analysis['network_density'] > 0.05 else 'low',
            'node_activation_level': 'high' if topology_analysis['nodes']['avg_activation'] > 0.6 else 'medium' if topology_analysis['nodes']['avg_activation'] > 0.3 else 'low',
            'network_stability': 'high' if network_stability_score > 0.7 else 'medium' if network_stability_score > 0.4 else 'low'
        }
        
        # 波动模式洞察
        fluctuation_analysis = self.analyze_fluctuation_patterns()
        avg_std = np.mean([v['std'] for v in fluctuation_analysis['basic_stats'].values()])
        
        # 波动频谱分析洞察
        spectrum_analysis = self.analyze_fluctuation_spectrum()
        dominant_frequencies = [v['dominant_frequency'] for v in spectrum_analysis['spectrum_analysis'].values()]
        avg_dominant_freq = np.mean(dominant_frequencies) if dominant_frequencies else 0
        
        # 波动趋势预测洞察
        trend_prediction = self.predict_fluctuation_trend(steps=50)
        trend_directions = [v['trend_direction'] for v in trend_prediction['predictions'].values()]
        
        insights['fluctuation_insights'] = {
            'fluctuation_intensity': 'high' if avg_std > 0.5 else 'medium' if avg_std > 0.2 else 'low',
            'pattern_complexity': 'high' if len(fluctuation_analysis['basic_stats']) > 2 else 'medium' if len(fluctuation_analysis['basic_stats']) > 1 else 'low',
            'average_dominant_frequency': avg_dominant_freq,
            'frequency_regime': 'high' if avg_dominant_freq > 0.1 else 'medium' if avg_dominant_freq > 0.05 else 'low',
            'trend_directions': trend_directions
        }
        
        # 聚类洞察
        cluster_analysis = self.cluster_topology_nodes()
        cluster_sizes = [v['size'] for v in cluster_analysis.values()]
        insights['cluster_insights'] = {
            'cluster_distribution': 'balanced' if max(cluster_sizes) / min(cluster_sizes) < 3 else 'unbalanced',
            'dominant_cluster': max(cluster_analysis, key=lambda x: cluster_analysis[x]['size'])
        }
        
        # 意识状态洞察
        consciousness_analysis = self.analyze_consciousness_state()
        insights['consciousness_insights'] = {
            'average_consciousness_level': 'high' if consciousness_analysis['basic_stats']['consciousness_level']['mean'] > 0.6 else 'medium' if consciousness_analysis['basic_stats']['consciousness_level']['mean'] > 0.3 else 'low',
            'average_resonance_score': 'high' if consciousness_analysis['basic_stats']['resonance_score']['mean'] > 0.7 else 'medium' if consciousness_analysis['basic_stats']['resonance_score']['mean'] > 0.4 else 'low',
            'consciousness_resonance_correlation': 'strong' if abs(consciousness_analysis['consciousness_resonance_correlation']) > 0.7 else 'moderate' if abs(consciousness_analysis['consciousness_resonance_correlation']) > 0.4 else 'weak',
            'system_state_distribution': consciousness_analysis['system_state_distribution']
        }
        
        return insights
    
    def get_analysis_summary(self) -> Dict:
        """获取分析摘要"""
        summary = {
            'topology_analysis': self.analyze_topology_network(),
            'fluctuation_analysis': self.analyze_fluctuation_patterns(),
            'fluctuation_spectrum_analysis': self.analyze_fluctuation_spectrum(),
            'fluctuation_trend_prediction': self.predict_fluctuation_trend(),
            'consciousness_analysis': self.analyze_consciousness_state(),
            'cluster_analysis': self.cluster_topology_nodes(),
            'dimensionality_reduction': self.reduce_fluctuation_dimensionality(),
            'insights': self.generate_insights()
        }
        
        return summary

if __name__ == "__main__":
    # 测试数据分析模块
    analysis_module = DataAnalysisModule()
    
    # 加载数据
    print("加载拓扑网络数据...")
    analysis_module.load_topology_data()
    
    print("加载波动数据...")
    analysis_module.load_fluctuation_data()
    
    print("加载意识状态数据...")
    analysis_module.load_consciousness_data()
    
    # 分析拓扑网络
    print("\n分析拓扑网络...")
    topology_results = analysis_module.analyze_topology_network()
    print("拓扑网络分析结果:")
    print(topology_results)
    
    # 分析波动模式
    print("\n分析波动模式...")
    fluctuation_results = analysis_module.analyze_fluctuation_patterns()
    print("波动模式分析结果:")
    print(fluctuation_results)
    
    # 分析意识状态
    print("\n分析意识状态...")
    consciousness_results = analysis_module.analyze_consciousness_state()
    print("意识状态分析结果:")
    print(consciousness_results)
    
    # 聚类分析
    print("\n聚类分析拓扑节点...")
    cluster_results = analysis_module.cluster_topology_nodes()
    print("聚类分析结果:")
    print(cluster_results)
    
    # 降维分析
    print("\n降维分析波动数据...")
    dim_reduction_results = analysis_module.reduce_fluctuation_dimensionality()
    print("降维分析结果:")
    print(dim_reduction_results)
    
    # 分析波动频谱
    print("\n分析波动频谱...")
    spectrum_results = analysis_module.analyze_fluctuation_spectrum()
    print("波动频谱分析结果:")
    print(spectrum_results)
    
    # 预测波动趋势
    print("\n预测波动趋势...")
    trend_results = analysis_module.predict_fluctuation_trend(steps=50)
    print("波动趋势预测结果:")
    print(f"预测包含的变量: {list(trend_results['predictions'].keys())}")
    
    # 生成洞察
    print("\n生成综合洞察...")
    insights = analysis_module.generate_insights()
    print("综合洞察:")
    print(insights)
    
    # 获取分析摘要
    print("\n获取分析摘要...")
    summary = analysis_module.get_analysis_summary()
    print("分析摘要生成完成！")
    print(f"摘要包含的部分: {list(summary.keys())}")
