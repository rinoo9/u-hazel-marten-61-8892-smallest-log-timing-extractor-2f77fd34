from re import*
from glob import*
p=glob('/input/*')[0]
print(sum(map(int,findall(r'took=(\d+)ms',open(p).read()))),file=open('/output/'+p[7:-2]+'out','w'))
