@echo off
chcp 65001 >nul
D:
cd \parenting-ai-intern
git add docs/system_design.md docs/prompt_drafts.md docs/ui_wireframe.md
git commit -m "3/22 [补传] FC工具schema设计 + 双端Prompt草稿 + UI草图说明"
git push
echo 3/22 上传完成！
pause
