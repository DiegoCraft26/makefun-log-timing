import os,re
I=os.getenv("MAKEFUN_INPUT_DIR","/input");O=os.getenv("MAKEFUN_OUTPUT_DIR","/output")
n=os.listdir(I)[0]
open(O+"/"+n[:-3]+".out","w").write(str(sum(map(int,re.findall(rb"took=(\d{1,30})ms",open(I+"/"+n,"rb").read())))))
