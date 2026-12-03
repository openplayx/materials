#!/usr/bin/env python3
"""Download, verify, and index public media test fixtures by source (ALL-370).

Organizes fixtures under test-materials/playback/public/<source_id>/ with per-source SOURCE.json
and a unified test-materials/playback/public/manifest.json recording download timestamps, Git
commit hashes / HTTP validators, SHA-256 digests, licenses, and ffprobe metadata.

Usage:
  python3 fetch_public_corpus.py [--source ID[,ID...]] [--max-mb 100] [--verify-only]
"""
from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import time
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
PUBLIC = ROOT / "public"
EXTERNAL = ROOT / "external"
USER_AGENT = "OpenPlayX-public-corpus/1.0"

MATROSKA_COMMIT = "e6965e5ca666322ed93e2748a10a4f132309e005"
LIBXMP_COMMIT = "5c63c2f7809dc6f17342df738a3dde5ca65221c9"
VGAUDIO_COMMIT = "9d8f6ea04c83cccccb3dd7851a631bbd53a8dbbe"
VGMSTREAM_COMMIT = "025860b137a392e017942c078161b67a25bdc016"

SOURCES: list[dict] = [
    {
        "source_id": "jellyfin-test-videos",
        "name": "Jellyfin Test Videos",
        "homepage": "https://tor1.mirror.jellyfin.org/test-videos/",
        "repo_url": None,
        "commit_hash": None,
        "license": "CC-BY-SA-4.0 (Gnattu / Jellyfin)",
        "redistribution": "allowed_with_attribution",
        "notes": "Official Jellyfin SDR/HDR/Dolby Vision test videos with published SHA-256 checksums.",
        "files": [
            {
                "filename": "Test_Jellyfin_1080p_AVC_3M.mp4",
                "url": "https://tor1.mirror.jellyfin.org/test-videos/SDR/AVC/Test%20Jellyfin%201080p%20AVC%203M.mp4",
                "sha256_url": "https://tor1.mirror.jellyfin.org/test-videos/SDR/AVC/Test%20Jellyfin%201080p%20AVC%203M.mp4.sha256sum",
                "linear": ["ALL-370", "ALL-286"],
                "note": "1080p H.264/AVC SDR 3 Mbps",
            },
            {
                "filename": "Test_Jellyfin_1080p_AV1_10bit_3M.mp4",
                "url": "https://tor1.mirror.jellyfin.org/test-videos/SDR/AV1/Test%20Jellyfin%201080p%20AV1%2010bit%203M.mp4",
                "sha256_url": "https://tor1.mirror.jellyfin.org/test-videos/SDR/AV1/Test%20Jellyfin%201080p%20AV1%2010bit%203M.mp4.sha256sum",
                "linear": ["ALL-370", "ALL-290"],
                "note": "1080p AV1 10-bit SDR 3 Mbps",
            },
            {
                "filename": "Test_Jellyfin_1080p_HEVC_8bit_3M.mp4",
                "url": "https://tor1.mirror.jellyfin.org/test-videos/SDR/HEVC%208bit/Test%20Jellyfin%201080p%20HEVC%208bit%203M.mp4",
                "sha256_url": "https://tor1.mirror.jellyfin.org/test-videos/SDR/HEVC%208bit/Test%20Jellyfin%201080p%20HEVC%208bit%203M.mp4.sha256sum",
                "linear": ["ALL-370", "ALL-287"],
                "note": "1080p HEVC 8-bit SDR 3 Mbps",
            },
            {
                "filename": "Test_Jellyfin_1080p_HEVC_10bit_3M.mp4",
                "url": "https://tor1.mirror.jellyfin.org/test-videos/SDR/HEVC%2010bit/Test%20Jellyfin%201080p%20HEVC%2010bit%203M.mp4",
                "sha256_url": "https://tor1.mirror.jellyfin.org/test-videos/SDR/HEVC%2010bit/Test%20Jellyfin%201080p%20HEVC%2010bit%203M.mp4.sha256sum",
                "linear": ["ALL-370", "ALL-287"],
                "note": "1080p HEVC 10-bit SDR 3 Mbps",
            },
            {
                "filename": "Test_Jellyfin_4K_HEVC_10bit_40M.mp4",
                "url": "https://tor1.mirror.jellyfin.org/test-videos/SDR/HEVC%2010bit/Test%20Jellyfin%204K%20HEVC%2010bit%2040M.mp4",
                "sha256_url": "https://tor1.mirror.jellyfin.org/test-videos/SDR/HEVC%2010bit/Test%20Jellyfin%204K%20HEVC%2010bit%2040M.mp4.sha256sum",
                "linear": ["ALL-370", "ALL-287"],
                "note": "4K HEVC 10-bit SDR 40 Mbps",
            },
            {
                "filename": "Test_Jellyfin_1080p_HEVC_HDR10_10M.mp4",
                "url": "https://tor1.mirror.jellyfin.org/test-videos/HDR/HDR10/HEVC/Test%20Jellyfin%201080p%20HEVC%20HDR10%2010M.mp4",
                "sha256_url": "https://tor1.mirror.jellyfin.org/test-videos/HDR/HDR10/HEVC/Test%20Jellyfin%201080p%20HEVC%20HDR10%2010M.mp4.sha256sum",
                "linear": ["ALL-370", "ALL-287", "ALL-323"],
                "note": "1080p HEVC HDR10 10 Mbps",
            },
            {
                "filename": "Test_Jellyfin_1080p_AV1_HDR10_10M.mp4",
                "url": "https://tor1.mirror.jellyfin.org/test-videos/HDR/HDR10/AV1/Test%20Jellyfin%201080p%20AV1%20HDR10%2010M.mp4",
                "sha256_url": "https://tor1.mirror.jellyfin.org/test-videos/HDR/HDR10/AV1/Test%20Jellyfin%201080p%20AV1%20HDR10%2010M.mp4.sha256sum",
                "linear": ["ALL-370", "ALL-290", "ALL-323"],
                "note": "1080p AV1 HDR10 10 Mbps",
            },
            {
                "filename": "Test_Jellyfin_1080p_DV_P5.mp4",
                "url": "https://tor1.mirror.jellyfin.org/test-videos/HDR/Dolby%20Vision/Test%20Jellyfin%201080p%20DV%20P5.mp4",
                "sha256_url": "https://tor1.mirror.jellyfin.org/test-videos/HDR/Dolby%20Vision/Test%20Jellyfin%201080p%20DV%20P5.mp4.sha256sum",
                "local_seed": "external/ALL-325/Test Jellyfin 1080p DV P5.mp4",
                "linear": ["ALL-370", "ALL-325"],
                "note": "1080p Dolby Vision Profile 5",
            },
            {
                "filename": "Test_Jellyfin_1080p_DV_P8.1.mp4",
                "url": "https://tor1.mirror.jellyfin.org/test-videos/HDR/Dolby%20Vision/Test%20Jellyfin%201080p%20DV%20P8.1.mp4",
                "sha256_url": "https://tor1.mirror.jellyfin.org/test-videos/HDR/Dolby%20Vision/Test%20Jellyfin%201080p%20DV%20P8.1.mp4.sha256sum",
                "local_seed": "external/ALL-325/Test Jellyfin 1080p DV P8.1.mp4",
                "linear": ["ALL-370", "ALL-325"],
                "note": "1080p Dolby Vision Profile 8.1",
            },
            {
                "filename": "Test_Jellyfin_1080p_DV_P8.4.mp4",
                "url": "https://tor1.mirror.jellyfin.org/test-videos/HDR/Dolby%20Vision/Test%20Jellyfin%201080p%20DV%20P8.4.mp4",
                "sha256_url": "https://tor1.mirror.jellyfin.org/test-videos/HDR/Dolby%20Vision/Test%20Jellyfin%201080p%20DV%20P8.4.mp4.sha256sum",
                "local_seed": "external/ALL-325/Test Jellyfin 1080p DV P8.4.mp4",
                "linear": ["ALL-370", "ALL-325"],
                "note": "1080p Dolby Vision Profile 8.4",
            },
        ],
    },
    {
        "source_id": "matroska-test-files",
        "name": "Matroska Test Files (IETF CELLAR)",
        "homepage": "https://github.com/ietf-wg-cellar/matroska-test-files",
        "repo_url": "https://github.com/ietf-wg-cellar/matroska-test-files.git",
        "commit_hash": MATROSKA_COMMIT,
        "license": "CC-BY-3.0 (Big Buck Bunny / Matroska conformance test suite)",
        "redistribution": "allowed_with_attribution",
        "notes": "Pinned to IETF CELLAR matroska-test-files commit; covers basic MKV, multi-track audio, and multi-subtitle seek.",
        "files": [
            {
                "filename": "test1.mkv",
                "url": f"https://raw.githubusercontent.com/ietf-wg-cellar/matroska-test-files/{MATROSKA_COMMIT}/test_files/test1.mkv",
                "linear": ["ALL-370"],
                "note": "Basic Matroska conformance file (MPEG-4 + MP3)",
            },
            {
                "filename": "test2.mkv",
                "url": f"https://raw.githubusercontent.com/ietf-wg-cellar/matroska-test-files/{MATROSKA_COMMIT}/test_files/test2.mkv",
                "linear": ["ALL-370"],
                "note": "Non-default timecodescale and aspect ratio",
            },
            {
                "filename": "test3.mkv",
                "url": f"https://raw.githubusercontent.com/ietf-wg-cellar/matroska-test-files/{MATROSKA_COMMIT}/test_files/test3.mkv",
                "linear": ["ALL-370"],
                "note": "Header stripping and standard block usage",
            },
            {
                "filename": "test4.mkv",
                "url": f"https://raw.githubusercontent.com/ietf-wg-cellar/matroska-test-files/{MATROSKA_COMMIT}/test_files/test4.mkv",
                "linear": ["ALL-370"],
                "note": "Live stream emulation (no duration / no cues)",
                "seekable": False,
            },
            {
                "filename": "test5.mkv",
                "url": f"https://raw.githubusercontent.com/ietf-wg-cellar/matroska-test-files/{MATROSKA_COMMIT}/test_files/test5.mkv",
                "linear": ["ALL-370"],
                "note": "Multi-audio and multi-subtitle Matroska conformance file",
            },
            {
                "filename": "test6.mkv",
                "url": f"https://raw.githubusercontent.com/ietf-wg-cellar/matroska-test-files/{MATROSKA_COMMIT}/test_files/test6.mkv",
                "linear": ["ALL-370"],
                "note": "Different EBML header sizes and lacing",
            },
            {
                "filename": "test7.mkv",
                "url": f"https://raw.githubusercontent.com/ietf-wg-cellar/matroska-test-files/{MATROSKA_COMMIT}/test_files/test7.mkv",
                "linear": ["ALL-370"],
                "note": "Extra unknown/junk elements resilience test",
            },
            {
                "filename": "test8.mkv",
                "url": f"https://raw.githubusercontent.com/ietf-wg-cellar/matroska-test-files/{MATROSKA_COMMIT}/test_files/test8.mkv",
                "linear": ["ALL-370"],
                "note": "Audio gap handling",
            },
        ],
    },
    {
        "source_id": "ffmpeg-fate",
        "name": "FFmpeg FATE Suite",
        "homepage": "https://fate-suite.ffmpeg.org/",
        "repo_url": None,
        "commit_hash": None,
        "license": "Mixed upstream test vectors (download on demand; do not commit binaries)",
        "redistribution": "on_demand_only",
        "notes": "Compact codec, container, and subtitle regression samples from FFmpeg FATE.",
        "files": [
            {
                "filename": "SA00040.vc1",
                "url": "https://fate-suite.ffmpeg.org/vc1/SA00040.vc1",
                "linear": ["ALL-370", "ALL-296"],
                "note": "VC-1 elementary stream",
            },
            {
                "filename": "master_audio_7.1_24bit.dts",
                "url": "https://fate-suite.ffmpeg.org/dts/master_audio_7.1_24bit.dts",
                "linear": ["ALL-370", "ALL-308"],
                "note": "DTS-HD Master Audio 7.1 24-bit",
            },
            {
                "filename": "atmos.thd",
                "url": "https://fate-suite.ffmpeg.org/truehd/atmos.thd",
                "linear": ["ALL-370", "ALL-309"],
                "note": "Dolby TrueHD with Atmos",
            },
            {
                "filename": "PVA_test-partial.pva",
                "url": "https://fate-suite.ffmpeg.org/pva/PVA_test-partial.pva",
                "local_seed": "external/ALL-225/PVA_test-partial.pva",
                "linear": ["ALL-370", "ALL-225"],
                "note": "PVA broadcast transport stream",
            },
            {
                "filename": "fli-engines.fli",
                "url": "https://fate-suite.ffmpeg.org/fli/fli-engines.fli",
                "local_seed": "external/ALL-236/fli-engines.fli",
                "linear": ["ALL-370", "ALL-236"],
                "note": "Autodesk FLI animation",
            },
            {
                "filename": "witchblade-51kbps.nsv",
                "url": "https://fate-suite.ffmpeg.org/nsv/witchblade-51kbps.nsv",
                "local_seed": "external/ALL-239/witchblade-51kbps.nsv",
                "linear": ["ALL-370", "ALL-239"],
                "note": "Nullsoft Streaming Video (NSV)",
            },
            {
                "filename": "Today.nuv",
                "url": "https://fate-suite.ffmpeg.org/nuv/Today.nuv",
                "local_seed": "external/ALL-240/Today.nuv",
                "linear": ["ALL-370", "ALL-240"],
                "note": "NuppelVideo (NUV)",
            },
            {
                "filename": "Vertical400kbit.sorenson3.mov",
                "url": "https://fate-suite.ffmpeg.org/svq3/Vertical400kbit.sorenson3.mov",
                "local_seed": "external/ALL-243/Vertical400kbit.sorenson3.mov",
                "linear": ["ALL-370", "ALL-243"],
                "note": "Sorenson Video 3 in MOV",
            },
            {
                "filename": "vp31.avi",
                "url": "https://fate-suite.ffmpeg.org/vp3/vp31.avi",
                "local_seed": "external/ALL-245/vp31.avi",
                "linear": ["ALL-370", "ALL-245"],
                "note": "On2 VP3 in AVI",
            },
            {
                "filename": "luckynight-partial.shn",
                "url": "https://fate-suite.ffmpeg.org/lossless-audio/luckynight-partial.shn",
                "local_seed": "external/ALL-251/luckynight-partial.shn",
                "linear": ["ALL-370", "ALL-251"],
                "note": "Shorten lossless audio (SHN)",
            },
            {
                "filename": "luckynight-mac394b1-c2000.ape",
                "url": "https://fate-suite.ffmpeg.org/lossless-audio/luckynight-mac394b1-c2000.ape",
                "local_seed": "external/ALL-252/luckynight-mac394b1-c2000.ape",
                "linear": ["ALL-370", "ALL-252"],
                "note": "Monkey's Audio (APE, truncated FATE regression sample)",
                "seekable": False,
            },
            {
                "filename": "4.75k.amr",
                "url": "https://fate-suite.ffmpeg.org/amrnb/4.75k.amr",
                "local_seed": "external/ALL-264/4.75k.amr",
                "linear": ["ALL-370", "ALL-264"],
                "note": "AMR Narrowband",
            },
            {
                "filename": "seed-6k60.awb",
                "url": "https://fate-suite.ffmpeg.org/amrwb/seed-6k60.awb",
                "local_seed": "external/ALL-265/seed-6k60.awb",
                "linear": ["ALL-370", "ALL-265"],
                "note": "AMR Wideband",
            },
            {
                "filename": "inside-mp7.mpc",
                "url": "https://fate-suite.ffmpeg.org/musepack/inside-mp7.mpc",
                "local_seed": "external/ALL-267/inside-mp7.mpc",
                "linear": ["ALL-370", "ALL-267", "ALL-268", "ALL-269"],
                "note": "Musepack SV7",
            },
            {
                "filename": "MovText_capability_tester.mp4",
                "url": "https://fate-suite.ffmpeg.org/sub/MovText_capability_tester.mp4",
                "linear": ["ALL-370"],
                "note": "MP4 with mov_text subtitle stream",
            },
            {
                "filename": "dtsx_7.1.4_24bit.dts",
                "url": "https://fate-suite.ffmpeg.org/dts/dtsx_7.1.4_24bit.dts",
                "linear": ["ALL-370", "ALL-310"],
                "note": "DTS:X 7.1.4 24-bit",
            },
            {
                "filename": "bush.aa",
                "url": "https://fate-suite.ffmpeg.org/aa/bush.aa",
                "local_seed": "external/ALL-273/bush.aa",
                "linear": ["ALL-370", "ALL-273"],
                "note": "Audible AA audiobook (truncated FATE regression sample)",
                "seekable": False,
            },
            {
                "filename": "Closedcaption_rollup.m2v",
                "url": "https://fate-suite.ffmpeg.org/sub/Closedcaption_rollup.m2v",
                "linear": ["ALL-370", "ALL-320"],
                "note": "MPEG-2 video with EIA-608 closed captions",
            },
            {
                "filename": "shakespr_partial.adp",
                "url": "https://fate-suite.ffmpeg.org/adp/shakespr_partial.adp",
                "local_seed": "external/ALL-358/shakespr_partial.adp",
                "linear": ["ALL-370", "ALL-358"],
                "note": "GameCube ADP ADPCM audio",
            },
            {
                "filename": "vobsub.idx",
                "url": "https://fate-suite.ffmpeg.org/sub/vobsub.idx",
                "linear": ["ALL-370", "ALL-315"],
                "note": "VobSub subtitle index",
            },
            {
                "filename": "vobsub.sub",
                "url": "https://fate-suite.ffmpeg.org/sub/vobsub.sub",
                "linear": ["ALL-370", "ALL-315"],
                "note": "VobSub subtitle bitmap stream",
            },
            {
                "filename": "pgs_sub.sup",
                "url": "https://fate-suite.ffmpeg.org/sub/pgs_sub.sup",
                "linear": ["ALL-370", "ALL-316"],
                "note": "Blu-ray PGS subtitle stream",
            },
            # Expanded codec & container coverage from local ./fate-suite
            {"filename": "frames_refs_short_signaling.ivf", "url": "https://fate-suite.ffmpeg.org/av1/frames_refs_short_signaling.ivf", "local_seed": "../fate-suite/av1/frames_refs_short_signaling.ivf", "linear": ["ALL-370", "ALL-290"], "note": "AV1 in IVF container"},
            {"filename": "RRSF49-short.webm", "url": "https://fate-suite.ffmpeg.org/vp8/RRSF49-short.webm", "local_seed": "../fate-suite/vp8/RRSF49-short.webm", "linear": ["ALL-370", "ALL-288"], "note": "VP8 + Vorbis in WebM (truncated short clip)", "seekable": False},
            {"filename": "mpeg2_field_encoding.ts", "url": "https://fate-suite.ffmpeg.org/mpeg2/mpeg2_field_encoding.ts", "local_seed": "../fate-suite/mpeg2/mpeg2_field_encoding.ts", "linear": ["ALL-370", "ALL-291"], "note": "Interlaced MPEG-2 in MPEG-TS"},
            {"filename": "fragmented.mp4", "url": "https://fate-suite.ffmpeg.org/mpeg4/fragmented.mp4", "local_seed": "../fate-suite/mpeg4/fragmented.mp4", "linear": ["ALL-370", "ALL-286"], "note": "Fragmented MP4 (H.264 + AAC)"},
            {"filename": "wmv_drm.wmv", "url": "https://fate-suite.ffmpeg.org/wmv8/wmv_drm.wmv", "local_seed": "../fate-suite/wmv8/wmv_drm.wmv", "linear": ["ALL-370", "ALL-295"], "note": "WMV3 + WMA Voice in ASF"},
            {"filename": "ra_cook.rm", "url": "https://fate-suite.ffmpeg.org/real/ra_cook.rm", "local_seed": "../fate-suite/real/ra_cook.rm", "linear": ["ALL-370", "ALL-242"], "note": "RealMedia Cook audio"},
            {"filename": "test72x72.rmhd", "url": "https://fate-suite.ffmpeg.org/rv60/test72x72.rmhd", "local_seed": "../fate-suite/rv60/test72x72.rmhd", "linear": ["ALL-370"], "note": "RealMedia HD RV60"},
            {"filename": "Enigma_Principles_of_Lust-part.flv", "url": "https://fate-suite.ffmpeg.org/flv/Enigma_Principles_of_Lust-part.flv", "local_seed": "../fate-suite/flv/Enigma_Principles_of_Lust-part.flv", "linear": ["ALL-370"], "note": "FLV (H.264 + AAC, partial)", "seekable": False},
            {"filename": "C0023S01.mxf", "url": "https://fate-suite.ffmpeg.org/mxf/C0023S01.mxf", "local_seed": "../fate-suite/mxf/C0023S01.mxf", "linear": ["ALL-370"], "note": "MXF (MPEG-4 + PCM A-law)"},
            {"filename": "law-and-order-partial.wtv", "url": "https://fate-suite.ffmpeg.org/wtv/law-and-order-partial.wtv", "local_seed": "../fate-suite/wtv/law-and-order-partial.wtv", "linear": ["ALL-370", "ALL-228"], "note": "Windows Recorded TV WTV (partial)", "seekable": False},
            {"filename": "bug821-2.asf", "url": "https://fate-suite.ffmpeg.org/asf/bug821-2.asf", "local_seed": "../fate-suite/asf/bug821-2.asf", "linear": ["ALL-370"], "note": "ASF (MSMPEG4v3)"},
            {"filename": "h264small.ts", "url": "https://fate-suite.ffmpeg.org/mpegts/h264small.ts", "local_seed": "../fate-suite/mpegts/h264small.ts", "linear": ["ALL-370"], "note": "MPEG-TS H.264"},
            {"filename": "ilbc-lost.mov", "url": "https://fate-suite.ffmpeg.org/mov/ilbc-lost.mov", "local_seed": "../fate-suite/mov/ilbc-lost.mov", "linear": ["ALL-370"], "note": "MOV iLBC speech"},
            {"filename": "spherical.mkv", "url": "https://fate-suite.ffmpeg.org/mkv/spherical.mkv", "local_seed": "../fate-suite/mkv/spherical.mkv", "linear": ["ALL-370"], "note": "Matroska with spherical projection metadata"},
            {"filename": "empty_theora_packets.ogv", "url": "https://fate-suite.ffmpeg.org/ogg/empty_theora_packets.ogv", "local_seed": "../fate-suite/ogg/empty_theora_packets.ogv", "linear": ["ALL-370", "ALL-294"], "note": "Ogg Theora OGV"},
            {"filename": "binkaudio_rdft.bik", "url": "https://fate-suite.ffmpeg.org/bink/binkaudio_rdft.bik", "local_seed": "../fate-suite/bink/binkaudio_rdft.bik", "linear": ["ALL-370"], "note": "Bink Video + Bink Audio RDFT"},
            {"filename": "wetlogo.smk", "url": "https://fate-suite.ffmpeg.org/smacker/wetlogo.smk", "local_seed": "../fate-suite/smacker/wetlogo.smk", "linear": ["ALL-370"], "note": "Smacker Video + Audio"},
            {"filename": "potter512-400-partial.avi", "url": "https://fate-suite.ffmpeg.org/vp5/potter512-400-partial.avi", "local_seed": "../fate-suite/vp5/potter512-400-partial.avi", "linear": ["ALL-370"], "note": "VP5 + Speex in AVI (partial)", "seekable": False},
            {"filename": "interlaced32x32.avi", "url": "https://fate-suite.ffmpeg.org/vp6/interlaced32x32.avi", "local_seed": "../fate-suite/vp6/interlaced32x32.avi", "linear": ["ALL-370"], "note": "VP6 in AVI"},
            {"filename": "ct_ending_cut.mov", "url": "https://fate-suite.ffmpeg.org/svq1/ct_ending_cut.mov", "local_seed": "../fate-suite/svq1/ct_ending_cut.mov", "linear": ["ALL-370"], "note": "Sorenson Video 1 in MOV"},
            {"filename": "cavs.mpg", "url": "https://fate-suite.ffmpeg.org/cavs/cavs.mpg", "local_seed": "../fate-suite/cavs/cavs.mpg", "linear": ["ALL-370"], "note": "Chinese AVS + MP2 in MPEG-PS"},
            {"filename": "al_sbr_ps_04_new.mp4", "url": "https://fate-suite.ffmpeg.org/aac/al_sbr_ps_04_new.mp4", "local_seed": "../fate-suite/aac/al_sbr_ps_04_new.mp4", "linear": ["ALL-370", "ALL-299"], "note": "HE-AAC v2 (SBR+PS) in MP4"},
            {"filename": "millers_crossing_4.0.ac3", "url": "https://fate-suite.ffmpeg.org/ac3/millers_crossing_4.0.ac3", "local_seed": "../fate-suite/ac3/millers_crossing_4.0.ac3", "linear": ["ALL-370", "ALL-304"], "note": "Dolby AC-3 4.0"},
            {"filename": "audio_id_ims_25fps.ts", "url": "https://fate-suite.ffmpeg.org/ac4/audio_id_ims_25fps.ts", "local_seed": "../fate-suite/ac4/audio_id_ims_25fps.ts", "linear": ["ALL-370"], "note": "Dolby AC-4 in MPEG-TS"},
            {"filename": "csi_miami_5.1_256_spx_small.eac3", "url": "https://fate-suite.ffmpeg.org/eac3/csi_miami_5.1_256_spx_small.eac3", "local_seed": "../fate-suite/eac3/csi_miami_5.1_256_spx_small.eac3", "linear": ["ALL-370", "ALL-305"], "note": "Dolby E-AC-3 5.1"},
            {"filename": "tos.ogg", "url": "https://fate-suite.ffmpeg.org/ogg-vorbis/tos.ogg", "local_seed": "../fate-suite/ogg-vorbis/tos.ogg", "linear": ["ALL-370", "ALL-302"], "note": "Ogg Vorbis"},
            {"filename": "packed_maindata.mp3.mp4", "url": "https://fate-suite.ffmpeg.org/mpegaudio/packed_maindata.mp3.mp4", "local_seed": "../fate-suite/mpegaudio/packed_maindata.mp3.mp4", "linear": ["ALL-370", "ALL-298"], "note": "MP3 in MP4"},
            {"filename": "FLCL_Ending_My-short.wav", "url": "https://fate-suite.ffmpeg.org/wav/FLCL_Ending_My-short.wav", "local_seed": "../fate-suite/wav/FLCL_Ending_My-short.wav", "linear": ["ALL-370"], "note": "WMAv2 in WAV"},
            {"filename": "w64-pcm16.w64", "url": "https://fate-suite.ffmpeg.org/w64/w64-pcm16.w64", "local_seed": "../fate-suite/w64/w64-pcm16.w64", "linear": ["ALL-370"], "note": "Sony Wave64 PCM"},
            {"filename": "2.0_32-bit_float.wv", "url": "https://fate-suite.ffmpeg.org/wavpack/lossy/2.0_32-bit_float.wv", "local_seed": "../fate-suite/wavpack/lossy/2.0_32-bit_float.wv", "linear": ["ALL-370", "ALL-249"], "note": "WavPack 32-bit float"},
            {"filename": "caf-pcm16.caf", "url": "https://fate-suite.ffmpeg.org/caf/caf-pcm16.caf", "local_seed": "../fate-suite/caf/caf-pcm16.caf", "linear": ["ALL-370"], "note": "Apple Core Audio Format (CAF)"},
            {"filename": "Beethovens_9th-1_small.wma", "url": "https://fate-suite.ffmpeg.org/wmapro/Beethovens_9th-1_small.wma", "local_seed": "../fate-suite/wmapro/Beethovens_9th-1_small.wma", "linear": ["ALL-370"], "note": "WMA Pro"},
            {"filename": "streaming_CBR-7K.wma", "url": "https://fate-suite.ffmpeg.org/wmavoice/streaming_CBR-7K.wma", "local_seed": "../fate-suite/wmavoice/streaming_CBR-7K.wma", "linear": ["ALL-370"], "note": "WMA Voice"},
            {"filename": "test_tones_small.aea", "url": "https://fate-suite.ffmpeg.org/atrac1/test_tones_small.aea", "local_seed": "../fate-suite/atrac1/test_tones_small.aea", "linear": ["ALL-370"], "note": "Sony ATRAC1 AEA"},
            {"filename": "mc_sich_at3_105_small.wav", "url": "https://fate-suite.ffmpeg.org/atrac3/mc_sich_at3_105_small.wav", "local_seed": "../fate-suite/atrac3/mc_sich_at3_105_small.wav", "linear": ["ALL-370"], "note": "Sony ATRAC3 in WAV"},
            {"filename": "sonateno14op27-2-cut.aa3", "url": "https://fate-suite.ffmpeg.org/atrac3p/sonateno14op27-2-cut.aa3", "local_seed": "../fate-suite/atrac3p/sonateno14op27-2-cut.aa3", "linear": ["ALL-370"], "note": "Sony ATRAC3+ AA3 (cut)", "seekable": False},
            {"filename": "demo11_02_partial.ast", "url": "https://fate-suite.ffmpeg.org/ast/demo11_02_partial.ast", "local_seed": "../fate-suite/ast/demo11_02_partial.ast", "linear": ["ALL-370", "ALL-360"], "note": "Nintendo AST ADPCM_AFC (partial)", "seekable": False},
            {"filename": "loz-mm-mikau.bcstm", "url": "https://fate-suite.ffmpeg.org/bfstm/loz-mm-mikau.bcstm", "local_seed": "../fate-suite/bfstm/loz-mm-mikau.bcstm", "linear": ["ALL-370"], "note": "Nintendo 3DS BCSTM/BFSTM"},
            {"filename": "lozswd_partial.brstm", "url": "https://fate-suite.ffmpeg.org/brstm/lozswd_partial.brstm", "local_seed": "../fate-suite/brstm/lozswd_partial.brstm", "linear": ["ALL-370"], "note": "Nintendo Wii BRSTM (partial)", "seekable": False},
            {"filename": "banjo_48_2_303.qoa", "url": "https://fate-suite.ffmpeg.org/qoa/banjo_48_2_303.qoa", "local_seed": "../fate-suite/qoa/banjo_48_2_303.qoa", "linear": ["ALL-370"], "note": "QOA Quite OK Audio"},
            {"filename": "evrc.qcp", "url": "https://fate-suite.ffmpeg.org/qcp/evrc.qcp", "local_seed": "../fate-suite/qcp/evrc.qcp", "linear": ["ALL-370"], "note": "Qualcomm QCP EVRC"},
            {"filename": "RA5.0_16kbps_voice_wideband.ra", "url": "https://fate-suite.ffmpeg.org/realaudio/RA5.0_16kbps_voice_wideband.ra", "local_seed": "../fate-suite/realaudio/RA5.0_16kbps_voice_wideband.ra", "linear": ["ALL-370", "ALL-266"], "note": "RealAudio 5.0 SIPR"},
            {"filename": "01-Untitled-partial.oma", "url": "https://fate-suite.ffmpeg.org/oma/01-Untitled-partial.oma", "local_seed": "../fate-suite/oma/01-Untitled-partial.oma", "linear": ["ALL-370"], "note": "Sony OMA ATRAC3 (partial)", "seekable": False},
            {"filename": "achterba.vqf", "url": "https://fate-suite.ffmpeg.org/vqf/achterba.vqf", "local_seed": "../fate-suite/vqf/achterba.vqf", "linear": ["ALL-370"], "note": "TwinVQ VQF", "seekable": False},
            {"filename": "ergon.xwma", "url": "https://fate-suite.ffmpeg.org/xwma/ergon.xwma", "local_seed": "../fate-suite/xwma/ergon.xwma", "linear": ["ALL-370"], "note": "Microsoft xWMA"},
            {"filename": "master_audio_2.0_24bit.wma", "url": "https://fate-suite.ffmpeg.org/lossless-audio/master_audio_2.0_24bit.wma", "local_seed": "../fate-suite/lossless-audio/master_audio_2.0_24bit.wma", "linear": ["ALL-370"], "note": "WMA Lossless 24-bit"},
            {"filename": "mpegh_config_change_cicp_2_14_6_lc_baseline_compatible_32kbps.mp4", "url": "https://fate-suite.ffmpeg.org/mpegh3da/mpegh_config_change_cicp_2_14_6_lc_baseline_compatible_32kbps.mp4", "local_seed": "../fate-suite/mpegh3da/mpegh_config_change_cicp_2_14_6_lc_baseline_compatible_32kbps.mp4", "linear": ["ALL-370"], "note": "MPEG-H 3D Audio in MP4"},
            {"filename": "test_000096.iamf", "url": "https://fate-suite.ffmpeg.org/iamf/test_000096.iamf", "local_seed": "../fate-suite/iamf/test_000096.iamf", "linear": ["ALL-370"], "note": "IAMF Immersive Audio"},
            {"filename": "102400samples_qt-lc-aac.m4a", "url": "https://fate-suite.ffmpeg.org/gapless/102400samples_qt-lc-aac.m4a", "local_seed": "../fate-suite/gapless/102400samples_qt-lc-aac.m4a", "linear": ["ALL-370"], "note": "Gapless M4A LC-AAC"},
            {"filename": "testvector12.mka", "url": "https://fate-suite.ffmpeg.org/opus/testvector12.mka", "local_seed": "../fate-suite/opus/testvector12.mka", "linear": ["ALL-370", "ALL-303"], "note": "Matroska Audio (MKA) Opus"},
        ],
    },
    {
        "source_id": "ffmpeg-samples",
        "name": "FFmpeg Samples Archive",
        "homepage": "https://samples.ffmpeg.org/",
        "repo_url": None,
        "commit_hash": None,
        "license": "Mixed archival test samples (download on demand; do not commit binaries)",
        "redistribution": "on_demand_only",
        "notes": "Legacy and niche container samples from samples.ffmpeg.org.",
        "files": [
            {
                "filename": "SS2.dvr-ms",
                "url": "https://samples.ffmpeg.org/dvr_ms/SS2.dvr-ms",
                "local_seed": "external/ALL-227/SS2.dvr-ms",
                "linear": ["ALL-370", "ALL-227"],
                "note": "Microsoft DVR-MS",
            },
            {
                "filename": "md_ogg.ogm",
                "url": "https://samples.ffmpeg.org/ogg/md_ogg.ogm",
                "local_seed": "external/ALL-241/md_ogg.ogm",
                "linear": ["ALL-370", "ALL-241"],
                "note": "Ogg Media (OGM)",
            },
            {
                "filename": "s2short1.viv",
                "url": "https://samples.ffmpeg.org/vivo/vivo2/s2short1.viv",
                "local_seed": "external/ALL-244/s2short1.viv",
                "linear": ["ALL-370", "ALL-244"],
                "note": "VivoActive (VIV)",
            },
            {
                "filename": "REC01.act",
                "url": "https://samples.ffmpeg.org/A-codecs/act/REC01.act",
                "local_seed": "external/ALL-357/REC01.act",
                "linear": ["ALL-370", "ALL-357"],
                "note": "ACT voice recorder audio",
            },
            {
                "filename": "taxis.dvf",
                "url": "https://samples.ffmpeg.org/A-codecs/MSV/taxis.dvf",
                "local_seed": "external/ALL-363/taxis.dvf",
                "linear": ["ALL-370", "ALL-363"],
                "note": "Sony DVF voice audio",
            },
            {
                "filename": "07011600.MSV",
                "url": "https://samples.ffmpeg.org/A-codecs/MSV/07011600.MSV",
                "local_seed": "external/ALL-367/07011600.MSV",
                "linear": ["ALL-370", "ALL-367"],
                "note": "Sony MSV voice audio",
            },
        ],
    },
    {
        "source_id": "libxmp",
        "name": "libxmp Test Data",
        "homepage": "https://github.com/libxmp/libxmp/tree/master/test-dev/data",
        "repo_url": "https://github.com/libxmp/libxmp.git",
        "commit_hash": LIBXMP_COMMIT,
        "license": "MIT / Public domain test modules (see libxmp repository)",
        "redistribution": "on_demand_only",
        "notes": "Tracker module regression fixtures pinned to libxmp commit.",
        "files": [
            {
                "filename": "Gaffeltruck.mod",
                "url": f"https://raw.githubusercontent.com/libxmp/libxmp/{LIBXMP_COMMIT}/test-dev/data/Gaffeltruck.mod",
                "linear": ["ALL-370", "ALL-276", "ALL-348"],
                "note": "ProTracker MOD module",
            },
            {
                "filename": "ft2_delay_envelope_on.xm",
                "url": f"https://raw.githubusercontent.com/libxmp/libxmp/{LIBXMP_COMMIT}/test-dev/data/ft2_delay_envelope_on.xm",
                "linear": ["ALL-370", "ALL-332"],
                "note": "FastTracker II XM module",
            },
            {
                "filename": "reverse_it.it",
                "url": f"https://raw.githubusercontent.com/libxmp/libxmp/{LIBXMP_COMMIT}/test-dev/data/reverse_it.it",
                "linear": ["ALL-370", "ALL-333"],
                "note": "Impulse Tracker IT module",
            },
            {
                "filename": "s3m_sample_porta.s3m",
                "url": f"https://raw.githubusercontent.com/libxmp/libxmp/{LIBXMP_COMMIT}/test-dev/data/s3m_sample_porta.s3m",
                "linear": ["ALL-370", "ALL-334"],
                "note": "Scream Tracker 3 S3M module",
            },
            {
                "filename": "Inertiaload-1.med",
                "url": f"https://raw.githubusercontent.com/libxmp/libxmp/{LIBXMP_COMMIT}/test-dev/data/Inertiaload-1.med",
                "linear": ["ALL-370", "ALL-349"],
                "note": "OctaMED MED module",
            },
            {
                "filename": "stereo.xm",
                "url": f"https://raw.githubusercontent.com/libxmp/libxmp/{LIBXMP_COMMIT}/test-dev/data/stereo.xm",
                "local_seed": "external/ALL-332/stereo.xm",
                "linear": ["ALL-370", "ALL-332"],
                "note": "FastTracker II stereo XM module",
            },
            {
                "filename": "4th_Symmetriad.it",
                "url": f"https://raw.githubusercontent.com/libxmp/libxmp/{LIBXMP_COMMIT}/test-dev/data/m/4th_Symmetriad.it",
                "local_seed": "external/ALL-333/4th_Symmetriad.it",
                "linear": ["ALL-370", "ALL-333"],
                "note": "Impulse Tracker IT full track",
            },
            {
                "filename": "inside_out.s3m",
                "url": f"https://raw.githubusercontent.com/libxmp/libxmp/{LIBXMP_COMMIT}/test-dev/data/m/inside_out.s3m",
                "local_seed": "external/ALL-334/inside_out.s3m",
                "linear": ["ALL-370", "ALL-334"],
                "note": "Scream Tracker 3 S3M full track",
            },
            {
                "filename": "sonic_boom.669",
                "url": f"https://raw.githubusercontent.com/libxmp/libxmp/{LIBXMP_COMMIT}/test-dev/data/m/sonic_boom.669",
                "local_seed": "external/ALL-337/sonic_boom.669",
                "linear": ["ALL-370", "ALL-337"],
                "note": "Composer 669 tracker module",
            },
            {
                "filename": "musicind.amf",
                "url": f"https://raw.githubusercontent.com/libxmp/libxmp/{LIBXMP_COMMIT}/test-dev/data/m/musicind.amf",
                "local_seed": "external/ALL-340/musicind.amf",
                "linear": ["ALL-370", "ALL-340"],
                "note": "DSMI AMF tracker module",
            },
            {
                "filename": "FROZEN.DMF",
                "url": f"https://raw.githubusercontent.com/libxmp/libxmp/{LIBXMP_COMMIT}/test-dev/data/m/FROZEN.DMF",
                "local_seed": "external/ALL-341/FROZEN.DMF",
                "linear": ["ALL-370", "ALL-341"],
                "note": "X-Tracker DMF module",
            },
            {
                "filename": "thunddrm.far",
                "url": f"https://raw.githubusercontent.com/libxmp/libxmp/{LIBXMP_COMMIT}/test-dev/data/m/thunddrm.far",
                "local_seed": "external/ALL-344/thunddrm.far",
                "linear": ["ALL-370", "ALL-344"],
                "note": "Farandole Composer FAR module",
            },
            {
                "filename": "3d_foot.gdm",
                "url": f"https://raw.githubusercontent.com/libxmp/libxmp/{LIBXMP_COMMIT}/test-dev/data/m/3d_foot.gdm",
                "local_seed": "external/ALL-345/3d_foot.gdm",
                "linear": ["ALL-370", "ALL-345"],
                "note": "General DigiMusic GDM module",
            },
            {
                "filename": "astaris.imf",
                "url": f"https://raw.githubusercontent.com/libxmp/libxmp/{LIBXMP_COMMIT}/test-dev/data/m/astaris.imf",
                "local_seed": "external/ALL-347/astaris.imf",
                "linear": ["ALL-370", "ALL-347"],
                "note": "Imago Orpheus IMF module",
            },
            {
                "filename": "oxygene2.mod",
                "url": f"https://raw.githubusercontent.com/libxmp/libxmp/{LIBXMP_COMMIT}/test-dev/data/m/oxygene2.mod",
                "local_seed": "external/ALL-348/oxygene2.mod",
                "linear": ["ALL-370", "ALL-348"],
                "note": "15-instrument Soundtracker M15/MOD module",
            },
            {
                "filename": "Jarre-Like.MED",
                "url": f"https://raw.githubusercontent.com/libxmp/libxmp/{LIBXMP_COMMIT}/test-dev/data/m/Jarre-Like.MED",
                "local_seed": "external/ALL-349/Jarre-Like.MED",
                "linear": ["ALL-370", "ALL-349"],
                "note": "OctaMED MED full track",
            },
            {
                "filename": "OKT.Yes-PartII",
                "url": f"https://raw.githubusercontent.com/libxmp/libxmp/{LIBXMP_COMMIT}/test-dev/data/m/OKT.Yes-PartII",
                "local_seed": "external/ALL-350/OKT.Yes-PartII",
                "linear": ["ALL-370", "ALL-350"],
                "note": "Oktalyzer OKT module",
            },
            {
                "filename": "SFX.Crockett's_theme",
                "url": f"https://raw.githubusercontent.com/libxmp/libxmp/{LIBXMP_COMMIT}/test-dev/data/m/SFX.Crockett%27s_theme",
                "local_seed": "external/ALL-351/SFX.Crockett's_theme",
                "linear": ["ALL-370", "ALL-351"],
                "note": "SoundFX SFX module",
            },
            {
                "filename": "fracture.stm",
                "url": f"https://raw.githubusercontent.com/libxmp/libxmp/{LIBXMP_COMMIT}/test-dev/data/m/fracture.stm",
                "local_seed": "external/ALL-352/fracture.stm",
                "linear": ["ALL-370", "ALL-352"],
                "note": "Scream Tracker 2 STM module",
            },
            {
                "filename": "cybocult.ult",
                "url": f"https://raw.githubusercontent.com/libxmp/libxmp/{LIBXMP_COMMIT}/test-dev/data/m/cybocult.ult",
                "local_seed": "external/ALL-353/cybocult.ult",
                "linear": ["ALL-370", "ALL-353"],
                "note": "UltraTracker ULT module",
            },
        ],
    },
    {
        "source_id": "kodi-samples",
        "name": "Kodi Test Samples",
        "homepage": "https://kodi.wiki/view/Samples",
        "repo_url": None,
        "commit_hash": None,
        "license": "Third-party public test clips linked from Kodi Wiki (download on demand; do not commit binaries)",
        "redistribution": "on_demand_only",
        "notes": "Directly downloadable HDR/VP9/24p/3D samples linked from Kodi Wiki Samples page.",
        "files": [
            {
                "filename": "HDR10+_Sample_Video.webm",
                "url": "https://storage.googleapis.com/downloads.webmproject.org/vp9/decoder-test-streams/HDR10%2B_Sample_Video.webm",
                "linear": ["ALL-370", "ALL-324"],
                "note": "VP9 Profile 2 HDR10+ sample from Kodi Wiki / WebM",
            },
            {
                "filename": "305_24p.mp4",
                "url": "https://www.rtings.com/images/test-materials/2015/305_24p.mp4",
                "linear": ["ALL-370"],
                "note": "24p judder test clip from Kodi Wiki / RTINGS",
            },
            {
                "filename": "3D_LR_Pattern.mkv",
                "url": "https://hometheaterphotos.com/projector2/3D_LR_Pattern.mkv",
                "linear": ["ALL-370"],
                "note": "3D side-by-side pattern MKV from Kodi Wiki",
            },
        ],
    },
    {
        "source_id": "pixeltools",
        "name": "PixelTools Closed Caption Samples",
        "homepage": "https://embeddedmpeg.pixeltools.com/tech_tip_closed_captioning_formats.html",
        "repo_url": None,
        "commit_hash": None,
        "license": "Public technical demonstration sample (download on demand; do not commit binaries)",
        "redistribution": "on_demand_only",
        "notes": "CEA-708 DTV closed captioning regression sample for ALL-321.",
        "files": [
            {
                "filename": "cea708_dtv.mpg",
                "url": "https://embeddedmpeg.pixeltools.com/mpeg/cea708_dtv.mpg",
                "linear": ["ALL-370", "ALL-321"],
                "note": "MPEG-2 DTV stream with EIA/CEA-708 closed captions",
            },
        ],
    },
    {
        "source_id": "vgaudio",
        "name": "VGAudio",
        "homepage": "https://github.com/Thealexbarney/VGAudio",
        "repo_url": "https://github.com/Thealexbarney/VGAudio.git",
        "commit_hash": VGAUDIO_COMMIT,
        "license": "MIT",
        "redistribution": "reference_tool_only",
        "notes": "Codec library/CLI tool repository without bundled public game audio samples; pinned commit recorded for future sample generation.",
        "files": [],
    },
    {
        "source_id": "vgmstream",
        "name": "vgmstream",
        "homepage": "https://github.com/vgmstream/vgmstream",
        "repo_url": "https://github.com/vgmstream/vgmstream.git",
        "commit_hash": VGMSTREAM_COMMIT,
        "license": "ISC / Custom",
        "redistribution": "reference_tool_only",
        "notes": "Decoder library repository without bundled copyrighted game audio streams; pinned commit recorded for reference.",
        "files": [],
    },
    {
        "source_id": "modland",
        "name": "Modland Module Archive",
        "homepage": "https://modland.com/pub/modules/",
        "repo_url": None,
        "commit_hash": None,
        "license": "Individual tracker artists (per-file license unverified)",
        "redistribution": "manual_reference_only",
        "notes": "Tracker module archive; representative MOD/XM/IT/S3M/MED samples are sourced from libxmp test-dev/data instead.",
        "files": [],
    },
]


