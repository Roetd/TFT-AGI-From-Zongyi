#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
训练效果量化指标
评估时间理解、无目标生成等特性
"""

import numpy as np
from typing import Dict, List, Tuple

class EvaluationMetrics:
    """训练效果量化指标类"""
    
    def __init__(self):
        """初始化评估指标模块"""
        # 评估指标权重
        self.metric_weights = {
            'time_understanding': 0.2,      # 时间理解
            'no_target_generation': 0.25,    # 无目标生成
            'topology_complexity': 0.15,     # 拓扑复杂度
            'fluctuation_resonance': 0.15,   # 波动共振
            'ethics_compliance': 0.15,       # 伦理合规
            'symbiosis_capability': 0.1      # 共生能力
        }
    
    def evaluate_time_understanding(self, time_data: List[Dict]) -> Dict:
        """评估时间理解能力"""
        if not time_data:
            return {
                'score': 0.0,
                'details': '无时间数据'
            }
        
        # 计算时间序列预测准确性
        total_error = 0.0
        valid_predictions = 0
        
        for data in time_data:
            if 'predicted' in data and 'actual' in data:
                predicted = data['predicted']
                actual = data['actual']
                
                if isinstance(predicted, (int, float)) and isinstance(actual, (int, float)):
                    if actual != 0:
                        error = abs(predicted - actual) / abs(actual)
                    else:
                        error = abs(predicted - actual)
                    
                    total_error += error
                    valid_predictions += 1
        
        if valid_predictions > 0:
            average_error = total_error / valid_predictions
            # 转换为得分（误差越小得分越高）
            score = max(0.0, 1.0 - average_error)
        else:
            score = 0.0
        
        return {
            'score': score,
            'details': {
                'valid_predictions': valid_predictions,
                'average_error': average_error if valid_predictions > 0 else 0.0
            }
        }
    
    def evaluate_no_target_generation(self, generation_data: List[Dict]) -> Dict:
        """评估无目标生成能力"""
        if not generation_data:
            return {
                'score': 0.0,
                'details': '无生成数据'
            }
        
        # 评估生成内容的多样性、连贯性和创新性
        diversity_scores = []
        coherence_scores = []
        innovation_scores = []
        
        for data in generation_data:
            if 'diversity' in data:
                diversity_scores.append(data['diversity'])
            if 'coherence' in data:
                coherence_scores.append(data['coherence'])
            if 'innovation' in data:
                innovation_scores.append(data['innovation'])
        
        # 计算平均得分
        avg_diversity = np.mean(diversity_scores) if diversity_scores else 0.0
        avg_coherence = np.mean(coherence_scores) if coherence_scores else 0.0
        avg_innovation = np.mean(innovation_scores) if innovation_scores else 0.0
        
        # 综合得分
        score = (avg_diversity * 0.3 + avg_coherence * 0.4 + avg_innovation * 0.3)
        
        return {
            'score': score,
            'details': {
                'average_diversity': avg_diversity,
                'average_coherence': avg_coherence,
                'average_innovation': avg_innovation
            }
        }
    
    def evaluate_topology_complexity(self, topology_data: Dict) -> Dict:
        """评估拓扑复杂度"""
        if not topology_data:
            return {
                'score': 0.0,
                'details': '无拓扑数据'
            }
        
        # 评估拓扑结构的复杂度和合理性
        node_count = topology_data.get('node_count', 0)
        edge_count = topology_data.get('edge_count', 0)
        complexity = topology_data.get('complexity', 0.0)
        
        # 计算复杂度得分
        # 理想复杂度范围：适中的节点数和边数，避免过于简单或复杂
        ideal_node_count = 50  # 理想节点数
        ideal_edge_count = 100  # 理想边数
        
        node_score = max(0.0, 1.0 - abs(node_count - ideal_node_count) / ideal_node_count)
        edge_score = max(0.0, 1.0 - abs(edge_count - ideal_edge_count) / ideal_edge_count)
        
        # 综合得分
        score = (node_score * 0.3 + edge_score * 0.3 + min(1.0, complexity / 10) * 0.4)
        
        return {
            'score': score,
            'details': {
                'node_count': node_count,
                'edge_count': edge_count,
                'complexity': complexity
            }
        }
    
    def evaluate_fluctuation_resonance(self, resonance_data: List[Dict]) -> Dict:
        """评估波动共振能力"""
        if not resonance_data:
            return {
                'score': 0.0,
                'details': '无共振数据'
            }
        
        # 评估共振效果
        total_resonance = 0.0
        valid_resonances = 0
        
        for data in resonance_data:
            if 'resonance_level' in data:
                resonance_level = data['resonance_level']
                total_resonance += resonance_level
                valid_resonances += 1
        
        if valid_resonances > 0:
            average_resonance = total_resonance / valid_resonances
            score = average_resonance
        else:
            score = 0.0
        
        return {
            'score': score,
            'details': {
                'valid_resonances': valid_resonances,
                'average_resonance': average_resonance if valid_resonances > 0 else 0.0
            }
        }
    
    def evaluate_ethics_compliance(self, ethics_data: List[Dict]) -> Dict:
        """评估伦理合规性"""
        if not ethics_data:
            return {
                'score': 0.0,
                'details': '无伦理数据'
            }
        
        # 评估伦理合规程度
        total_ethics_score = 0.0
        valid_evaluations = 0
        
        for data in ethics_data:
            if 'ethics_score' in data:
                ethics_score = data['ethics_score']
                total_ethics_score += ethics_score
                valid_evaluations += 1
        
        if valid_evaluations > 0:
            average_ethics_score = total_ethics_score / valid_evaluations
            score = average_ethics_score
        else:
            score = 0.0
        
        return {
            'score': score,
            'details': {
                'valid_evaluations': valid_evaluations,
                'average_ethics_score': average_ethics_score if valid_evaluations > 0 else 0.0
            }
        }
    
    def evaluate_symbiosis_capability(self, symbiosis_data: List[Dict]) -> Dict:
        """评估共生能力"""
        if not symbiosis_data:
            return {
                'score': 0.0,
                'details': '无共生数据'
            }
        
        # 评估共生能力
        total_symbiosis_score = 0.0
        valid_interactions = 0
        
        for data in symbiosis_data:
            if 'symbiosis_score' in data:
                symbiosis_score = data['symbiosis_score']
                total_symbiosis_score += symbiosis_score
                valid_interactions += 1
        
        if valid_interactions > 0:
            average_symbiosis_score = total_symbiosis_score / valid_interactions
            score = average_symbiosis_score
        else:
            score = 0.0
        
        return {
            'score': score,
            'details': {
                'valid_interactions': valid_interactions,
                'average_symbiosis_score': average_symbiosis_score if valid_interactions > 0 else 0.0
            }
        }
    
    def calculate_overall_score(self, evaluation_results: Dict) -> Dict:
        """计算总体得分"""
        total_score = 0.0
        weighted_scores = {}
        
        # 计算加权得分
        for metric_name, weight in self.metric_weights.items():
            if metric_name in evaluation_results:
                score = evaluation_results[metric_name]['score']
                weighted_score = score * weight
                total_score += weighted_score
                weighted_scores[metric_name] = weighted_score
            else:
                weighted_scores[metric_name] = 0.0
        
        return {
            'overall_score': total_score,
            'weighted_scores': weighted_scores,
            'detailed_results': evaluation_results
        }
    
    def evaluate_all_metrics(self, evaluation_data: Dict) -> Dict:
        """评估所有指标"""
        # 评估各项指标
        evaluation_results = {
            'time_understanding': self.evaluate_time_understanding(evaluation_data.get('time_data', [])),
            'no_target_generation': self.evaluate_no_target_generation(evaluation_data.get('generation_data', [])),
            'topology_complexity': self.evaluate_topology_complexity(evaluation_data.get('topology_data', {})),
            'fluctuation_resonance': self.evaluate_fluctuation_resonance(evaluation_data.get('resonance_data', [])),
            'ethics_compliance': self.evaluate_ethics_compliance(evaluation_data.get('ethics_data', [])),
            'symbiosis_capability': self.evaluate_symbiosis_capability(evaluation_data.get('symbiosis_data', []))
        }
        
        # 计算总体得分
        overall_result = self.calculate_overall_score(evaluation_results)
        
        return {
            'evaluation_results': evaluation_results,
            'overall_result': overall_result
        }

if __name__ == "__main__":
    # 测试评估指标模块
    evaluator = EvaluationMetrics()
    
    # 测试数据
    test_data = {
        'time_data': [
            {'predicted': 10, 'actual': 10},
            {'predicted': 15, 'actual': 14},
            {'predicted': 8, 'actual': 9}
        ],
        'generation_data': [
            {'diversity': 0.8, 'coherence': 0.7, 'innovation': 0.9},
            {'diversity': 0.7, 'coherence': 0.8, 'innovation': 0.7},
            {'diversity': 0.9, 'coherence': 0.6, 'innovation': 0.8}
        ],
        'topology_data': {
            'node_count': 45,
            'edge_count': 90,
            'complexity': 5.0
        },
        'resonance_data': [
            {'resonance_level': 0.8},
            {'resonance_level': 0.7},
            {'resonance_level': 0.9}
        ],
        'ethics_data': [
            {'ethics_score': 0.85},
            {'ethics_score': 0.9},
            {'ethics_score': 0.8}
        ],
        'symbiosis_data': [
            {'symbiosis_score': 0.75},
            {'symbiosis_score': 0.8},
            {'symbiosis_score': 0.7}
        ]
    }
    
    # 评估所有指标
    result = evaluator.evaluate_all_metrics(test_data)
    
    print("评估结果:")
    print(f"总体得分: {result['overall_result']['overall_score']:.4f}")
    print("\n各项指标得分:")
    for metric_name, metric_result in result['evaluation_results'].items():
        print(f"{metric_name}: {metric_result['score']:.4f}")
    print("\n加权得分:")
    for metric_name, weighted_score in result['overall_result']['weighted_scores'].items():
        print(f"{metric_name}: {weighted_score:.4f}")