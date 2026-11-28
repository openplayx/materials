#!/usr/bin/env python3
"""Package all shared materials as deterministic, checksummed Release volumes."""
import argparse
import hashlib
import json
import pathlib
import tarfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
GROUPS = ('playback', 'fate-suite', 'matroska-test-files', 'mcp-imdb-testdata', 'subtitle-sync')


class Volumes:
    def __init__(self, output, group, limit):
        self.output, self.group, self.limit = output, group, limit
        self.file = None
        self.size = 0
        self.parts = []

    def finish(self):
        if self.file is not None:
            self.file.close()
            self.parts.append(dict(name=self.file.name.rsplit('/', 1)[-1],
                                   bytes=self.size, sha256=self.digest.hexdigest()))
            self.file = None

    def write(self, data):
        original_size = len(data)
        view = memoryview(data)
        while view:
            if self.file is None:
                name = f'{self.group}.tar.part{len(self.parts) + 1:03d}'
                self.file = (self.output / name).open('xb')
                self.size = 0
                self.digest = hashlib.sha256()
            count = min(len(view), self.limit - self.size)
            self.file.write(view[:count])
            self.digest.update(view[:count])
            self.size += count
            view = view[count:]
            if self.size == self.limit:
                self.finish()
        return original_size


class HashReader:
    def __init__(self, file):
        self.file = file
        self.digest = hashlib.sha256()

    def read(self, size=-1):
        data = self.file.read(size)
        self.digest.update(data)
        return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', required=True, type=pathlib.Path)
    parser.add_argument('--manifest', default=ROOT / 'release-manifest.json', type=pathlib.Path)
    parser.add_argument('--part-mib', type=int, default=1024)
    parser.add_argument('--group', action='append', choices=GROUPS)
    args = parser.parse_args()
    if not 1 <= args.part_mib < 2048:
        parser.error('--part-mib must be between 1 and 2047')
    output = args.out.resolve()
    if output == ROOT or ROOT in output.parents:
        parser.error('--out must be outside the materials repository')
    output.mkdir(parents=True, exist_ok=True)
    result = dict(schema_version=1, groups=[])
    for group in args.group or GROUPS:
        source = ROOT / group
        if not source.is_dir():
            raise SystemExit(f'Missing material directory: {source}')
        files = sorted(p for p in source.rglob('*') if p.is_file()
                       and p.resolve() != args.manifest.resolve()
                       and not any(x in ('.git', '__pycache__', '.DS_Store') for x in p.parts)
                       and p.suffix != '.pyc')
        writer = Volumes(output, group, args.part_mib * 1024 * 1024)
        entries = []
        try:
            with tarfile.open(fileobj=writer, mode='w|', format=tarfile.PAX_FORMAT) as archive:
                for path in files:
                    if path.is_symlink():
                        raise SystemExit(f'Unexpected symlink: {path}')
                    relative = path.relative_to(ROOT).as_posix()
                    before = path.stat()
                    info = archive.gettarinfo(str(path), arcname=relative)
                    info.uid = info.gid = info.mtime = 0
                    info.uname = info.gname = ''
                    with path.open('rb') as stream:
                        reader = HashReader(stream)
                        archive.addfile(info, reader)
                    after = path.stat()
                    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
                        raise SystemExit(f'File changed during packaging: {path}')
                    entries.append(dict(path=relative, bytes=info.size,
                                        sha256=reader.digest.hexdigest()))
        finally:
            writer.finish()
        item = dict(name=group, files=entries, parts=writer.parts)
        result['groups'].append(item)
        print(f'{group}: {len(entries)} files, {len(writer.parts)} volumes', flush=True)
    text = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
    args.manifest.write_text(text)
    (output / 'release-manifest.json').write_text(text)
    sums = ''.join(f"{p['sha256']}  {p['name']}\n" for g in result['groups'] for p in g['parts'])
    sums += f"{hashlib.sha256(text.encode()).hexdigest()}  release-manifest.json\n"
    (output / 'SHA256SUMS').write_text(sums)


if __name__ == '__main__':
    main()
