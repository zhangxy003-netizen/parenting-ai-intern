@echo off
echo [Day 1] Uploading to GitHub...
git add .
git commit -m "Upload day 1 files"
git push origin main
echo ========================================
echo  上传完成！请去 GitHub 刷新页面查看。
echo ========================================
pause