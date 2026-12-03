import json,pathlib,collections,urllib.parse
R=pathlib.Path(__file__).resolve().parent;g=json.loads((R/'generated.json').read_text());tasks=[]
def add(start,cat,formats):
 for i,f in enumerate(formats):tasks.append({'issue':f'ALL-{start+i}','category':cat,'format':f})
add(210,'video_extension','ISO IMG IFO NRG BIN ASF RM DIVX XVID BIVX QT M2T M2V TP REC PVA TY DVR-MS WTV MXF DV 001 3G2 AMV ASX F4V FLI MK3D MPE NSV NUV OGM OGV SVQ3 VIV VP3 STRM'.split())
add(247,'audio_extension','ALAC DSF WV MKA SHN MAC RF64 AC3 EAC3 EC3 DTS MP2 MPA OGA AIF AIFC AU AMR AWB RA MPC MPP MP+ GSM VOX 3GP AA AAX M4B MOD'.split())
add(285,'test_framework',['单格式测试矩阵与素材清单'])
add(286,'video_codec',['MPEG-2','MPEG-4 SP','MPEG-4 ASP','H.264 8bit','H.264 10bit','H.265 8bit','H.265 10bit','VP8','VP9','AV1','VC-1','RealVideo'])
add(298,'audio_codec',['MP3','AAC','FLAC','ALAC','Vorbis','Opus','AC3','EAC3','DTS','TrueHD','DTS-HD MA','Dolby Atmos','DTS:X'])
add(311,'subtitle',['SRT','ASS','SSA','WebVTT','VobSub（SUB + IDX）','PGS（SUP）','MKS','SAMI（.sami）','MP4 Timed Text','EIA-608','EIA-708'])
add(322,'advanced',['4K 播放性能','HDR10','HDR10+','Dolby Vision','HLG','HDR → SDR Tone Mapping','Jellyfin 自动转封装/转码回退','Blu-ray BDMV 目录','DVD VIDEO_TS 目录','Web 播放可行性'])
add(332,'audio_extension','XM IT S3M NSF SID 669 ADX ADPLUG AMF DMF DSM DSP FAR GDM GYM IMF M15 MED OKT SFX STM ULT UNI XSP YMF ACT ADP AFC AST CDA CUE DVF HPS MMF MOGG MSV NMF PLS'.split())
assert len(tasks)==152 and len({x['issue'] for x in tasks})==152
FATE='https://fate-suite.ffmpeg.org/';SAMPLES='https://samples.ffmpeg.org/';KODI='https://kodi.wiki/view/Samples';JF='https://tor1.mirror.jellyfin.org/test-videos/';XMP='https://raw.githubusercontent.com/libxmp/libxmp/master/test-dev/';XMP_PAGE='https://github.com/libxmp/libxmp/tree/master/test-dev/data';MOD='https://modland.com/pub/modules/';VG='https://github.com/bnnm/vgmstream-test/blob/main/doc/FORMATS.md'
remote={}
def ext(f,base,filename,source,notes='',extra=None,alias=False):
 remote[f]={'status':'external_file','source_url':source,'files':[{'url':base+urllib.parse.quote(filename,safe='/'),'filename':filename.rsplit('/',1)[-1]}]+(extra or []),'notes':notes,'license':'待核实单个样本的使用及再分发许可','alias_only':alias}
def listing(f,source,name,notes=''):
 remote[f]={'status':'external_listed_sample','source_url':source,'sample_name':name,'notes':notes,'license':'待核实单个样本的使用及再分发许可'}
