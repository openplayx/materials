import subprocess as sp, pathlib as pl, json, hashlib, shlex, concurrent.futures as cf, struct, math
ROOT=pl.Path(__file__).resolve().parent; F=ROOT/'fixtures'; F.mkdir(exist_ok=True); R={}; J={}
V='-f lavfi -i testsrc2=size=320x240:rate=25:duration=3'; A='-f lavfi -i sine=frequency=440:sample_rate=48000:duration=3'
def add(k,n,args): J[k]=(n,args)
def check(p):
 j=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','format=format_name,duration:stream=codec_name,codec_type,profile,pix_fmt,width,height,channels,color_space,color_transfer,color_primaries','-of','json',str(p)],stderr=sp.PIPE,timeout=15)); assert j.get('streams'); return dict(path=str(p.relative_to(ROOT)),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size,probe=j)
def run(item):
 k,(n,args)=item;p=F/n;p.parent.mkdir(exist_ok=True,parents=True)
 try:
  z=sp.run(['ffmpeg','-nostdin','-y','-v','error','-filter_threads','1','-filter_complex_threads','1']+shlex.split(args)+[str(p)],capture_output=True,timeout=30)
  if z.returncode: raise ValueError(z.stderr.decode()[-300:])
  return k,check(p)
 except Exception as e:p.unlink(missing_ok=True);return k,{'error':str(e)}
for line in '''ASF|asf.asf|-c:v wmv2 -f asf
RM|real.rm|-c:v rv20 -f rm
DIVX|divx.divx|-c:v mpeg4 -vtag DIVX -f avi
XVID|xvid.xvid|-c:v libxvid -vtag XVID -f avi
QT|quicktime.qt|-c:v libx264 -preset ultrafast -f mov
M2T|transport.m2t|-c:v mpeg2video -f mpegts
M2V|mpeg2.m2v|-c:v mpeg2video -f mpeg2video
TP|transport.tp|-c:v mpeg2video -f mpegts
WTV|tv.wtv|-c:v mpeg2video -f wtv
3G2|mobile.3g2|-c:v mpeg4 -f 3g2
F4V|flash.f4v|-c:v libx264 -preset ultrafast -f f4v
MK3D|stereo.mk3d|-vf 'split[a][b];[a][b]hstack' -c:v libx264 -preset ultrafast -metadata:s:v:0 stereo_mode=left_right -f matroska
MPE|mpeg.mpe|-c:v mpeg1video -f mpeg
OGV|theora.ogv|-c:v libtheora -f ogg
MPEG-2|mpeg2.mpg|-c:v mpeg2video -f mpeg
MPEG-4 SP|mpeg4-sp.avi|-c:v mpeg4 -profile:v 0 -bf 0 -f avi
MPEG-4 ASP|mpeg4-asp.avi|-c:v mpeg4 -profile:v 15 -bf 2 -f avi
H.264 8bit|h264-8.mp4|-c:v libx264 -preset ultrafast -pix_fmt yuv420p
H.264 10bit|h264-10.mp4|-c:v libx264 -preset ultrafast -pix_fmt yuv420p10le -profile:v high10
H.265 8bit|hevc-8.mp4|-c:v libx265 -preset ultrafast -pix_fmt yuv420p -x265-params pools=1:frame-threads=1:log-level=error -tag:v hvc1
H.265 10bit|hevc-10.mp4|-c:v libx265 -preset ultrafast -pix_fmt yuv420p10le -x265-params pools=1:frame-threads=1:log-level=error -tag:v hvc1
VP8|vp8.webm|-c:v libvpx -deadline realtime -cpu-used 8
VP9|vp9.webm|-c:v libvpx-vp9 -deadline realtime -cpu-used 8
AV1|av1.webm|-c:v libaom-av1 -cpu-used 8 -row-mt 1 -b:v 0 -crf 40
RealVideo|realvideo.rm|-c:v rv20 -f rm'''.splitlines():
 k,n,o=line.split('|');add(k,'video/'+n,V+' -t 3 -an -threads 2 '+o)
