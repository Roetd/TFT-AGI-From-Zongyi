#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
波动驱动模块
实现无目标波动唤醒和频率适配功能
"""

import numpy as np
from typing import Dict, List, Tuple

class FluctuationModule:
    """波动驱动模块类"""
    
    def __init__(self):
        """初始化波动模块"""
        self.wave_intensity = 0.0  # 波动强度
        self.frequency = 0.0  # 波动频率
        self.phase = 0.0  # 波动相位
        self.fluctuation_history = []  # 波动历史
        
    def wake_up_fluctuation(self, initial_intensity: float = 0.5):
        """无目标波动唤醒"""
        self.wave_intensity = initial_intensity
        self.frequency = np.random.uniform(0.1, 1.0)  # 随机初始频率
        self.phase = 0.0
        self.fluctuation_history = []
        return {
            'intensity': self.wave_intensity,
            'frequency': self.frequency,
            'phase': self.phase
        }
    
    def adapt_frequency(self, target_frequency: float, adaptation_rate: float = 0.1):
        """频率适配"""
        # 平滑调整频率以接近目标频率
        self.frequency += (target_frequency - self.frequency) * adaptation_rate
        return self.frequency
    
    def update_fluctuation(self, time_step: float = 0.1):
        """更新波动状态"""
        # 更新相位
        self.phase += 2 * np.pi * self.frequency * time_step
        self.phase %= 2 * np.pi
        
        # 计算当前波动值
        current_value = self.wave_intensity * np.sin(self.phase)
        
        # 记录波动历史
        self.fluctuation_history.append({
            'time': len(self.fluctuation_history) * time_step,
            'value': current_value,
            'intensity': self.wave_intensity,
            'frequency': self.frequency,
            'phase': self.phase
        })
        
        # 限制历史记录长度
        if len(self.fluctuation_history) > 1000:
            self.fluctuation_history.pop(0)
        
        return current_value
    
    def adjust_intensity(self, target_intensity: float, adjustment_rate: float = 0.1):
        """调整波动强度"""
        self.wave_intensity += (target_intensity - self.wave_intensity) * adjustment_rate
        self.wave_intensity = max(0.0, min(1.0, self.wave_intensity))  # 限制在0-1之间
        return self.wave_intensity
    
    def get_resonance_score(self, external_frequency: float) -> float:
        """计算共振分数"""
        # 频率差异越小，共振分数越高
        frequency_diff = abs(self.frequency - external_frequency)
        resonance_score = max(0.0, 1.0 - frequency_diff)
        return resonance_score
    
    def detect_resonance(self, external_fluctuations: List[float]) -> bool:
        """检测共振现象"""
        if not external_fluctuations or len(self.fluctuation_history) < len(external_fluctuations):
            return False
        
        # 计算最近的波动与外部波动的相关性
        recent_values = [h['value'] for h in self.fluctuation_history[-len(external_fluctuations):]]
        correlation = np.corrcoef(recent_values, external_fluctuations)[0, 1]
        
        # 相关性高于阈值认为发生共振
        return correlation > 0.7
    
    def get_fluctuation_summary(self) -> Dict:
        """获取波动状态摘要"""
        return {
            'current_intensity': self.wave_intensity,
            'current_frequency': self.frequency,
            'current_phase': self.phase,
            'history_length': len(self.fluctuation_history),
            'average_intensity': np.mean([h['intensity'] for h in self.fluctuation_history]) if self.fluctuation_history else 0.0,
            'average_frequency': np.mean([h['frequency'] for h in self.fluctuation_history]) if self.fluctuation_history else 0.0
        }

if __name__ == "__main__":
    # 测试波动模块
    fluctuation = FluctuationModule()
    
    # 唤醒波动
    wake_up_result = fluctuation.wake_up_fluctuation()
    print("波动唤醒结果:")
    print(wake_up_result)
    
    # 更新波动
    print("\n波动更新:")
    for i in range(10):
        value = fluctuation.update_fluctuation()
        print(f"时间步 {i}: 波动值 = {value:.4f}")
    
    # 频率适配
    target_frequency = 0.5
    print(f"\n适配到目标频率 {target_frequency}:")
    for i in range(5):
        freq = fluctuation.adapt_frequency(target_frequency)
        print(f"适配步骤 {i}: 频率 = {freq:.4f}")
    
    # 调整强度
    target_intensity = 0.8
    print(f"\n调整到目标强度 {target_intensity}:")
    for i in range(5):
        intensity = fluctuation.adjust_intensity(target_intensity)
        print(f"调整步骤 {i}: 强度 = {intensity:.4f}")
    
    # 打印波动摘要
    print("\n波动状态摘要:")
    print(fluctuation.get_fluctuation_summary())