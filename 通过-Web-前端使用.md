## 在线使用

可以直接访问公共前端页面：**https://meme-frontend.pages.dev**

该页面托管在 Cloudflare Pages 上，默认连接 `http://localhost:2233` 作为后端地址。你需要在本地运行 meme-generator-rs 后端服务，或者通过设置面板连接到其他可用的后端实例。

## 功能介绍

- **表情包浏览**：网格布局展示所有表情模板，支持懒加载预览
- **表情包搜索**：支持按关键词/标签搜索，并提供随机标签推荐
- **表情包制作**：上传图片、输入文字、调整选项参数，实时预览生成结果
- **结果下载**：生成后可直接下载表情包
- **后端地址切换**：通过设置面板可连接不同的后端实例

## 连接后端

首次打开页面时，前端默认连接 `http://localhost:2233`。如果你的后端运行在其他地址，可以点击页面右上角的 **设置按钮（⚙）** 修改后端地址。

修改步骤：

1. 点击右上角的 ⚙ 图标打开设置面板
2. 在输入框中填入后端地址（例如 `http://your-server-ip:2233`）
3. 点击 **测试连接** 确认后端可达
4. 点击 **保存** 完成配置

配置会保存在浏览器的 localStorage 中，下次访问时会自动使用上次的设置。

> **注意**：如果后端部署在其他服务器上，需确保后端启用了 CORS（跨域资源共享），否则前端将无法正常访问 API。

## 自行部署前端

如果需要自行部署前端，可以参考 [meme-generator-frontend](https://github.com/MemeCrafters/meme-generator-frontend) 项目。

### 前置条件

- [Node.js](https://nodejs.org/) >= 18
- 正在运行的 meme-generator-rs 后端服务

### 部署步骤

```bash
# 克隆项目
git clone https://github.com/MemeCrafters/meme-generator-frontend.git
cd meme-generator-frontend

# 安装依赖
npm install

# 构建生产版本
npm run build
```

构建产物输出到 `dist/` 目录，可直接部署为静态站点（如 Nginx、Cloudflare Pages、Vercel 等）。

### 本地开发

```bash
npm run dev
```

开发服务器运行在 http://localhost:3000

### 使用反向代理

如需通过反向代理部署，可修改 `src/api.ts` 中的 `DEFAULT_BASE` 为相对路径（如 `/api`），并在 Nginx 等反向代理中配置转发规则。

Nginx 配置示例：

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        root /path/to/dist;
        try_files $uri $uri/ /index.html;
    }

    location /api/ {
        proxy_pass http://127.0.0.1:2233/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```
