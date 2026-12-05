#!/usr/bin/env python3
"""Add the PS2 network modules to a PPF-patched Nitrobike (USA) ISO.

Usage:
  python inject_modules.py "Nitrobike (patched).iso" SOURCE [SOURCE ...]

Each SOURCE can be a PS2 game ISO, a folder, or a single .IRX file.
The script searches all sources for the 11 modules by checksum and writes
the matching ones into the Nitrobike ISO. Only exact matches are used.
"""
import sys, os, struct, hashlib

MODULES = {  # name: (LBA, size, md5)
    'DEV9.IRX':     (1599000,  14309, 'a82b49e52e90aeef756f3f2f1db48aca'),
    'EZNETCNF.IRX': (1599007,   8157, 'b5a2b4e277d74b6251d6f00d154cf9c2'),
    'EZNETCTL.IRX': (1599011,  12293, '499ce4bbfb9e9ef40ab79343b079bfd1'),
    'INET.IRX':     (1599018, 143677, 'e2f6ef99f3b86dd270d03f661452ac67'),
    'INETCTL.IRX':  (1599089,  24861, '34484377b5abdaa753040c0a711364e3'),
    'LIBNET.IRX':   (1599102,   6693, 'ba522bb7d8d80268ab590e474ad3f8e0'),
    'MSIFRPC.IRX':  (1599106,   8105, 'c396795711f3484d78789aa07f64bb60'),
    'NETCNF.IRX':   (1599110,  66253, '2c56f50bbd868ed67c09d73339470cad'),
    'PPP.IRX':      (1599143, 102589, 'b3d319acddb66890050c00cdcf9776bb'),
    'PPPOE.IRX':    (1599194,  17305, 'a8a7f808971cc37569ae6d97feb92ec1'),
    'SMAP.IRX':     (1599203,  17089, '3be9d2678eeeda31ae7fdbaaf8aae612'),
}
BY_MD5 = {v[2]: k for k, v in MODULES.items()}
SIZES = {v[1] for v in MODULES.values()}

def iso_files(f):
    f.seek(16 * 2048); pvd = f.read(2048)
    if pvd[1:6] != b'CD001':
        return
    root = pvd[156:190]
    stack = [(struct.unpack('<I', root[2:6])[0], struct.unpack('<I', root[10:14])[0], 0)]
    while stack:
        lba, size, depth = stack.pop()
        f.seek(lba * 2048); data = f.read(size); i = 0
        while i < len(data):
            n = data[i]
            if n == 0:
                i = (i // 2048 + 1) * 2048; continue
            rec = data[i:i + n]; i += n
            name = rec[33:33 + rec[32]]
            if name in (b'\x00', b'\x01'):
                continue
            elba = struct.unpack('<I', rec[2:6])[0]; esize = struct.unpack('<I', rec[10:14])[0]
            if rec[25] & 2:
                if depth < 6: stack.append((elba, esize, depth + 1))
            elif esize in SIZES:
                yield elba, esize

def find_modules(sources):
    found = {}
    def check(data):
        name = BY_MD5.get(hashlib.md5(data).hexdigest())
        if name and name not in found:
            found[name] = data
    for src in sources:
        if os.path.isdir(src):
            for root, _, files in os.walk(src):
                for fn in files:
                    p = os.path.join(root, fn)
                    if os.path.getsize(p) in SIZES:
                        check(open(p, 'rb').read())
        elif os.path.getsize(src) in SIZES:
            check(open(src, 'rb').read())
        else:
            with open(src, 'rb') as f:
                for lba, size in iso_files(f):
                    f.seek(lba * 2048); check(f.read(size))
    return found

def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    target, sources = sys.argv[1], sys.argv[2:]
    with open(target, 'rb') as f:
        names = {}
        for lba, size in iso_files(f):
            names[lba] = size
    if any(names.get(l) != s for l, s, _ in MODULES.values()):
        sys.exit('This ISO has not been patched with the Nitrobike PPF yet (or is a different game). Apply the PPF first.')
    found = find_modules(sources)
    with open(target, 'r+b') as f:
        for name, data in sorted(found.items()):
            lba, size, _ = MODULES[name]
            f.seek(lba * 2048); f.write(data + b'\0' * (-size % 2048))
            print('added   ', name)
    missing = sorted(set(MODULES) - set(found))
    for name in missing:
        print('MISSING ', name)
    if missing:
        print('\n%d of 11 modules added. Run again with more sources to add the rest.' % (11 - len(missing)))
        sys.exit(2)
    print('\nAll 11 network modules added.')

if __name__ == '__main__':
    main()
