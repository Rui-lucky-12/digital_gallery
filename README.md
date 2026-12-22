# 数字创意主题展厅 · 使用说明

这是一个用 **Python + Streamlit** 开发的线上展厅。你不需要写很多代码，按下面的步骤操作就能在自己电脑上跑起来，再替换成自己的作品即可。

---

## 一、项目文件说明

```
digital_gallery/
├── app.py                  # 网页主程序（页面布局、筛选、详情、数据面板）
├── data.py                 # 展品数据（新增作品只改这个文件）
├── requirements.txt        # 需要安装的 Python 库清单
├── images/                 # 所有图片都放在这里（英文文件名）
│   ├── cover.png           # 封面图
│   ├── work1.png ~ work8.png  # 8 件展品的占位图
├── tools/
│   └── make_placeholders.py # 重新生成占位图的脚本（一般不用运行）
├── .streamlit/
│   └── config.toml         # 国风配色和页面主题
├── 网址/                   # 部署后把网址写在这里
├── 录屏/                   # 放演示录屏
└── 开发记录/               # 开发记录文档
```

> `likes.json` 是第一次点击“收藏”后自动生成的文件，用来保存收藏数量，不用手动创建。

---

## 二、第一步：安装 Python（已安装可跳过）

1. 打开 Python 官网 <https://www.python.org/downloads/>，下载 **Python 3.9 ~ 3.11**（任务书推荐版本）。
2. 安装时**一定要勾选最下面的 `Add Python to PATH`（把 Python 加入环境变量）**，再点 Install。
3. 安装完成后，按 `Win + R` 输入 `cmd` 打开命令行，输入：

   ```bash
   python --version
   ```

   能看到类似 `Python 3.11.x` 的版本号就成功了。

> 如果提示“不是内部或外部命令”，说明安装时没有勾选 PATH，重新安装并勾选即可。

---

## 三、第二步：用 VS Code 打开项目

1. 安装 VS Code：<https://code.visualstudio.com/>。
2. 打开 VS Code →「文件」→「打开文件夹」→ 选择解压后的 `digital_gallery` 文件夹。
3. 建议安装 Python 扩展（左侧扩展栏搜索 `Python`，安装微软官方扩展）。

---

## 四、第三步：安装依赖库

