PRX Quantum 投稿材料 — 2026-10-13

PROJECT_ROOT = memory-magic-exchange-law
SUBMISSION_ROOT = submission/PRX_Quantum_2026-10-13
以下路径均相对于 SUBMISSION_ROOT，搬到另一台电脑后仍可使用。

主要联系作者：Xiu-Hao Deng，dengxiuhao@iqasz.cn
ORCID：0000-0003-0105-9074
类型：Research Article；首次期刊投稿。
作者顺序：Jinze Yang, Haotong Luan, Yangyang Li, Xiu-Hao Deng。

upload/main.pdf               主稿，含图、附录和完整 bibliography
upload/supplement.pdf         独立 Supplemental Material
upload/cover_letter.pdf       一页投稿信，由 Astra 起草
submission_forms/             可直接复制的英文系统字段
source/                       对应 TeX、图及源文件 ZIP
ONLINE_SUBMISSION_GUIDE.txt    系统字段与文件对应表
AUTHOR_ACTIONS.txt            尚需作者补充或确认的信息
internal/                     修改依据和编辑笔记
audit/                        来源、校验结果和文件哈希

投稿副本补齐了 5 篇只在补充材料中出现的文献，并保守校正摘要和模型讨论中与正文定理不一致的简写；数学定义、定理和证明未改。差异见 internal/manuscript_submission_changes.diff 和 internal/CHANGES.txt。项目根目录 main.tex 为整理前版本；本目录 PDF 对应的 TeX 是 source/manuscript/main.tex。

Cover letter、popular summary、journal fit、novelty、optional press summary 和 related-work statement 由 gpt-6-astra 起草，随后核对了假设、数值和主张边界。作者信息、基金和声明来自当前 TeX 或作者答复。提交前核对 AUTHOR_ACTIONS.txt。

使用顺序
1. 阅读 AUTHOR_ACTIONS.txt，核对投稿 TeX 的差异记录。
2. 在 APS 选择 PRX Quantum / Research Article，上传本地 PDF。当前 arXiv v2 的作者名单较旧。
3. 按 ONLINE_SUBMISSION_GUIDE.txt 粘贴字段并核对系统预览。
4. 更新稿件后运行 source/build.ps1，并更新摘要字段、校验结果和 ZIP。Windows 若以默认执行策略限制 .ps1，可按 source/manuscript/README_BUILD.txt 逐条编译；本次 PDF 按同一顺序编译通过，build.ps1 已作语法检查。

完整打包文件：PRX_Quantum_submission_2026-10-13.zip；其中 source/manuscript_source.zip 是只含 TeX、图和交叉引用启动文件的源文件包。MANIFEST_SHA256.txt 使用相对路径记录逐文件哈希。audit/validate_and_package.py 可在带 pypdf 的 Python 环境重建校验记录和 ZIP；其固定版本检查针对本次快照，修改稿件后需相应更新。

本次完成文件准备与本地验证；实际投稿由联系作者在 APS 最终审核后提交。

投稿信已于 2026-10-13 按编辑初筛视角修订为 355 词、11 pt、一页；见 internal/cover_letter_editorial_review.txt。完整 ZIP 已同步修订稿。

官方要求核对日期：2026-10-13
https://journals.aps.org/prxquantum/authors
https://journals.aps.org/authors/web-submission-guidelines-physical-review
https://journals.aps.org/authors/physh

