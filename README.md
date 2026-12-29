<!-- Chinese first, with the English guide below. -->
<p align="center">
  <img width="100%" src="assets/banner.svg" alt="把话说清楚 · Clear Talk ZH">
</p>

<p align="center">
  <strong>中文</strong>　·　<a href="#english">English</a>　 ·　 <a href="#安装">安装</a>　 ·　 <a href="#三种用法">用法</a>　 ·　 <a href="#上游与许可">来源</a>
</p>

<p align="center">
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-096959?style=flat-square"></a>
  <img alt="Codex skills" src="https://img.shields.io/badge/Codex-3_skills-173b40?style=flat-square">
  <img alt="Python 3.10 or newer" src="https://img.shields.io/badge/Python-3.10%2B-b64c2c?style=flat-square">
</p>

**Clear Talk ZH** 给 Codex 加上一套中文对话偏好。日常问答直说重点，遇到难题，把最容易跳过的那一步讲清楚。它把 [Talk Normal](https://github.com/hexiecs/talk-normal) 的直接表达与 [Humanizer-zh](https://github.com/op7418/Humanizer-zh) 对中文语感和事实的要求整合到一起。

## 同一个问题，两种说法

> 我刚删了缓存，怎么还会读到旧价格？

| 抽象的说法 | 换一种讲法 |
| --- | --- |
| 并发读写可能导致缓存失效后发生旧值回填。 | 可能有个请求刚查到旧价格，还没来得及写进缓存。你改了价格、删了缓存，它才把手里的旧价格写回去。 |

> 准确率从 82% 涨到 83%，能说新方法更好吗？

**可以说这次高了 1 个百分点。** 要看优势稳不稳定，还得在相同的数据划分和训练条件下多跑几次，看看每次相差多少。

这两段是说明写法的例子。实际回答会随模型、题目和项目指令变化。

## 安装

需要 Git、Python 3.10 或更新版本，以及已安装的 Codex。下载仓库后，安装器只用 Python 标准库，可以离线运行。

```sh
git clone https://github.com/Uderwood-TZ/clear-talk-zh.git
cd clear-talk-zh
python install.py --dry-run
python install.py
python install.py --check
```

Windows 可将 `python` 换成 `py -3`，macOS 或 Linux 可用 `python3`。安装后新开一个 Codex 会话即可。

<details>
<summary><strong>安装器会改哪些文件？如何撤回？</strong></summary>

- 默认使用 `CODEX_HOME`，未设置时使用 `~/.codex`。可给每条命令加 `--home 路径` 指定独立目录。
- 在 `AGENTS.md` 末尾写入一个带边界标记的融合规则区块。原有内容按字节保留。三个技能放在 `skills/` 下。
- 写入前备份已有全局指令并显示备份位置。已有同名技能、全局覆盖文件或手动改动的区块可能阻止安装，避免覆盖本地定制。
- 不写入 `config.toml`，不读取登录凭据，也不改动其他技能。

在同一版本的仓库目录中运行：

```sh
python install.py --uninstall
```

卸载会移除本项目的规则区块，把本项目未修改的技能移至备份目录，保留区块外后续添加的内容。若修改过本项目文件，先核对差异。更新版本前，请先用旧版卸载。

</details>

## 三种用法

| 想做什么 | 怎么用 |
| --- | --- |
| 平时聊天或讨论技术 | 直接提问。融合规则默认生效，也可点名 `$clear-talk-zh`。 |
| 试试更短的原版回答 | `$talk-normal 帮我解释这个报错。` |
| 润色一段已有中文 | `$humanizer-zh 按原意改写下面这段话，保留数字和限定条件。` |

默认只加载融合规则。两个上游技能留给显式调用，避免三套规则反复约束同一段话。需要展开证明时，融合版没有固定句数上限。学术写作与评审继续使用你已有的规范，安装器不会附带或替换学术写作技能。

> [!NOTE]
> 提示词会影响输出，也可能影响模型表现。安装器保留模型和推理档位设置，无法保证每一道题都得到相同的答案。重要结论仍需核验。

## 上游与许可

本项目采用 [MIT 许可证](LICENSE)。原始提示词和技能文件固定到以下版本，保留上游许可与署名。详见 [第三方声明](THIRD_PARTY_NOTICES.md)。

| 来源 | 使用方式 |
| --- | --- |
| [hexiecs/talk-normal · prompt.md](https://github.com/hexiecs/talk-normal/blob/d89cf329e775e640181427fae071652198264c7e/prompt.md) | 原文随附，另加 Codex 调用入口。融合版采用直接作答、减少复述等原则。 |
| [op7418/Humanizer-zh · SKILL.md](https://github.com/op7418/Humanizer-zh/blob/f4518a8eab97b8bfebc66a89d34320a89bef6930/SKILL.md) | 保留原文件。融合版采用保留信息、语气和证据强度等编辑原则。 |

本地校验可运行 `python -m unittest -v`。测试覆盖安装、重复执行、冲突保护、卸载和上游文件一致性。它们不评估模型能力。

---

## English

[Back to Chinese ↑](#同一个问题两种说法) · [Combined rules](skills/clear-talk-zh/SKILL.md) · [License](LICENSE)

**Clear Talk ZH** is a Chinese conversation style for Codex. It combines the directness of [Talk Normal](https://github.com/hexiecs/talk-normal) with [Humanizer-zh](https://github.com/op7418/Humanizer-zh)'s attention to meaning, tone and evidence. Ask a quick question and get to the point. Ask about a derivation and get the conditions that make the tricky step work.

### What it sounds like

> I just cleared the cache. How can the old price still show up?

| Abstract | Concrete |
| --- | --- |
| Concurrent access may cause stale values to repopulate the cache after invalidation. | A request may have read the old price just before you changed it. You cleared the cache, then that request wrote the old price back. |

> Accuracy went from 82% to 83%. Can we say the new method is better?

**It scored one percentage point higher on this run.** To see whether the gain holds up, repeat the comparison with matched data splits and training conditions. Look at how much the difference varies across runs.

These examples illustrate the intended style. The default rules respect the language you request.

### Install

You'll need Codex, Git and Python 3.10 or later. The installer uses only the Python standard library and runs offline after cloning.

```sh
git clone https://github.com/Uderwood-TZ/clear-talk-zh.git
cd clear-talk-zh
python install.py --dry-run
python install.py
python install.py --check
```

Use `py -3` on Windows or `python3` on macOS and Linux if needed. Start a new Codex session.

### Choose a style

| Task | Invocation |
| --- | --- |
| Everyday chat and technical explanations | Ask normally. The combined rules are global. You can also invoke `$clear-talk-zh`. |
| Shorter replies using the original Talk Normal prompt | `$talk-normal Explain this error.` |
| Edit an existing Chinese draft | `$humanizer-zh Polish this paragraph without changing the numbers or claims.` |

The two upstream styles are opt-in. The combined style sets no sentence limit on proofs. Your existing academic writing and review instructions take precedence. The installer leaves model and reasoning settings untouched. A prompt can still affect performance, so verify important conclusions.

### Files, removal and checks

The installer uses `CODEX_HOME` or `~/.codex`. Pass `--home PATH` consistently to use a separate directory. It backs up existing instructions, appends one marked block to `AGENTS.md` and adds three directories under `skills/`. It leaves credentials, `config.toml` and unrelated skills alone. It stops on conflicting files.

Run `python install.py --uninstall` from the same checkout before upgrading or to remove the integration. This moves unmodified bundled skills into a backup and removes the managed block, keeping later changes outside it. Check local edits before removing a customized installation.

Run `python -m unittest -v` to test installation, repeated runs, conflict handling, removal and upstream file integrity. These tests cover the installer, not model performance.

### Credits

Released under the [MIT License](LICENSE). The original Talk Normal prompt and Humanizer-zh skill are bundled at [pinned revisions](#上游与许可). See [third-party notices](THIRD_PARTY_NOTICES.md) for attribution and licenses.
