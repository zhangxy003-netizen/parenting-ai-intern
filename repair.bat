@echo off
echo [1/4] Configuring Git...
git config --global user.name "’≈ˆŒ—“"
git config --global user.email "945599402@qq.com"

echo [2/4] Switching to D: drive...
D:
cd \

echo [3/4] Cloning repository...
git clone https://github.com/zhangxy003-netizen/parenting-ai-intern.git

echo [4/4] Copying files...
xcopy /E /I /Y "%~dp0*" "D:\parenting-ai-intern\"

echo Done! Check D:\parenting-ai-intern
pause