#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
模型训练模块单元测试
"""

import unittest
import os
import tempfile
import pandas as pd
import numpy as np
from model_training import ModelTrainingModule

class TestModelTrainingModule(unittest.TestCase):
    """测试模型训练模块"""
    
    def setUp(self):
        """设置测试环境"""
        self.training_module = ModelTrainingModule()
    
    def test_prepare_topology_data(self):
        """测试准备拓扑网络训练数据"""
        # 测试生成模拟数据
        features, labels = self.training_module.prepare_topology_data()
        self.assertIsInstance(features, np.ndarray)
        self.assertIsInstance(labels, np.ndarray)
        self.assertEqual(features.shape[1], 3)  # 3个特征
        self.assertEqual(len(labels), features.shape[0])  # 标签数量与特征数量一致
    
    def test_prepare_fluctuation_data(self):
        """测试准备波动训练数据"""
        # 测试生成模拟数据
        X, y = self.training_module.prepare_fluctuation_data()
        self.assertIsInstance(X, np.ndarray)
        self.assertIsInstance(y, np.ndarray)
        self.assertEqual(len(X.shape), 3)  # 时间序列数据为三维数组
        self.assertEqual(len(y.shape), 2)  # 标签为二维数组
        self.assertEqual(X.shape[0], y.shape[0])  # 样本数量一致
    
    def test_create_topology_model(self):
        """测试创建拓扑网络模型"""
        input_shape = (3,)
        model = self.training_module.create_topology_model(input_shape)
        self.assertIsNotNone(model)
        self.assertEqual(model.input_shape, (None,) + input_shape)
    
    def test_create_fluctuation_model(self):
        """测试创建波动预测模型"""
        input_shape = (10, 3)  # 10个时间步，3个特征
        model = self.training_module.create_fluctuation_model(input_shape)
        self.assertIsNotNone(model)
        self.assertEqual(model.input_shape, (None,) + input_shape)
    
    def test_train_topology_model(self):
        """测试训练拓扑网络模型"""
        results = self.training_module.train_topology_model(epochs=10, batch_size=32)
        self.assertIn('test_accuracy', results)
        self.assertIn('epochs', results)
        self.assertIn('batch_size', results)
        self.assertIn('classification_report', results)
        self.assertIn('confusion_matrix', results)
    
    def test_train_fluctuation_model(self):
        """测试训练波动预测模型"""
        results = self.training_module.train_fluctuation_model(epochs=10, batch_size=32)
        self.assertIn('test_loss', results)
        self.assertIn('test_mae', results)
        self.assertIn('epochs', results)
        self.assertIn('batch_size', results)
    
    def test_evaluate_models(self):
        """测试评估所有模型"""
        # 先训练模型
        self.training_module.train_topology_model(epochs=5, batch_size=32)
        self.training_module.train_fluctuation_model(epochs=5, batch_size=32)
        
        # 评估模型
        evaluation_results = self.training_module.evaluate_models()
        self.assertIn('topology', evaluation_results)
        self.assertIn('fluctuation', evaluation_results)
        self.assertIn('loss', evaluation_results['topology'])
        self.assertIn('accuracy', evaluation_results['topology'])
        self.assertIn('loss', evaluation_results['fluctuation'])
        self.assertIn('mae', evaluation_results['fluctuation'])
    
    def test_generate_predictions(self):
        """测试生成模型预测"""
        # 先训练模型
        self.training_module.train_topology_model(epochs=5, batch_size=32)
        self.training_module.train_fluctuation_model(epochs=5, batch_size=32)
        
        # 生成预测
        predictions = self.training_module.generate_predictions()
        self.assertIn('topology', predictions)
        self.assertIn('fluctuation', predictions)
        self.assertIn('predictions', predictions['topology'])
        self.assertIn('confidence', predictions['topology'])
        self.assertIn('predictions', predictions['fluctuation'])
        self.assertIn('actual', predictions['fluctuation'])
    
    def test_generate_batch_predictions(self):
        """测试批量生成模型预测"""
        # 先训练模型
        self.training_module.train_topology_model(epochs=5, batch_size=32)
        self.training_module.train_fluctuation_model(epochs=5, batch_size=32)
        
        # 准备测试数据
        X, y = self.training_module.prepare_topology_data()
        batch_size = 10
        test_inputs = X[:batch_size]
        
        # 测试批量预测
        predictions = self.training_module.generate_batch_predictions({'topology_inputs': test_inputs})
        self.assertIn('topology', predictions)
        self.assertIn('predictions', predictions['topology'])
        self.assertIn('confidence', predictions['topology'])
        self.assertEqual(len(predictions['topology']['predictions']), batch_size)
    
    def test_predict_single(self):
        """测试单个样本预测"""
        # 先训练模型
        self.training_module.train_topology_model(epochs=5, batch_size=32)
        
        # 准备测试数据
        X, y = self.training_module.prepare_topology_data()
        test_input = X[0]
        
        # 测试单样本预测
        predictions = self.training_module.predict_single('topology', test_input)
        self.assertIn('topology', predictions)
        self.assertIn('predictions', predictions['topology'])
        self.assertIn('confidence', predictions['topology'])
        self.assertEqual(len(predictions['topology']['predictions']), 1)
    
    def test_get_training_summary(self):
        """测试获取训练摘要"""
        # 先训练模型
        self.training_module.train_topology_model(epochs=5, batch_size=32)
        self.training_module.train_fluctuation_model(epochs=5, batch_size=32)
        
        # 获取训练摘要
        summary = self.training_module.get_training_summary()
        self.assertIn('models', summary)
        self.assertIn('train_history', summary)
        self.assertIn('evaluation', summary)
        self.assertIn('predictions', summary)
        self.assertIn('topology', summary['models'])
        self.assertIn('fluctuation', summary['models'])

if __name__ == '__main__':
    unittest.main()
