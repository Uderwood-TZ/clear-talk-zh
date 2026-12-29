<!-- Chinese first, with the English guide below. -->
<p align="center">
  <img width="100%" src="assets/banner.svg" alt="把话说清楚 · Clear Talk ZH">
</p>

<p align="center">
  <strong>中文</strong>　·　<a href="#english">English</a>　 ·　 <a href="#五题实测">五题实测</a>　 ·　 <a href="#安装">安装</a>　 ·　 <a href="#三种用法">用法</a>　 ·　 <a href="#上游与许可">来源</a>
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

## 五题实测

**五题都变短了，字符总数减少 14.8%，核对的关键结论和推导步骤都保留了。** 最明显的变化是有些地方更快说到了读者卡住的那一步。前三题仍有多余的开场白。

| 回答总长度 | Markdown 标题数 | 通过下表核对的题数 |
| :---: | :---: | :---: |
| 19,303 → **16,448** 字符 | 32 → **27** | 5/5 → **5/5** |

<img width="100%" src="assets/five-problems.svg" alt="五题融合前后字符数，XXZ 2877 到 2163，动量 3913 到 3326，磁通 4138 到 3716，SSH 6094 到 5482，Berry 2281 到 1761">

### 哪些话读起来更自然

下面摘录两版回答中解释同一步的原句，省去加粗标记，公式改用行内排版。

| 题目 | 融合前 | 融合后 |
| --- | --- | --- |
| 磁通环 | 有磁通时，任意弱的吸引都能产生负能态，这句话一般不再成立。只有 $\theta=0$ 时才成立。 | 只有当磁通对应的相位 $\theta=0$ 时，任意弱的吸引都能产生负能态。 |
| SSH 链 | 有限 $N$ 时，$v<w$ 并不足以保证存在一对严格落在体能隙内的能级。 | 有限 $N$ 时，$v<w$ 还不够。 |
| Berry 相位 | 关键在于，哈密顿量走了一圈回到原点，你选的基态波函数却没有回到原点。 | 哈密顿量回到了原点，波函数却变了个负号。 |

**Berry 相位这句最有说服力。** “没回到原点”还得让读者自己想差在哪儿。“变了个负号”直接点出了漏掉的相位。SSH 那句单独看反而少了信息，紧跟着的公式才补齐了判据。前三题的融合版还先报了一遍准备怎么做，读起来仍有点像工作汇报。

### 推导有没有缩水

| 题目 | 两版都通过的核对点 |
| --- | --- |
| **01** · 八格点 XXZ 链 | 两种配对各有 $4!$ 种次序，区分能量分母后得到劈裂首项 $5J\lambda^4$，$k=0$ 态更低。 |
| **02** · 九格点自旋链 | $k=0$ 和 $2\pi/3$ 子空间维数分别为 60 和 58。块内最低二重，全空间分别最低二重和四重，两版都说明了下界可达。 |
| **03** · 磁通环与吸引点势 | $g_c=2(1-\cos\theta)/L$。仅当 $g>g_c$ 时有且只有一个负能态，临界零能态单重。两版也给出了临界斜率。 |
| **04** · 有限长 SSH 链 | 严格隙内条件为 $r=v/w<N/(N+1)$。两版都推导了固定 $0<r<1$ 时的指数首项，并单独处理了 $r=1-c/N$ 的三种情形。 |
| **05** · Berry 相位 | 实规范下局部联络为零，首尾相差负号，几何相位为 $\pi$。两版都区分了整体相位和干涉可见的相对相位。 |

<details>
<summary><strong>展开看最容易省掉的证明步骤，以及这次测试的局限</strong></summary>

SSH 题少了 612 个字符。设衰减因子为 $t$，仅凭 $t\to r$ 无法推出 $t^N/r^N\to1$，因为指数也在增长。把两版符号统一后，关键估计都在。

$$
r<t\le r(1+1/N),\qquad t-r=(1-rt)t^{2N+1}=O_r(r^{2N+1}).
$$

因此 $t^N/r^N=1+O_r(Nr^{2N})$，这才得到 $E_{\min}\sim w(1-r^2)r^N$。这个估计只用于固定的 $0<r<1$。

对照取自原配置保存的回答，复测使用本仓库的融合规则。每题每种配置各一次，题面和原有学术指令相同，均请求 `gpt-6.3-astra` 和 `xhigh`。逐题核对推导，部分结果另做了数值检验。标题按行首 Markdown 标题标记计数。

总长度按原始 Markdown 字符统计，包含公式、标记和可见进度消息，合计少 **14.8%**。仅统计汉字（U+4E00–U+9FFF）为 4,383 → 3,826，少 **12.7%**。没有自然度盲评，也没有 Claude 对照。样本只能说明这五次复测没有发现上述数学内容退步，无法据此给自然度打分或推断整体推理能力不变。

</details>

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

