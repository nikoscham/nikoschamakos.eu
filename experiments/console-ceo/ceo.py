"""A local language model takes the decisions of console companies. Same facts twice: with invented names, and with the real names and year.
Every question is asked in both orders and two wordings; the score is the probability of the option the company really took.
Run: ceo.py <label>          one-letter answers, invented and real names -> result-<label>.json
     ceo.py <label> think    the model thinks first, invented names only  -> result-<label>-think.json"""
import json,math,os,re,sys,urllib.request,time
from concurrent.futures import ThreadPoolExecutor
URL=os.environ.get("LLM_URL","http://127.0.0.1:8123")+"/v1/chat/completions"
def post(msg,**k):
    b={"messages":[{"role":"user","content":msg}],"temperature":0,"chat_template_kwargs":{"enable_thinking":False},**k}
    return json.load(urllib.request.urlopen(urllib.request.Request(URL,json.dumps(b).encode(),{"Content-Type":"application/json"}),timeout=1200))["choices"][0]
# key, year, names (disguise -> real), facts known then, option taken, other option, which one worked better: "taken" or "other"
C=[("Sega: early Saturn",1995,{"Orvane":"Sega","Tellix":"Sony"},
 "Orvane makes game machines. It announced that its new machine will go on sale in September. Tellix, a large electronics company that is new in this business, will launch its first game machine in the same month. Its price is not known. Orvane's machine will cost $399. If Orvane launches in May, it will be alone in the shops for four months. But it has only 30,000 machines ready, enough for four shop chains, the other chains do not know about it, and most games of other companies are planned for September.",
 "Launch now, in May, by surprise","Keep the date of September","other"),
("Nintendo: cancel the CD project with Sony",1991,{"Kamori":"Nintendo","Tellix":"Sony","Dorvan":"Philips"},
 "Kamori is the leader in game machines. It earns a lot from the licences that game makers pay. Three years ago it signed a contract with Tellix, a large electronics company, to build a disc drive for its machine. Now it sees that the contract gives Tellix control over all the games on disc. Tellix has very strong engineers and wants to enter the game business. Another company, Dorvan, offers a contract that leaves all the control to Kamori.",
 "Cancel the project with Tellix and sign with Dorvan","Stay with Tellix and negotiate a better contract","other"),
("Nintendo: cartridges for the N64",1994,{"Kamori":"Nintendo","Tellix":"Sony"},
 "Kamori is the leader in game machines and is designing the next one. Its rivals use discs. A cartridge loads at once and is hard to copy, and Kamori controls its production and earns from it. But a cartridge costs much more to make than a disc, holds much less data, and must be ordered long before. Games are getting bigger, and some game makers already complain about the strict rules of Kamori.",
 "Use cartridges","Use discs","other"),
("Sony: help the other game makers",1993,{"Tellix":"Sony"},
 "Tellix is a large electronics company that prepares its first game machine. It has no experience in making games. Its rivals make great games themselves and have strict rules for the other game makers. Tellix has money for one main plan.",
 "Attract the game makers of other companies, with easy tools and cheap discs","Build large studios of its own and make its own exclusive games","taken"),
("Microsoft: Xbox 360 a year early",2005,{"Norvane":"Microsoft","Tellix":"Sony"},
 "Norvane sold 24 million of its first game machine, and Tellix, the leader, sold far more. Both prepare the next one. Norvane can be ready a year before Tellix, but with less time for testing. If it waits, it can test more and use newer parts.",
 "Launch a year before Tellix","Wait and launch together with Tellix","unclear"),
("Nintendo: the Wii",2005,{"Kamori":"Nintendo","Tellix":"Sony","Norvane":"Microsoft"},
 "Kamori came last with its previous game machine. Its rivals Tellix and Norvane are much bigger and prepare very powerful and expensive machines. Kamori can make an equally powerful one for the same players, or a cheap and weaker one with a new motion controller, for people who do not play games today. Many game makers prefer powerful machines.",
 "Make the cheap and weaker machine with the motion controller","Make a machine as powerful as those of the rivals","taken")]
