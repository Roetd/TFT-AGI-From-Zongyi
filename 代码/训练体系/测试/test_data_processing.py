#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据处理模块单元测试
"""

import unittest
import os
import tempfile
import json
import numpy as np
from data_processing import DataProcessingModule

class TestDataProcessingModule(unittest.TestCase):
    """测试数据处理模块"""
    
    def setUp(self):
        """设置测试环境"""
        self.processor = DataProcessingModule()
    
    def test_load_raw_data(self):
        """测试加载原始数据"""
        # 测试加载文本文件
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as f:
            f.write('这是一个测试文本文件')
            text_file = f.name
        
        try:
            result = self.processor.load_raw_data(text_file)
            self.assertIn('content', result)
            self.assertEqual(result['content'], '这是一个测试文本文件')
        finally:
            os.unlink(text_file)
        
        # 测试加载JSON文件
        test_data = {'key': 'value'}
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False, encoding='utf-8') as f:
            json.dump(test_data, f)
            json_file = f.name
        
        try:
            result = self.processor.load_raw_data(json_file)
            self.assertEqual(result, test_data)
        finally:
            os.unlink(json_file)
    
    def test_load_raw_data_error(self):
        """测试加载原始数据失败的情况"""
        # 测试加载不存在的文件
        non_existent_file = 'non_existent_file.txt'
        result = self.processor.load_raw_data(non_existent_file)
        self.assertIn('error', result)
        self.assertIn('retries', result)
        self.assertEqual(result['retries'], 3)  # 默认重试3次
    
    def test_encode_raw_data(self):
        """测试编码原始数据"""
        # 测试编码文本数据
        raw_data = {'content': '这是一个测试文本文件'}
        encoded_data = self.processor.encode_raw_data(raw_data)
        self.assertIn('data_type', encoded_data)
        self.assertEqual(encoded_data['data_type'], 'text')
        self.assertIn('content_length', encoded_data)
        self.assertIn('word_count', encoded_data)
        self.assertIn('char_count', encoded_data)
        self.assertIn('sentence_count', encoded_data)
        self.assertIn('keywords', encoded_data)
    
    def test_transform_to_topology_vector(self):
        """测试转换为拓扑向量"""
        # 测试转换文本编码数据
        raw_data = {'content': '这是一个测试文本文件'}
        encoded_data = self.processor.encode_raw_data(raw_data)
        vector = self.processor.transform_to_topology_vector(encoded_data)
        self.assertEqual(len(vector), 128)  # 向量维度为128
        self.assertTrue(all(isinstance(v, float) for v in vector))
    
    def test_transform_to_topology_vector_error(self):
        """测试转换为拓扑向量失败的情况"""
        # 测试处理错误数据
        error_data = {'error': '测试错误'}
        vector = self.processor.transform_to_topology_vector(error_data)
        self.assertEqual(len(vector), 128)  # 向量维度为128
        self.assertTrue(all(isinstance(v, float) for v in vector))
    
    def test_process_batch_data(self):
        """测试批处理数据"""
        # 创建测试文件
        test_files = []
        for i in range(3):
            with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as f:
                f.write(f'测试文件 {i}')
                test_files.append(f.name)
        
        try:
            result = self.processor.process_batch_data(test_files)
            self.assertIn('processed_files', result)
            self.assertIn('vectors', result)
            self.assertIn('errors', result)
            self.assertEqual(len(result['processed_files']), 3)
            self.assertEqual(len(result['vectors']), 3)
            self.assertEqual(len(result['errors']), 0)
        finally:
            for file_path in test_files:
                os.unlink(file_path)
    
    def test_process_batch_data_async(self):
        """测试异步批处理数据"""
        # 创建测试文件
        test_files = []
        for i in range(3):
            with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as f:
                f.write(f'测试文件 {i}')
                test_files.append(f.name)
        
        try:
            result = self.processor.process_batch_data_async(test_files)
            self.assertIn('processed_files', result)
            self.assertIn('vectors', result)
            self.assertIn('errors', result)
            self.assertEqual(len(result['processed_files']), 3)
            self.assertEqual(len(result['vectors']), 3)
            self.assertEqual(len(result['errors']), 0)
        finally:
            for file_path in test_files:
                os.unlink(file_path)
    
    def test_get_data_summary(self):
        """测试获取数据处理摘要"""
        # 创建测试处理结果
        processed_data = {
            'processed_files': ['file1.txt', 'file2.txt'],
            'vectors': [
                {'vector': [0.1] * 128},
                {'vector': [0.2] * 128}
            ],
            'errors': []
        }
        summary = self.processor.get_data_summary(processed_data)
        self.assertIn('total_files', summary)
        self.assertIn('successful_files', summary)
        self.assertIn('error_files', summary)
        self.assertIn('average_vector_norm', summary)
        self.assertEqual(summary['total_files'], 2)
        self.assertEqual(summary['successful_files'], 2)
        self.assertEqual(summary['error_files'], 0)
    
    def test_get_default_topology_vector(self):
        """测试获取默认拓扑向量"""
        vector = self.processor._get_default_topology_vector()
        self.assertEqual(len(vector), 128)
        self.assertTrue(all(isinstance(v, float) for v in vector))

if __name__ == '__main__':
    unittest.main()
