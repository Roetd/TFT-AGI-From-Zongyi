#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
训练数据预处理模块
实现原始资料编码和拓扑向量转化
"""

import numpy as np
import json
import os
import pandas as pd
import asyncio
from concurrent.futures import ThreadPoolExecutor
from typing import Dict, List, Tuple

class DataProcessingModule:
    """数据预处理模块类"""
    
    def __init__(self, data_directory: str = None, max_workers: int = 4):
        """初始化数据预处理模块"""
        self.data_directory = data_directory
        self.vector_dimension = 128  # 拓扑向量维度
        self.executor = ThreadPoolExecutor(max_workers=max_workers)
        self.loop = asyncio.get_event_loop() if asyncio.get_event_loop().is_running() else asyncio.new_event_loop()
    
    def load_raw_data(self, file_path: str, max_retries: int = 3, retry_delay: float = 0.5) -> Dict:
        """加载原始数据（带重试机制）"""
        for attempt in range(max_retries):
            try:
                if file_path.endswith('.json'):
                    with open(file_path, 'r', encoding='utf-8') as f:
                        return json.load(f)
                elif file_path.endswith('.csv'):
                    # 加载CSV格式的模拟数据
                    df = pd.read_csv(file_path)
                    return {'dataframe': df, 'columns': df.columns.tolist(), 'shape': df.shape}
                else:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        return {'content': f.read()}
            except Exception as e:
                if attempt < max_retries - 1:
                    import time
                    time.sleep(retry_delay)
                    continue
                else:
                    return {'error': str(e), 'retries': attempt + 1}
    
    def encode_raw_data(self, raw_data: Dict) -> Dict:
        """编码原始数据"""
        if 'error' in raw_data:
            return raw_data
        
        # 处理CSV格式的模拟数据
        if 'dataframe' in raw_data:
            df = raw_data['dataframe']
            encoded_data = {
                'data_type': 'csv',
                'columns': raw_data['columns'],
                'shape': raw_data['shape'],
                'statistics': {}
            }
            
            # 计算数值列的统计信息
            for col in df.columns:
                if pd.api.types.is_numeric_dtype(df[col]):
                    encoded_data['statistics'][col] = {
                        'mean': df[col].mean(),
                        'std': df[col].std(),
                        'min': df[col].min(),
                        'max': df[col].max()
                    }
                elif pd.api.types.is_categorical_dtype(df[col]) or df[col].dtype == 'object':
                    encoded_data['statistics'][col] = {
                        'unique_values': df[col].nunique(),
                        'top_values': df[col].value_counts().head(5).to_dict()
                    }
            
            return encoded_data
        
        # 处理文本内容
        content = raw_data.get('content', '')
        
        # 简单的文本编码实现
        # 实际应用中应使用更复杂的编码方法，如BERT等
        encoded_data = {
            'data_type': 'text',
            'content_length': len(content),
            'word_count': len(content.split()),
            'char_count': len(content),
            'sentence_count': len(content.split('.'))
        }
        
        # 提取关键词频率
        keywords = self._extract_keywords(content)
        encoded_data['keywords'] = keywords
        
        return encoded_data
    
    def transform_to_topology_vector(self, encoded_data: Dict, use_fallback: bool = True) -> List[float]:
        """将编码数据转化为拓扑向量（带降级策略）"""
        if 'error' in encoded_data:
            if use_fallback:
                # 使用默认向量作为降级策略
                return self._get_default_topology_vector()
            else:
                return [0.0] * self.vector_dimension
        
        try:
            # 构建拓扑向量
            vector = []
            
            # 处理CSV格式的编码数据
            if encoded_data.get('data_type') == 'csv':
                # 添加数据形状特征
                shape = encoded_data.get('shape', (0, 0))
                vector.append(min(shape[0] / 1000.0, 1.0))  # 归一化行数
                vector.append(min(shape[1] / 50.0, 1.0))   # 归一化列数
                
                # 添加统计特征
                statistics = encoded_data.get('statistics', {})
                for col, stats in statistics.items():
                    if 'mean' in stats:
                        # 归一化均值
                        mean_value = stats['mean']
                        normalized_mean = min(mean_value / 10.0, 1.0)  # 假设最大值为10
                        vector.append(normalized_mean)
                        
                        # 添加标准差
                        std_value = stats['std']
                        normalized_std = min(std_value / 5.0, 1.0)  # 假设标准差最大值为5
                        vector.append(normalized_std)
                    elif 'unique_values' in stats:
                        # 添加唯一值数量
                        unique_count = stats['unique_values']
                        normalized_unique = min(unique_count / 100.0, 1.0)  # 假设最大值为100
                        vector.append(normalized_unique)
            
            # 处理文本格式的编码数据
            elif encoded_data.get('data_type') == 'text':
                # 添加基本统计特征
                vector.append(encoded_data.get('word_count', 0) / 1000.0)  # 归一化
                vector.append(encoded_data.get('sentence_count', 0) / 100.0)  # 归一化
                vector.append(encoded_data.get('char_count', 0) / 10000.0)  # 归一化
                
                # 添加关键词特征
                keywords = encoded_data.get('keywords', {})
                keyword_scores = list(keywords.values())[:10]  # 取前10个关键词
                vector.extend(keyword_scores)
            
            # 补零到指定维度
            while len(vector) < self.vector_dimension:
                vector.append(0.0)
            
            # 归一化向量
            norm = np.linalg.norm(vector)
            if norm > 0:
                vector = [v / norm for v in vector]
            
            return vector
        except Exception as e:
            if use_fallback:
                # 发生异常时使用默认向量作为降级策略
                return self._get_default_topology_vector()
            else:
                return [0.0] * self.vector_dimension
    
    def _get_default_topology_vector(self) -> List[float]:
        """获取默认拓扑向量（降级策略）"""
        # 创建一个默认的拓扑向量，均值为0.5，标准差为0.1
        vector = [0.5] * self.vector_dimension
        # 归一化向量
        norm = np.linalg.norm(vector)
        if norm > 0:
            vector = [v / norm for v in vector]
        return vector
    
    def process_batch_data(self, file_paths: List[str]) -> Dict:
        """批处理数据"""
        results = {
            'processed_files': [],
            'vectors': [],
            'errors': []
        }
        
        for file_path in file_paths:
            try:
                # 加载原始数据
                raw_data = self.load_raw_data(file_path)
                
                if 'error' in raw_data:
                    results['errors'].append({'file': file_path, 'error': raw_data['error']})
                    continue
                
                # 编码数据
                encoded_data = self.encode_raw_data(raw_data)
                
                # 转化为拓扑向量
                topology_vector = self.transform_to_topology_vector(encoded_data)
                
                # 保存结果
                results['processed_files'].append(file_path)
                results['vectors'].append({
                    'file': file_path,
                    'vector': topology_vector,
                    'encoded_data': encoded_data
                })
                
            except Exception as e:
                results['errors'].append({'file': file_path, 'error': str(e)})
        
        return results
    
    def save_processed_data(self, processed_data: Dict, output_directory: str):
        """保存处理后的数据"""
        os.makedirs(output_directory, exist_ok=True)
        
        # 保存向量数据
        vectors_file = os.path.join(output_directory, 'topology_vectors.json')
        with open(vectors_file, 'w', encoding='utf-8') as f:
            json.dump(processed_data['vectors'], f, ensure_ascii=False, indent=2)
        
        # 保存错误信息
        if processed_data.get('errors'):
            errors_file = os.path.join(output_directory, 'errors.json')
            with open(errors_file, 'w', encoding='utf-8') as f:
                json.dump(processed_data['errors'], f, ensure_ascii=False, indent=2)
        
        # 保存处理统计
        stats = {
            'total_files': len(processed_data.get('processed_files', [])) + len(processed_data.get('errors', [])),
            'successful_files': len(processed_data.get('processed_files', [])),
            'error_files': len(processed_data.get('errors', [])),
            'vector_dimension': self.vector_dimension
        }
        
        stats_file = os.path.join(output_directory, 'processing_stats.json')
        with open(stats_file, 'w', encoding='utf-8') as f:
            json.dump(stats, f, ensure_ascii=False, indent=2)
    
    def _extract_keywords(self, text: str) -> Dict:
        """提取关键词"""
        # 简化实现，实际应使用更复杂的关键词提取算法
        # 这里使用简单的词频统计
        words = text.lower().split()
        word_count = {}
        
        # 过滤停用词
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by'}
        
        for word in words:
            # 去除标点符号
            word = ''.join(c for c in word if c.isalnum())
            if word and word not in stop_words:
                word_count[word] = word_count.get(word, 0) + 1
        
        # 计算词频得分
        total_words = sum(word_count.values())
        keyword_scores = {}
        for word, count in word_count.items():
            if count > 1:  # 只保留出现次数大于1的词
                keyword_scores[word] = count / total_words
        
        # 按得分排序并取前20个
        sorted_keywords = sorted(keyword_scores.items(), key=lambda x: x[1], reverse=True)[:20]
        return dict(sorted_keywords)
    
    def get_data_summary(self, processed_data: Dict) -> Dict:
        """获取数据处理摘要"""
        if not processed_data.get('vectors'):
            return {
                'total_files': 0,
                'successful_files': 0,
                'error_files': len(processed_data.get('errors', [])),
                'average_vector_norm': 0.0
            }
        
        # 计算平均向量范数
        vectors = [v['vector'] for v in processed_data['vectors']]
        norms = [np.linalg.norm(v) for v in vectors]
        average_norm = np.mean(norms)
        
        return {
            'total_files': len(processed_data.get('processed_files', [])) + len(processed_data.get('errors', [])),
            'successful_files': len(processed_data.get('processed_files', [])),
            'error_files': len(processed_data.get('errors', [])),
            'average_vector_norm': average_norm,
            'vector_dimension': self.vector_dimension
        }
    
    async def async_load_raw_data(self, file_path: str) -> Dict:
        """异步加载原始数据"""
        return await self.loop.run_in_executor(
            self.executor,
            self.load_raw_data,
            file_path
        )
    
    async def async_encode_raw_data(self, raw_data: Dict) -> Dict:
        """异步编码原始数据"""
        return await self.loop.run_in_executor(
            self.executor,
            self.encode_raw_data,
            raw_data
        )
    
    async def async_transform_to_topology_vector(self, encoded_data: Dict) -> List[float]:
        """异步将编码数据转化为拓扑向量"""
        return await self.loop.run_in_executor(
            self.executor,
            self.transform_to_topology_vector,
            encoded_data
        )
    
    async def async_process_file(self, file_path: str) -> Dict:
        """异步处理单个文件"""
        try:
            # 异步加载原始数据
            raw_data = await self.async_load_raw_data(file_path)
            
            if 'error' in raw_data:
                return {'file': file_path, 'error': raw_data['error']}
            
            # 异步编码数据
            encoded_data = await self.async_encode_raw_data(raw_data)
            
            # 异步转化为拓扑向量
            topology_vector = await self.async_transform_to_topology_vector(encoded_data)
            
            # 返回处理结果
            return {
                'file': file_path,
                'vector': topology_vector,
                'encoded_data': encoded_data
            }
        except Exception as e:
            return {'file': file_path, 'error': str(e)}
    
    async def async_process_batch_data(self, file_paths: List[str]) -> Dict:
        """异步批处理数据"""
        results = {
            'processed_files': [],
            'vectors': [],
            'errors': []
        }
        
        # 创建所有文件的处理任务
        tasks = [self.async_process_file(file_path) for file_path in file_paths]
        
        # 执行所有任务
        task_results = await asyncio.gather(*tasks)
        
        # 处理任务结果
        for result in task_results:
            if 'error' in result:
                results['errors'].append(result)
            else:
                results['processed_files'].append(result['file'])
                results['vectors'].append(result)
        
        return results
    
    async def async_save_processed_data(self, processed_data: Dict, output_directory: str):
        """异步保存处理后的数据"""
        await self.loop.run_in_executor(
            self.executor,
            self.save_processed_data,
            processed_data,
            output_directory
        )
    
    def process_batch_data_async(self, file_paths: List[str]) -> Dict:
        """批处理数据（异步）"""
        if not self.loop.is_running():
            return self.loop.run_until_complete(self.async_process_batch_data(file_paths))
        else:
            # 如果事件循环已经在运行，返回一个协程
            return self.async_process_batch_data(file_paths)

if __name__ == "__main__":
    # 测试数据预处理模块
    processor = DataProcessingModule()
    
    # 创建测试数据
    test_text = "拓扑波动理论是一种基于拓扑学和波动理论的全新AI架构设计思路，通过同源共振和迭代优化实现AI的智能进化。该架构将信息表示为拓扑空间中的波动模式，通过分析模式的相互作用实现更深入的认知和决策能力。"
    
    # 测试编码
    encoded = processor.encode_raw_data({'content': test_text})
    print("文本编码结果:")
    print(encoded)
    
    # 测试拓扑向量转化
    vector = processor.transform_to_topology_vector(encoded)
    print("\n文本拓扑向量:")
    print(f"向量长度: {len(vector)}")
    print(f"前10个元素: {vector[:10]}")
    print(f"向量范数: {np.linalg.norm(vector):.4f}")
    
    # 测试CSV数据处理
    print("\n=== 测试CSV数据处理 ===")
    
    # 测试加载拓扑节点数据
    csv_file = 'D:\\桌面\\拓扑波动AI架构\\TFT-AGI-From-Zongyi\\原始资料\\topology_nodes_simulation_data.csv'
    if os.path.exists(csv_file):
        raw_data = processor.load_raw_data(csv_file)
        print(f"CSV数据加载结果: {raw_data.keys()}")
        print(f"数据形状: {raw_data.get('shape')}")
        print(f"列名: {raw_data.get('columns')}")
        
        # 测试编码
        encoded_csv = processor.encode_raw_data(raw_data)
        print("\nCSV编码结果:")
        print(f"数据类型: {encoded_csv.get('data_type')}")
        print(f"形状: {encoded_csv.get('shape')}")
        print(f"统计信息: {list(encoded_csv.get('statistics', {}).keys())}")
        
        # 测试拓扑向量转化
        vector_csv = processor.transform_to_topology_vector(encoded_csv)
        print("\nCSV拓扑向量:")
        print(f"向量长度: {len(vector_csv)}")
        print(f"前10个元素: {vector_csv[:10]}")
        print(f"向量范数: {np.linalg.norm(vector_csv):.4f}")
    else:
        print(f"CSV文件不存在: {csv_file}")
    
    # 测试批处理
    # 创建临时测试文件
    import tempfile
    
    test_files = []
    for i in range(3):
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as f:
            f.write(test_text * (i+1))
            test_files.append(f.name)
    
    # 批处理测试
    batch_result = processor.process_batch_data(test_files)
    print("\n批处理结果:")
    print(f"处理文件数: {len(batch_result.get('processed_files', []))}")
    print(f"错误文件数: {len(batch_result.get('errors', []))}")
    print(f"生成向量数: {len(batch_result.get('vectors', []))}")
    
    # 清理临时文件
    for file_path in test_files:
        os.unlink(file_path)
    
    # 打印数据处理摘要
    summary = processor.get_data_summary(batch_result)
    print("\n数据处理摘要:")
    print(summary)