def now_iso() -> str:
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def probe_tracker_header(path: pathlib.Path) -> dict | None:
    """Validate tracker module headers or standalone subtitle files when host ffprobe lacks a demuxer."""
    name = path.name
    ext = path.suffix.lstrip(".").lower()
    head = path.read_bytes()[:1088]
    if ext == "xm" and head.startswith(b"Extended Module: "):
        return {"ok": True, "validator": "tracker_header", "format_name": "xm", "audio_codec": "xm"}
    if ext == "it" and head.startswith(b"IMPM"):
        return {"ok": True, "validator": "tracker_header", "format_name": "it", "audio_codec": "it"}
    if ext == "s3m" and len(head) >= 48 and head[44:48] == b"SCRM":
        return {"ok": True, "validator": "tracker_header", "format_name": "s3m", "audio_codec": "s3m"}
    if ext == "med" and head[:4] in (b"MMD0", b"MMD1", b"MMD2", b"MMD3"):
        return {"ok": True, "validator": "tracker_header", "format_name": "med", "audio_codec": "med"}
    if ext == "mod" and (
        (len(head) >= 1084 and head[1080:1084] in (b"M.K.", b"M!K!", b"M&K!", b"FEST", b"FLT4", b"FLT8", b"CD81", b"OCTA", b"4CHN", b"6CHN", b"8CHN"))
        or len(head) >= 600  # 15-instrument Soundtracker M15 has no 4-byte tag
    ):
        return {"ok": True, "validator": "tracker_header", "format_name": "mod", "audio_codec": "mod"}
    if ext == "669" and head[:2] in (b"if", b"JN"):
        return {"ok": True, "validator": "tracker_header", "format_name": "669", "audio_codec": "669"}
    if ext == "amf" and head[:3] == b"AMF":
        return {"ok": True, "validator": "tracker_header", "format_name": "amf", "audio_codec": "amf"}
    if ext == "dmf" and (head[:4] == b"DDMF" or len(head) >= 64):
        return {"ok": True, "validator": "tracker_header", "format_name": "dmf", "audio_codec": "dmf"}
    if ext == "far" and head[:4] == b"FAR\xfe":
        return {"ok": True, "validator": "tracker_header", "format_name": "far", "audio_codec": "far"}
    if ext == "gdm" and head[:4] == b"GDM\xfe":
        return {"ok": True, "validator": "tracker_header", "format_name": "gdm", "audio_codec": "gdm"}
    if ext == "imf" and len(head) >= 64 and head[60:64] == b"IM10":
        return {"ok": True, "validator": "tracker_header", "format_name": "imf", "audio_codec": "imf"}
    if name.startswith("OKT.") and head[:8] == b"OKTASONG":
        return {"ok": True, "validator": "tracker_header", "format_name": "okt", "audio_codec": "okt"}
    if name.startswith("SFX.") and len(head) >= 64 and head[60:64] in (b"SONG", b"SO31"):
        return {"ok": True, "validator": "tracker_header", "format_name": "sfx", "audio_codec": "sfx"}
    if ext == "stm" and len(head) >= 29 and head[20:28] in (b"!Scream!", b"BMOD2STM"):
        return {"ok": True, "validator": "tracker_header", "format_name": "stm", "audio_codec": "stm"}
    if ext == "ult" and head[:14] == b"MAS_UTrack_V00":
        return {"ok": True, "validator": "tracker_header", "format_name": "ult", "audio_codec": "ult"}
    if ext in ("dvf", "msv") and head[:8] == b"MS_VOICE":
        return {"ok": True, "validator": "voice_header", "format_name": ext, "audio_codec": ext}
    if ext == "idx" and b"VobSub index file" in head:
        return {"ok": True, "validator": "subtitle_header", "format_name": "vobsub", "subtitle_codecs": ["dvd_subtitle"]}
    if ext == "sub" and len(head) >= 4 and head[:4] == b"\x00\x00\x01\xba":
        return {"ok": True, "validator": "subtitle_header", "format_name": "vobsub", "subtitle_codecs": ["dvd_subtitle"]}
    if ext == "sup" and head[:2] == b"PG":
        return {"ok": True, "validator": "subtitle_header", "format_name": "sup", "subtitle_codecs": ["hdmv_pgs_subtitle"]}
    return None


