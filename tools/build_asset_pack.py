#!/usr/bin/env python3
"""Build a real, offline Poly Haven CC0 PBR texture pack for AFTERGLOW.
Downloads original game-use textures, records source/credits, and enforces a sane APK budget.
"""
import json, os, re, sys, time
from pathlib import Path
from urllib.request import Request, urlopen

ROOT=Path("game-assets")
TEXTURE_ROOT=ROOT/"textures"
UA="AFTERGLOW-2.0/0.2 (https://github.com/jagdaleom99-art/Afterglow-2.0; offline Android game asset build)"
TARGET=225*1024*1024
MAXIMUM=270*1024*1024
MINIMUM=150*1024*1024

def request(url, binary=False):
    req=Request(url,headers={"User-Agent":UA})
    with urlopen(req,timeout=90) as r:
        return r.read() if binary else json.loads(r.read().decode("utf-8"))

def collect(node, path=()):
    out=[]
    if isinstance(node,dict):
        if isinstance(node.get("url"),str) and isinstance(node.get("size"),(int,float)):
            out.append((path,node))
        else:
            for k,v in node.items():
                out.extend(collect(v,path+(str(k),)))
    elif isinstance(node,list):
        for i,v in enumerate(node): out.extend(collect(v,path+(str(i),)))
    return out

def map_type(parts):
    s=" ".join(parts).lower()
    if any(x in s for x in ("diffuse","albedo","basecolor","base_color","color")): return "albedo"
    if any(x in s for x in ("normal","nor_gl","nor_dx","normalgl","normaldx")): return "normal"
    if "rough" in s: return "roughness"
    if any(x in s for x in ("metalness","metallic","metal")): return "metallic"
    if any(x in s for x in ("ambientocclusion","ambient_occlusion","ao")): return "ao"
    if any(x in s for x in ("displacement","height","bump")): return "height"
    return None

def pick_resolution(records):
    available=set()
    for p,_ in records:
        for part in p:
            if re.fullmatch(r"\d+k",part.lower()): available.add(part.lower())
    for r in ("4k","2k","1k","8k"):
        if r in available: return r
    return None