for k,n,o in [('MXF','professional.mxf','-c:v mpeg2video -b:v 2M -f mxf'),('DV','pal.dv','-c:v dvvideo -pix_fmt yuv420p -f dv')]:add(k,'video/'+n,'-f lavfi -i testsrc2=size=720x576:rate=25:duration=3 -an -threads 2 '+o)
add('AMV','video/player.amv','-f lavfi -i testsrc2=size=160x120:rate=25:duration=3 -f lavfi -i sine=frequency=440:sample_rate=22050:duration=3 -t 3 -c:v amv -strict -2 -c:a adpcm_ima_amv -block_size 882 -ar 22050 -ac 1 -f amv')
for line in '''ALAC|lossless.alac|-c:a alac -f ipod
WV|lossless.wv|-c:a wavpack -f wv
MKA|audio.mka|-c:a flac -f matroska
RF64|large_header.rf64|-c:a pcm_s16le -rf64 always -f wav
AC3|dolby.ac3|-c:a ac3 -f ac3
EAC3|dolby.eac3|-c:a eac3 -f eac3
EC3|dolby.ec3|-c:a eac3 -f eac3
DTS|dts.dts|-c:a dca -strict -2 -f dts
MP2|layer2.mp2|-c:a mp2 -f mp2
MPA|layer2.mpa|-c:a mp2 -f mp2
OGA|vorbis.oga|-c:a libvorbis -f ogg
AIF|pcm.aif|-c:a pcm_s16be -f aiff
AIFC|compressed.aifc|-c:a pcm_mulaw -f aiff
AU|sun.au|-c:a pcm_s16be -f au
RA|real.ra|-c:a real_144 -ar 8000 -ac 1 -f rm
GSM|phone.gsm|-c:a libgsm -ar 8000 -ac 1 -f gsm
3GP|voice.3gp|-c:a aac -f 3gp
M4B|book.m4b|-c:a aac -f ipod
ADX|game.adx|-c:a adpcm_adx -f adx
AST|game.ast|-c:a pcm_s16be_planar -f ast
MMF|ringtone.mmf|-c:a adpcm_yamaha -ar 8000 -f mmf
MP3|mp3.mp3|-c:a libmp3lame
AAC|aac.m4a|-c:a aac
FLAC|flac.flac|-c:a flac
ALAC codec|alac.m4a|-c:a alac
Vorbis|vorbis.ogg|-c:a libvorbis
Opus|opus.opus|-c:a libopus
TrueHD|truehd.thd|-c:a truehd -strict -2 -f truehd'''.splitlines():
 k,n,o=line.split('|');add(k,'audio/'+n,A+' -vn -threads 2 '+o)
add('BASE','common/baseline.mp4',V+' '+A+' -t 3 -threads 2 -c:v libx264 -preset ultrafast -pix_fmt yuv420p -c:a aac -movflags +faststart')
add('4K 播放性能','advanced/4k.mp4','-f lavfi -i testsrc2=size=3840x2160:rate=24:duration=2 -threads 2 -c:v libx264 -preset ultrafast -crf 24 -pix_fmt yuv420p')
add('HDR10','advanced/hdr10.mp4',V+' -an -threads 2 -vf zscale=pin=bt709:tin=bt709:min=bt709:p=bt2020:t=smpte2084:m=bt2020nc:npl=100,format=yuv420p10le -c:v libx265 -preset ultrafast -x265-params pools=1:frame-threads=1:log-level=error:hdr10=1:repeat-headers=1:master-display=G(13250,34500)B(7500,3000)R(34000,16000)WP(15635,16450)L(10000000,1):max-cll=1000,400 -color_primaries bt2020 -color_trc smpte2084 -colorspace bt2020nc -tag:v hvc1')
add('HLG','advanced/hlg.mp4',V+' -an -threads 2 -vf zscale=pin=bt709:tin=bt709:min=bt709:p=bt2020:t=arib-std-b67:m=bt2020nc:npl=100,format=yuv420p10le -c:v libx265 -preset ultrafast -x265-params pools=1:frame-threads=1:log-level=error -color_primaries bt2020 -color_trc arib-std-b67 -colorspace bt2020nc -tag:v hvc1')
add('cue_wav','reference/tone.wav','-f lavfi -i sine=frequency=440:sample_rate=44100:duration=3 -c:a pcm_s16le -ac 2')
with cf.ThreadPoolExecutor(max_workers=4) as pool:
 for k,r in pool.map(run,J.items()):R[k]=r

def txt(k,n,s,probe=True):
 p=F/n;p.parent.mkdir(exist_ok=True,parents=True);p.write_text(s,encoding='utf-8')
 try:R[k]=check(p) if probe else dict(path=str(p.relative_to(ROOT)),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size,kind='reference_text')
 except Exception as e:R[k]={'error':str(e)};p.unlink(missing_ok=True)
