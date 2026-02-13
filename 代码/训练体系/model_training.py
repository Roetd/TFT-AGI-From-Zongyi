#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
模型训练模块
参考人类失衡研究的方法，实现基于拓扑波动理论的模型训练
"""

import numpy as np
import pandas as pd
import os
from typing import Dict, List, Tuple
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, LSTM, Dropout, Input, BatchNormalization
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import classification_report, confusion_matrix

class ModelTrainingModule:
    """模型训练模块类"""
    
    def __init__(self):
        """初始化模型训练模块"""
        self.models = {}
        self.scalers = {}
        self.train_history = {}
    
    def prepare_topology_data(self, nodes_file: str = None, edges_file: str = None, max_retries: int = 3) -> Tuple[np.ndarray, np.ndarray]:
        """准备拓扑网络训练数据（带降级策略）"""
        for attempt in range(max_retries):
            try:
                if nodes_file and edges_file:
                    # 从文件加载数据
                    nodes_df = pd.read_csv(nodes_file)
                    edges_df = pd.read_csv(edges_file)
                else:
                    # 尝试加载默认的模拟数据文件
                    default_nodes_file = 'D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\原始资料\\topology_nodes_simulation_data.csv'
                    default_edges_file = 'D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\原始资料\\topology_edges_simulation_data.csv'
                    
                    if os.path.exists(default_nodes_file) and os.path.exists(default_edges_file):
                        nodes_df = pd.read_csv(default_nodes_file)
                        edges_df = pd.read_csv(default_edges_file)
                    else:
                        # 生成模拟数据
                        nodes_df, edges_df = self._generate_topology_training_data()
                
                # 提取特征和标签
                features = nodes_df[['stability', 'activation', 'complexity']].values
                
                # 生成标签：基于节点属性预测节点类型
                type_mapping = {'concept': 0, 'emotion': 1, 'memory': 2}
                labels = nodes_df['type'].map(type_mapping).values
                
                # 数据归一化
                scaler = MinMaxScaler()
                features_scaled = scaler.fit_transform(features)
                self.scalers['topology'] = scaler
                
                return features_scaled, labels
            except Exception as e:
                if attempt < max_retries - 1:
                    import time
                    time.sleep(0.5)
                    continue
                else:
                    # 降级策略：使用生成的模拟数据
                    print(f"警告: 加载拓扑数据失败，使用模拟数据: {str(e)}")
                    nodes_df, edges_df = self._generate_topology_training_data()
                    
                    # 提取特征和标签
                    features = nodes_df[['stability', 'activation', 'complexity']].values
                    
                    # 生成标签：基于节点属性预测节点类型
                    type_mapping = {'concept': 0, 'emotion': 1, 'memory': 2}
                    labels = nodes_df['type'].map(type_mapping).values
                    
                    # 数据归一化
                    scaler = MinMaxScaler()
                    features_scaled = scaler.fit_transform(features)
                    self.scalers['topology'] = scaler
                    
                    return features_scaled, labels
    
    def prepare_fluctuation_data(self, data_file: str = None, max_retries: int = 3) -> Tuple[np.ndarray, np.ndarray]:
        """准备波动训练数据（带降级策略）"""
        for attempt in range(max_retries):
            try:
                if data_file:
                    # 从文件加载数据
                    fluctuation_df = pd.read_csv(data_file)
                else:
                    # 尝试加载默认的模拟数据文件
                    default_file = 'D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\原始资料\\fluctuation_simulation_data.csv'
                    
                    if os.path.exists(default_file):
                        fluctuation_df = pd.read_csv(default_file)
                    else:
                        # 生成模拟数据
                        fluctuation_df = self._generate_fluctuation_training_data()
                
                # 提取特征和标签
                if 'time_step' in fluctuation_df.columns:
                    time_col = 'time_step'
                    fluctuation_columns = [col for col in fluctuation_df.columns if col != 'time_step']
                elif 'time' in fluctuation_df.columns:
                    time_col = 'time'
                    fluctuation_columns = [col for col in fluctuation_df.columns if col != 'time']
                else:
                    fluctuation_columns = fluctuation_df.columns.tolist()
                
                # 准备时间序列数据
                sequence_length = 10
                X, y = [], []
                
                for i in range(len(fluctuation_df) - sequence_length):
                    # 前sequence_length个时间步作为特征
                    seq = fluctuation_df[fluctuation_columns].iloc[i:i+sequence_length].values
                    X.append(seq)
                    # 下一个时间步作为标签
                    label = fluctuation_df[fluctuation_columns].iloc[i+sequence_length].values
                    y.append(label)
                
                X = np.array(X)
                y = np.array(y)
                
                # 数据归一化
                scaler = MinMaxScaler()
                # 展平数据进行归一化
                n_samples, n_time_steps, n_features = X.shape
                X_flat = X.reshape(-1, n_features)
                X_flat_scaled = scaler.fit_transform(X_flat)
                X_scaled = X_flat_scaled.reshape(n_samples, n_time_steps, n_features)
                
                # 归一化标签
                y_scaled = scaler.transform(y)
                
                self.scalers['fluctuation'] = scaler
                
                return X_scaled, y_scaled
            except Exception as e:
                if attempt < max_retries - 1:
                    import time
                    time.sleep(0.5)
                    continue
                else:
                    # 降级策略：使用生成的模拟数据
                    print(f"警告: 加载波动数据失败，使用模拟数据: {str(e)}")
                    fluctuation_df = self._generate_fluctuation_training_data()
                    
                    # 提取特征和标签
                    if 'time' in fluctuation_df.columns:
                        time_col = 'time'
                        fluctuation_columns = [col for col in fluctuation_df.columns if col != 'time']
                    else:
                        fluctuation_columns = fluctuation_df.columns.tolist()
                    
                    # 准备时间序列数据
                    sequence_length = 10
                    X, y = [], []
                    
                    for i in range(len(fluctuation_df) - sequence_length):
                        # 前sequence_length个时间步作为特征
                        seq = fluctuation_df[fluctuation_columns].iloc[i:i+sequence_length].values
                        X.append(seq)
                        # 下一个时间步作为标签
                        label = fluctuation_df[fluctuation_columns].iloc[i+sequence_length].values
                        y.append(label)
                    
                    X = np.array(X)
                    y = np.array(y)
                    
                    # 数据归一化
                    scaler = MinMaxScaler()
                    # 展平数据进行归一化
                    n_samples, n_time_steps, n_features = X.shape
                    X_flat = X.reshape(-1, n_features)
                    X_flat_scaled = scaler.fit_transform(X_flat)
                    X_scaled = X_flat_scaled.reshape(n_samples, n_time_steps, n_features)
                    
                    # 归一化标签
                    y_scaled = scaler.transform(y)
                    
                    self.scalers['fluctuation'] = scaler
                    
                    return X_scaled, y_scaled
    
    def _generate_topology_training_data(self) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """生成拓扑网络训练数据"""
        # 生成节点数据
        n_nodes = 200
        nodes_data = {
            'node_id': [f'node_{i}' for i in range(n_nodes)],
            'type': np.random.choice(['concept', 'emotion', 'memory'], size=n_nodes),
            'stability': np.random.uniform(0.1, 1.0, size=n_nodes),
            'activation': np.random.uniform(0.0, 1.0, size=n_nodes),
            'complexity': np.random.uniform(0.1, 0.9, size=n_nodes)
        }
        nodes_df = pd.DataFrame(nodes_data)
        
        # 生成边数据
        n_edges = 600
        edges_data = {
            'source': np.random.choice([f'node_{i}' for i in range(n_nodes)], size=n_edges),
            'target': np.random.choice([f'node_{i}' for i in range(n_nodes)], size=n_edges),
            'weight': np.random.uniform(0.1, 1.0, size=n_edges),
            'strength': np.random.uniform(0.1, 1.0, size=n_edges),
            'stability': np.random.uniform(0.1, 1.0, size=n_edges)
        }
        edges_df = pd.DataFrame(edges_data)
        
        return nodes_df, edges_df
    
    def _generate_fluctuation_training_data(self) -> pd.DataFrame:
        """生成波动训练数据"""
        n_time_steps = 1000
        time_steps = np.arange(n_time_steps)
        
        # 生成多种频率的波动
        frequencies = [0.01, 0.05, 0.1]
        amplitudes = [0.8, 0.5, 0.3]
        
        fluctuation_data = {'time': time_steps}
        for i, (freq, amp) in enumerate(zip(frequencies, amplitudes)):
            noise = np.random.normal(0, 0.1, size=n_time_steps)
            fluctuation_data[f'frequency_{i}'] = amp * np.sin(2 * np.pi * freq * time_steps) + noise
        
        return pd.DataFrame(fluctuation_data)
    
    def create_topology_model(self, input_shape: Tuple) -> tf.keras.Model:
        """创建拓扑网络模型"""
        model = Sequential([
            Input(shape=input_shape),
            Dense(128, activation='relu'),
            BatchNormalization(),
            Dropout(0.3),
            Dense(64, activation='relu'),
            BatchNormalization(),
            Dropout(0.3),
            Dense(32, activation='relu'),
            BatchNormalization(),
            Dropout(0.2),
            Dense(3, activation='softmax')  # 3种节点类型
        ])
        
        model.compile(
            optimizer=Adam(learning_rate=0.0005),  # 降低学习率以提高稳定性
            loss='sparse_categorical_crossentropy',
            metrics=['accuracy']
        )
        
        return model
    
    def create_fluctuation_model(self, input_shape: Tuple) -> tf.keras.Model:
        """创建波动预测模型"""
        model = Sequential([
            Input(shape=input_shape),
            LSTM(128, return_sequences=True),
            Dropout(0.3),
            BatchNormalization(),
            LSTM(64, return_sequences=True),
            Dropout(0.3),
            BatchNormalization(),
            LSTM(32),
            Dropout(0.2),
            BatchNormalization(),
            Dense(64, activation='relu'),
            Dropout(0.2),
            Dense(input_shape[1], activation='linear')  # 预测多个频率的波动值
        ])
        
        model.compile(
            optimizer=Adam(learning_rate=0.0005),  # 降低学习率以提高稳定性
            loss='mse',
            metrics=['mae']
        )
        
        return model
    
    def train_topology_model(self, epochs: int = 100, batch_size: int = 32) -> Dict:
        """训练拓扑网络模型"""
        # 准备数据
        X, y = self.prepare_topology_data()
        
        # 划分训练集和测试集
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # 创建模型
        model = self.create_topology_model((X.shape[1],))
        
        # 创建回调
        early_stopping = EarlyStopping(
            monitor='val_loss',
            patience=10,
            restore_best_weights=True
        )
        
        # 训练模型
        history = model.fit(
            X_train, y_train,
            epochs=epochs,
            batch_size=batch_size,
            validation_data=(X_test, y_test),
            verbose=1,
            callbacks=[early_stopping]
        )
        
        # 评估模型
        test_loss, test_accuracy = model.evaluate(X_test, y_test, verbose=0)
        
        # 生成详细的评估报告
        y_pred = model.predict(X_test)
        y_pred_classes = np.argmax(y_pred, axis=1)
        class_report = classification_report(y_test, y_pred_classes, output_dict=True)
        conf_matrix = confusion_matrix(y_test, y_pred_classes).tolist()
        
        # 保存模型和训练历史
        self.models['topology'] = model
        self.train_history['topology'] = history.history
        
        return {
            'test_loss': test_loss,
            'test_accuracy': test_accuracy,
            'epochs': len(history.history['loss']),  # 实际训练的轮数
            'batch_size': batch_size,
            'classification_report': class_report,
            'confusion_matrix': conf_matrix
        }
    
    def train_fluctuation_model(self, epochs: int = 100, batch_size: int = 32) -> Dict:
        """训练波动预测模型"""
        # 准备数据
        X, y = self.prepare_fluctuation_data()
        
        # 划分训练集和测试集
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # 创建模型
        model = self.create_fluctuation_model((X.shape[1], X.shape[2]))
        
        # 创建回调
        early_stopping = EarlyStopping(
            monitor='val_loss',
            patience=10,
            restore_best_weights=True
        )
        
        # 训练模型
        history = model.fit(
            X_train, y_train,
            epochs=epochs,
            batch_size=batch_size,
            validation_data=(X_test, y_test),
            verbose=1,
            callbacks=[early_stopping]
        )
        
        # 评估模型
        test_loss, test_mae = model.evaluate(X_test, y_test, verbose=0)
        
        # 保存模型和训练历史
        self.models['fluctuation'] = model
        self.train_history['fluctuation'] = history.history
        
        return {
            'test_loss': test_loss,
            'test_mae': test_mae,
            'epochs': len(history.history['loss']),  # 实际训练的轮数
            'batch_size': batch_size
        }
    
    def evaluate_models(self) -> Dict:
        """评估所有模型"""
        evaluation_results = {}
        
        # 评估拓扑模型
        if 'topology' in self.models:
            X, y = self.prepare_topology_data()
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
            loss, accuracy = self.models['topology'].evaluate(X_test, y_test, verbose=0)
            evaluation_results['topology'] = {
                'loss': loss,
                'accuracy': accuracy
            }
        
        # 评估波动模型
        if 'fluctuation' in self.models:
            X, y = self.prepare_fluctuation_data()
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
            loss, mae = self.models['fluctuation'].evaluate(X_test, y_test, verbose=0)
            evaluation_results['fluctuation'] = {
                'loss': loss,
                'mae': mae
            }
        
        return evaluation_results
    
    def generate_predictions(self) -> Dict:
        """生成模型预测"""
        predictions = {}
        
        # 拓扑模型预测
        if 'topology' in self.models:
            X, y = self.prepare_topology_data()
            y_pred = self.models['topology'].predict(X)
            y_pred_classes = np.argmax(y_pred, axis=1)
            
            # 反转换标签
            inverse_type_mapping = {0: 'concept', 1: 'emotion', 2: 'memory'}
            y_pred_labels = [inverse_type_mapping[cls] for cls in y_pred_classes]
            
            predictions['topology'] = {
                'predictions': y_pred_labels,
                'confidence': np.max(y_pred, axis=1).tolist()
            }
        
        # 波动模型预测
        if 'fluctuation' in self.models:
            X, y = self.prepare_fluctuation_data()
            y_pred = self.models['fluctuation'].predict(X)
            
            # 反归一化预测结果
            if 'fluctuation' in self.scalers:
                y_pred_denormalized = self.scalers['fluctuation'].inverse_transform(y_pred)
                y_denormalized = self.scalers['fluctuation'].inverse_transform(y)
            else:
                y_pred_denormalized = y_pred
                y_denormalized = y
            
            predictions['fluctuation'] = {
                'predictions': y_pred_denormalized.tolist(),
                'actual': y_denormalized.tolist()
            }
        
        return predictions
    
    def generate_batch_predictions(self, input_data: Dict, max_retries: int = 3) -> Dict:
        """批量生成模型预测（带降级策略）"""
        predictions = {}
        
        # 拓扑模型批量预测
        if 'topology' in self.models and 'topology_inputs' in input_data:
            for attempt in range(max_retries):
                try:
                    topology_inputs = input_data['topology_inputs']
                    # 确保输入是numpy数组
                    if isinstance(topology_inputs, list):
                        topology_inputs = np.array(topology_inputs)
                    
                    # 批量预测
                    y_pred = self.models['topology'].predict(topology_inputs, batch_size=32)
                    y_pred_classes = np.argmax(y_pred, axis=1)
                    
                    # 反转换标签
                    inverse_type_mapping = {0: 'concept', 1: 'emotion', 2: 'memory'}
                    y_pred_labels = [inverse_type_mapping[cls] for cls in y_pred_classes]
                    
                    predictions['topology'] = {
                        'predictions': y_pred_labels,
                        'confidence': np.max(y_pred, axis=1).tolist()
                    }
                    break
                except Exception as e:
                    if attempt < max_retries - 1:
                        import time
                        time.sleep(0.1)
                        continue
                    else:
                        # 降级策略：返回默认预测结果
                        print(f"警告: 拓扑模型预测失败，使用默认结果: {str(e)}")
                        n_samples = len(input_data['topology_inputs']) if isinstance(input_data['topology_inputs'], list) else input_data['topology_inputs'].shape[0]
                        predictions['topology'] = {
                            'predictions': ['concept'] * n_samples,  # 默认预测为concept类型
                            'confidence': [0.5] * n_samples,  # 默认置信度为0.5
                            'error': str(e)
                        }
        
        # 波动模型批量预测
        if 'fluctuation' in self.models and 'fluctuation_inputs' in input_data:
            for attempt in range(max_retries):
                try:
                    fluctuation_inputs = input_data['fluctuation_inputs']
                    # 确保输入是numpy数组
                    if isinstance(fluctuation_inputs, list):
                        fluctuation_inputs = np.array(fluctuation_inputs)
                    
                    # 批量预测
                    y_pred = self.models['fluctuation'].predict(fluctuation_inputs, batch_size=32)
                    
                    # 反归一化预测结果
                    if 'fluctuation' in self.scalers:
                        y_pred_denormalized = self.scalers['fluctuation'].inverse_transform(y_pred)
                    else:
                        y_pred_denormalized = y_pred
                    
                    predictions['fluctuation'] = {
                        'predictions': y_pred_denormalized.tolist()
                    }
                    break
                except Exception as e:
                    if attempt < max_retries - 1:
                        import time
                        time.sleep(0.1)
                        continue
                    else:
                        # 降级策略：返回默认预测结果
                        print(f"警告: 波动模型预测失败，使用默认结果: {str(e)}")
                        n_samples = len(input_data['fluctuation_inputs']) if isinstance(input_data['fluctuation_inputs'], list) else input_data['fluctuation_inputs'].shape[0]
                        n_features = input_data['fluctuation_inputs'][0].shape[1] if isinstance(input_data['fluctuation_inputs'], list) else input_data['fluctuation_inputs'].shape[2]
                        predictions['fluctuation'] = {
                            'predictions': [[0.0] * n_features for _ in range(n_samples)],  # 默认预测为0
                            'error': str(e)
                        }
        
        return predictions
    
    def predict_single(self, model_type: str, input_data, max_retries: int = 3) -> Dict:
        """单个样本预测（内部使用，支持批量处理）"""
        # 转换为批处理格式
        if model_type == 'topology':
            try:
                # 确保输入是二维数组
                if len(np.shape(input_data)) == 1:
                    input_data = np.array([input_data])
                return self.generate_batch_predictions({'topology_inputs': input_data}, max_retries=max_retries)
            except Exception as e:
                # 降级策略：返回默认预测结果
                print(f"警告: 拓扑模型单样本预测失败，使用默认结果: {str(e)}")
                return {
                    'topology': {
                        'predictions': ['concept'],  # 默认预测为concept类型
                        'confidence': [0.5],  # 默认置信度为0.5
                        'error': str(e)
                    }
                }
        elif model_type == 'fluctuation':
            try:
                # 确保输入是三维数组
                if len(np.shape(input_data)) == 2:
                    input_data = np.array([input_data])
                return self.generate_batch_predictions({'fluctuation_inputs': input_data}, max_retries=max_retries)
            except Exception as e:
                # 降级策略：返回默认预测结果
                print(f"警告: 波动模型单样本预测失败，使用默认结果: {str(e)}")
                n_features = input_data.shape[1] if len(np.shape(input_data)) == 2 else input_data.shape[2]
                return {
                    'fluctuation': {
                        'predictions': [[0.0] * n_features],  # 默认预测为0
                        'error': str(e)
                    }
                }
        else:
            return {'error': f"Unknown model type: {model_type}"}
    
    def get_training_summary(self) -> Dict:
        """获取训练摘要"""
        summary = {
            'models': list(self.models.keys()),
            'train_history': self.train_history,
            'evaluation': self.evaluate_models(),
            'predictions': self.generate_predictions()
        }
        
        return summary

if __name__ == "__main__":
    # 测试模型训练模块
    training_module = ModelTrainingModule()
    
    # 训练拓扑模型
    print("训练拓扑网络模型...")
    topology_results = training_module.train_topology_model(epochs=100, batch_size=32)
    print("拓扑网络模型训练结果:")
    print(f"测试准确率: {topology_results['test_accuracy']:.4f}")
    print(f"训练轮数: {topology_results['epochs']}")
    print(f"分类报告: {topology_results['classification_report']}")
    
    # 训练波动模型
    print("\n训练波动预测模型...")
    fluctuation_results = training_module.train_fluctuation_model(epochs=100, batch_size=32)
    print("波动预测模型训练结果:")
    print(f"测试MAE: {fluctuation_results['test_mae']:.4f}")
    print(f"训练轮数: {fluctuation_results['epochs']}")
    
    # 评估模型
    print("\n评估模型...")
    evaluation_results = training_module.evaluate_models()
    print("模型评估结果:")
    print(evaluation_results)
    
    # 生成预测
    print("\n生成模型预测...")
    predictions = training_module.generate_predictions()
    print("模型预测结果:")
    print(predictions)
    
    # 获取训练摘要
    print("\n获取训练摘要...")
    summary = training_module.get_training_summary()
    print("训练摘要生成完成！")
    print(f"摘要包含的模型: {summary['models']}")
