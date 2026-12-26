# Mini Game Forge

一句话生成小游戏，并打包成网页版、抖音小站版、TapTap H5 版。

> Type one sentence, get a playable mini game, packaged for Web / Douyin Xiaozhan / TapTap.

## 为什么做这个

做小游戏最烦的不是玩法，是打包、封面、文案、配置来回折腾。
Mini Game Forge 把这条链路压成一条命令：

```bash
python3 forge.py "做个捏水果解压游戏" --out dist
```

输出：

- `dist/web/` 网页版，直接打开 `index.html` 就能玩
- `dist/douyin.zip` 抖音小站包（含 `project.config.json`）
- `dist/taptap.zip` TapTap H5 包（根目录 `index.html`）
- `dist/publish.md` 标题、简介、话题、封面文案，复制就能发

## 内置模板

| 模板 | 触发词 | 玩法 |
|---|---|---|
| squishy | 捏、解压、捏捏 | 点击捏爆，计分连击 |
| slice | 切、水果、切水果 | 滑动切割，避开炸弹 |
| reaction | 反应、反应力、测试 | 等绿灯点击，测毫秒 |

## 快速开始

```bash
git clone https://github.com/Xcsx115/XDZ.git
cd XDZ
python3 forge.py "做个切水果游戏" --title "切爆它" --out dist
python3 -m http.server -d dist/web 8000
# 打开 http://localhost:8000
```

## 设计原则

- **零依赖**：只用 Python 标准库，生成的游戏是单文件 HTML
- **人工审核**：工具只生成和打包，不自动发布，不刷量
- **可扩展**：模板在 `templates/`，照着写一个 HTML 就能加新玩法

## 路线图

- [ ] AI 生成玩法参数（主题、配色、难度）
- [ ] 自动生成封面图
- [ ] 更多模板：刮刮乐、二选一、合成大西瓜
- [ ] 在线版生成器

## License

MIT
