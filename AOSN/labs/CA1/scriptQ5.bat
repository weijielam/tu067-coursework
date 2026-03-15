echo "Hello this is a test batch file"
cat /etc/os-release
ifconfig
ping www.google.com
ls / > dirList.log
cat dirList.log
man rm
cd /bin
ls ~/
ls ~/ | grep -E '^[a-zA-Z].*[0-9]' > ~/NumberedFunctions.txt