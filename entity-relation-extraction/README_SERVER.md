# 启动服务指南 / Server Startup Guide

## 快速启动 / Quick Start

### Windows

**方式1：使用批处理文件**
```batch
start_services.bat
```

**方式2：手动启动**

1. 启动实体/关系提取API服务：
```batch
cd entity-relation-extraction
D:/package/venv310/Scripts/python.exe start_server.py
```

2. 启动Quote Generator Web服务（新终端）：
```batch
cd quote-generator
D:/package/venv310/Scripts/python.exe -m http.server 8080
```

### Linux/Mac

**方式1：使用Shell脚本**
```bash
chmod +x start_services.sh
./start_services.sh
```

**方式2：手动启动**

1. 启动实体/关系提取API服务：
```bash
cd entity-relation-extraction
python3 start_server.py
```

2. 启动Quote Generator Web服务（新终端）：
```bash
cd quote-generator
python3 -m http.server 8080
```

## 服务地址 / Service URLs

- **实体/关系提取API**: http://127.0.0.1:5001
  - API文档: http://127.0.0.1:5001/
  - 健康检查: http://127.0.0.1:5001/health
  - 提取接口: http://127.0.0.1:5001/api/extract

- **Quote Generator**: http://127.0.0.1:8080
  - 打开浏览器访问: http://127.0.0.1:8080/index.html

## API使用示例 / API Usage Example

### 使用curl测试API

```bash
curl -X POST http://127.0.0.1:5000/api/extract \
  -H "Content-Type: application/json" \
  -d '{"text": "John Smith works for Acme Corporation located in New York, NY."}'
```

### 使用Python测试API

```python
import requests

response = requests.post('http://127.0.0.1:5000/api/extract', 
    json={'text': 'John Smith works for Acme Corporation.'})
print(response.json())
```

## 停止服务 / Stop Services

- Windows: 在运行服务的终端窗口按 `Ctrl+C`
- Linux/Mac: 按 `Ctrl+C` 或使用 `kill` 命令

## 故障排除 / Troubleshooting

1. **端口被占用**: 修改 `start_server.py` 中的端口号（默认5000）
2. **依赖缺失**: 运行 `pip install -r requirements.txt`
3. **Python路径错误**: 修改启动脚本中的Python路径

