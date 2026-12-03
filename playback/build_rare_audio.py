#!/usr/bin/env python3
"""Generate original SID, DSM, UNI, CRI AAX, DSP and HPS regression fixtures.

No downloaded music is used. VGAudio is optional; pass its CLI DLL to encode
DSP/HPS from the original WAV. The generated manifest records structural
inspection separately from ffprobe and never claims player compatibility.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import math
from pathlib import Path
import struct
import subprocess
import tempfile
import wave
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent


def sid() -> bytes:
    # PSID v2, PAL/6581, one song. Original 6502 init sets a sustained sawtooth
    # at ~440 Hz; the VBI play routine is RTS. No embedded player length/seek.
    code = bytearray()
    frequency = round(440 * 2**24 / 985248)
    for register, value in [(24, 15), (0, frequency & 255),
                            (1, frequency >> 8), (5, 0), (6, 0xf0), (4, 0x21)]:
        code += bytes([0xa9, value, 0x8d, register, 0xd4])
    code += b'\x60\x60'
    header = struct.pack('>4s7HI', b'PSID', 2, 124, 0x1000, 0x1000,
                         0x1000 + len(code) - 1, 1, 1, 0)
    header += b'OpenPlayX original tone'.ljust(32, b'\0')
    header += b'OpenPlayX'.ljust(32, b'\0') + b'2026 original fixture'.ljust(32, b'\0')
    return header + struct.pack('>H4B', 0x14, 0, 0, 0, 0) + code


def sine_cycle() -> bytes:
    return bytes(round(100 * math.sin(2 * math.pi * i / 100)) & 255 for i in range(100))


def dsm() -> bytes:
    # RIFF DSMF / DSIK v2. One 64-row pattern, one looping signed 8-bit sample.
    # Layout reference: OpenMPT soundlib/Load_dsm.cpp (not Dynamic Studio DSM).
    def chunk(tag: bytes, data: bytes) -> bytes:
        return tag + struct.pack('<I', len(data)) + data

    song = b'OpenPlayX original tone'.ljust(28, b'\0')
    song += struct.pack('<8H4B', 0x200, 0, 0, 0, 1, 1, 1, 4, 64, 64, 3, 125)
    song += bytes([64] * 16) + bytes(128)
    pattern = b'\0\0' + bytes([0xe0, 49, 1, 64, 0]) + bytes(63)
    sample = b'tone.raw'.ljust(13, b'\0') + struct.pack('<HB5I', 3, 64, 100, 0, 100, 0, 44100)
    sample += b'Original sine cycle'.ljust(28, b'\0') + sine_cycle()
    body = b'DSMF' + chunk(b'SONG', song) + chunk(b'PATT', pattern) + chunk(b'INST', sample)
    return b'RIFF' + struct.pack('<I', len(body)) + body


def uni() -> bytes:
    # APlayer UNIMod 1.06, documented by libmikmod loaders/load_uni.c.
    def string(value: bytes) -> bytes:
        return struct.pack('<H', len(value)) + value

    data = b'APUN' + struct.pack('>HHBB6H3BH', 0x106, 0, 1, 1,
                                 1, 1, 1, 1, 1, 0, 3, 125, 128, 32)
    data += string(b'OpenPlayX original tone') + string(b'Original synthetic fixture')
    data += struct.pack('>HHB', 0, 128, 64)  # order, panning, channel volume
    data += struct.pack('>HIBH5I6B', 0x102, 44100, 64, 128,
                        100, 0, 100, 0, 0, 64, 0, 0, 0, 0, 0)
    data += string(b'Original sine cycle') + struct.pack('>HH', 64, 0)
    track = bytes([5, 2, 0, 1, 60]) + bytes([1] * 63) + b'\0'
    return data + struct.pack('>H', len(track)) + track + sine_cycle()


def cri_aax(adx: bytes) -> bytes:
    """One-segment CRI @UTF table with ADX data; unrelated to Audible AAX."""
    schema = bytes([0x5b]) + struct.pack('>I', 4)  # named, per-row data blob
    rows_offset = 32 + len(schema)
    strings = b'AAX\0data\0'
    strings_offset = rows_offset + 8
    data_offset = strings_offset + len(strings)
    header = b'@UTF' + struct.pack('>IHHIIIHHI', data_offset + len(adx) - 8,
                                   0, rows_offset - 8, strings_offset - 8,
                                   data_offset - 8, 0, 1, 8, 1)
    return header + schema + struct.pack('>II', 0, len(adx)) + strings + adx


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--vgaudio-cli', type=Path)
    parser.add_argument('--vgaudio-source', type=Path,
                        help='Build an existing VGAudio checkout with the installed .NET SDK')
    parser.add_argument('--vgaudio-revision', default='unspecified')
    args = parser.parse_args()
    if args.vgaudio_source:
        source = args.vgaudio_source.resolve()
        args.vgaudio_revision = subprocess.check_output(
            ['git', '-C', str(source), 'rev-parse', 'HEAD'], text=True).strip()
        major = subprocess.check_output(['dotnet', '--version'], text=True).split('.')[0]
        # The upstream CLI targets retired .NET versions. Build unchanged C#
        # sources against the local SDK, without any NuGet package dependencies.
        with tempfile.TemporaryDirectory(prefix='opx-vgaudio-build-') as temp:
            project = Path(temp) / 'VGAudioCli.csproj'
            items = ''.join(f'<Compile Include="{escape(str(source / "src" / name))}/**/*.cs" '
                            f'Exclude="{escape(str(source / "src" / name))}/obj/**;'
                            f'{escape(str(source / "src" / name))}/bin/**"/>'
                            for name in ('VGAudio', 'VGAudio.Cli'))
            project.write_text('<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup>'
                               f'<TargetFramework>net{major}.0</TargetFramework><OutputType>Exe</OutputType>'
                               '<EnableDefaultCompileItems>false</EnableDefaultCompileItems>'
                               '<GenerateAssemblyInfo>false</GenerateAssemblyInfo>'
                               '</PropertyGroup><ItemGroup>' + items + '</ItemGroup></Project>')
            output = Path(temp) / 'bin'
            subprocess.run(['dotnet', 'build', str(project), '--ignore-failed-sources', '-o', str(output)], check=True)
            subprocess.run(['python3', str(Path(__file__).resolve()), '--vgaudio-cli',
                            str(output / 'VGAudioCli.dll'), '--vgaudio-revision', args.vgaudio_revision], check=True)
        return
    folder = ROOT / 'fixtures' / 'audio'
    folder.mkdir(parents=True, exist_ok=True)
    files = [('ALL-336', 'sid', sid(), 'PSID v2 PAL 6581', None),
             ('ALL-342', 'dsm', dsm(), 'RIFF DSMF / DSIK v2', 3840),
             ('ALL-354', 'uni', uni(), 'APlayer UNIMod 1.06', 3840)]
    for _, ext, content, _, _ in files:
        (folder / f'original.{ext}').write_bytes(content)
    # FFmpeg encodes our original signal to ADX; the UTF table is constructed
    # from the CRI structure read by FFmpeg's libavformat/aaxdec.c.
    adx = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i',
                          'sine=frequency=440:sample_rate=32000:duration=6',
                          '-ac', '1', '-c:a', 'adpcm_adx', '-f', 'adx', 'pipe:1'],
                         check=True, capture_output=True).stdout
    aax = cri_aax(adx)
    (folder / 'original.aax').write_bytes(aax)
    files.append(('ALL-274', 'aax', aax, 'CRI AAX / UTF + ADX (not Audible)', 6000))
    mulaw = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i',
                            'sine=frequency=440:sample_rate=8000:duration=6',
                            '-ac', '1', '-c:a', 'pcm_mulaw', '-f', 'mulaw', 'pipe:1'],
                           check=True, capture_output=True).stdout
    parameters = struct.pack('<hI', 10, 1) + bytes([7]) + bytes(15)
    nmf = bytearray()
    for offset in range(0, len(mulaw), 160):
        chunk = mulaw[offset:offset + 160]
        nmf += struct.pack('<BhBddII', 4, 0, 0, offset / 8000,
                           (offset + len(chunk)) / 8000, len(parameters) + len(chunk), len(parameters))
        nmf += parameters + chunk
    nmf += struct.pack('<BhBddII', 7, 0, 0, 6, 6, 0, 0)
    (folder / 'original.nmf').write_bytes(nmf)
    files.append(('ALL-368', 'nmf', nmf, 'NICE packet stream / single G.711 mu-law', 6000))
    if args.vgaudio_cli:
        with tempfile.TemporaryDirectory(prefix='opx-original-audio-') as temp:
            wav = Path(temp) / 'tone.wav'
            with wave.open(str(wav), 'wb') as out:
                out.setparams((1, 2, 32000, 0, 'NONE', 'not compressed'))
                out.writeframes(b''.join(struct.pack('<h', round(8000 * math.sin(2 * math.pi * 440 * i / 32000)))
                                         for i in range(32000 * 6)))
            for issue, ext in [('ALL-343', 'dsp'), ('ALL-364', 'hps')]:
                dest = folder / f'original.{ext}'
                subprocess.run(['dotnet', str(args.vgaudio_cli.resolve()), str(wav), str(dest)], check=True)
                files.append((issue, ext, dest.read_bytes(), 'Nintendo GC-ADPCM / ' + ext.upper(), 6000))
    dsp_path = folder / 'original.dsp'
    if dsp_path.exists():
        dsp = dsp_path.read_bytes()
        sample_count, nibbles, rate = struct.unpack_from('>III', dsp)
        raw = dsp[96:96 + (nibbles + 1) // 2]
        # Yuke's audio YMF, per vgmstream src/meta/ymf.c: two DSP channels,
        # 0x20000-byte interleave and 0x180-byte header (not YM/VGM renamed).
        header = bytearray(0x180)
        struct.pack_into('>4I', header, 0, 0x180, len(raw) * 2, 3, 0xcccccccc)
        struct.pack_into('>I', header, 0xa8, rate)
        struct.pack_into('>I', header, 0xdc, sample_count)
        header[0xae:0xce] = dsp[28:60]
        header[0x10e:0x12e] = dsp[28:60]
        body = bytearray()
        for offset in range(0, len(raw), 0x20000):
            channel = raw[offset:offset + 0x20000].ljust(0x20000, b'\0')
            body += channel + channel
        ymf = bytes(header + body)
        (folder / 'original.ymf').write_bytes(ymf)
        files.append(('ALL-356', 'ymf', ymf, 'Yuke YMF audio / stereo GC-ADPCM', 6000))
    clear_aax = folder / 'original-clear.aax'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i',
                    'sine=frequency=440:sample_rate=32000:duration=6', '-ac', '1',
                    '-c:a', 'aac', '-fflags', '+bitexact', '-flags:a', '+bitexact',
                    '-brand', 'aax ', '-f', 'mp4', str(clear_aax)], check=True)
    records = {}
    for issue, ext, content, container, duration in files:
        records[issue] = {
            'status': 'local_media', 'path': f'fixtures/audio/original.{ext}',
            'sha256': hashlib.sha256(content).hexdigest(), 'bytes': len(content),
            'license': 'CC0-1.0; original synthetic OpenPlayX regression fixture',
            'generator': 'build_rare_audio.py',
            'format_validation': container + '; generated from format structure, not an ffprobe result',
            'probe_method': 'generator structure; native playback validation recorded separately',
            'probe': {'format': {'format_name': container, 'duration': duration / 1000 if duration else None},
                      'streams': [{'codec_type': 'audio', 'codec_name': 'sid' if ext == 'sid' else 'pcm_s8' if ext in ('dsm', 'uni') else 'adpcm_adx' if ext == 'aax' else 'pcm_mulaw' if ext == 'nmf' else 'adpcm_thp'}]},
            'playback_expect': {'tone_hz': 440 if ext in ('dsp', 'hps', 'aax', 'nmf', 'ymf') else None,
                                'seek': ext != 'sid', 'play_to_end': ext != 'sid',
                                'duration_ms': duration},
            'notes': '原创合成样本；结构生成不代表现有播放内核支持。仅覆盖所注明变体。',
        }
        if ext in ('dsp', 'hps'):
            records[issue]['probe']['streams'][0].update(sample_rate='32000', channels=1)
            records[issue]['encoder'] = {'name': 'VGAudio', 'revision': args.vgaudio_revision,
                                         'license': 'MIT', 'url': 'https://github.com/Thealexbarney/VGAudio'}
        if ext == 'nmf':
            records[issue]['probe']['streams'][0].update(sample_rate='8000', channels=1)
            records[issue]['notes'] += ' NICE packet-stream，单音轨 G.711 mu-law；以 nmf_to_wav 的上游包解析器独立核对，不涵盖其他编码或多音轨。'
        if ext == 'ymf':
            records[issue]['probe']['streams'][0].update(sample_rate='32000', channels=2)
            records[issue]['source_url'] = 'https://github.com/vgmstream/vgmstream/blob/master/src/meta/ymf.c'
        inspected = subprocess.run(['ffprobe', '-v', 'error', '-show_format', '-show_streams',
                                    '-of', 'json', str(folder / f'original.{ext}')],
                                   capture_output=True, text=True)
        if inspected.returncode == 0:
            records[issue]['probe'] = json.loads(inspected.stdout)
            records[issue]['probe']['format'].pop('filename', None)
            records[issue]['probe_method'] = 'ffprobe'
        if ext == 'aax':
            records[issue]['notes'] += ' CRI AAX / UTF + ADX；不是 Audible AAX，不代表支持 Audible 或任何 DRM。'
            clear_probe = json.loads(subprocess.check_output(['ffprobe', '-v', 'error',
                '-show_format', '-show_streams', '-of', 'json', str(clear_aax)], text=True))
            clear_probe['format'].pop('filename', None)
            records[issue]['variants'] = [{
                'id_suffix': 'clear', 'path': 'fixtures/audio/original-clear.aax',
                'sha256': hashlib.sha256(clear_aax.read_bytes()).hexdigest(),
                'bytes': clear_aax.stat().st_size, 'probe': clear_probe,
                'playback_expect': {'tone_hz': 440, 'seek': True, 'duration_ms': 6000, 'play_to_end': True},
                'notes': '原创未加密 AAX-brand ISO BMFF / AAC；不是 Audible 服务下载文件，不代表 DRM 解密支持。',
            }]
    manifest = ROOT / 'rare-audio-manifest.json'
    # Preserve optional encoder records when regenerating only the builtin files.
    previous = json.loads(manifest.read_text()) if manifest.exists() else {}
    # A Kodi smart playlist is an XML query, never a standalone audio sample.
    reference = ROOT / 'fixtures' / 'reference' / 'original.xsp'
    reference.parent.mkdir(parents=True, exist_ok=True)
    reference.write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                         '<smartplaylist type="songs"><name>OpenPlayX original fixtures</name>'
                         '<match>all</match><rule field="filename" operator="contains">'
                         '<value>original</value></rule><order direction="ascending">title</order>'
                         '</smartplaylist>\n')
    records['ALL-355'] = {
        'status': 'scenario', 'path': 'fixtures/reference/original.xsp',
        'sha256': hashlib.sha256(reference.read_bytes()).hexdigest(),
        'bytes': reference.stat().st_size, 'license': 'CC0-1.0; original synthetic fixture',
        'generator': 'build_rare_audio.py',
        'source_url': 'https://kodi.wiki/view/Smart_playlists',
        'notes': '原创合法 XML 查询样本；需配套包含 original 文件名的音频媒体库。App 已实现本地 songs 规则子集、可见库查询及队列播放；仍不按普通音频纳入扫描或 pack 解码用例，实测见 RARE_AUDIO.md。',
    }
    cda = bytearray(44)
    cda[0:4] = b'RIFF'; cda[8:16] = b'CDDAfmt '
    struct.pack_into('<I', cda, 16, 24)
    # fmt payload: version, track, disc ID, start and duration in 75 Hz frames.
    struct.pack_into('<I', cda, 4, 36)
    struct.pack_into('<HH5I', cda, 20, 1, 3, 1234, 150, 450, 0, 0)
    cda_path = reference.with_name('original.cda'); cda_path.write_bytes(cda)
    records['ALL-361'] = {'status': 'scenario', 'path': 'fixtures/reference/original.cda',
        'bytes': 44, 'sha256': hashlib.sha256(cda).hexdigest(), 'generator': 'build_rare_audio.py',
        'license': 'CC0-1.0; original synthetic descriptor',
        'notes': '原创 RIFF/CDDA 音轨引用，仅用于解析与无光盘失败行为测试，不包含音频，不代表真实光驱验收。用户已同意先完成软件部分并保留设备验收。'}
    records['ALL-339'] = {
        'status': 'not_applicable',
        'source_url': 'https://adplug.github.io/download.html',
        'notes': '用户确认按不适用关闭：AdPlug 是播放库，支持 RAW/IMF/CMF 等具体格式，没有独立 .adplug 规范；调查依据保留于 RARE_AUDIO.md。',
    }
    previous.update(records)
    manifest.write_text(json.dumps(previous, ensure_ascii=False, indent=2) + '\n')
    primary_path = ROOT / 'manifest.json'
    if primary_path.exists():
        primary = json.loads(primary_path.read_text())
        for task in primary['tasks']:
            if task['issue'] in records:
                task.update(records[task['issue']])
        primary['counts'] = dict(collections.Counter(t['status'] for t in primary['tasks']))
        primary_path.write_text(json.dumps(primary, ensure_ascii=False, indent=2) + '\n')
        index = ['# OpenPlayX 测试素材索引（ALL-209）', '',
                 '152 项任务；本地文件状态表示素材可用，不表示 App 已完成播放验收。',
                 '各状态数量：' + json.dumps(primary['counts'], ensure_ascii=False), '',
                 '| Linear | 格式 | 状态 | 素材路径 / 来源 |', '|---|---|---|---|']
        for task in primary['tasks']:
            source = (task.get('path') or ', '.join('[' + f['filename'] + '](' + f['url'] + ')'
                      for f in task.get('files', [])) or
                      ('[' + task.get('sample_name', '待检索来源') + '](' + task['source_url'] + ')'
                       if task.get('source_url') else '待补'))
            index.append(f"| [{task['issue']}]({task['issue_url']}) | {task['category']} / {task['format']} | {task['status']} | {source} |")
        (ROOT / 'INDEX.md').write_text('\n'.join(index) + '\n')
    print(json.dumps({k: {'bytes': v['bytes'], 'sha256': v['sha256']} for k, v in records.items() if 'bytes' in v}, indent=2))


if __name__ == '__main__':
    main()
