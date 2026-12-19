# 项目三：Django 个人博客

一个用 Django 搭的个人博客。首页介绍作者并按日期列出全部文章，访客不用登录就能读；登录用户可以发文和编辑自己的文章，编辑视图在处理表单前先比对登录用户与文章 owner。

## 项目结构

```
manage.py                  Django 管理入口
Blog/                      项目配置（settings.py、urls.py）
blogs/                     应用：models.py、forms.py、views.py、urls.py、admin.py
blogs/migrations/          数据库迁移
templates/                 base.html、登录页与四个页面模板
static/style.css           页面样式
requirements.txt           依赖
```

`BlogPost` 四个字段：`title`（Article heading）、`text`（Full article）、`date_added`（When it was created）、`owner`（The user who wrote it）；`Meta.ordering = ['-date_added']` 让首页按日期排。

## 环境与依赖

- Windows 11 / Python 3.13 / Django 5.2.20
- `pip install -r requirements.txt`
- 数据库为 Django 默认的 SQLite，`db.sqlite3` 由 `migrate` 生成，不随仓库提交

## 本地运行

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

打开 `http://127.0.0.1:8000/`。`python manage.py check` 应显示 `System check identified no issues (0 silenced)`。

## 复现报告里的演示数据

从空库开始：

1. 在 `/admin/` 用 superuser 登录，进 `Blog posts` 添加两篇短文，owner 选 admin（对应作业要求的 "add two short posts in the admin site"）。
2. 在 `/admin/auth/user/add/` 建两个普通用户 `mina` 和 `kai`。
3. 用 `mina` 登录，点 `New post` 发一篇，再打开该文的 `Edit post` 改标题保存；刷新后文章和 owner 都还在。
4. 退出登录看公开首页；换 `kai` 登录访问同一篇的 `edit_post/<id>/`，看到 403 拒绝页。

本地演示用过的账号（只在本地 SQLite 里，仓库不含数据库）：

| 账号 | 密码 | 角色 |
| --- | --- | --- |
| admin | BlogAdmin2026 | superuser，在 admin 站点录入初始两篇 |
| mina | MinaBlog2026 | 作者本人 |
| kai | KaiBlog2026 | 另一位登录用户 |

## 页面流

| URL | 视图 | 说明 |
| --- | --- | --- |
| `/` | `index` | 公开首页：自我介绍 + 全部文章按日期倒序，标题、日期、全文入口 |
| `/post/<id>/` | `post_detail` | 文章全文，公开 |
| `/accounts/login/` | Django `LoginView` | 未登录访问发文/编辑时跳转到此 |
| `/new_post/` | `new_post` | `@login_required`，`NewPostForm`，保存时 `owner = request.user` |
| `/edit_post/<id>/` | `edit_post` | `@login_required`，`EditPostForm` 用 `instance=post` 载入并更新同一条 |

## 权限规则

| 身份 | 操作 | 结果 |
| --- | --- | --- |
| Guest | 打开首页读文章 | 全部文章公开 |
| Guest | 试着新增或编辑 | 跳转登录页，Sign-in is required |
| mina 登录 | 发文后改标题 | 同一篇显示新标题 |
| kai 登录 | 改 mina 的文章 | 403 拒绝页，The change is refused |

`edit_post` 先 `post = get_object_or_404(...)`，紧接着 `if post.owner != request.user: return render(..., status=403)`，之后才处理 GET 表单或 POST 提交。两个表单 `NewPostForm` 与 `EditPostForm` 是 `blogs/forms.py` 中两个独立的 `ModelForm`。

## 报告证据

报告中的四张截图取自本地运行的网站：公开首页（带日期文章）、未登录访问发文跳登录页、作者保存编辑后的文章、另一位用户尝试编辑被拒。截图随 Overleaf 报告包提交。
