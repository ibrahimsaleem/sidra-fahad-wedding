#!/usr/bin/env python3
"""Wedding photo album helper (runs on your Mac).
  photos.py sync                download new guest uploads, make small review copies
  photos.py publish labels.json put labelled photos into the passcode album
  photos.py set-passcode        change the album passcode
Needs ~/.config/wedding-album/env containing  SUPABASE_SECRET_KEY=...  (never commit it)."""
import json,os,sys,subprocess,uuid,hashlib,getpass,urllib.request,urllib.error,pathlib
URL="https://apiqtqvfziorvauizxgg.supabase.co"
H=pathlib.Path.home(); CFG=H/".config/wedding-album"; D=H/"wedding-photos"
for s in("inbox","review","web"): (D/s).mkdir(parents=True,exist_ok=True)
MAN=D/"manifest.json"; man=json.loads(MAN.read_text()) if MAN.exists() else {}
def key():
    for l in (CFG/"env").read_text().splitlines():
        if l.startswith("SUPABASE_SECRET_KEY="): return l.split("=",1)[1].strip().strip('"')
    sys.exit("Add SUPABASE_SECRET_KEY=... to ~/.config/wedding-album/env")
def call(method,path,body=None,ctype=None,extra=None):
    k=key(); h={"apikey":k,"Authorization":"Bearer "+k,**(extra or {})}
    if ctype: h["Content-Type"]=ctype
    try: return urllib.request.urlopen(urllib.request.Request(URL+path,data=body,method=method,headers=h),timeout=120).read()
    except urllib.error.HTTPError as e: sys.exit(f"{method} {path} -> {e.code} {e.read()[:200]}")
def save(): MAN.write_text(json.dumps(man,indent=1))
def sips(src,dst,px,q): subprocess.run(["sips","-s","format","jpeg","-s","formatOptions",str(q),"-Z",str(px),str(src),"--out",str(dst)],check=True,capture_output=True)
def sync():
    import glob,shutil
    dr=glob.glob(str(H/"Library/CloudStorage/GoogleDrive-*/My Drive/Wedding Uploads"))
    if dr:   # photos saved to Google Drive (Drive for desktop keeps this folder on the Mac)
        new=0
        for f in sorted(pathlib.Path(dr[0]).iterdir()):
            if f.suffix.lower() not in(".jpg",".jpeg",".png",".webp",".heic",".heif"): continue
            i=str(uuid.uuid5(uuid.NAMESPACE_URL,f.name))
            if i in man: continue
            shutil.copy(f,D/"inbox"/f.name); sips(D/"inbox"/f.name,D/"review"/(i+".jpg"),1000,70)
            who=f.name.split("__")[0]; man[i]={"path":f.name,"uploader":None if who=="Guest" else who,"created":None,"published":False}; new+=1
        save(); print(f"{new} new from Google Drive, {len(man)} total. Review copies: {D/'review'}"); return
    rows=json.loads(call("GET","/rest/v1/gallery_photos?select=id,path,uploader,created_at&order=created_at"))
    new=[r for r in rows if r["id"] not in man]
    for r in new:
        f=D/"inbox"/r["path"]; f.write_bytes(call("GET","/storage/v1/object/gallery/"+r["path"]))
        sips(f,D/"review"/(r["id"]+".jpg"),1000,70)
        man[r["id"]]={"path":r["path"],"uploader":r["uploader"],"created":r["created_at"],"published":False}
    save(); print(f"{len(new)} new, {len(man)} total. Review copies: {D/'review'}")
def publish(lab):
    labels=json.loads(pathlib.Path(lab).read_text()); n=0
    for i,l in labels.items():
        m=man.get(i)
        if not m or m["published"] or l.get("skip"): continue
        web,th=uuid.uuid4().hex+".jpg",uuid.uuid4().hex+".jpg"
        sips(D/"inbox"/m["path"],D/"web"/web,2000,85); sips(D/"inbox"/m["path"],D/"web"/("t_"+web),480,75)
        call("POST","/storage/v1/object/album/"+web,(D/"web"/web).read_bytes(),"image/jpeg")
        call("POST","/storage/v1/object/album/"+th,(D/"web"/("t_"+web)).read_bytes(),"image/jpeg")
        call("POST","/rest/v1/album_photos",json.dumps({"source_id":i,"file":web,"thumb":th,"album":l.get("album","Unsorted"),
             "caption":l.get("caption"),"uploader":m["uploader"],"sort":l.get("sort",0)}).encode(),"application/json",{"Prefer":"return=minimal"})
        m["published"]=True; n+=1; save()
    print(f"published {n}; unlabelled/unpublished left: {sum(not v['published'] for v in man.values())}")
def passcode():
    p=getpass.getpass("New passcode: ").strip().lower()
    call("POST","/rest/v1/album_settings",json.dumps({"id":1,"pass_hash":hashlib.sha256(p.encode()).hexdigest()}).encode(),
         "application/json",{"Prefer":"resolution=merge-duplicates,return=minimal"}); print("passcode updated")
a=sys.argv[1:]
{"sync":sync,"publish":lambda:publish(a[1]),"set-passcode":passcode}.get(a[0] if a else "",lambda:sys.exit(__doc__))()
