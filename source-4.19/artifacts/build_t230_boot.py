from pathlib import Path
import argparse
import hashlib
import struct

base = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description='Build the staged SM-T230 r01 boot image')
parser.add_argument('--template', type=Path, default=None)
parser.add_argument('--kernel', type=Path, default=None)
parser.add_argument('--output', type=Path, default=None)
args = parser.parse_args()

template_path = args.template or base / 'boot-template.img'
kernel_path = args.kernel or base / 'kernel-zImage-dtb-degaswifi-r01'
out = args.output or base / 'boot.img'

template = template_path.read_bytes()
kernel = kernel_path.read_bytes()
assert template[:8]==b'ANDROID!', template[:8]
old_ks=struct.unpack_from('<I',template,8)[0]
ramdisk_size=struct.unpack_from('<I',template,16)[0]
page=struct.unpack_from('<I',template,44)[0]
assert page==2048, page
align=lambda n: ((n+page-1)//page)*page
ramdisk_off=page+align(old_ks)
tail_off=ramdisk_off+align(ramdisk_size)
ramdisk=template[ramdisk_off:ramdisk_off+ramdisk_size]
tail=template[tail_off:]
assert len(ramdisk)==ramdisk_size
assert ramdisk[:4]==bytes.fromhex('fd377a58')
assert tail.count(bytes.fromhex('d00dfeed'))==6
assert kernel.endswith(b'\xd0\x0d\xfe\xed') or bytes.fromhex('d00dfeed') in kernel[-60000:]
header=bytearray(template[:page])
struct.pack_into('<I',header,8,len(kernel))
image=header+kernel+b'\0'*(align(len(kernel))-len(kernel))+ramdisk+b'\0'*(align(ramdisk_size)-ramdisk_size)+tail
# This legacy Samsung boot image stores SHA-1 at bytes 584..603 over kernel+ramdisk+the six-DTB tail.
digest=hashlib.sha1(kernel+ramdisk+tail).digest()
image[584:604]=digest
out.write_bytes(image)
# Structural check of the produced image.
check=out.read_bytes()
new_ks=struct.unpack_from('<I',check,8)[0]
new_rs=struct.unpack_from('<I',check,16)[0]
new_ro=page+align(new_ks)
new_tail=new_ro+align(new_rs)
assert check[page:page+new_ks]==kernel
assert check[new_ro:new_ro+new_rs]==ramdisk
assert check[new_tail:]==tail
assert check[584:604]==digest
print('output',out)
print('bytes',len(check),'kernel',new_ks,'ramdisk',new_rs,'tail',len(tail),'dtbs',tail.count(bytes.fromhex('d00dfeed')))
print('sha256',hashlib.sha256(check).hexdigest())
print('boot image structure verified; hardware boot not tested')