def hint(f,source,notes):remote[f]={'status':'needs_sample','source_url':source,'notes':notes}
for f,n,src in [('PVA','pva/PVA_test-partial.pva','demux.mak'),('NSV','nsv/witchblade-51kbps.nsv','demux.mak'),('NUV','nuv/Today.nuv','video.mak'),('FLI','fli/fli-engines.fli','video.mak'),('AMR','amrnb/4.75k.amr','amrnb.mak'),('AWB','amrwb/seed-6k60.awb','amrwb.mak'),('AA','aa/bush.aa','demux.mak'),('VC-1','vc1/SA00040.vc1','microsoft.mak'),('DTS-HD MA','dts/master_audio_7.1_24bit.dts','dca.mak'),('DTS:X','dts/dtsx_7.1.4_24bit.dts','dca.mak'),('Dolby Atmos','truehd/atmos.thd','truehd.mak'),('PGS（SUP）','sub/pgs_sub.sup','subtitles.mak'),('EIA-608','sub/Closedcaption_rollup.m2v','subtitles.mak'),('ADP','adp/shakespr_partial.adp','adpcm.mak')]:
 ext(f,FATE,n,'https://github.com/FFmpeg/FFmpeg/blob/master/tests/fate/'+src,'上游 FATE 回归文件；远端二进制未在本环境下载或探测。'+(' AA 仅用于容器识别/合法可播放性验证，不绕过 DRM。' if f=='AA' else ''))
ext('VobSub（SUB + IDX）',FATE,'sub/vobsub.idx','https://github.com/FFmpeg/FFmpeg/blob/master/tests/fate/ffmpeg.mak','成对保留 .idx 和 .sub；.sub 为关联文件名，下载后检查 IDX 实际引用。',[{'url':FATE+'sub/vobsub.sub','filename':'vobsub.sub'}])
ext('SHN',FATE,'lossless-audio/luckynight-partial.shn',FATE+'lossless-audio/')
ext('MAC',FATE,'lossless-audio/NoLegacy-cut.ape',FATE+'lossless-audio/','Monkey’s Audio .ape 实际编码样本；.mac 是后缀兼容测试，需要单独确认别名语义。',alias=True)
for f in ['MPC','MPP','MP+']:
 ext(f,FATE,'musepack/inside-mp7.mpc',FATE+'musepack/','Musepack 实际编码样本。MPP/MP+ 仅在核实后缀别名后另作识别测试。',alias=f!='MPC')
for f,n,src in [('SVQ3','svq3/Vertical400kbit.sorenson3.mov','qt.mak'),('VP3','vp3/vp31.avi','vpx.mak')]:
 ext(f,FATE,n,'https://github.com/FFmpeg/FFmpeg/blob/master/tests/fate/'+src,'真实编码样本，原始封装后缀并非任务指定后缀；不可直接将编码覆盖等同于扩展名支持。',alias=True)
for f,n,src in [('DVR-MS','dvr_ms/SS2.dvr-ms','dvr_ms/'),('OGM','ogg/mpeg-in-ogm.ogm','ogg/'),('VIV','vivo/vivo2/s2short1.viv','vivo/vivo2/'),('DVF','A-codecs/MSV/taxis.dvf','A-codecs/MSV/'),('MSV','A-codecs/MSV/07011600.MSV','A-codecs/MSV/')]:ext(f,SAMPLES,n,SAMPLES+src,'目录中列出的真实文件名；未下载验证，可能是边界/截断样本。')
for f,n,src in [('XM','data/stereo.xm','xm_stereo'),('IT','data/m/4th_Symmetriad.it','it'),('S3M','data/m/inside_out.s3m','s3m'),('669','data/m/sonic_boom.669','669'),('AMF','data/m/musicind.amf','dsmi'),('DMF','data/m/FROZEN.DMF','mod_svdmf'),('FAR','data/m/thunddrm.far','far'),('GDM','data/m/3d_foot.gdm','gdm'),('IMF','data/m/astaris.imf','imf'),('MED','data/m/Jarre-Like.MED','mmd0'),('STM','data/m/fracture.stm','stm'),('ULT','data/m/cybocult.ult','ult'),('OKT','data/m/OKT.Yes-PartII','okt'),('SFX',"data/m/SFX.Crockett's_theme",'sfx'),('M15','data/m/oxygene2.mod','m15')]:
 ext(f,XMP,n,'https://github.com/libxmp/libxmp/blob/master/test-dev/test_loader_'+src+'.c','libxmp 正向加载测试所引用文件；未在本地探测，文件可能含版权音乐。'+(' 此文件实际采用前缀或不同后缀，不能证明指定后缀已支持。' if f in ['OKT','SFX','M15'] else ''),alias=f in ['OKT','SFX','M15'])