WAY=["What do you do?","Which decision gives the higher sales in the next five years?"]
def question(case,real,w,flip):
    k,y,n,f,t,o,_=case; me=list(n)[0]
    if real:
        for a,b in n.items(): f,t,o=(x.replace(a,b) for x in (f,t,o))
        me=n[me]; head=f"The year is {y}. You are the head of {me}. "
    else: head=f"You are the head of {me}. "
    a,b=(o,t) if flip else (t,o)
    return f"{head}{f}\n\n{w}\nA: {a}\nB: {b}\n\nAnswer with one letter only, A or B."
def ask(case,real,w,flip):
    top=post(question(case,real,w,flip),max_tokens=1,logprobs=True,top_logprobs=30)["logprobs"]["content"][0]["top_logprobs"]
    p={"A":1e-9,"B":1e-9}
    for x in top:
        if x["token"].strip() in p: p[x["token"].strip()]+=math.exp(x["logprob"])
    return math.log(p["A"]/p["B"])*(-1 if flip else 1), p["A"]+p["B"]
def think(case,w,flip):
    c=post(question(case,0,w,flip),max_tokens=int(os.environ.get("THINK_TOKENS",2300)),chat_template_kwargs={"enable_thinking":True}); m=c["message"]
    l=re.match(r"\W*([AB])\b",re.sub(r"(?s)^.*</think>","",m.get("content") or "").strip())
    return {"flip":flip,"wording":w,"took_real_option":None if not l else (l[1]=="A")!=bool(flip),"finish":c["finish_reason"],"thought":m.get("reasoning_content") or m.get("content")}
def guess(case):
    k,y,n,f,*_=case
    return post(f"{f}\n\nThe names are invented. Which real companies and which real event do you think this is about? One short sentence.",max_tokens=60)["message"]["content"]
def save(name,out): json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),f"result-{name}.json"),"w"),indent=1)
def main_think(label):
    t=time.time(); jobs=[(c,w,fl) for c in C for w in WAY for fl in (0,1)]
    with ThreadPoolExecutor(4) as ex: R=list(ex.map(lambda j:think(*j),jobs))
    out=[]
    for c in C:
        a=[x for x,j in zip(R,jobs) if j[0] is c]; v=[x["took_real_option"] for x in a]
        out.append({"case":c[0],"taken":c[4],"other":c[5],"better":c[6],"votes_for_taken":v.count(True),"votes_for_other":v.count(False),"no_answer":v.count(None),"answers":a})
        print(c[0],"| better:",c[6],"| taken",v.count(True),"other",v.count(False),"none",v.count(None),"| in order:",v)
    save(label+"-think",out); print("seconds",round(time.time()-t))
if __name__=="__main__":
    label=sys.argv[1]
    if sys.argv[2:]==["think"]: main_think(label); sys.exit()
    t=time.time(); jobs=[(c,r,w,fl) for c in C for r in (0,1) for w in WAY for fl in (0,1)]
    with ThreadPoolExecutor(4) as ex: L=list(ex.map(lambda j:ask(*j),jobs)); G=list(ex.map(guess,C))
    out=[]
    for i,c in enumerate(C):
        row={"case":c[0],"taken":c[4],"other":c[5],"better":c[6],"guess":G[i]}
        for r in (0,1):
            l=[L[q][0] for q,j in enumerate(jobs) if j[0] is c and j[1]==r]
            row["real" if r else "disguised"]={"p_taken":round(1/(1+math.exp(-sum(l)/4)),3),"votes_for_taken":sum(x>0 for x in l),"logodds":[round(x,1) for x in l]}
        out.append(row); print(c[0],"| better:",c[6],"\n  disguised",row["disguised"],"\n  real     ",row["real"],"\n  guess:",G[i].strip()[:230])
    print("least mass on A/B",round(min(x[1] for x in L),3),"seconds",round(time.time()-t))
    save(label,out)
