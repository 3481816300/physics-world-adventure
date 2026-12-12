# Cloudflare Pages 长期部署

《物律远征》的生产前端已迁移到 Cloudflare Pages，不再依赖本机服务器或 Cloudflare Tunnel。

## 生产结构

- 主域名：<https://wulvyuanzheng.dpdns.org/>
- Pages 默认域名：<https://wulvyuanzheng.pages.dev/>
- Cloudflare Pages 项目：`wulvyuanzheng`
- GitHub 仓库：`3481816300/physics-world-adventure`
- 默认分支：`main`
- 前端：原生 HTML / CSS / JavaScript
- 云端数据：Supabase
- DNS：`CNAME wulvyuanzheng.dpdns.org → wulvyuanzheng.pages.dev`，代理开启，TTL Auto

## 构建与部署

构建命令：

```powershell
node deploy-static.js
```

输出目录：

```text
dist/
```

GitHub Actions 工作流：

```text
.github/workflows/cloudflare-pages.yml
```

每次推送到 `main` 后，工作流会：

1. 安装 Node.js 22.19。
2. 执行 `node deploy-static.js`。
3. 使用 Wrangler 将 `dist/` 发布到 Cloudflare Pages。

Cloudflare Pages 的 CI Token 和账户 ID 保存在 GitHub Actions Secrets：

- `CLOUDFLARE_API_TOKEN`
- `CLOUDFLARE_ACCOUNT_ID`

不要将这些值写入仓库、文档或前端代码。

## 本地开发

生产部署不需要本机服务器。仅本地开发时运行：

```powershell
node server.js
```

打开 <http://127.0.0.1:8000/>。

不要再为生产访问启动 `cloudflared` 或本地 Python HTTP Server。

## 回滚到 GitHub Pages

GitHub Pages 工作流和 `CNAME` 暂时保留，作为回滚路径。

1. 在 Cloudflare DNS 将 `wulvyuanzheng` 的 CNAME 改为 `3481816300.github.io`。
2. 保持代理开启，TTL Auto。
3. 确认 `.github/workflows/pages.yml` 最近一次运行成功。
4. 等待 DNS 与证书恢复后访问主域名验证。

不要删除 GitHub Pages 工作流，直到 Cloudflare Pages 长期稳定并另行确认。

## 验证清单

- 首页、CSS、JS、角色、Boss 和标题图均返回 200。
- 第一章 9 关自动试玩通过。
- 暂停菜单按钮可见，暂存返回和继续进度可用。
- Supabase 访客反馈入口、无效登录、无效存档令牌和所有者权限拒绝均返回预期结果。
- 所有者账号管理、反馈管理、数据中心可正常读取。