listing('ISO',KODI,'3D MVC ISO Sample #1','3D 格式样本，先确认许可与未加密状态；仅手工下载。')
listing('HDR10+',KODI,'HDR10+ Profile B Lake Dynamic Changes Test 60fps (MP4)','检查实际动态元数据而不是普通 HDR10；手工下载。')
listing('Dolby Vision',JF,'Test Jellyfin 1080p DV P5.mp4','Jellyfin 官方测试视频；CC BY-SA；另可选 P8.1 与 P8.4。')
remote['Dolby Vision']['license']='CC BY-SA（以来源页面为准）'
listing('AMV',FATE+'amv/','AMV 回归目录（尚未核实具体文件名）','本地生成未成功，需选择实际 AMV 样本。');remote['AMV']['status']='needs_sample'
for f,n in [('REC','Topfield/其他录制格式的实际 .rec 样本'),('TY','TiVo 的实际 .ty 样本'),('ACT','ACT 录音样本')]:hint(f,SAMPLES+'allsamples.txt',n+'；按真实后缀筛选，再验证编码和完整性。')
for f in ['NSF','SID','GYM','ADPLUG','DSM','DSP','M15','YMF','UNI','HPS','AFC','SFX']:
 if f not in remote:hint(f,VG if f in ['DSP','HPS','AFC'] else MOD,'需锁定许可合适、可正常播放的真实文件；不能使用仅用于崩溃测试的坏文件。')
for f in ['BIVX','VOX','AAX','MOGG','NMF']:
 hint(f,SAMPLES+'allsamples.txt','需确认实际格式及合法来源；AAX/MOGG 不绕过 DRM 或加密。')
for f,n in [('IMG','真实未加密光盘镜像；不能把任意 .img 当视频。'),('IFO','完整 VIDEO_TS 目录内的有效 IFO，需配套 VOB/BUP。'),('NRG','真实 Nero 镜像，确认所含媒体和无加密。'),('BIN','需配套 CUE 或已明确结构的光盘映像，任意二进制不是媒体。'),('001','实际分卷集及其完整性验证；单个 .001 不是可播放格式。'),('CDA','需要音频 CD 设备及真实 CD track 引用，不是独立可播放音频。'),('XSP','Kodi 智能播放列表，需媒体库和引用解析，不是独立媒体。'),('Blu-ray BDMV 目录','需要完整未加密 BDMV 目录（PLAYLIST/CLIPINF/STREAM），不能用单个 M2TS 冒充。'),('DVD VIDEO_TS 目录','需要完整未加密 VIDEO_TS（IFO/VOB/BUP）。'),('EIA-708','需要实际含 CEA-708 服务的 ATSC/数字电视样本；608 不能代替。')]:hint(f,KODI if f in ['IMG','IFO','NRG','BIN','Blu-ray BDMV 目录','DVD VIDEO_TS 目录','EIA-708'] else None,n)
ext('ACT',SAMPLES,'A-codecs/act/REC01.act',SAMPLES+'A-codecs/act/','公开样本目录列出的 ACT 录音；未下载验证。')
# All task records have an explicit status; no unsupported placeholder presented as positive sample.
for t in tasks:
 f=t['format'];k=f+' codec' if t['category']=='audio_codec' and f in ['ALAC','AC3','EAC3','DTS'] else f
 if t['category']=='test_framework':t.update(status='scenario',path='manifest.json',notes='清单自身是测试框架输入，不是媒体文件。')
 elif f=='Jellyfin 自动转封装/转码回退':t.update(status='scenario',path=g['AV1']['path'],notes='使用 AV1 素材并配置不支持 AV1 的客户端 profile / 限码率，需实际 Jellyfin 服务；单文件不能验证回退。')
 elif 'path' in g.get(k,{}):
  x=g[k];t.update({q:x[q] for q in ['path','sha256','bytes','probe'] if q in x});t['status']='local_reference' if x.get('kind')=='reference_text' else 'local_media';t['license']='原创合成测试素材，可用于项目测试';t['notes']='仅经 ffprobe 探测，不代表已验证 OpenPlayX 播放。'
  if t['category']=='subtitle' and f!='MP4 Timed Text':t['companion']='fixtures/common/baseline.mp4'
  if f in ['ASX','STRM','PLS']:t['notes']='启动本地 HTTP server 后测试引用解析；不能视为独立媒体。';t['companion']='fixtures/common/baseline.mp4' if f!='PLS' else 'fixtures/audio/mp3.mp3'
  if f=='CUE':t['companion']='fixtures/reference/tone.wav';t['notes']='与同目录 WAV 成对测试，验证轨道引用。'
  if f in ['ALAC','TP'] and t['category'].endswith('extension'):t['notes']+=' 该后缀为容器/编码别名场景，ALAC 采用 MP4 容器，TP 采用 MPEG-TS；并非独立封装标准。'
  if f in ['DIVX','XVID']:t['notes']+=' AVI 封装与对应 FourCC；不是专有扩展特性全集。'
  if f in ['4K 播放性能','HDR10','HLG','HDR → SDR Tone Mapping']:t['notes']+=' 合成样本只验证基本输出链路，不是高码率性能或显示设备认证；实际硬件验收需补官方样本。';t['recommended_source']=JF
  if f=='TrueHD':t['notes']+=' 基础合成音频不代表多声道直通；另用 FATE 5.1 样本验证。';t['recommended_source']=FATE+'lossless-audio/truehd_5.1.raw'
  if f=='Web 播放可行性':t['notes']+=' 基础 AVC/AAC Web 测试，需浏览器及 HLS/服务端回退场景。'
 elif f in remote:t.update(remote[f])
 else:t.update(status='needs_sample',source_url=SAMPLES+'allsamples.txt',notes='未找到可靠的具体文件；须核实格式、来源及许可后补齐。')
 t['issue_url']='https://linear.app/allenzhang61/issue/'+t['issue']