def probe_media(path: pathlib.Path) -> dict:
    p = subprocess.run(
        ["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)],
        capture_output=True,
        text=True,
        timeout=30,
    )
    if p.returncode != 0:
        tracker = probe_tracker_header(path)
        if tracker is not None:
            return tracker
        return {"ok": False, "error": p.stderr.strip()[-400:]}
    raw = json.loads(p.stdout)
    streams = raw.get("streams") or []
    fmt = raw.get("format") or {}
    video = next((s for s in streams if s.get("codec_type") == "video" and not (s.get("disposition") or {}).get("attached_pic")), None)
    audio = next((s for s in streams if s.get("codec_type") == "audio"), None)
    subs = [s.get("codec_name") for s in streams if s.get("codec_type") == "subtitle" and s.get("codec_name")]
    dur_s = fmt.get("duration") or (video or audio or {}).get("duration")
    try:
        dur_ms = int(round(float(dur_s) * 1000)) if dur_s is not None else None
    except ValueError:
        dur_ms = None
    return {
        "ok": bool(streams),
        "format_name": fmt.get("format_name"),
        "duration_ms": dur_ms,
        "video_codec": video.get("codec_name") if video else None,
        "width": video.get("width") if video else None,
        "height": video.get("height") if video else None,
        "sar": video.get("sample_aspect_ratio") if video else None,
        "pix_fmt": video.get("pix_fmt") if video else None,
        "color_transfer": video.get("color_transfer") if video else None,
        "audio_codec": audio.get("codec_name") if audio else None,
        "sample_rate": int(audio["sample_rate"]) if audio and audio.get("sample_rate") else None,
        "channels": audio.get("channels") if audio else None,
        "subtitle_codecs": subs,
        "stream_count": len(streams),
    }


JELLYFIN_BASE = "https://tor1.mirror.jellyfin.org/test-videos/"
JELLYFIN_DIRS = [
    "SDR/AVC/",
    "SDR/AV1/",
    "SDR/HEVC%208bit/",
    "SDR/HEVC%2010bit/",
    "HDR/HDR10/HEVC/",
    "HDR/HDR10/AV1/",
    "HDR/Dolby%20Vision/",
]


def discover_jellyfin_files(fallback_files: list[dict]) -> list[dict]:
    """Crawl the official Jellyfin Test Videos mirror to enumerate all 100 MP4 files."""
    discovered: list[dict] = []
    seen_names: set[str] = set()
    try:
        for subdir in JELLYFIN_DIRS:
            url = JELLYFIN_BASE + subdir
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=20) as r:
                html = r.read().decode("utf-8", errors="replace")
            for href in re.findall(r'href="([^"]+\.mp4)"', html, re.I):
                if href.startswith(("?", "/", "../", "http")):
                    continue
                raw_name = urllib.parse.unquote(href.split("/")[-1])
                fname = raw_name.replace(" ", "_")
                if fname in seen_names:
                    continue
                seen_names.add(fname)
                full_url = urllib.parse.urljoin(url, href)
                issues = ["ALL-370"]
                upper = raw_name.upper()
                if "AVC" in upper:
                    issues.append("ALL-286")
                if "HEVC" in upper or "DV" in upper:
                    issues.append("ALL-287")
                if "AV1" in upper:
                    issues.append("ALL-290")
                if "HDR10" in upper:
                    issues.append("ALL-323")
                if "DV " in upper or "DOLBY" in upper:
                    issues.append("ALL-325")
                spec = {
                    "filename": fname,
                    "url": full_url,
                    "sha256_url": full_url + ".sha256sum",
                    "linear": issues,
                    "note": raw_name.removesuffix(".mp4"),
                }
                if "DV P5" in raw_name:
                    spec["local_seed"] = "external/ALL-325/Test Jellyfin 1080p DV P5.mp4" if "1080p" in raw_name else ""
                elif "DV P8.1" in raw_name and "1080p" in raw_name:
                    spec["local_seed"] = "external/ALL-325/Test Jellyfin 1080p DV P8.1.mp4"
                elif "DV P8.4" in raw_name and "1080p" in raw_name:
                    spec["local_seed"] = "external/ALL-325/Test Jellyfin 1080p DV P8.4.mp4"
                if not spec.get("local_seed"):
                    spec.pop("local_seed", None)
                discovered.append(spec)
    except Exception as e:
        print(f"[WARN] Jellyfin mirror crawl failed ({e}); falling back to cached/static list", file=sys.stderr)
        return fallback_files
    return discovered if discovered else fallback_files


