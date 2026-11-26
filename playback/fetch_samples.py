#!/usr/bin/env python3
"""Download exact external candidates only when the operator has reviewed their rights. No discovery or downloading by default."""
import argparse,json,pathlib,hashlib,urllib.request,subprocess,os
R=pathlib.Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--issue',action='append',default=[]);p.add_argument('--all-listed',action='store_true');p.add_argument('--rights-reviewed',action='store_true');p.add_argument('--max-mb',type=int,default=200);a=p.parse_args();m=json.loads((R/'manifest.json').read_text());rows=[t for t in m['tasks'] if t['status']=='external_file' and (a.all_listed or t['issue'] in a.issue)]
if not a.rights_reviewed or not rows:
 print('Usage: python fetch_samples.py --issue ALL-296 --rights-reviewed');print('Review each source license first; --all-listed is opt-in. No download performed.');raise SystemExit(0)
results=[]
for t in rows:
 for f in t['files']:
  dest=R/'external'/t['issue']/f['filename'];dest.parent.mkdir(parents=True,exist_ok=True);tmp=dest.with_suffix(dest.suffix+'.part');item={'issue':t['issue'],'url':f['url'],'path':str(dest.relative_to(R))}
  try:
   with urllib.request.urlopen(urllib.request.Request(f['url'],headers={'User-Agent':'OpenPlayX-fixture-research/1.0'}),timeout=30) as r,open(tmp,'wb') as out:
    total=0
    while True:
     b=r.read(1024*1024)
     if not b:break
     total+=len(b)
     if total>a.max_mb*1024*1024:raise ValueError('size limit exceeded')
     out.write(b)
   if not total:raise ValueError('empty file')
   os.replace(tmp,dest);item.update(bytes=total,sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),status='downloaded_unvalidated')
  except Exception as e:tmp.unlink(missing_ok=True);item.update(status='download_error',error=str(e))
  results.append(item);print(item['issue'],f['filename'],item['status'])
 # probe after companions are downloaded
 for item in results:
  if item['issue']!=t['issue'] or item['status']!='downloaded_unvalidated':continue
  try:
   q=subprocess.run(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(R/item['path'])],capture_output=True,timeout=30,check=True);item['probe']=json.loads(q.stdout);item['status']='probe_ok' if item['probe'].get('streams') else 'needs_review'
  except Exception as e:item['probe_error']=str(e);item['status']='needs_review'
(R/'external_results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
