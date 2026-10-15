PRX Quantum 投稿材料 — 2026-10-14，叙述修订与 Astra max 审核定稿

PROJECT_ROOT = memory-magic-exchange-law
SUBMISSION_ROOT = submission/PRX_Quantum_2026-10-14
以下路径相对于 SUBMISSION_ROOT。

本目录的主稿及补充材料与项目根目录 main.tex / supplement.tex 完全同步。
本轮修改摘要、模型说明、结果导航、计数机制、数值叙述、图注及猜想证据范围；
修正期望符号及端点附近的渐近余项表述。GPT-6-astra（max）已完成两轮全文审核
和一轮合成精度换算专项复核，最终结论为没有剩余的叙述或语义交付阻碍。
历史实测成本保留，明确标注名义精度、严格精度换算及 200/20,000 的验证范围。
完整证明未在本轮重新独立认证。

upload/main.pdf               主稿，31 页，含图、附录及 57 条参考文献
upload/supplement.pdf         Supplemental Material，15 页
upload/cover_letter.pdf       当前投稿信，1 页，405 词，指定信头
submission_forms/             可复制的系统文字；摘要已与主稿同步
submission_forms/abstract_plain.txt  摘要纯文本版
submission_forms/physh.txt     PhySH 推荐与填写说明
source/manuscript_source.zip  两份 TeX、图及交叉引用引导文件
source/cover_letter_source.zip  投稿信独立源文件包
PRX_Quantum_submission_2026-10-14.zip  完整本地投稿准备包
MANIFEST_SHA256.txt            包内文件校验值
ONLINE_SUBMISSION_GUIDE.txt    在线字段对应表
AUTHOR_ACTIONS.txt            作者仍需补充的信息

审核记录分别为 internal/gpt6_astra_max_narrative_round1.txt 和
internal/gpt6_astra_max_narrative_round2.txt；专项复核见
internal/gpt6_astra_max_precision_check.txt。
源文件差异见 internal/manuscript_submission_changes.diff 及
internal/supplement_submission_changes.diff；构建、数值与一致性记录见 audit/validation.json。
项目内备份与迭代证据见 ../../reviews/2026-10-14/narrative-revision-astra/。

重编译：运行 source/build.ps1；之后用安装了 pypdf 的 Python 运行
audit/validate_and_package.py，刷新记录和 ZIP。主稿/补充材料使用 pdfLaTeX，
投稿信使用 XeLaTeX。source/manuscript/README_BUILD.txt 给出依赖与编译顺序。
补充材料有既存的 REVTeX 浮动体放置警告；对应表格已完整渲染并核对。

联系人：Xiu-Hao Deng，dengxiuhao@iqasz.cn，ORCID 0000-0003-0105-9074。
PhySH：Quantum circuits（Primary）；Quantum gates；Quantum information theory；
Quantum software；Computational complexity。Information theory 可选。
投稿信、PhySH 选择和作者信息沿用此前已确认的内容。本目录仅准备本地文件。
