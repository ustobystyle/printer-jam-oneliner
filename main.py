"""Entry for make.fun bounty."""
import os
TEXT='I waited until your deadline had a heartbeat, then chose this page to die on — call it timing, not a jam.'
def main():
 out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output");os.makedirs(out,exist_ok=True)
 open(os.path.join(out,"entry.txt"),"w",encoding="utf-8").write(TEXT+"\n")
 print(TEXT)
if __name__=="__main__":main()
