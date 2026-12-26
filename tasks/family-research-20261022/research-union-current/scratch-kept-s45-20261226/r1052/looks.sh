export GIT_OPTIONAL_LOCKS=0
flock /home/user/tmp-pytest/heavy.lock /home/user/out/bin/peak python3 /home/user/out/r1052/look.py 20231002 /home/user/out/swing-trades/try/20231002 > /home/user/out/r1052/look-20231002.txt 2>&1; echo "EXIT=$?" >> /home/user/out/r1052/look-20231002.txt