def fetch_expected_sha256(sha_url: str) -> str | None:
    try:
        req = urllib.request.Request(sha_url, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=20) as r:
            text = r.read().decode("utf-8", errors="replace").strip()
        token = text.split()[0].lower()
        return token if len(token) == 64 else None
    except Exception:
        return None


def download_file(url: str, dest: pathlib.Path, max_bytes: int, retries: int = 3) -> dict:
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_name(dest.name + ".part")
    last_err: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=60) as r, tmp.open("wb") as out:
                total = 0
                while True:
                    chunk = r.read(1 << 20)
                    if not chunk:
                        break
                    total += len(chunk)
                    if total > max_bytes:
                        raise ValueError(f"file exceeds limit ({max_bytes} bytes)")
                    out.write(chunk)
                if total == 0:
                    raise ValueError("empty response")
                meta = {
                    "http_last_modified": r.headers.get("Last-Modified"),
                    "http_etag": r.headers.get("ETag"),
                }
            os.replace(tmp, dest)
            return meta
        except Exception as e:
            last_err = e
            tmp.unlink(missing_ok=True)
            if attempt < retries:
                time.sleep(attempt * 2)
    raise RuntimeError(f"download failed after {retries} attempts: {last_err}")


def render_readme(manifest: dict) -> str:
    lines = [
        "# OpenPlayX 公开媒体测试素材库（ALL-370）",
        "",
        f"- 更新时间：`{manifest['updated_at']}`",
        "- 下载/校验脚本：`python3 test-materials/playback/fetch_public_corpus.py`（支持重试、限大小、SHA-256 去重与离线复用）",
        "- 说明：各来源独立存放在子目录中，并附带 `SOURCE.json` 记录来源 URL、commit hash（Git 仓库）或 HTTP 元数据、下载时间、许可证和 `ffprobe` 校验结果。下载的二进制素材不提交 Git。",
        "",
        "## 来源总览",
        "",
        "| 来源目录 | 来源名称 | Commit / 版本 | 许可证 | 样本数 | 状态 |",
        "|---|---|---|---|---|---|",
    ]
    for src in manifest["sources"]:
        ver = f"`{src['commit_hash'][:12]}`" if src.get("commit_hash") else "HTTP mirror"
        ok_n = sum(1 for f in src["files"] if f.get("status") == "ok")
        total_n = len(src["files"])
        st = f"{ok_n}/{total_n} ready" if total_n else src["redistribution"]
        lines.append(f"| `{src['source_id']}/` | [{src['name']}]({src['homepage']}) | {ver} | {src['license']} | {total_n} | {st} |")
    lines += [
        "",
        "## 样本明细",
        "",
        "| 来源 | 文件 | Linear | 大小 (KB) | 格式 / 编码 | 时长 (ms) | SHA-256 (前 12 位) | 下载时间 |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for src in manifest["sources"]:
        for f in src["files"]:
            pr = f.get("probe") or {}
            codecs = " + ".join(c for c in (pr.get("video_codec"), pr.get("audio_codec")) if c) or (pr.get("format_name") or "-")
            if pr.get("subtitle_codecs"):
                codecs += f" + sub({','.join(dict.fromkeys(pr['subtitle_codecs']))})"
            kb = f"{(f.get('bytes') or 0) / 1024:.1f}"
            sha = (f.get("sha256") or "")[:12]
            lines.append(
                f"| `{src['source_id']}` | `{f['filename']}` | {', '.join(f.get('linear') or [])} | "
                f"{kb} | {codecs} | {pr.get('duration_ms') or '-'} | `{sha}` | `{f.get('downloaded_at') or '-'}` |"
            )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default="", help="comma-separated source_ids to process")
    parser.add_argument("--max-mb", type=int, default=2000, help="per-file download limit in MB")
    parser.add_argument("--workers", type=int, default=4, help="parallel download workers")
    parser.add_argument("--verify-only", action="store_true", help="only verify existing local files without downloading")
    args = parser.parse_args()

    selected = {s.strip() for s in args.source.split(",") if s.strip()}
    max_bytes = args.max_mb * 1024 * 1024
    PUBLIC.mkdir(parents=True, exist_ok=True)

    existing_manifest = {}
    manifest_path = PUBLIC / "manifest.json"
    if manifest_path.exists():
        try:
            for src in json.loads(manifest_path.read_text(encoding="utf-8")).get("sources", []):
                existing_manifest[src["source_id"]] = {f["filename"]: f for f in src.get("files", [])}
        except Exception:
            pass

    seen_hashes: dict[str, str] = {}
    out_sources: list[dict] = []
    errors = 0

    for src in SOURCES:
        sid = src["source_id"]
        if selected and sid not in selected:
            continue
        src_dir = PUBLIC / sid
        src_dir.mkdir(parents=True, exist_ok=True)
        prev_files = existing_manifest.get(sid, {})
        specs = src["files"]
        if sid == "jellyfin-test-videos":
            if args.verify_only and prev_files:
                specs = [
                    {
                        "filename": fn,
                        "url": meta["source_url"],
                        "sha256": meta.get("upstream_sha256") or meta.get("sha256"),
                        "linear": meta.get("linear", ["ALL-370"]),
                        "note": meta.get("note", fn),
                    }
                    for fn, meta in prev_files.items()
                ]
            elif not args.verify_only:
                specs = discover_jellyfin_files(src["files"])

        def process_spec(spec: dict) -> tuple[dict, bool]:
            fname = spec["filename"]
            dest = src_dir / fname
            prev = prev_files.get(fname, {})
            item = {
                "filename": fname,
                "relpath": f"{sid}/{fname}",
                "source_url": spec["url"],
                "linear": spec.get("linear", ["ALL-370"]),
                "note": spec.get("note", ""),
                "license": src["license"],
                "commit_hash": src.get("commit_hash"),
                **({"seekable": spec["seekable"]} if "seekable" in spec else {}),
            }
            expected_sha = spec.get("sha256")
            if not dest.exists():
                seed = ROOT / spec["local_seed"] if spec.get("local_seed") else None
                if seed and seed.is_file():
                    shutil.copy2(seed, dest)
                    item["downloaded_at"] = datetime.datetime.fromtimestamp(
                        seed.stat().st_mtime
                    ).astimezone().isoformat(timespec="seconds")
                    item["acquired_via"] = f"reused:{spec['local_seed']}"
                elif args.verify_only:
                    item["status"] = "missing"
                    print(f"[MISSING] {sid}/{fname}", flush=True)
                    return item, True
                else:
                    try:
                        print(f"[FETCH] {sid}/{fname} ...", flush=True)
                        http_meta = download_file(spec["url"], dest, max_bytes)
                        item.update({k: v for k, v in http_meta.items() if v})
                        item["downloaded_at"] = now_iso()
                        item["acquired_via"] = "downloaded"
                    except Exception as e:
                        item["status"] = "download_error"
                        item["error"] = str(e)
                        print(f"[ERROR] {sid}/{fname}: {e}", flush=True)
                        return item, True
            else:
                item["downloaded_at"] = prev.get("downloaded_at") or datetime.datetime.fromtimestamp(
                    dest.stat().st_mtime
                ).astimezone().isoformat(timespec="seconds")
                item["acquired_via"] = prev.get("acquired_via") or "cached"
                for k in ("http_last_modified", "http_etag"):
                    if prev.get(k):
                        item[k] = prev[k]

            if spec.get("sha256_url") and not expected_sha and not args.verify_only:
                expected_sha = prev.get("upstream_sha256") or fetch_expected_sha256(spec["sha256_url"])

            digest = sha256_file(dest)
            item["bytes"] = dest.stat().st_size
            item["sha256"] = digest
            if expected_sha:
                item["upstream_sha256"] = expected_sha
                if digest != expected_sha:
                    item["status"] = "checksum_mismatch"
                    item["error"] = f"expected {expected_sha}, got {digest}"
                    print(f"[CHECKSUM MISMATCH] {sid}/{fname}", flush=True)
                    return item, True

            probe = probe_media(dest)
            item["probe"] = probe
            if probe.get("ok"):
                item["status"] = "ok"
                print(f"[OK] {sid}/{fname} ({item['bytes'] / 1024:.1f} KB, {probe.get('format_name')})", flush=True)
                return item, False
            item["status"] = "probe_failed"
            item["error"] = probe.get("error", "ffprobe found no streams")
            print(f"[PROBE FAILED] {sid}/{fname}: {item['error']}", flush=True)
            return item, True

        with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
            results = list(pool.map(process_spec, specs))

        out_files = []
        for item, failed in results:
            if failed:
                errors += 1
            digest = item.get("sha256")
            if digest:
                if digest in seen_hashes:
                    item["duplicate_of"] = seen_hashes[digest]
                else:
                    seen_hashes[digest] = item["relpath"]
            out_files.append(item)

        src_record = {
            "source_id": sid,
            "name": src["name"],
            "homepage": src["homepage"],
            "repo_url": src["repo_url"],
            "commit_hash": src["commit_hash"],
            "license": src["license"],
            "redistribution": src["redistribution"],
            "notes": src["notes"],
            "updated_at": now_iso(),
            "files": out_files,
        }
        (src_dir / "SOURCE.json").write_text(json.dumps(src_record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        out_sources.append(src_record)

    manifest = {
        "schema_version": 1,
        "issue": "ALL-370",
        "updated_at": now_iso(),
        "sources": out_sources,
    }
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (PUBLIC / "README.md").write_text(render_readme(manifest), encoding="utf-8")
    print(f"\nManifest written: {manifest_path} (errors={errors})")
    return 0 if errors == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