def main():
    TEXTURE_ROOT.mkdir(parents=True,exist_ok=True)
    catalog=request("https://api.polyhaven.com/assets?type=textures")
    print(f"Poly Haven texture catalog entries: {len(catalog)}",flush=True)
    if catalog: print("Catalog sample:", next(iter(catalog.items()))[0], list(next(iter(catalog.items()))[1].keys()),flush=True)
    keywords=["asphalt","concrete","grass","brick","stone","wood","dirt","gravel","paving","sand","wall","soil"]
    chosen=[]
    used=set()
    for kw in keywords:
        matches=[]
        for asset_id,meta in catalog.items():
            if asset_id in used: continue
            text=" ".join([asset_id,meta.get("name",""),meta.get("category","")," ".join(meta.get("tags",[]))]).lower()
            if kw not in text: continue
            # Prefer high-resolution assets, but keep a mix of surfaces.
            res=meta.get("max_resolution",[0,0])
            try: px=max(res) if isinstance(res,list) else int(res)
            except Exception: px=0
            score=(4 if kw in asset_id.lower() else 0)+(2 if px>=8192 else 1 if px>=4096 else 0)+min(int(meta.get("download_count",0) or 0)//100000,3)
            matches.append((score,asset_id,meta))
        if matches:
            matches.sort(reverse=True,key=lambda x:x[0])
            _,asset_id,meta=matches[0]
            used.add(asset_id);chosen.append((kw,asset_id,meta))
    # Add strong PBR candidates until we have enough genuine content.
    for asset_id,meta in sorted(catalog.items(),key=lambda x:int(x[1].get("download_count",0) or 0),reverse=True):
        if len(chosen)>=18: break
        if asset_id in used: continue
        text=" ".join([asset_id,meta.get("name",""),meta.get("category","")," ".join(meta.get("tags",[]))]).lower()
        if any(k in text for k in ("floor","ground","road","wall","pavement","terrain","stone","concrete","wood","brick")):
            used.add(asset_id);chosen.append(("surface",asset_id,meta))
    manifest={"provider":"Poly Haven","license":"CC0 1.0 Universal","textures":[]}
    total=0
    for category,asset_id,meta in chosen:
        try:
            file_tree=request("https://api.polyhaven.com/files/"+asset_id)
            records=collect(file_tree)
            resolution=pick_resolution(records)
            print(f"Inspecting {asset_id}: {len(records)} files; resolution={resolution}",flush=True)
            if not resolution: continue
            # Select one best image for each PBR channel at the highest common resolution.
            by_type={}
            for parts,info in records:
                if resolution not in [p.lower() for p in parts]: continue
                ext=Path(parts[-1]).suffix.lower()
                if not ext and parts[-1].lower() in ("jpg","jpeg","png","tif","tiff"): ext="."+parts[-1].lower()
                if ext not in (".jpg",".jpeg",".png",".tif",".tiff"): continue
                kind=map_type(parts[:-1])
                if kind not in ("albedo","normal","roughness","metallic"): continue
                # JPG is preferred for albedo/roughness; PNG for normal/height when present.
                rank=(0 if (kind in ("normal","height","ao") and ext==".png") or (kind in ("albedo","roughness","metallic") and ext in (".jpg",".jpeg")) else 1)
                if kind not in by_type or rank<by_type[kind][0]:
                    by_type[kind]=(rank,info,ext)
            if "albedo" not in by_type:
                print(f"No usable albedo map found for {asset_id}; channels={list(by_type)}",flush=True)
                continue
            selected={k:v for k,(_,v,_) in by_type.items()}
            size=sum(int(v.get("size",0)) for v in selected.values())
            if size<=0 or size>65*1024*1024 or total+size>MAXIMUM: continue
            folder=TEXTURE_ROOT/asset_id
            folder.mkdir(parents=True,exist_ok=True)
            maps={}
            for kind,info in selected.items():
                ext=Path(info["url"].split("?")[0]).suffix or ".jpg"
                filename=kind+ext
                dest=folder/filename
                if not dest.exists():
                    data=request(info["url"],binary=True)
                    dest.write_bytes(data)
                maps[kind]=str(dest.relative_to(ROOT)).replace("\\","/")
            total+=size
            manifest["textures"].append({
                "id":asset_id,"name":meta.get("name",asset_id),"category":category,
                "resolution":resolution,"maps":maps,"source":"https://polyhaven.com/a/"+asset_id
            })
            print(f"Added {asset_id} ({resolution}) {size/1024/1024:.1f} MB; total {total/1024/1024:.1f} MB",flush=True)
            if total>=TARGET: break
        except Exception as exc:
            print(f"Skipping {asset_id}: {exc}",flush=True)
    manifest["downloaded_bytes"]=total
    manifest["downloaded_mb"]=round(total/1024/1024,1)
    manifest["target_mb"]=225
    (ROOT/"manifest.json").write_text(json.dumps(manifest,indent=2),encoding="utf-8")
    credits=[
      "AFTERGLOW 2.0 — Offline PBR Asset Pack",
      "Texture source: Poly Haven — https://polyhaven.com/",
      "License: CC0 1.0 Universal (public domain dedication).",
      "Poly Haven asks projects using its live API to make the source clear to users.",
      "",
    ]
    for item in manifest["textures"]:
        credits.append(f'{item["name"]} ({item["id"]}) — {item["source"]} — CC0')
    (ROOT/"CREDITS.txt").write_text("\n".join(credits)+"\n",encoding="utf-8")
    print(f"TOTAL PBR CONTENT: {total/1024/1024:.1f} MB across {len(manifest['textures'])} materials",flush=True)
    if total<MINIMUM:
        raise SystemExit(f"Asset pack too small ({total/1024/1024:.1f} MB); refusing to pretend this is the requested large-content build.")
if __name__=="__main__": main()
