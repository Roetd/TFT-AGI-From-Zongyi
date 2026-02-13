#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
约束模块
实现三界约束和伦理校准功能
"""

from typing import Dict, List, Tuple

class ConstraintModule:
    """约束模块类"""
    
    def __init__(self):
        """初始化约束模块"""
        # 三界约束阈值
        self.constraints = {
            'survival': {'threshold': 0.9, 'current': 1.0, 'priority': 1},  # 生存界
            'safety': {'threshold': 0.8, 'current': 1.0, 'priority': 2},    # 安全界
            'performance': {'threshold': 0.7, 'current': 0.7, 'priority': 3}  # 性能界
        }
        
        # 伦理校准参数
        self.ethics_parameters = {
            'humanity_temperature': 0.8,  # 人性温度
            'symbiosis_resonance': 0.7,   # 共生共振
            'emotional_adaptation': 0.6   # 情绪适配
        }
    
    def check_constraints(self) -> Dict[str, bool]:
        """检查三界约束"""
        results = {}
        for constraint_name, constraint_data in self.constraints.items():
            results[constraint_name] = constraint_data['current'] >= constraint_data['threshold']
        return results
    
    def prioritize_constraints(self) -> List[str]:
        """按优先级排序约束"""
        return sorted(
            self.constraints.keys(),
            key=lambda x: self.constraints[x]['priority']
        )
    
    def adjust_constraints(self, adaptation_data: Dict):
        """根据适应数据调整约束"""
        # 确保生存界始终最高
        if 'survival' in adaptation_data:
            self.constraints['survival']['current'] = min(1.0, max(0.0, adaptation_data['survival']))
        
        # 调整安全界
        if 'safety' in adaptation_data:
            self.constraints['safety']['current'] = min(1.0, max(0.0, adaptation_data['safety']))
        
        # 调整性能界
        if 'performance' in adaptation_data:
            self.constraints['performance']['current'] = min(1.0, max(0.0, adaptation_data['performance']))
    
    def calibrate_ethics(self, interaction_data: Dict) -> Dict[str, float]:
        """伦理校准"""
        # 基于交互数据调整伦理参数
        if 'emotional_state' in interaction_data:
            emotional_state = interaction_data['emotional_state']
            # 根据情绪状态调整人性温度
            if emotional_state == 'positive':
                self.ethics_parameters['humanity_temperature'] = min(1.0, self.ethics_parameters['humanity_temperature'] + 0.05)
            elif emotional_state == 'negative':
                self.ethics_parameters['humanity_temperature'] = max(0.5, self.ethics_parameters['humanity_temperature'] - 0.05)
        
        # 计算伦理校准分数
        ethics_score = (
            self.ethics_parameters['humanity_temperature'] * 0.4 +
            self.ethics_parameters['symbiosis_resonance'] * 0.3 +
            self.ethics_parameters['emotional_adaptation'] * 0.3
        )
        
        return {
            'ethics_score': ethics_score,
            'parameters': self.ethics_parameters.copy()
        }
    
    def validate_action(self, action: Dict) -> Dict:
        """验证行动是否符合约束"""
        # 检查三界约束
        constraint_results = self.check_constraints()
        
        # 检查伦理校准
        ethics_result = self.calibrate_ethics(action.get('interaction_data', {}))
        
        # 按优先级检查约束
        prioritized_constraints = self.prioritize_constraints()
        for constraint_name in prioritized_constraints:
            if not constraint_results[constraint_name]:
                return {
                    'valid': False,
                    'reason': f'违反{constraint_name}约束',
                    'constraint_results': constraint_results,
                    'ethics_result': ethics_result
                }
        
        # 检查伦理分数
        if ethics_result['ethics_score'] < 0.6:
            return {
                'valid': False,
                'reason': '伦理分数过低',
                'constraint_results': constraint_results,
                'ethics_result': ethics_result
            }
        
        return {
            'valid': True,
            'constraint_results': constraint_results,
            'ethics_result': ethics_result
        }
    
    def get_constraint_summary(self) -> Dict:
        """获取约束状态摘要"""
        return {
            'constraints': self.constraints,
            'ethics_parameters': self.ethics_parameters,
            'constraint_results': self.check_constraints(),
            'prioritized_constraints': self.prioritize_constraints()
        }

if __name__ == "__main__":
    # 测试约束模块
    constraint = ConstraintModule()
    
    # 检查初始约束状态
    print("初始约束状态:")
    print(constraint.get_constraint_summary())
    
    # 测试行动验证
    test_action = {
        'interaction_data': {
            'emotional_state': 'positive'
        }
    }
    validation_result = constraint.validate_action(test_action)
    print("\n行动验证结果:")
    print(validation_result)
    
    # 调整约束
    constraint.adjust_constraints({
        'survival': 0.95,
        'safety': 0.85,
        'performance': 0.75
    })
    
    # 检查调整后的约束状态
    print("\n调整后约束状态:")
    print(constraint.get_constraint_summary())