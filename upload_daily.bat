@echo off
chcp 65001 >nul
echo ========================================
echo  每日上传脚本
echo ========================================
echo.

D:
cd \parenting-ai-intern

echo [1/3] 添加所有改动...
git add .

echo.
set /p MSG=今天做了什么？（输入 commit 描述，回车确认）: 
git commit -m "%MSG%"

echo.
echo [2/3] 推送到 GitHub...
git push

echo.
echo [3/3] 完成！去 GitHub 截图发微信汇报吧
echo  https://github.com/zhangxy003-netizen/parenting-ai-intern/commits
echo.
pause
