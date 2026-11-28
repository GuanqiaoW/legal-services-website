# 腾讯云 CloudBase 部署

本仓库用 `scripts/build.py` 生成纯静态网站到 `dist/`，通过 GitHub Actions 发布到 CloudBase 静态网站托管。

## 首次配置

1. 在腾讯云完成账号实名认证，创建**中国大陆地域**的 CloudBase 环境并开通静态网站托管。
2. 在 CloudBase 控制台创建仅限目标环境的环境级 API Key。
3. 在 GitHub 仓库 `Settings → Secrets and variables → Actions` 添加：
   - `CLOUDBASE_API_KEY`：CloudBase 环境级 API Key。
   - `CLOUDBASE_ENV_ID`：CloudBase 环境 ID。
4. 确认域名注册人和备案主体资料真实一致。由备案主体通过腾讯云 ICP 备案流程申请；备案通过前不要将正式域名解析到中国大陆托管资源。
5. 在 CloudBase 静态网站托管中添加 `sushanshanlaw.cn` 和需要的 `www.sushanshanlaw.cn`，按控制台提示配置 DNS。保留邮件等现有 DNS 记录，不要直接套用示例 IP 或 CNAME。
6. GitHub Actions 工作流在 `sushanshan-personal-brand` 分支有新提交时构建并部署。也可在仓库 `Actions` 页面手动运行。

## 安全与发布说明

- 不要把 API Key 写进代码、提交记录或公开 issue；仅存放于 GitHub Actions Secrets。
- 推荐使用 CloudBase 环境级 API Key，避免使用权限覆盖整个腾讯云账号的长期 SecretId/SecretKey。
- 第一次正式部署前，确认该 CloudBase 环境和 `dist/` 目录属于本网站，避免覆盖其他线上文件。
- 本网站目前没有咨询表单，不收集或存储当事人材料。发布案例、律师执业信息、联系方式或专业文章前，须由苏律师核实，并按律所审核流程确认可公开。
- 部署成功后，还需在中国大陆网络下验证域名解析、HTTPS、页面内容和备案号展示要求。

## 相关官方文档

- [CloudBase 静态网站托管部署方式](https://docs.cloudbase.net/hosting/web-hosting)
- [CloudBase 与 Git 平台 CI/CD 集成](https://docs.cloudbase.net/hosting/cli-devops)
- [CloudBase CLI 登录认证](https://docs.cloudbase.net/cli-v1/login)
- [CloudBase 静态托管部署命令](https://docs.cloudbase.net/cli-v1/hosting/deploy)
