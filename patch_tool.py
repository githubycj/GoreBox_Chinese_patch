#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""GoreBox 简体中文汉化补丁 · 安装 / 还原 / 状态

用法（在游戏根目录的 GoreBox_CN_Patch 文件夹内）：
  python patch_tool.py status     查看当前状态
  python patch_tool.py apply      安装汉化（等价于 一键安装汉化.bat）
  python patch_tool.py restore    还原原版（等价于 一键还原原版.bat）
  python patch_tool.py verify     校验补丁与备份文件散列
"""
import os, sys, json, hashlib, shutil, time

PKG = os.path.dirname(os.path.abspath(__file__))
GAME = os.path.dirname(PKG)
REL = os.path.join('GoreBox_Data', 'data.unity3d')
GAME_FILE = os.path.join(GAME, REL)
PATCH_FILE = os.path.join(PKG, 'files', REL)
BACKUP_FILE = os.path.join(PKG, 'backup', 'data.unity3d')
MANIFEST = os.path.join(PKG, 'manifest.json')
STATE = os.path.join(PKG, 'applied_state.json')

def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()

def load_manifest():
    return json.load(open(MANIFEST, encoding='utf-8'))

def check(cond, msg):
    if not cond:
        print('[失败] ' + msg)
        return False
    print('[通过] ' + msg)
    return True

def do_verify():
    m = load_manifest()
    f = m['files'][0]
    ok = True
    ok &= check(os.path.exists(PATCH_FILE), '补丁文件存在: ' + PATCH_FILE)
    if os.path.exists(PATCH_FILE):
        ok &= check(sha_file(PATCH_FILE) == f['sha256_new'], '补丁文件散列 == manifest.sha256_new')
    ok &= check(os.path.exists(BACKUP_FILE), '原版备份存在: ' + BACKUP_FILE)
    if os.path.exists(BACKUP_FILE):
        ok &= check(sha_file(BACKUP_FILE) == f['sha256_orig'], '原版备份散列 == manifest.sha256_orig')
    return 0 if ok else 1

def do_status():
    m = load_manifest(); f = m['files'][0]
    print('游戏目录:', GAME)
    print('当前 data.unity3d:', GAME_FILE)
    cur = sha_file(GAME_FILE) if os.path.exists(GAME_FILE) else '<缺失>'
    print('  当前 SHA-256 :', cur)
    print('  原版 SHA-256 :', f['sha256_orig'])
    print('  汉化 SHA-256 :', f['sha256_new'])
    if cur == f['sha256_new']:
        print('状态: 已安装简体中文汉化')
    elif cur == f['sha256_orig']:
        print('状态: 原版（未汉化）')
    else:
        print('状态: 未知（文件被其他程序修改过）')
    if os.path.exists(BACKUP_FILE):
        print('原版备份:', BACKUP_FILE, 'OK' if sha_file(BACKUP_FILE) == f['sha256_orig'] else '散列不符')
    else:
        print('原版备份: 缺失')
    return 0

def do_apply():
    m = load_manifest(); f = m['files'][0]
    orig = f['sha256_orig']; new = f['sha256_new']
    if not os.path.exists(PATCH_FILE):
        print('[失败] 找不到补丁文件:', PATCH_FILE); return 1
    if sha_file(PATCH_FILE) != new:
        print('[失败] 补丁文件散列与 manifest 不符，补丁可能损坏'); return 1
    cur = sha_file(GAME_FILE)
    if cur == new:
        print('[完成] 汉化已经是安装状态，无需重复操作'); return 0
    if cur != orig:
        print('[失败] 当前 data.unity3d 既不是原版也不是已知汉化版本，拒绝覆盖。'); return 1
    # 备份：若包内没有备份，则先用当前原版文件建立备份
    os.makedirs(os.path.dirname(BACKUP_FILE), exist_ok=True)
    if not os.path.exists(BACKUP_FILE):
        print('[备份] 正在备份原版 data.unity3d ...')
        shutil.copy2(GAME_FILE, BACKUP_FILE + '.tmp')
        os.replace(BACKUP_FILE + '.tmp', BACKUP_FILE)
    if sha_file(BACKUP_FILE) != orig:
        print('[失败] 原版备份散列校验失败，拒绝继续'); return 1
    print('[备份] 原版文件已备份并校验:', BACKUP_FILE)
    # 登记制写入（原子替换）
    tmp = GAME_FILE + '.l10n.tmp'
    print('[写入] 正在写入汉化资源包（约 750MB，请稍候）...')
    shutil.copyfile(PATCH_FILE, tmp)
    with open(tmp, 'r+b') as fh:
        fh.flush(); os.fsync(fh.fileno())
    os.replace(tmp, GAME_FILE)
    got = sha_file(GAME_FILE)
    if got != new:
        print('[失败] 写入后散列不符，正在还原原版...')
        shutil.copy2(BACKUP_FILE, GAME_FILE)
        return 1
    json.dump({'applied_at': time.strftime('%Y-%m-%d %H:%M:%S'), 'sha256': new},
              open(STATE, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('[完成] 简体中文汉化已安装，写入 SHA-256:', got)
    print('       如需还原原版，运行 一键还原原版.bat（或 python patch_tool.py restore）')
    return 0

def do_restore():
    m = load_manifest(); f = m['files'][0]
    orig = f['sha256_orig']; new = f['sha256_new']
    if not os.path.exists(BACKUP_FILE):
        print('[失败] 找不到原版备份:', BACKUP_FILE); return 1
    if sha_file(BACKUP_FILE) != orig:
        print('[失败] 原版备份散列校验失败，拒绝还原'); return 1
    cur = sha_file(GAME_FILE) if os.path.exists(GAME_FILE) else ''
    if cur == orig:
        print('[完成] 当前已经是原版文件，无需还原'); return 0
    print('[还原] 正在用原版备份覆盖 data.unity3d ...')
    tmp = GAME_FILE + '.restore.tmp'
    shutil.copyfile(BACKUP_FILE, tmp)
    with open(tmp, 'r+b') as fh:
        fh.flush(); os.fsync(fh.fileno())
    os.replace(tmp, GAME_FILE)
    got = sha_file(GAME_FILE)
    if got != orig:
        print('[失败] 还原后散列校验失败:', got); return 1
    if os.path.exists(STATE):
        os.remove(STATE)
    print('[完成] 已还原为原版，SHA-256 与备份完全一致:', got)
    return 0

def main():
    cmd = sys.argv[1].lower() if len(sys.argv) > 1 else 'status'
    if cmd == 'verify': return do_verify()
    if cmd == 'apply': return do_apply()
    if cmd == 'restore': return do_restore()
    if cmd == 'status': return do_status()
    print(__doc__); return 2

if __name__ == '__main__':
    sys.exit(main())
