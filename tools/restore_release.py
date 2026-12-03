#!/usr/bin/env python3
"""Download Release volumes, verify SHA-256, and restore material directories."""
import argparse
import hashlib
import io
import json
import pathlib
import subprocess
import tarfile

ROOT = pathlib.Path(__file__).resolve().parents[1]


class JoinedReader(io.RawIOBase):
    def __init__(self, paths):
        self.paths = iter(paths)
        self.current = None

    def readable(self):
        return True

    def readinto(self, buffer):
        while True:
            if self.current is None:
                path = next(self.paths, None)
                if path is None:
                    return 0
                self.current = path.open('rb')
            count = self.current.readinto(buffer)
            if count:
                return count
            self.current.close()
            self.current = None

    def close(self):
        if self.current:
            self.current.close()
        super().close()


def digest(path):
    result = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            result.update(block)
    return result.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', default='openplayx/test-materials')
    parser.add_argument('--tag', default='materials-v1')
    parser.add_argument('--manifest', type=pathlib.Path, default=ROOT / 'release-manifest.json',
                        help='committed manifest authenticating the selected Release')
    parser.add_argument('--cache', type=pathlib.Path, default=ROOT / '.release-cache')
    parser.add_argument('--group', action='append', help='restore selected groups only')
    parser.add_argument('--offline', action='store_true', help='use already downloaded volumes')
    args = parser.parse_args()
    cache = args.cache.resolve()
    cache.mkdir(parents=True, exist_ok=True)
    manifest_path = cache / 'release-manifest.json'
    if not args.offline:
        subprocess.run(['gh', 'release', 'download', args.tag, '--repo', args.repo,
                        '--pattern', 'release-manifest.json', '--dir', str(cache), '--clobber'], check=True)
    manifest = json.loads(manifest_path.read_text())
    # The manifest committed with this checkout authenticates the release's checksums.
    expected = json.loads(args.manifest.read_text())
    if manifest != expected:
        raise SystemExit('Release manifest differs from this checkout; use its matching tag.')
    names = {g['name'] for g in manifest['groups']}
    if args.group and not set(args.group) <= names:
        parser.error('unknown group')
    for group in manifest['groups']:
        if args.group and group['name'] not in args.group:
            continue
        paths = []
        for part in group['parts']:
            if pathlib.Path(part['name']).name != part['name']:
                raise SystemExit('Invalid volume name')
            path = cache / part['name']
            valid = path.is_file() and path.stat().st_size == part['bytes'] and digest(path) == part['sha256']
            if not valid and not args.offline:
                subprocess.run(['gh', 'release', 'download', args.tag, '--repo', args.repo,
                                '--pattern', part['name'], '--dir', str(cache), '--clobber'], check=True)
                valid = path.stat().st_size == part['bytes'] and digest(path) == part['sha256']
            if not valid:
                raise SystemExit(f'Missing or corrupt volume: {part["name"]}')
            paths.append(path)
        entries = {f['path']: f for f in group['files']}
        seen = set()
        with io.BufferedReader(JoinedReader(paths)) as stream:
            with tarfile.open(fileobj=stream, mode='r|') as archive:
                for member in archive:
                    item = entries.get(member.name)
                    if item is None or member.name in seen or not member.isfile() or member.size != item['bytes']:
                        raise SystemExit(f'Unexpected archive entry: {member.name}')
                    # The data filter rejects traversal, links and dangerous permissions.
                    archive.extract(member, path=ROOT, filter='data')
                    path = ROOT / member.name
                    if digest(path) != item['sha256']:
                        raise SystemExit(f'File checksum mismatch: {member.name}')
                    seen.add(member.name)
        if seen != set(entries):
            raise SystemExit(f'Incomplete archive: {group["name"]}')
        print(f"Restored {group['name']}: {len(seen)} verified files", flush=True)


if __name__ == '__main__':
    main()
