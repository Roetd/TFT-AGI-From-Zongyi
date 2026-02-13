# 贡献指南

感谢您对 TFT-AGI Pro 项目的关注和支持！我们非常欢迎社区成员的贡献，无论是代码、数据、文档还是反馈。

## 贡献方式

### 1. 报告问题

如果您发现了bug或有功能建议，请在GitHub上创建一个issue：

1. 访问项目的GitHub仓库：[TFT-AGI-Pro](https://github.com/TFT-AGI-Pro/TFT-AGI-Pro)
2. 点击"Issues"标签
3. 点击"New issue"
4. 选择合适的模板（bug报告或功能请求）
5. 填写详细信息，包括：
   - 问题描述
   - 复现步骤
   - 预期行为
   - 实际行为
   - 环境信息（Python版本、操作系统等）

### 2. 提交代码

如果您想直接贡献代码，请按照以下步骤操作：

1. **Fork 仓库**：在GitHub上fork项目仓库到您自己的账户

2. **克隆仓库**：将fork后的仓库克隆到本地
   ```bash
   git clone https://github.com/your-username/TFT-AGI-Pro.git
   cd TFT-AGI-Pro
   ```

3. **创建分支**：创建一个新的分支来开发您的功能或修复
   ```bash
   git checkout -b feature/your-feature-name
   # 或
   git checkout -b fix/your-bug-fix
   ```

4. **安装依赖**：
   ```bash
   pip install -r 代码/requirements.txt
   ```

5. **开发代码**：实现您的功能或修复bug，确保代码风格一致

6. **测试代码**：运行测试确保您的更改没有破坏现有功能
   ```bash
   python -m unittest discover 代码/src/tests
   ```

7. **提交更改**：
   ```bash
   git add .
   git commit -m "描述您的更改"
   ```

8. **推送分支**：将您的分支推送到GitHub
   ```bash
   git push origin feature/your-feature-name
   ```

9. **创建Pull Request**：在GitHub上创建一个Pull Request，描述您的更改和解决的问题

### 3. 贡献数据

如果您有TFT游戏数据（尤其是美服、欧服的数据），可以通过以下方式贡献：

1. 整理数据为标准化格式（参考`数据分析/processed/match_cn_13.5.csv`）
2. 创建一个issue，描述您的数据内容和来源
3. 我们会联系您获取数据并添加到项目中

### 4. 完善文档

如果您发现文档有错误或需要改进，可以：

1. 直接编辑文档文件（如README.md、ARCHITECTURE.md等）
2. 提交Pull Request，描述您的更改

## 代码规范

### Python代码规范

- 遵循PEP 8代码风格指南
- 使用4个空格进行缩进
- 每行不超过79个字符
- 函数和方法应该有清晰的文档字符串
- 变量和函数命名应清晰明了

### 提交信息规范

提交信息应简洁明了，描述您的更改内容：

- **Bug修复**：`fix: 描述修复的问题`
- **功能添加**：`feat: 描述添加的功能`
- **文档更新**：`docs: 描述文档更改`
- **代码重构**：`refactor: 描述重构内容`
- **测试添加**：`test: 描述添加的测试`

## 开发环境

### 推荐环境

- Python 3.8+
- pip 20.0+
- Windows/Linux/macOS

### 安装依赖

```bash
pip install -r 代码/requirements.txt
```

### 运行测试

```bash
python -m unittest discover 代码/src/tests
```

### 运行示例

```bash
python 代码/src/main.py --rank Gold --round 4-1 --team Ahri
```

## 行为准则

我们希望所有参与项目的成员都能遵守以下行为准则：

- 尊重他人，不使用冒犯性语言
- 接受建设性批评
- 专注于项目的最佳利益
- 对其他贡献者提供帮助和支持

## 联系我们

如果您有任何问题或需要帮助，可以通过以下方式联系我们：

- GitHub Issues：[项目Issues页面](https://github.com/TFT-AGI-Pro/TFT-AGI-Pro/issues)
- Reddit：[r/TeamfightTactics](https://www.reddit.com/r/TeamfightTactics/)

再次感谢您的贡献！

TFT-AGI Pro 团队