txt('SRT','subtitle/baseline.srt','1\n00:00:00,500 --> 00:00:01,500\nOpenPlayX cue one\n\n2\n00:00:02,000 --> 00:00:02,800\nOpenPlayX cue two\n')
txt('WebVTT','subtitle/baseline.vtt','WEBVTT\n\n00:00:00.500 --> 00:00:01.500\nOpenPlayX cue one\n\n00:00:02.000 --> 00:00:02.800\nOpenPlayX cue two\n')
for k,n,o in [('ASS','subtitle/baseline.ass',f'-i {F}/subtitle/baseline.srt -c:s ass'),('MKS','subtitle/baseline.mks',f'-i {F}/subtitle/baseline.srt -c:s srt -f matroska'),('MP4 Timed Text','subtitle/timed-text.mp4',f'-i {F}/common/baseline.mp4 -i {F}/subtitle/baseline.srt -map 0:v -map 0:a -map 1:s -c:v copy -c:a copy -c:s mov_text')]:
 _,R[k]=run((k,(n,o)))
txt('SSA','subtitle/baseline.ssa','[Script Info]\nScriptType: v4.00\n[V4 Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, TertiaryColour, BackColour, Bold, Italic, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, AlphaLevel, Encoding\nStyle: Default,Arial,20,16777215,255,0,0,0,0,1,1,0,2,10,10,12,0,1\n[Events]\nFormat: Marked, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\nDialogue: Marked=0,0:00:00.50,0:00:01.50,Default,,0,0,0,,OpenPlayX cue one\n')
txt('SAMI（.sami）','subtitle/baseline.sami','<SAMI>\n<HEAD><TITLE>OpenPlayX</TITLE></HEAD><BODY>\n<SYNC Start=500><P Class=ENCC>OpenPlayX cue one\n<SYNC Start=1500><P Class=ENCC>&nbsp;\n</BODY></SAMI>\n')
u='http://127.0.0.1:8765/fixtures/common/baseline.mp4'
txt('STRM','reference/test.strm',u+'\n',False);txt('ASX','reference/test.asx',f'<ASX version="3.0"><ENTRY><TITLE>OpenPlayX</TITLE><REF HREF="{u}"/></ENTRY></ASX>\n',False);txt('PLS','reference/test.pls','[playlist]\nNumberOfEntries=1\nFile1=http://127.0.0.1:8765/fixtures/audio/mp3.mp3\nTitle1=OpenPlayX\nLength1=3\nVersion=2\n',False);txt('CUE','reference/tone.cue','FILE "tone.wav" WAVE\n  TRACK 01 AUDIO\n    INDEX 01 00:00:00\n',False)
try:
 p=F/'audio/tone.mod';sample=bytes((int(100*math.sin(2*math.pi*i/64))&255) for i in range(64));buf=b'OpenPlayX tone'.ljust(20,b'\0')+b'Tone'.ljust(22,b'\0')+struct.pack('>HBBHH',32,0,48,0,32)+bytes(900)+bytes([1,0])+bytes(128)+b'M.K.';pat=bytearray(1024)
 for row in (0,16,32,48):pat[row*16:row*16+4]=bytes([1,172,0x10,0])
 p.write_bytes(buf+pat+sample);R['MOD']=check(p)
except Exception as e:R['MOD']={'error':str(e)};p.unlink(missing_ok=True)
# Original mono DSD64, 6 s (long enough for a seek test): first-order sigma-delta modulation, LSb-first DSF blocks.
try:
 p=F/'audio/tone.dsf';sr=2822400; n=6*sr;block=4096; bits=bytearray((n+7)//8);err=0.0
 for i in range(n):
  err+=0.20*math.sin(2*math.pi*440*i/sr);b=1 if err>=0 else -1;err-=b
  if b==1:bits[i//8]|=1<<(i%8)
 bits+=bytes([0x69])*((-len(bits))%block);size=28+52+12+len(bits)
 p.write_bytes(b'DSD '+struct.pack('<QQQ',28,size,0)+b'fmt '+struct.pack('<QIIIIIIQII',52,1,0,1,1,sr,1,n,block,0)+b'data'+struct.pack('<Q',12+len(bits))+bits);R['DSF']=check(p)
except Exception as e:R['DSF']={'error':str(e)};p.unlink(missing_ok=True)
if 'path' in R.get('HDR10',{}):R['HDR → SDR Tone Mapping']=R['HDR10']
for k in ['AC3','EAC3','DTS']:R[k+' codec']=R[k]
R['Web 播放可行性']=R['BASE'];(ROOT/'generated.json').write_text(json.dumps(R,ensure_ascii=False,indent=2));print('OK',sum('path' in v for v in R.values()),'of',len(R));print('FAILED',[(k,v['error']) for k,v in R.items() if 'error' in v])