[Back to Chinese ↑](#同一个问题两种说法) · [Five problems](#five-problem-check) · [Combined rules](skills/clear-talk-zh/SKILL.md) · [License](LICENSE)

**Clear Talk ZH** is a Chinese conversation style for Codex. It combines the directness of [Talk Normal](https://github.com/hexiecs/talk-normal) with [Humanizer-zh](https://github.com/op7418/Humanizer-zh)'s attention to meaning, tone and evidence. Ask a quick question and get to the point. Ask about a derivation and get the conditions that make the tricky step work.

### What it sounds like

> I just cleared the cache. How can the old price still show up?

| Abstract | Concrete |
| --- | --- |
| Concurrent access may cause stale values to repopulate the cache after invalidation. | A request may have read the old price just before you changed it. You cleared the cache, then that request wrote the old price back. |

> Accuracy went from 82% to 83%. Can we say the new method is better?

**It scored one percentage point higher on this run.** To see whether the gain holds up, repeat the comparison with matched data splits and training conditions. Look at how much the difference varies across runs.

These examples illustrate the intended style. The default rules respect the language you request.

### Five-problem check

**All five answers got shorter, with 14.8% fewer characters overall. Both versions passed the same mathematical checks.** Some explanations got to the sticking point faster. Three of the new replies still opened with a progress update.

| Total length | Markdown headings | Problems passing the checks below |
| :---: | :---: | :---: |
| 19,303 → **16,448** characters | 32 → **27** | 5/5 → **5/5** |

<img width="100%" src="assets/five-problems.svg" alt="Before and after character counts. XXZ 2877 to 2163, momentum 3913 to 3326, flux 4138 to 3716, SSH 6094 to 5482, Berry 2281 to 1761.">

#### How the wording changed

These are translations of excerpts from the Chinese runs. The chart measures the original Chinese answers.

| Problem | Before | After |
| --- | --- | --- |
| Ring with flux | With flux, the claim that any attraction, however weak, produces a negative-energy state generally fails. It holds only at $\theta=0$. | An arbitrarily weak attraction produces a negative-energy state only when the flux phase is $\theta=0$. |
| SSH chain | At finite $N$, $v<w$ does not guarantee a pair of levels strictly inside the bulk gap. | For finite $N$, $v<w$ alone isn’t enough. |
| Berry phase | The key point is that the Hamiltonian returns to its starting point after one loop, but your choice of ground-state wavefunction does not. | The Hamiltonian came back to where it started. The wavefunction picked up a minus sign. |

The **minus sign** is the clearest improvement. It tells the reader exactly what changed. The shorter SSH sentence depends on the formula that follows it. In the first three replies the model still announced its approach before answering, which made them sound more formal than necessary.

#### Checking the derivations

| Problem | Checks passed by both versions |
| --- | --- |
| **01** · Eight-site XXZ chain | Each pairing has $4!$ orderings. Accounting for different denominators gives a leading splitting of $5J\lambda^4$, with $k=0$ lower. |
| **02** · Nine-site spin chain | The $k=0$ and $2\pi/3$ sectors have dimensions 60 and 58. The minimum multiplicity is two within each block and two and four respectively in the full space. Both answers establish attainability. |
| **03** · Ring with flux and an attractive point potential | Exactly one negative-energy state exists for $g>g_c=2(1-\cos\theta)/L$ and none below or at threshold. Both answers recover a simple zero mode at threshold and the slope there. |
| **04** · Finite SSH chain | The strict in-gap condition is $r=v/w<N/(N+1)$. Both answers derive the leading exponential for fixed $0<r<1$ and treat all three regimes of $r=1-c/N$. |
| **05** · Berry phase | In a real gauge the connection vanishes locally. The endpoint sign gives a phase of $\pi$. Both answers distinguish a global phase from a relative phase visible in interference. |

<details>
<summary><strong>A proof step worth keeping, and what this test can tell us</strong></summary>

The SSH reply lost 612 characters. Knowing that a decay factor $t$ tends to $r$ does not by itself give $t^N/r^N\to1$ because the exponent grows too. Both derivations include the following estimates, written here in common notation.

$$
r<t\le r(1+1/N),\qquad t-r=(1-rt)t^{2N+1}=O_r(r^{2N+1}).
$$

For fixed $0<r<1$, these give $t^N/r^N=1+O_r(Nr^{2N})$ and justify $E_{\min}\sim w(1-r^2)r^N$.

We compared saved baseline answers with one fresh run per problem under the combined rules. Both sets used identical questions and the same existing academic instructions, with `gpt-6.3-astra` and `xhigh` requested throughout. We checked the derivations against the points above and spot-checked selected results numerically. Heading counts use line-leading Markdown heading markers.

Raw Markdown length fell **14.8%**, including formulas, markup and visible progress messages. Counting only Han characters in U+4E00–U+9FFF gave 4,383 → 3,826, down **12.7%**. There was no blind reader study or Claude comparison. These five pairs show no loss on the checks above. They cannot quantify naturalness or establish unchanged reasoning ability in general.

</details>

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
