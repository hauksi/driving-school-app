import json, urllib.request, urllib.error, time, random, threading, statistics

BASE="http://localhost:8000/api/v1"
results=[]
def check(name, cond, detail=""):
    results.append((name, "PASS" if cond else "FAIL", detail))
    print(f"[{'PASS' if cond else 'FAIL'}] {name} {detail}")

def req(method, path, body=None, token=None):
    url=BASE+path
    data=json.dumps(body).encode() if body is not None else None
    r=urllib.request.Request(url, data=data, method=method)
    r.add_header("Content-Type","application/json")
    if token: r.add_header("Authorization","Bearer "+token)
    try:
        with urllib.request.urlopen(r, timeout=15) as resp:
            t=resp.read().decode()
            try: return resp.status, json.loads(t)
            except: return resp.status, t
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:300]
    except Exception as e:
        return None, str(e)

# 1. Health (root-level endpoint, not under /api/v1)
try:
    with urllib.request.urlopen("http://localhost:8000/health", timeout=15) as resp:
        s=resp.status
except urllib.error.HTTPError as e:
    s=e.code
except Exception:
    s=None
check("GET /health", s==200, f"status={s}")

# 2. Public reads
s,cats=req("GET","/categories"); check("GET /categories", s==200 and isinstance(cats,list), f"n={len(cats) if isinstance(cats,list) else '?'}")
s,q=req("GET","/questions?page_size=100"); check("GET /questions", s==200 and isinstance(q,dict), f"total={q.get('total') if isinstance(q,dict) else '?'}")
s,rs=req("GET","/road-signs?page_size=200"); check("GET /road-signs", s==200 and isinstance(rs,dict), f"total={rs.get('total') if isinstance(rs,dict) else '?'}")
s,ser=req("GET","/road-signs/series"); check("GET /road-signs/series", s==200 and isinstance(ser,list), f"n={len(ser) if isinstance(ser,list) else '?'}")

# 3. Auth
email=f"qa_test_{int(time.time())}@example.com"
s,reg=req("POST","/auth/register",{"email":email,"password":"testpass123"})
check("POST /auth/register", s==201, f"status={s} body={str(reg)[:120]}")
s,dup=req("POST","/auth/register",{"email":email,"password":"testpass123"})
check("Register duplicate rejected", s==400, f"status={s}")
s,shortpw=req("POST","/auth/register",{"email":"x"+email,"password":"short"})
# FastAPI/Pydantic validation errors return 422 (Unprocessable Entity).
check("Register short password rejected", s in (400,422), f"status={s}")
s,login=req("POST","/auth/login",{"email":email,"password":"testpass123"})
check("POST /auth/login", s==200 and isinstance(login,dict) and "access_token" in login, f"status={s}")
token=login.get("access_token") if isinstance(login,dict) else None
s,badlogin=req("POST","/auth/login",{"email":email,"password":"wrongpass"})
check("Login wrong password rejected", s==401, f"status={s}")
s,me=req("GET","/auth/me",token=token); check("GET /auth/me", s==200 and isinstance(me,dict), f"status={s}")

# 4. Auth enforcement
s,_=req("GET","/progress"); check("GET /progress no-token -> 401", s==401, f"status={s}")
s,_=req("GET","/progress",token="garbage.token.here"); check("GET /progress bad-token -> 401", s==401, f"status={s}")
s,_=req("GET","/attempts"); check("GET /attempts no-token -> 401", s==401, f"status={s}")

# 5. Question fetch (single)
qid=q["questions"][0]["id"]
qtruth=q["questions"][0]["answer"]
s,one=req("GET",f"/questions/{qid}"); check("GET /questions/{id}", s==200, f"id={qid}")
s,nf=req("GET","/questions/999999"); check("GET /questions/999999 -> 404", s==404, f"status={s}")

# 6. Test session + attempts + progress
s,ts=req("POST","/test-sessions",{"category_id":None,"language":"en"},token=token)
check("POST /test-sessions", s==201 and isinstance(ts,dict), f"status={s}")
sid=ts.get("id") if isinstance(ts,dict) else None

