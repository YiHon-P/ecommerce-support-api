# 🛒 电商智能客服 API (Ecommerce Support API)

基于 OpenClaw 构建的电商智能客服解决方案，自动分析客户留言，生成专业回复，并分类工单。帮助中小卖家减少人工客服成本，提升响应速度。

## ✨ 核心功能

- **意图识别**：自动判断客户意图（退款、物流、咨询、投诉）。
- **情绪分析**：检测客户情绪（愤怒、焦急、平静），优先处理高情绪风险。
- **智能回复**：生成符合品牌调性的专业回复，支持多场景话术。
- **工单分类**：自动标记工单紧急程度，建议处理策略。
- **结构化输出**：返回标准 JSON，方便对接现有 ERP/CRM 系统。

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

创建 `.env` 文件（或直接在命令行设置）：

```bash
# Windows PowerShell
$env:API_SECRET_KEY="your_secret_key_here"
$env:OPENCLAW_GATEWAY_URL="http://127.0.0.1:3000"

# Linux/Mac
export API_SECRET_KEY="your_secret_key_here"
export OPENCLAW_GATEWAY_URL="http://127.0.0.1:3000"
```

> **注意**：`API_SECRET_KEY` 是调用 API 的密钥，请妥善保管。

### 3. 启动服务

```bash
python api_server.py
```

服务启动后，监听地址为 `http://0.0.0.0:8000`。

## 📡 API 文档

### 1. 生成客服回复

**接口**: `POST /api/support/reply`

**请求头**:
```
x-api-key: your_secret_key_here
Content-Type: application/json
```

**请求体**:
```json
{
  "customer_message": "衣服全是线头，我要退款！",
  "product_context": "纯棉T恤 (¥59)",
  "order_status": "已签收 2天"
}
```

**响应**:
```json
{
  "intent": "quality_complaint",
  "sentiment": "angry",
  "urgency": "high",
  "suggested_action": "full_refund_or_replace",
  "draft_reply": "亲，真的非常抱歉！看到您发的图片确实是我们质检的疏忽，让您失望了😭。我们绝不推卸责任！现在为您申请**全额退款**，衣服您不用寄回，直接送给您处理，或者我们马上为您**免费补发一件全新升级款**（加急发货），您看哪种方案更合适？",
  "tags": ["质量", "退款", "情绪激动"],
  "timestamp": "2026-04-13T12:35:00Z"
}
```

### 2. 健康检查

**接口**: `GET /health`

**响应**:
```json
{
  "status": "healthy"
}
```

## 🛠️ 部署到 VPS

### 使用 Docker (推荐)

1. 构建镜像:
   ```bash
   docker build -t ecommerce-support-api .
   ```

2. 运行容器:
   ```bash
   docker run -d \
     -p 8000:8000 \
     -e API_SECRET_KEY=your_secret_key \
     -e OPENCLAW_GATEWAY_URL=http://host.docker.internal:3000 \
     --name ecommerce-api \
     ecommerce-support-api
   ```

### 使用 Systemd (Linux)

创建服务文件 `/etc/systemd/system/ecommerce-api.service`:

```ini
[Unit]
Description=Ecommerce Support API
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/ecommerce-support-api
Environment="API_SECRET_KEY=your_secret_key"
Environment="OPENCLAW_GATEWAY_URL=http://127.0.0.1:3000"
ExecStart=/usr/bin/python3 -m uvicorn api_server:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
```

启动服务:
```bash
sudo systemctl daemon-reload
sudo systemctl enable ecommerce-api
sudo systemctl start ecommerce-api
```

## 📈 定价策略建议

- **免费版**: 每天 50 次请求（吸引试用）。
- **专业版**: $10/月，无限次 + 优先支持。
- **企业版**: $50/月，定制回复模板 + 批量处理 + SLA 保障。

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

---

**开发**: OpenClaw Community  
**版本**: 1.0.0  
**最后更新**: 2026-04-13