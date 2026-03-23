@echo off
chcp 65001 >nul
echo ========================================
echo  GitHub 首次配置脚本
echo  执行前请确保已安装 Git
echo ========================================
echo.

echo [1/4] 配置 Git 身份...
git config --global user.name "张鑫岩"
git config --global user.email "945599402@qq.com"
echo 完成！

echo.
echo [2/4] 进入 D 盘...
D:
cd \

echo.
echo [3/4] 克隆仓库到 D:\parenting-ai-intern
echo 请把下面这行的 YOUR_TOKEN 替换成你的 GitHub Personal Access Token
echo 然后按回车继续
echo.
set /p TOKEN=请输入你的 GitHub Token: 
git clone https://%TOKEN%@github.com/zhangxy003-netizen/parenting-ai-intern.git
echo.

echo [4/4] 把本地文件复制进去...
xcopy /E /I /Y "%~dp0*" "D:\parenting-ai-intern\"
echo.

echo ========================================
echo  完成！文件夹在 D:\parenting-ai-intern
echo  以后每天用 upload_daily.bat 上传
echo ========================================
pause
