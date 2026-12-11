# Claude Ads CN

Claude Ads CN 是基于
[`AgriciDaniel/claude-ads`](https://github.com/AgriciDaniel/claude-ads)
的中文本地化、Codex/Claude Code 多 Agent 技能适配和维护分发仓库。

本仓库的目标不是重新包装上游作者的成果，而是把 Claude Ads 的广告审计、
投放规划、素材生成、监控、实验和报告工作流，整理成更适合中文维护者、
中国出海团队和 Codex/Agent Skills 使用场景的公开版本。

## 本仓库维护范围

- 中文 README、使用说明、申请说明和运行边界说明。
- 面向 Codex、Claude Code、Gemini、Cursor 等 Agent Skills 主机的安装和使用提示。
- 对安装脚本、依赖锁、测试、报告输出和安全边界做公开可复核的维护。
- 保留上游 MIT License、版权声明、第三方声明和来源记录。
- 不声称本仓库拥有上游 GitHub stars、forks 或全部贡献历史。

## 与上游的关系

上游项目：[`AgriciDaniel/claude-ads`](https://github.com/AgriciDaniel/claude-ads)

本仓库来自公开 MIT 许可代码，保留原始版权声明。后续中文本地化、文档、
Codex 适配和维护记录会在本仓库公开提交。详见
[FORK_NOTICE.md](FORK_NOTICE.md)。

## 快速开始

```bash
git clone https://github.com/Chance-Linx/claude-ads-cn.git
cd claude-ads-cn
python3.12 -m venv .venv
.venv/bin/python -m pip install --no-deps -e .
.venv/bin/python -m pip install --require-hashes --only-binary=:all: -r requirements.lock
.venv/bin/python -m pytest -q
```

基础命令：

```bash
python -m claude_ads_core --version
python -m claude_ads_core --help
python -m claude_ads_core validate finding path/to/finding.json
```

## 开源许可

本仓库继续采用 MIT License。第三方广告平台、API、商标、文档和引用材料
分别受其自身条款约束。不要把客户账号导出、凭证、Prompt 记录、原始调研
或私有投放数据提交到 Git 历史。

---



<p align="center">
  <img src="assets/banner.svg" alt="Claude Ads, Claude-first paid-media operations across twelve advertising platforms" width="100%">
</p>

# Claude Ads

Claude-first, portable paid-media operations for agencies, consultants, and
in-house performance teams.

Claude Ads turns authorized exports or account reads into source-grounded
audits, plans, creative workflows, experiments, monitoring, and reports. It is
read-only by default. Live changes stay disabled until the exact platform and
operation pass approval, idempotency, verification, audit, and rollback gates.

> [!NOTE]
> The original Claude Ads project ships from two homes: the **public release** at
> [`AgriciDaniel/claude-ads`](https://github.com/AgriciDaniel/claude-ads)
> (MIT, no membership required) and the **community mirror** at
> `AI-Marketing-Hub/claude-ads`, where
> [AI Marketing Hub Pro](https://www.skool.com/ai-marketing-hub-pro) members
> get early access and direct collaboration. This `claude-ads-cn` repository is
> an independent Chinese localization and maintenance fork.

<p align="center">
  <img src="assets/diagrams/how-it-works.svg" alt="Validated inputs flow through bounded workers into schema-valid findings and deterministic reports" width="100%">
</p>

## What it does

- Audits paid-media accounts with dated evidence and explicit confidence.
- Plans campaigns, channels, budgets, measurement, and experiments.
- Creates copy, image, video, and product-photo briefs and assets.
- Monitors pacing, delivery, tracking, fatigue, policy, and performance.
- Produces versioned JSON, then renders Markdown, HTML, and optional PDF.
- Drafts safe account changes without applying them by default.
- Reports missing data, stale sources, contradictions, and partial failures.

## Platforms

<p align="center">
  <img src="assets/diagrams/platform-coverage.svg" alt="Twelve first-class paid-advertising platform surfaces" width="100%">
</p>

| Segment | Platforms |
| --- | --- |
| Search, video, and social | Google Ads, Meta Ads, YouTube Ads, LinkedIn Ads, TikTok Ads, Microsoft Advertising, Reddit Ads, Snapchat Ads, X Ads |
| Commerce and retail media | Apple Ads, Amazon Ads, Pinterest Ads |

Each platform has a focused skill, audit worker, control reference, capability
declaration, and testable routing surface. The
[capability manifest](control-plane/manifests/capability-manifest.json) is the
authoritative record for live reads and writes.

## Commands

Standalone installs use `/ads`. Claude Code plugins are namespaced and use
`/claude-ads:ads`. Both load the same `ads/SKILL.md` contract.

| Command | Outcome |
| --- | --- |
| `/ads setup` | Create the client, account, KPI, privacy, and guardrail profile |
| `/ads audit [all\|platform\|scope]` | Run a complete or scoped evidence-backed audit |
| `/ads plan` | Build channel, campaign, budget, competitor, and measurement plans |
| `/ads create` | Produce copy, image, video, or product-photo assets |
| `/ads launch --draft` | Draft a campaign mutation plan without changing the account |
| `/ads monitor` | Review pacing, delivery, tracking, fatigue, policy, and performance |
| `/ads optimize --draft` | Draft evidence-backed optimization changes |
| `/ads experiment` | Design or read out a controlled test |
| `/ads report` | Render a validated JSON run bundle |
| `/ads research refresh` | Refresh platform, policy, API, benchmark, and ecosystem evidence |
| `/ads validate` | Validate contracts, runs, capabilities, maturity, or release readiness |
| `/ads status`, `/ads next` | Show current status and the highest-priority blocker |

Platform shortcuts such as `/ads google`, `/ads meta`, `/ads amazon`, and
`/ads reddit` route to the matching platform audit.

## Demo

<p align="center">
  <img src="assets/demo.gif" alt="Claude Ads command discovery inside Claude Code" width="800">
</p>

The GIF shows the original command-discovery experience. The v2 command table
above and the platform table are current and authoritative.

## Installation

Claude Code is the canonical runtime. Codex, Gemini, Cursor, Windsurf, Goose,
and compatible Agent Skills hosts can consume the same skill files where their
runtime supports them.

Prefer the host's native plugin flow or a tagged release archive with a verified
SHA-256 checksum. Never pipe a remote installer directly to a shell.

For the original Claude Code plugin, the native plugin flow is:

```text
/plugin marketplace add AgriciDaniel/claude-ads
/plugin install claude-ads@ai-marketing-hub-claude-ads
```

Or install from this Chinese maintenance fork:

```bash
git clone https://github.com/Chance-Linx/claude-ads-cn.git
cd claude-ads-cn
bash install.sh --source=local
```

Select another standalone host explicitly:

```bash
bash install.sh --target=codex --source=local
bash install.sh --target=gemini --source=local --no-deps
```

PowerShell uses the same managed ownership model:

```powershell
git clone https://github.com/Chance-Linx/claude-ads-cn.git
Set-Location claude-ads-cn
.\install.ps1 -Source local
```

托管 Python 依赖支持 CPython 3.11 和 3.12，适用于 glibc 2.27 及以上的
Linux x86-64、macOS 11 及以上（Intel 和 Apple Silicon）以及 Windows x86-64。
Linux 的 glibc 低于 2.27 时，安装器会在修改目标目录前停止并显示检测到的版本。
可升级 Linux 环境，或使用 `--no-deps`（PowerShell 使用 `-NoDeps`）跳过 Python
依赖安装。已有的托管环境会保留原锁和回执，仍可用标准卸载命令移除。

glibc 2.27 是 Linux 托管 Python wheel 安装的下限。运行 Playwright 桌面浏览器
截图时，还需满足其系统要求并单独安装浏览器。锁定版本的 Linux 浏览器运行要求为
Debian 12/13 或 Ubuntu 22.04/24.04/26.04。安装 Playwright Python 包成功
不代表该机器能启动浏览器。PDF 渲染还需要兼容的 WeasyPrint 系统库（包括
Pango），详见项目的[外部运行时依赖清单](control-plane/manifests/external-runtime-dependencies.json)
和 [Playwright 1.61 系统要求](https://github.com/microsoft/playwright/blob/v1.61.0/docs/src/intro-python.md#system-requirements)。

升级或回退托管依赖时，安装器会在原路径创建干净环境。安装失败会还原上一次
安装。若进程被强制结束，保留技能根目录中的 `.claude-ads-install-transaction`
以供恢复，待安装进程退出后按[恢复说明](control-plane/INSTALL_RECOVERY.md)处理。

严格 Python 依赖审计和 Pillow wheel 内嵌的 Brotli 风险分别记录在
[依赖安全记录](SECURITY_AUDIT_EXCEPTIONS.md)。

Uninstall only manifest-owned files:

```bash
bash uninstall.sh --target=claude
```

The PowerShell equivalent is `uninstall.ps1`.

## Architecture

<p align="center">
  <img src="assets/diagrams/architecture.svg" alt="One conductor dispatches platform and cross-platform workers, then validates and renders a canonical JSON bundle" width="100%">
</p>

One conductor owns scope, policy, aggregation, and final artifacts. Workers
analyze bounded slices and return schema-valid findings. Required-worker failure
makes the run partial. It is never silently presented as a complete audit.

The canonical result is versioned JSON. Markdown, HTML, and PDF are renderings
of the same validated run bundle.

## Scoring and evidence

<p align="center">
  <img src="assets/diagrams/ads-health-score.svg" alt="Health and evidence coverage remain separate; scoring requires an approved platform profile" width="100%">
</p>

Controls use `pass`, `fail`, `unknown`, or `not_applicable`.

- Health, evidence coverage, regulatory exposure, and opportunities stay separate.
- Unknown controls reduce evidence coverage without changing known health.
- Coverage of 80% or more is graded, 60 to 79% is provisional, and below 60%
  is insufficient evidence.
- Optional, beta, premium, unavailable, and ineligible features stay unscored.
- A disabled or unapproved platform profile produces no health score.
- A failed platform is excluded from portfolio scoring and makes the run partial.

See the [scoring reference](ads/references/scoring-system.md) and production
implementation in `claude_ads_core/scoring.py`.

## Account safety

All adapters are read-only by default. Applying a change requires:

1. A tested and enabled capability for the exact operation.
2. Explicit account and object IDs.
3. A human-readable before and after diff with blast radius.
4. Owner approval within account-defined ceilings.
5. An idempotency key, audit destination, rollback, and verification window.
6. Verification that remote state still matches the mutation precondition.

Missing ceilings mean no write. Permanent deletion is not supported in v2.
Credentials belong in environment variables, an OS keychain, or an approved
secret manager. They never belong in the repository, profiles, reports, or logs.

## Evidence and release controls

The public-safe `control-plane/` records product boundaries, dated sources,
claims, capabilities, safety rules, privacy rules, ecosystem decisions, and
release requirements.

- No source means no current platform claim.
- No implementation, fixture, and test means no capability claim.
- No approval and rollback means no account mutation.
- No independent verification means no release.

See the [release requirements](control-plane/RELEASE_REQUIREMENTS.md) and
[publishing policy](control-plane/PUBLISHING_POLICY.md).

## Development

Create a virtual environment and run the complete suite:

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install --no-deps -e .
.venv/bin/python -m pip install --require-hashes --only-binary=:all: -r requirements.lock
.venv/bin/python -m pip install --require-hashes --only-binary=:all: -r requirements-dev.lock
.venv/bin/python -m pip check
.venv/bin/python -m pytest -q
```

Useful focused checks:

```bash
python -m claude_ads_core --version
python -m claude_ads_core validate finding path/to/finding.json
bash -n install.sh uninstall.sh
```

## Repository map

```text
ads/                  main skill, interface metadata, and shared references
skills/               platform and lifecycle skills
agents/               platform, cross-platform, research, and verifier workers
claude_ads_core/      typed contracts, adapters, validation, and scoring
control-plane/        evidence, capability, safety, maturity, and release state
scripts/              browser, creative, reporting, and release helpers
evals/                routing and behavioral evaluation cases
tests/                deterministic, security, installer, and adapter tests
```

## Privacy

Client data, raw private research, captured prompts, credentials, account
exports, and agent transcripts must never enter Git history, reports, or release
archives. Keep credentials in environment variables, an OS keychain, or an
approved secret manager.

## License

Original Claude Ads code and documentation are available under the MIT License.
Third-party APIs, trademarks, documentation, and cited artifacts remain subject
to their own terms. Review the [source ledger](control-plane/manifests/source-ledger.json)
and [third-party notices](THIRD_PARTY_NOTICES.md) before importing external work.
