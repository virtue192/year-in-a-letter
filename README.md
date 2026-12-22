# 见字如年 · Year in a Letter

一枚写年终信的 Agent Skill。把年初的一句话，寄到年末再读一遍。

> 我有点想知道，那只碗后来还漏不漏水。
>
> 三月你第一次去学做陶。下课前，老师让大家给自己的作品取个名字，你想了半天，在纸条上写了个「碗」。你说先别叫它别的，等烧出来，看看能不能盛汤。
>
> 后来它漏水。你给我讲到这里，还特意补了一句，盛干的倒是可以。

[读完这封虚构的信](examples/letter.txt)　·　[看它怎样取材](skills/year-in-a-letter/SKILL.md)

## 写给谁

**给自己留一封。** 和能读取对话历史的助手说：

> 请翻翻今年我们聊过的事，给我写一封信。挑一件你觉得我自己可能已经忘了的事。如果你不同意我当时的看法，我也想听。

**写给过去的自己。** 给助手几页日记，试试换一个时间落笔：

> 只读我附上的笔记。请用十二月的我的口吻，给三月份的我回一封信。留一个惊喜，别把所有结果都告诉我。

**准备公开。** 另写一版，保护故事里的人：

> 请把这封信改成一篇可以公开的年末随笔。隐去能拼出身份的细节，舍得删掉那些只有熟人才懂的段落。

## 安装

在支持 Agent Skills 的助手中，安装 [`skills/year-in-a-letter`](skills/year-in-a-letter) 整个目录。使用 Cindy 时，可在 macOS 或 Linux 终端运行：

```sh
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/virtue192/year-in-a-letter.git
cp -R year-in-a-letter/skills/year-in-a-letter "$HOME/.agents/skills/"
```

新开一个会话，输入 `/year-in-a-letter`，再说你想读一封怎样的信。也可以直接把 [写作说明](skills/year-in-a-letter/SKILL.md) 和你愿意分享的几段材料交给助手。

Skill 本身不连接任何账号，也不会解锁聊天历史。能回看多远，取决于助手已有的权限与用户提供的材料。只有几页笔记，就从那几页写起。

## 把信留在纸上

写信不需要 Python。如果想打印，在仓库根目录用 Python 3.9 或更高版本试排样信：

```sh
python3 skills/year-in-a-letter/scripts/letter.py examples/letter.txt "$HOME/letter-preview.html"
```

用浏览器打开生成的文件，选择打印或另存为 PDF。排版脚本只用标准库，保留段落和换行，页面不加载网络资源，也不会覆盖已有文件。

私人原稿和成品请放在仓库外。排版不会自动脱敏。打算分享时，再读一遍，想想熟人能不能把几处线索拼在一起认出谁。

---

[排版脚本](skills/year-in-a-letter/scripts/letter.py) · [测试](tests/test_letter.py) · `python3 -m unittest discover -s tests`
