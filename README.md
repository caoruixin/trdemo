# 智慧算卦 - 在线算卦应用

一个基于Python Flask和现代Web技术的在线算卦应用，支持Google登录和使用次数限制。

## 功能特性

- 🔮 **智能算卦**: 基于用户姓名、出生日期和性别进行多维度运势分析
- 🎯 **使用限制**: 未登录用户3次，登录用户10次使用限制
- 🔐 **Google登录**: 支持Gmail账号登录认证
- 🎨 **现代UI**: 欧美风格的现代化界面设计
- 📱 **响应式**: 支持桌面和移动设备
- 🤖 **AI驱动**: 使用OpenAI GPT模型生成积极正面的算卦结果

## 技术栈

### 后端
- Python 3.8+
- Flask 2.3.3
- Google OAuth 2.0
- 阿里云通义千问 Qwen3 API

### 前端
- HTML5
- CSS3 (现代化设计)
- Vanilla JavaScript
- Google Sign-In API

## 安装和配置

### 1. 克隆项目
```bash
git clone <repository-url>
cd trdemo
```

### 2. 安装依赖
```bash
pip install -r requirements.txt
```

### 3. 配置环境变量

复制环境变量模板：
```bash
cp .env.example .env
```

编辑 `.env` 文件，填入以下配置：

#### Google OAuth 配置
1. 访问 [Google Cloud Console](https://console.cloud.google.com/)
2. 创建新项目或选择现有项目
3. 启用 Google+ API
4. 创建 OAuth 2.0 客户端ID
5. 将客户端ID填入 `GOOGLE_CLIENT_ID`

#### Qwen3 API 配置
1. 访问 [阿里云DashScope](https://dashscope.aliyun.com/)
2. 注册账号并获取API密钥
3. 将API密钥填入 `QWEN_API_KEY`

#### Flask 密钥
生成一个安全的密钥：
```python
import secrets
print(secrets.token_hex(32))
```
将生成的密钥填入 `SECRET_KEY`

### 4. 更新Google Client ID

编辑 `static/index.html` 文件，将以下行中的 `YOUR_GOOGLE_CLIENT_ID` 替换为实际的Google Client ID：
```html
<div id="g_id_onload"
     data-client_id="YOUR_GOOGLE_CLIENT_ID"
     data-callback="handleCredentialResponse"
     data-auto_prompt="false">
</div>
```

### 5. 运行应用
```bash
python app.py
```

应用将在 `http://localhost:5000` 启动。

## 使用说明

### 未登录用户
- 可以免费使用3次算卦功能
- 使用完毕后需要登录继续使用

### 登录用户
- 使用Google账号登录
- 登录后可再使用7次（总共10次）
- 达到10次上限后无法继续使用

### 算卦功能
1. 输入姓名、出生日期和性别
2. 点击"开始算卦"按钮
3. 系统将生成包含以下维度的运势分析：
   - 整体运势
   - 事业运势
   - 财运
   - 感情运势
   - 健康运势
   - 学业运势
   - 近期行动建议

## 项目结构

```
trdemo/
├── app.py                 # Flask应用主文件
├── requirements.txt       # Python依赖
├── .env.example          # 环境变量模板
├── README.md             # 项目说明
└── static/               # 静态文件
    ├── index.html        # 主页面
    ├── css/
    │   └── style.css     # 样式文件
    └── js/
        └── app.js        # 前端JavaScript
```

## API接口

### POST /api/fortune
获取算卦结果

**请求体：**
```json
{
  "name": "张三",
  "birth_date": "1990-01-01",
  "gender": "男"
}
```

**响应：**
```json
{
  "result": "算卦结果文本",
  "remaining_uses": 2
}
```

### POST /api/auth/google
Google登录认证

### POST /api/auth/logout
退出登录

### GET /api/user/status
获取用户状态和剩余使用次数

## 注意事项

1. **API密钥安全**: 请妥善保管Qwen3 API密钥，不要提交到版本控制系统
2. **生产环境**: 生产环境建议使用数据库存储用户数据，当前使用内存存储
3. **HTTPS**: 生产环境必须使用HTTPS，Google登录要求安全连接
4. **域名配置**: Google OAuth需要配置正确的授权域名

## 开发说明

### 自定义算卦逻辑
可以在 `app.py` 的 `generate_fortune()` 函数中修改算卦的prompt模板，调整算卦结果的风格和内容。

### 样式定制
可以修改 `static/css/style.css` 来调整界面样式和主题色彩。

### 功能扩展
- 添加更多登录方式（微信、QQ等）
- 集成数据库存储用户数据
- 添加支付功能解锁更多使用次数
- 增加算卦历史记录功能

## 许可证

本项目仅供学习和娱乐使用，请理性对待算卦结果。