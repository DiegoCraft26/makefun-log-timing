import os,re
n=os.listdir("/input")[0]
open("/output/"+n[:-3]+".out","w").write(str(sum(map(int,re.findall(r"took=(\d{1,30})ms",open("/input/"+n).read())))))
