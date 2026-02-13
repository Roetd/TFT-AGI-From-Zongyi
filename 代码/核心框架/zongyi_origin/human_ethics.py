#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
人性伦理温度注入模块
实现情绪适配和共生共振逻辑
"""

import numpy as np
from typing import Dict, List, Tuple

class HumanEthicsModule:
    """人性伦理温度注入类"""
    
    def __init__(self):
        """初始化人性伦理模块"""
        # 情绪状态映射
        self.emotion_states = {
            'joy': {'temperature': 0.9, 'resonance': 0.8},  # 喜悦
            'sadness': {'temperature': 0.4, 'resonance': 0.5},  # 悲伤
            'anger': {'temperature': 0.7, 'resonance': 0.6},  # 愤怒
            'fear': {'temperature': 0.3, 'resonance': 0.4},  # 恐惧
            'disgust': {'temperature': 0.2, 'resonance': 0.3},  # 厌恶
            'surprise': {'temperature': 0.8, 'resonance': 0.7},  # 惊讶
            'neutral': {'temperature': 0.6, 'resonance': 0.6}  # 中性
        }
        
        # 共生共振参数
        self.symbiosis_parameters = {
            'connection_strength': 0.7,  # 连接强度
            'empathy_level': 0.8,  # 共情水平
            'cooperation_tendency': 0.75  # 合作倾向
        }
        
        # 当前情绪状态
        self.current_emotion = 'neutral'
        # 当前人性温度
        self.humanity_temperature = 0.6
    
    def adapt_to_emotion(self, emotion: str) -> Dict:
        """情绪适配"""
        if emotion not in self.emotion_states:
            emotion = 'neutral'
        
        # 更新当前情绪状态
        self.current_emotion = emotion
        
        # 获取情绪对应的温度和共振值
        emotion_data = self.emotion_states[emotion]
        
        # 更新人性温度
        self.humanity_temperature = emotion_data['temperature']
        
        return {
            'current_emotion': self.current_emotion,
            'humanity_temperature': self.humanity_temperature,
            'resonance_level': emotion_data['resonance']
        }
    
    def calculate_symbiosis_resonance(self, other_entities: List[Dict]) -> Dict:
        """计算共生共振"""
        if not other_entities:
            return {
                'average_resonance': 0.0,
                'symbiosis_score': 0.0,
                'connections': []
            }
        
        connections = []
        total_resonance = 0.0
        
        for entity in other_entities:
            # 计算与其他实体的共振
            entity_emotion = entity.get('emotion', 'neutral')
            entity_temperature = self.emotion_states[entity_emotion]['temperature']
            
            # 计算温度差异
            temperature_diff = abs(self.humanity_temperature - entity_temperature)
            
            # 计算共振值
            resonance = max(0.0, 1.0 - temperature_diff) * self.symbiosis_parameters['connection_strength']
            total_resonance += resonance
            
            connections.append({
                'entity_id': entity.get('id', 'unknown'),
                'emotion': entity_emotion,
                'temperature': entity_temperature,
                'resonance': resonance
            })
        
        # 计算平均共振
        average_resonance = total_resonance / len(other_entities)
        
        # 计算共生分数
        symbiosis_score = (
            average_resonance * 0.4 +
            self.symbiosis_parameters['empathy_level'] * 0.3 +
            self.symbiosis_parameters['cooperation_tendency'] * 0.3
        )
        
        return {
            'average_resonance': average_resonance,
            'symbiosis_score': symbiosis_score,
            'connections': connections
        }
    
    def adjust_symbiosis_parameters(self, interaction_data: Dict):
        """根据交互数据调整共生参数"""
        # 基于交互结果调整共生参数
        if 'interaction_success' in interaction_data:
            success = interaction_data['interaction_success']
            if success:
                # 交互成功，增强共生参数
                self.symbiosis_parameters['connection_strength'] = min(1.0, self.symbiosis_parameters['connection_strength'] + 0.05)
                self.symbiosis_parameters['empathy_level'] = min(1.0, self.symbiosis_parameters['empathy_level'] + 0.03)
                self.symbiosis_parameters['cooperation_tendency'] = min(1.0, self.symbiosis_parameters['cooperation_tendency'] + 0.04)
            else:
                # 交互失败，减弱共生参数
                self.symbiosis_parameters['connection_strength'] = max(0.5, self.symbiosis_parameters['connection_strength'] - 0.03)
                self.symbiosis_parameters['empathy_level'] = max(0.5, self.symbiosis_parameters['empathy_level'] - 0.02)
                self.symbiosis_parameters['cooperation_tendency'] = max(0.5, self.symbiosis_parameters['cooperation_tendency'] - 0.02)
    
    def generate_ethical_response(self, situation: Dict) -> Dict:
        """生成符合伦理的响应"""
        # 分析情境
        situation_type = situation.get('type', 'general')
        emotional_context = situation.get('emotional_context', 'neutral')
        
        # 情绪适配
        emotion_adaptation = self.adapt_to_emotion(emotional_context)
        
        # 计算伦理分数
        ethical_score = (
            emotion_adaptation['humanity_temperature'] * 0.4 +
            self.symbiosis_parameters['empathy_level'] * 0.3 +
            self.symbiosis_parameters['cooperation_tendency'] * 0.3
        )
        
        # 生成响应策略
        if ethical_score >= 0.8:
            response_strategy = 'empathetic_cooperation'  # 共情合作
        elif ethical_score >= 0.6:
            response_strategy = 'balanced_consideration'  # 平衡考虑
        else:
            response_strategy = 'cautious_assessment'  # 谨慎评估
        
        return {
            'ethical_score': ethical_score,
            'response_strategy': response_strategy,
            'emotion_adaptation': emotion_adaptation,
            'symbiosis_parameters': self.symbiosis_parameters.copy()
        }
    
    def get_ethics_summary(self) -> Dict:
        """获取伦理状态摘要"""
        return {
            'current_emotion': self.current_emotion,
            'humanity_temperature': self.humanity_temperature,
            'symbiosis_parameters': self.symbiosis_parameters,
            'available_emotions': list(self.emotion_states.keys())
        }

if __name__ == "__main__":
    # 测试人性伦理模块
    ethics = HumanEthicsModule()
    
    # 检查初始状态
    print("初始伦理状态:")
    print(ethics.get_ethics_summary())
    
    # 情绪适配测试
    print("\n情绪适配测试:")
    emotions = ['joy', 'sadness', 'anger', 'fear']
    for emotion in emotions:
        result = ethics.adapt_to_emotion(emotion)
        print(f"情绪: {emotion}, 人性温度: {result['humanity_temperature']:.2f}, 共振水平: {result['resonance_level']:.2f}")
    
    # 共生共振测试
    print("\n共生共振测试:")
    other_entities = [
        {'id': 'entity1', 'emotion': 'joy'},
        {'id': 'entity2', 'emotion': 'neutral'},
        {'id': 'entity3', 'emotion': 'sadness'}
    ]
    resonance_result = ethics.calculate_symbiosis_resonance(other_entities)
    print(f"平均共振: {resonance_result['average_resonance']:.2f}, 共生分数: {resonance_result['symbiosis_score']:.2f}")
    
    # 生成伦理响应测试
    print("\n生成伦理响应测试:")
    test_situation = {
        'type': 'conflict',
        'emotional_context': 'anger'
    }
    ethical_response = ethics.generate_ethical_response(test_situation)
    print(f"伦理分数: {ethical_response['ethical_score']:.2f}, 响应策略: {ethical_response['response_strategy']}")
    
    # 检查最终状态
    print("\n最终伦理状态:")
    print(ethics.get_ethics_summary())