# 服务状态 / Services Status

## ✅ 服务已启动 / Services Started

### 1. 实体/关系提取API服务 / Entity/Relation Extraction API
- **状态**: ✅ 运行中
- **地址**: http://127.0.0.1:5001
- **健康检查**: http://127.0.0.1:5001/health
- **API文档**: http://127.0.0.1:5001/

**测试API**:
```bash
curl -X POST http://127.0.0.1:5001/api/extract \
  -H "Content-Type: application/json" \
  -d "{\"text\": \"John Smith works for Acme Corporation located in New York, NY.\"}"
```

### 2. Quote Generator Web应用 / Quote Generator Web App
- **状态**: ✅ 运行中
- **地址**: http://127.0.0.1:8080
- **打开浏览器**: http://127.0.0.1:8080/index.html

## 📝 API端点说明 / API Endpoints

### POST /api/extract
提取文本中的实体和关系

**请求体**:
```json
{
  "text": "Your text here..."
}
```

**响应**:
```json
{
  "text": "...",
  "entities": [
    {
      "text": "John Smith",
      "label": "PERSON",
      "start": 0,
      "end": 10,
      "confidence": 0.9
    }
  ],
  "relations": [
    {
      "head": "John Smith",
      "relation": "WORKS_FOR",
      "tail": "Acme Corporation",
      "confidence": 0.8
    }
  ],
  "timestamp": "2025-11-18T08:35:44.123456"
}
```

### POST /api/extract/batch
批量提取多个文本

**请求体**:
```json
{
  "texts": ["text1", "text2", "text3"]
}
```

## 🛑 停止服务 / Stop Services

在运行服务的终端窗口中按 `Ctrl+C` 停止服务。

## 📚 更多信息 / More Information

- API详细文档: 访问 http://127.0.0.1:5000/
- 启动指南: 查看 `entity-relation-extraction/README_SERVER.md`

