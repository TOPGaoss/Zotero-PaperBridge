# Zotero PaperBridge

一款中英全文对照，并带有原文排版的AI翻译插件，在 Windows 版 Zotero 10 的文献列表中，右键选择「用论文翻译器 V2.0 打开」，默认浏览器会载入选中的 PDF。翻译由用户手动发起。

## 安装

1. 安装 Windows 版 Python 3.10 或更高版本。将本项目解压到固定目录。
2. 将自己已有的 DocTranslate AI 文件 pdf_ai_v2.0.html 放在 openpdf.py 旁，或保留在用户桌面的「论文翻译器」文件夹。仅有插件无法完成翻译。
3. 在项目目录运行 python build.py。脚本只依赖 Python 标准库。
4. 在 Zotero 的「工具 → 插件」中点击齿轮，选择 Install Plugin From File，打开 PaperBridge-local.xpi。
5. 右键单篇文献或已下载的 PDF 附件。多附件时建议直接右键目标 PDF。
6. 效果如下
<img width="1920" height="911" alt="image" src="https://github.com/user-attachments/assets/9647a9e5-a119-46a6-a25a-15f18ad1c444" />



## 本地数据与限制

生成的 XPI 含本机 Python 和脚本路径，请勿发布。移动目录或更换 Python 后需要重新构建并安装。插件不自动更新。

桥接脚本仅监听 127.0.0.1 的随机端口，通过随机路径返回一次页面，随后退出。刷新旧页面无法重新载入，请从 Zotero 再次打开。随机端口也可能导致浏览器无法复用翻译器设置。

PDF 在内存中编码，较大文件可能消耗较多内存。翻译页面使用外部脚本和在线翻译服务，页面脚本可访问 PDF 内容。请仅使用可信的翻译器和适合在线处理的资料。
