import argparse
import os
import subprocess
import sys
import time

from study import BUILD, CASES, CODE, env, WORK


def call(script,*args,threads=8):
    subprocess.run([sys.executable,"-B",CODE/(script+".py"),*map(str,args)],
                   env=dict(env(threads),OMP_WAIT_POLICY="PASSIVE"),check=True,timeout=14100)


def wait_degree(path,n):
    start=time.monotonic()
    while time.monotonic()-start<13900:
        if path.exists():
            content=path.read_text().strip()
            if content and int(content)>=n:return
        time.sleep(15)
    raise TimeoutError(n)


def suite(large=False):
    BUILD.mkdir(exist_ok=True);WORK.mkdir(exist_ok=True)
    if not large:
        call("study","vectors",threads=12)
        for first in range(2,65537,4096):
            call("blocks","run",first,min(first+4094,65536),10,threads=10)
        for first in range(2,32769,4096):
            call("blocks","orbits",first,min(first+4094,32768),8,threads=8)
    for case in sorted(CASES,key=lambda x:x[2]):
        k,t,J=case;n=int(J)//2*2
        if large and J<=38000:continue
        wait_degree(WORK/"vector_degree",n)
        for name in ("slice","annuli","transfer","circles","wholemesh","mesh","pairs","strata","finalists","optimize4"):
            if name in ("circles","mesh","wholemesh") and J<=2400:continue
            if name in ("strata","finalists") and J<=16400:continue
            if name=="pairs":call(name,J,J,"--full",16400,threads=8)
            else:call(name,J,J,threads=8)
        call("periodic","mixed",J,J,threads=6)
        call("periodic","slice",J,J,threads=6)
    if not large:
        call("certificate",threads=4)
        call("axis_certificate",threads=4)
        call("critical",0,66000,threads=6)
        call("polish",threads=8)
        call("orbitcheck",threads=6)
        call("blocks","optimize",threads=4)
        call("checks",threads=6);call("precision",threads=6);call("finish",threads=4);call("results",threads=1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--large",action="store_true")
    suite(p.parse_args().large)
