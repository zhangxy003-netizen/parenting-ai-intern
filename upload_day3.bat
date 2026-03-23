@echo off
chcp 65001 >nul
D:
cd \parenting-ai-intern
git add src/ data/
git commit -m "3/23 ParentingSessionState数据模型 + FC工具骨架 + scenes.json初版5场景"
git push
echo 3/23 上传完成！
pause
