#!/usr/bin/env python3
"""Reproduce original advanced fixtures; optionally fetch licensed Jellyfin DV.

python3 build_advanced.py --tsmuxer /path/to/tsMuxeR [--download-dv]
Requires ffmpeg (libx264/libx265), ffprobe, dvdauthor, tsMuxer 2.7+.
No commercial media or encrypted discs. Generated discs are ignored by Git.
"""
import argparse, collections, copy, hashlib, json, os, pathlib, subprocess, urllib.request
ROOT=pathlib.Path(__file__).resolve().parent
A=ROOT/'fixtures/advanced'
def run(args): subprocess.run([str(x) for x in args],check=True)
def ff(args,dest): run(['ffmpeg','-nostdin','-v','error','-y',*args,dest])
def probe(path): return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(path)]))
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def record(path): return dict(path=str(path.relative_to(ROOT)),sha256=digest(path),bytes=path.stat().st_size,probe=probe(path))
p=argparse.ArgumentParser();p.add_argument('--tsmuxer',default='tsMuxeR');p.add_argument('--download-dv',action='store_true');a=p.parse_args();A.mkdir(parents=True,exist_ok=True)
# Own metadata values; JSON schema is the x265 dhdr10-info format.
scene={'NumberOfWindows':1,'BezierCurveData':{'Anchors':list(range(100,1000,100)),'KneePointX':100,'KneePointY':200},'LuminanceParameters':{'AverageRGB':100,'MaxScl':[1000]*3,'LuminanceDistributions':{'DistributionIndex':[1,5,10,25,50,75,90,95,99],'DistributionValues':[1,5,10,25,50,100,200,400,1000]}}}
scenes=[]
for i in range(150):
 s=copy.deepcopy(scene);s.update(SceneFrameIndex=i%75,SceneId=i//75,SequenceFrameIndex=i,TargetedSystemDisplayMaximumLuminance=400 if i<75 else 1000);scenes.append(s)
metadata={'JSONInfo':{'HDR10plusProfile':'B','Version':'1.0'},'SceneInfo':scenes,'SceneInfoSummary':{'SceneFirstFrameIndex':[0,75],'SceneFrameNumbers':[75,75]}}
meta=A/'hdr10plus-metadata.json';meta.write_text(json.dumps(metadata,indent=2)+'\n')
ff(['-f','lavfi','-i','testsrc2=size=320x240:rate=25:duration=6','-vf','format=yuv420p10le','-c:v','libx265','-preset','ultrafast','-x265-params',f'pools=1:frame-threads=1:log-level=error:hdr10=1:dhdr10-info={meta}','-color_primaries','bt2020','-color_trc','smpte2084','-colorspace','bt2020nc','-tag:v','hvc1'],A/'hdr10plus.mp4')
frames=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_frames','-of','json',str(A/'hdr10plus.mp4')]))['frames']
levels={s['targeted_system_display_maximum_luminance'] for f in frames for s in f.get('side_data_list',[]) if 'SMPTE2094-40' in s['side_data_type']}
assert levels=={'400/1','1000/1'},levels
ff(['-f','lavfi','-i','testsrc2=size=1280x720:rate=24:duration=8','-f','lavfi','-i','sine=frequency=440:sample_rate=48000:duration=8','-c:v','libx264','-preset','ultrafast','-profile:v','high','-level','4.1','-pix_fmt','yuv420p','-x264-params','bluray-compat=1:keyint=24:vbv-maxrate=15000:vbv-bufsize=15000','-c:a','ac3','-b:a','192k','-ac','2'],A/'disc-source.ts')
bdmeta=A/'bdmv.meta';bdmeta.write_text(f'MUXOPT --blu-ray --auto-chapters=1\nV_MPEG4/ISO/AVC, "{A}/disc-source.ts", track=256\nA_AC3, "{A}/disc-source.ts", track=257\n')
run([a.tsmuxer,bdmeta,A/'bluray'])
ff(['-f','lavfi','-i','testsrc2=size=720x576:rate=25:duration=8','-f','lavfi','-i','sine=frequency=440:sample_rate=48000:duration=8','-target','pal-dvd','-aspect','16:9'],A/'dvd-source.mpg')
# Re-running must not append another title set.
if (A/'dvd').exists():
 import shutil;shutil.rmtree(A/'dvd')
run(['dvdauthor','-o',A/'dvd','-t','-c','0,4',A/'dvd-source.mpg'])
subprocess.run(['dvdauthor','-o',str(A/'dvd'),'-T'],env={**os.environ,'VIDEO_FORMAT':'PAL'},check=True)
ff(['-i',ROOT/'fixtures/common/baseline.mp4','-c:v','libx264','-profile:v','baseline','-level','3.0','-c:a','aac','-movflags','frag_keyframe+empty_moov+default_base_moof'],A/'web-fragmented.mp4')
(A/'web-hls').mkdir(exist_ok=True)
ff(['-i',ROOT/'fixtures/common/baseline.mp4','-c:v','libx264','-profile:v','baseline','-g','25','-c:a','aac','-hls_time','1','-hls_playlist_type','vod'],A/'web-hls/index.m3u8')
updates={'ALL-324':{**record(A/'hdr10plus.mp4'),'status':'local_media','license':'原创合成测试素材，可用于项目测试','notes':'6 秒原创图案，150 帧均带 HDR10+ 元数据，目标亮度在 400/1000 nit 间变化；实际 HDR10+ 显示输出仍需真机验收。'}}
for issue,name in [('ALL-329','bluray'),('ALL-330','dvd')]:
 folder=A/name;files=[dict(path=str(f.relative_to(ROOT)),sha256=digest(f),bytes=f.stat().st_size) for f in sorted(folder.rglob('*')) if f.is_file()]
 updates[issue]={'status':'local_disc','path':str(folder.relative_to(ROOT)),'files':files,'license':'原创合成测试素材，可用于项目测试','notes':'完整未加密光盘目录；单一主片，8 秒，440 Hz 音轨。目录生成不等于播放支持。'}
DV={'P5':'c0dedeeef7d11c404955e126f9544318cdeb6eab62423528cfde9b567e8ca1a4','P8.1':'266cda3ffbf46bb73daaf38716ed7dfb2b49e689ca5eb18c585426c1a57957d4','P8.4':'eaf21cc55e31694758c9d5cf2ba9f7b448f8447655907380259d4e42a2ea7276'}
dv=[]
for profile,expected in DV.items():
 name=f'Test Jellyfin 1080p DV {profile}.mp4';dest=ROOT/'external/ALL-325'/name
 url='https://tor1.mirror.jellyfin.org/test-videos/HDR/Dolby%20Vision/'+urllib.parse.quote(name)
 if a.download_dv and not dest.exists():
  dest.parent.mkdir(parents=True,exist_ok=True);urllib.request.urlretrieve(url,dest)
 if dest.exists():
  assert digest(dest)==expected,(profile,'checksum mismatch')
  dv.append({**record(dest),'profile':profile,'url':url})
if len(dv)==3:
 reference=ROOT/'external/ALL-325/reference-sdr.mp4'
 reference_url='https://tor1.mirror.jellyfin.org/test-videos/SDR/AVC/Test%20Jellyfin%201080p%20AVC%203M.mp4'
 if a.download_dv and not reference.exists():urllib.request.urlretrieve(reference_url,reference)
 assert digest(reference)=='30f19d65b19f606f5352deb956843692cb6cee9a5bcfb43fce549f94e3bd29ce'
 pixels=subprocess.check_output(['ffmpeg','-v','error','-ss','1','-i',str(reference),'-frames:v','1','-vf','scale=32:24:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'])
 means=[sum(pixels[c::3])/len(pixels[c::3]) for c in range(3)]
 color_reference={**record(reference),'url':reference_url,'chroma':[m/sum(means) for m in means]}
 updates['ALL-325']={'status':'external_downloaded','path':dv[0]['path'],'files':dv,'color_reference':color_reference,'license':'CC BY-SA 4.0; Gnattu / Jellyfin Test Videos','source':'https://tor1.mirror.jellyfin.org/test-videos/','notes':'官方校验值已核对；覆盖 P5/P8.1/P8.4，并以同图案官方 SDR 素材检查明显偏色。解码与实际 DV 显示输出分别验收。'}
(ROOT/'advanced-manifest.json').write_text(json.dumps(updates,ensure_ascii=False,indent=2)+'\n')
manifest=json.loads((ROOT/'manifest.json').read_text())
for t in manifest['tasks']:
 if t['issue'] in updates:t.update(updates[t['issue']])
manifest['counts']=dict(collections.Counter(t['status'] for t in manifest['tasks']))
manifest['validation']='See per-task sample status and reports/advanced-playback; probing, package-media playback, and real HDR display output are separate checks.'
(ROOT/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
index=ROOT/'INDEX.md'
lines=index.read_text().splitlines()
for n,line in enumerate(lines):
 for t in manifest['tasks']:
  if t['issue'] in updates and line.startswith(f'| [{t["issue"]}]'):
   lines[n]=f'| [{t["issue"]}]({t["issue_url"]}) | {t["category"]} / {t["format"]} | {t["status"]} | {t["path"]} |'
index.write_text('\n'.join(lines)+'\n')
print('Advanced fixtures and checksums recorded')