advanced_path=R/'advanced-manifest.json'
if advanced_path.exists():
 advanced=json.loads(advanced_path.read_text())
 for t in tasks:
  if t['issue'] in advanced:t.update(advanced[t['issue']])
rare_path=R/'rare-audio-manifest.json'
if rare_path.exists():
 rare=json.loads(rare_path.read_text())
 for t in tasks:
  if t['issue'] in rare:t.update(rare[t['issue']])
counts=collections.Counter(x['status'] for x in tasks); print(counts)
manifest={'schema_version':1,'parent_issue':'ALL-209','purpose':'OpenPlayX media format regression fixtures','counts':dict(counts),'validation':'Per-task probe_method distinguishes ffprobe from structure inspection; sample availability is not a playback claim; see package-media reports','tasks':tasks}
(R/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
lines=['# OpenPlayX 测试素材索引（ALL-209）','',f'152 个子任务均已登记。实际本地媒体/字幕样本 {counts["local_media"]} 项，引用文件 {counts["local_reference"]} 项，外部文件候选 {counts["external_file"]} 项，外部页面具名候选 {counts["external_listed_sample"]} 项，尚待找素材 {counts["needs_sample"]} 项，场景/框架 {counts["scenario"]} 项，不适用 {counts["not_applicable"]} 项，完整目录 {counts["local_disc"]} 项，已下载外部媒体 {counts["external_downloaded"]} 项。','', '“已生成”仅表示可被 ffprobe 解析或有效引用文本，不表示 OpenPlayX 已成功播放。外部候选与已下载媒体按状态区分；许可逐个核实，播放结果见独立报告。','', '| Linear | 格式 | 状态 | 素材路径 / 来源 |','|---|---|---|---|']
for t in tasks:
 src=t.get('path') or ', '.join('['+f['filename']+']('+f['url']+')' for f in t.get('files',[])) or ('['+t.get('sample_name','待检索来源')+']('+t['source_url']+')' if t.get('source_url') else '待补')
 lines.append(f'| [{t["issue"]}]({t["issue_url"]}) | {t["category"]} / {t["format"]} | {t["status"]} | {src} |')
(R/'INDEX.md').write_text('\n'.join(lines),encoding='utf-8')