在 VS Code 里按 `` Ctrl + ` ``（反引号）打开终端，确认终端当前路径是 `digital_gallery` 文件夹，然后执行：

```bash
pip install -r requirements.txt
```

如果下载很慢，可以换成国内镜像：

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

安装完成后，可以用下面的命令检查是否成功：

```bash
streamlit --version
```

能显示版本号即安装成功。

> 可选：如果想使用独立虚拟环境，先执行 `python -m venv venv`，Windows 下运行 `venv\Scripts\activate`，Mac/Linux 下运行 `source venv/bin/activate`，再执行上面的 pip 安装。不使用虚拟环境也完全可以。

---

## 五、第四步：运行网页

在终端执行：

```bash
streamlit run app.py
```

运行后会自动打开浏览器；如果没有自动打开，手动在浏览器访问终端里显示的地址，一般是：

```
http://localhost:8501
```

停止服务：在终端按 `Ctrl + C`。

> 修改代码后，网页右上角会出现 `Rerun`（重新运行）按钮，点一下即可看到最新效果；如果没有反应，就按 `Ctrl + C` 停止后重新运行。

---

## 六、第五步：逐项验证功能

请按下面顺序操作并录屏（录屏要求见第八步）：

1. **封面与导言**：打开页面能看到封面图、标题和策展导言。
2. **类别筛选**：在左侧取消某几个类别，卡片墙数量会变化；点“全部”恢复。
3. **关键词搜索**：在搜索框输入“山水”“敦煌”“铜鱼”等词，只显示匹配的作品；清空后恢复全部。
4. **查看详情**：点任意卡片的“查看详情”，页面下方出现大图、创作工具、作者和创作说明；点“关闭详情”返回卡片墙。
5. **收藏**：点“收藏”，按钮变成“★ 已收藏”，收藏数加 1；刷新浏览器后收藏状态仍然保留。
6. **数据面板**：滚动到页面底部，能看到当前展品数、总数、类别数，以及柱状图和占比进度条；筛选后数字和图表会同步变化。

---

## 七、替换图片与新增展品

### 1. 替换图片

把你自己的作品图片放进 `images/` 文件夹，建议使用英文文件名，例如 `my_art_01.png`。

然后打开 `data.py`，把对应字典里的 `image` 改成新文件名（含扩展名，区分大小写）：

```python
"image": "my_art_01.png",
```

> 不要使用中文文件名，也不要写成 `My_Art_01.PNG` 却实际是 `.png`，否则图片可能不显示。

### 2. 新增一件展品

在 `data.py` 的 `EXHIBITS` 列表末尾，复制一段字典并修改内容：

```python
{
    "id": 9,
    "name": "作品名称",
    "category": "数字插画",
    "tool": "使用的工具",
    "author": "作者",
    "image": "my_art_01.png",
    "description": "这里写创作说明。",
},
```

保存后刷新网页，卡片墙会自动多出一张卡片，不需要修改 `app.py`。

注意：`category` 的文字必须和 `CATEGORIES` 里的完全一致（包括空格），否则筛选时会出现“选了类别却看不到作品”的情况。

---

## 八、录制演示视频

用录屏软件（如 Windows 的 `Win + G`、Mac 的 `Cmd + Shift + 5`，或剪映）录制 **1~2 分钟**，完整演示：

- 封面与导言；
- 类别多选筛选并恢复；
- 关键词搜索；
- 查看大图与创作说明、关闭返回；
- 收藏及刷新保持；
- 数据面板的数字、柱状图和占比条。

视频文件放到 `录屏/` 文件夹，建议命名为 `demo.mp4`。

---

## 九、部署成可访问网址（加分项）

本地的 `localhost:8501` 只能在你自己电脑打开。要让老师和同学通过网址访问，推荐使用 Streamlit Community Cloud（免费）：

1. 把整个 `digital_gallery` 文件夹上传到 GitHub（仓库名建议用英文，如 `digital-gallery`）。
2. 打开 <https://streamlit.io/cloud>，用 GitHub 账号登录。
3. 点击 `New app`，选择你的仓库、主文件 `app.py`，部署。
4. 部署成功后会得到一个 `https://xxx.streamlit.app` 网址，复制到 `网址/网址说明.txt`。

> 部署时确保 `requirements.txt`、`data.py`、`images/` 都已上传，并且 `likes.json` 这类运行时文件不需要上传。

如果只需要在同一局域网用手机访问：运行时加上参数：

```bash
streamlit run app.py --server.address 0.0.0.0
```

然后在手机浏览器输入电脑的局域网 IP（如 `http://192.168.1.5:8501`），手机和电脑需连同一个 Wi-Fi。

---

## 十、常见问题

| 问题 | 解决方法 |
| --- | --- |
| `ModuleNotFoundError: No module named 'streamlit'` | 重新执行 `pip install -r requirements.txt` |
| 图片不显示 | 检查文件名大小写、扩展名、是否放在 `images/` 目录、是否使用中文路径 |
| 筛选后数量不对 | 检查 `data.py` 中类别名是否与 `CATEGORIES` 完全一致 |
| 改了代码没反应 | 点网页右上角 `Rerun`，或在终端 `Ctrl+C` 后重新运行 |
| 中文显示成方块 | 确认文件保存为 UTF-8；可在 `.streamlit/config.toml` 中更换字体 |
| 换电脑跑不起来 | 拷贝整个文件夹（含 `images/`、`requirements.txt`），重新安装依赖 |
| 端口被占用 | 运行 `streamlit run app.py --server.port 8502` 换一个端口 |
| 图表报 `pyarrow requires NumPy 2.0` | 执行 `pip install -U numpy pyarrow`，再重新运行 |
| 控制台出现 `use_container_width` 黄色警告 | 只是版本提示，不影响功能，可直接忽略 |

---

## 十一、提交打包

确认以下内容齐全后，把整个 `digital_gallery` 文件夹压缩成 zip：

1. **网址**：`网址/` 中填写可访问链接；
2. **录屏**：`录屏/` 中放入演示视频；
3. **开发记录**：`开发记录/` 中填写完成的开发记录；
4. 源码、图片、`requirements.txt` 一并保留，方便老师复现。
