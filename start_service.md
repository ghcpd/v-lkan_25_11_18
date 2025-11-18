# 服务启动说明

## 当前状态

- ✅ **实体/关系提取API**: 运行在端口 **5001**
  - 访问地址: http://127.0.0.1:5001
  - API文档: http://127.0.0.1:5001/
  - 健康检查: http://127.0.0.1:5001/health

- ⚠️ **Quote Generator**: 需要手动启动在端口 **8080**
  - 访问地址: http://127.0.0.1:8080/index.html

## 快速启动方法

### 方法1：使用批处理文件（推荐）

双击运行 `start_all_services.bat`，它会自动启动两个服务。

### 方法2：手动启动

**启动API服务（端口5001）：**
```batch
cd entity-relation-extraction
D:/package/venv310/Scripts/python.exe start_server.py
```

**启动Quote Generator（端口8080）- 在新终端窗口：**
```batch
cd quote-generator
D:/package/venv310/Scripts/python.exe -m http.server 8080
```

## 测试服务

运行测试脚本检查服务状态：
```batch
D:/package/venv310/Scripts/python.exe test_services.py
```

## 端口说明

- **端口5000**: 被其他项目占用（Community Events应用）
- **端口5001**: 实体/关系提取API服务（已修改）
- **端口8080**: Quote Generator Web应用

## 访问地址总结

1. **API服务**: http://127.0.0.1:5001
2. **Quote Generator**: http://127.0.0.1:8080/index.html

## 停止服务

在运行服务的终端窗口中按 `Ctrl+C` 停止服务。