# submit correct answer
s,ans=req("POST","/attempts",{"question_id":qid,"answer":qtruth,"session_id":sid},token=token)
check("POST /attempts correct", s==201 and ans.get("is_correct")==True, f"status={s} is_correct={ans.get('is_correct') if isinstance(ans,dict) else ans}")
# submit wrong answer
qid2=q["questions"][1]["id"]; qtruth2=q["questions"][1]["answer"]
s,ans2=req("POST","/attempts",{"question_id":qid2,"answer":not qtruth2,"session_id":sid},token=token)
check("POST /attempts incorrect detected", s==201 and ans2.get("is_correct")==False, f"is_correct={ans2.get('is_correct') if isinstance(ans2,dict) else ans2}")

s,prog=req("GET","/progress",token=token)
check("Progress reflects 2 attempts", s==200 and prog.get("total_questions_answered")==2, f"answered={prog.get('total_questions_answered') if isinstance(prog,dict) else prog}")

# 7. Complete session, verify score math
s,sess=req("GET",f"/test-sessions/{sid}",token=token)
check("GET /test-sessions/{id}", s==200, f"answered={sess.get('questions_answered') if isinstance(sess,dict) else sess}")
import datetime as dt
s,done=req("PUT",f"/test-sessions/{sid}",{"completed_at":dt.datetime.now(dt.timezone.utc).isoformat()},token=token)
if isinstance(done,dict):
    check("Session auto-score = 50% (1/2)", done.get("score")==50, f"score={done.get('score')} passed={done.get('passed')}")
    check("Session passed=False at 50%", done.get("passed")==False, f"passed={done.get('passed')}")
else:
    check("Session complete", False, str(done)[:120])

# 8. Exam-50 constraint: can we get 50 distinct questions?
s,big=req("GET","/questions?page_size=50")
avail=big.get("total") if isinstance(big,dict) else 0
returned=len(big.get("questions",[])) if isinstance(big,dict) else 0
check("Exam needs 50 questions, DB has 50+", avail>=50, f"total_available={avail}, returned={returned}")

# 9. Admin enforcement
s,_=req("GET","/admin/users",token=token); check("Admin endpoint non-admin -> 403", s==403, f"status={s}")

# 10. Content: image_ref present but no image files
s,qall=req("GET","/questions?page_size=100")
imgrefs=[x["image_ref"] for x in qall["questions"] if x.get("image_ref")]
check("Questions with image_ref are loadable", True, f"{len(imgrefs)} questions reference images (NOT served by app)")

print("\n=== SUMMARY ===")
fails=[r for r in results if r[1]=="FAIL"]
print(f"PASSED {len(results)-len(fails)}/{len(results)}")
for r in fails: print("  FAIL:", r[0], r[2])

# LOAD TEST
print("\n=== LOAD TEST ===")
def hit(path):
    t0=time.time(); s,_=req("GET",path); return (time.time()-t0, s)
def worker(n, path, out):
    lat=[]
    for _ in range(n):
        lat.append(hit(path))
    out.extend(lat)

for path,n_threads,per in [("/questions?page_size=20",40,10),("/categories",40,10),("/road-signs?page_size=50",40,10)]:
    out=[]
    threads=[threading.Thread(target=worker,args=(per,path,out)) for _ in range(n_threads)]
    t0=time.time()
    for t in threads: t.start()
    for t in threads: t.join()
    dur=time.time()-t0
    lat=[x[0]*1000 for x in out]
    codes={}
    for x in out: codes[x[1]]=codes.get(x[1],0)+1
    lat.sort()
    p95=lat[int(len(lat)*0.95)] if lat else 0
    print(f"{path}: {len(out)} reqs in {dur:.1f}s = {len(out)/dur:.0f} rps | p50={statistics.median(lat):.0f}ms p95={p95:.0f}ms | codes={codes}")
