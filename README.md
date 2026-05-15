# Finance AI Agent

基于 OCR + LLM 的财务票据识别 Agent。

## 功能

- 发票识别
- 报销分类
- 票据结构化
- Excel 导出

## 技术栈

- Python
- Flask
- OCR
- LLM

## 工作流

上传票据
   ↓
OCR识别
   ↓
LLM字段提取
   ↓
结构化输出

## 启动

```bash
pip install -r requirements.txt
python main.py
```
