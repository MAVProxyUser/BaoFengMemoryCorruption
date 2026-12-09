#!/usr/bin/env python3
"""Annotate known executable packet regions at their actual run addresses."""
import json,re,struct,subprocess,tempfile
from pathlib import Path
from firmware_scan_core import toolchain,LINE
ROOT=Path(__file__).resolve().parents[1]

def symbols(version):
 out={0x14100000:'GPIOB_DR',0xe000f004:'ICACHE_INVALIDATE'}
 for p in sorted((ROOT/'firmware/profiles').glob(version+'-*.json')):
  m=json.loads(p.read_text())
  for k,v in m['symbols'].items():
   if 'address'in v:out.setdefault(v['address'],k)
  break
 return out

def regions(path,meta):
 path=Path(path);folder=path.parent;aprs=meta.get('schema')=='dm32-aprs-experiment/1';code=(folder/'rx-installer.bin').read_bytes() if (folder/'rx-installer.bin').exists() else bytes.fromhex(meta.get('staged_hex',''))
 if not code:return [],[],[]
 if path.name=='recipient-plan.json':
  ref=json.loads((ROOT/'payloads/led-cps/plan.json').read_text())
  if meta.get('staged_hex')==ref.get('staged_hex'):meta=meta|{'portable_payload':ref['portable_payload']}
 if bytes.fromhex(meta.get('staged_hex',code.hex()))!=code and not aprs:raise ValueError('staged code differs from recorded plan')
 layout=json.loads((folder/'layout.json').read_text()) if aprs else next((v for k,v in meta.items() if k.endswith('_payload') and isinstance(v,dict)),{})
 base=meta.get('prefix_write_start',0x3c02e);stage=layout.get('entry',base+100) if aprs else meta['staged_address'];offset=stage-base
 resident=layout.get('resident');length=layout.get('resident_length');ins=layout.get('installer_length',len(code)-length if length is not None else None);out=[];data=[];summary=[]
 def add(name,start,n,va):
  if n and 0<=start<start+n<=len(code):out.append({'name':name,'run_address':va,'message_offset':offset+start,'bytes':code[start:start+n]})
 if ins is not None:
  add('RX installer',0,ins,stage)
  if 'portable_payload'in meta:
   add('returning LED routine',ins,layout['led_length'],resident);add('CPS response wrapper',ins+layout['cps_wrapper']-resident,layout['wrapper_length'],layout['cps_wrapper']);data.append((offset+ins+layout['flag']-resident,8,'CPS flag bytes'))
  elif 'screen_payload'in meta:
   add('LED routine and UI tail jump',ins,74,resident);add('CPS response wrapper',ins+0x80,116,resident+0x80)
   for name,key in [('deferred UI queue','queue'),('draw callback','draw')]:add(name,ins+layout[key]-resident,layout[key+'_length'],layout[key])
   data.append((offset+ins+layout['text']-resident,16,'NUL-terminated display text'));data.append((offset+ins+0x100,8,'CPS flag bytes'))
  elif 'qr_payload'in meta or 'bitmap_payload'in meta:
   add('deferred display resident',ins,layout['code_length'],resident)
   if length>layout['code_length']:data.append((offset+ins+layout['code_length'],length-layout['code_length'],'display strings and packed QR matrix'))
  elif 'tx_payload'in meta:
   add('PTT dispatcher jump',ins,10,resident);add('CPS response wrapper',ins+0x80,116,resident+0x80);add('PTT state machine',ins+layout['main']-resident,layout['main_length'],layout['main']);data.append((offset+ins+0x100,8,'CPS flag bytes'))
  else:add('relocated resident',ins,length,resident)
  summary.append('Install the received resident at '+hex(resident)+', update its callback/state, and return to the firmware caller.')
 elif 'receiver_observer'in meta:
  q=meta['receiver_observer'];n=q.get('code_length',len(code)-8)
  add('one-use CPS screen observer',0,n,stage)
  data.append((offset+n,len(code)-n,'stock CPS identity bytes'))
  summary.append('Report bitmap and resident hashes through CPS, restore the stock CPS callback, and return.')
 elif 'bootloader_recovery'in meta:
  q=meta['bootloader_recovery'];n=q['installer_length'];task=q['task_offset'];size=q['task_length']
  add('vendor-loader recovery installer',0,n,stage)
  add('RAM loader transition',n,task,q['resident'])
  add('vendor update task',n+task,size,q['task_address'])
  data.append((offset+n+task+size,len(code)-n-task-size,'loader transition literal pool'))
  summary.append('Copy the identified vendor-loader transition to RAM and enter its normal update task.')
 elif 'screen_load'in meta:
  q=meta['screen_load'];add('bitmap chunk loader',0,q['installer_length'],stage);data.append((offset+q['installer_length'],q['length'],'grey2 image +0x%x, copied to 0x%x'%(q['image_offset'],q['address'])))
 elif 'gps_load'in meta:
  q=meta['gps_load'];n=q['length'];add('GPS resident chunk loader',0,len(code)-n,stage);data.append((offset+len(code)-n,n,'GPS resident bytes copied to 0x%x'%q['address']));summary.append('Stage the received code chunk, reset reassembly state, and return.')
 elif 'gps_return_payload'in meta:
  add('hash-guarded GPS activation',0,len(code),stage);summary.append('Hash all staged resident bytes, restore stock CPS, copy the complete resident to 0x56000, initialize its reply destination, and install its idle callback.')
 elif 'onehop_load'in meta:
  n=meta['onehop_load']['length'];add('RAM staging loader',0,len(code)-n,stage);data.append((offset+len(code)-n,n,'embedded outgoing DMR records'));summary.append('Copy '+str(n)+' embedded bytes to '+hex(meta['onehop_load']['address'])+' and return.')
 elif re.search(r'installer-message-\d+',str(path)):
  job=int(re.search(r'installer-message-(\d+)',str(path))[1])
  if job<14:add('persistent image chunk loader',0,76,stage);data.append((offset+76,len(code)-76,'linked flash-agent image bytes +0x%x..+0x%x; see the complete linked-image disassembly'%((job//2)*640,(job//2)*640+len(code)-76)))
  else:add('guarded sector commit' if job<16 else 'activation worker',0,len(code),stage)
 else:
  data.append((offset,len(code),'unclassified staged bytes; consult the named source builder'))
 return out,data,summary

def disassemble(region,names):
 data=region['bytes'];base=region['run_address'];a,d=toolchain(ROOT)
 with tempfile.TemporaryDirectory(prefix='dm32-code-') as tmp:
  p=Path(tmp);(p/'code.bin').write_bytes(data);(p/'code.S').write_text('.text\n.incbin "'+str(p/'code.bin')+'"\n');subprocess.run([str(a),'-mcpu=ck803','-EL',str(p/'code.S'),'-o',str(p/'code.o')],check=True,capture_output=True)
  raw=subprocess.run([str(d),'-d','--adjust-vma='+hex(base),str(p/'code.o')],check=True,capture_output=True,text=True).stdout
 rows=[];literals=set();regs={}
 for line in raw.splitlines():
  m=LINE.match(line)
  if not m:continue
  va=int(m[1],16);mn=m[3];op=m[4];slot=re.search(r'// (0x[0-9a-f]+)',op)
  if mn=='lrw' and slot:
   q=int(slot[1],16)
   if base<=q<base+len(data)-3:literals.add(q)
  rows.append((va,len(m[2])//2,mn,op.split('//')[0].strip()))
 def fmt(v):return names.get(v,hex(v)) if isinstance(v,int) else str(v)
 def operands(op):return [x.strip() for x in op.split(',')]
 def val(x):
  try:return int(x,0)
  except ValueError:return regs.get(x,x)
 output=[];skip=-1
 for va,n,mn,op in rows:
  if va<skip:continue
  off=va-base;note='';args=operands(op);loc=region['message_offset']+off
  if va in literals:
   n=4;skip=va+4;v=int.from_bytes(data[off:off+4],'little');mn='.word';op=hex(v);note='literal '+fmt(v)
  elif mn in ('movi','movih','lrw') and len(args)>=2:
   v=val(args[1]);v=(v<<16) if mn=='movih' and isinstance(v,int) else v;regs[args[0]]=v;note=args[0]+' = '+fmt(v)
  elif mn=='mov' and len(args)==2:regs[args[0]]=val(args[1]);note=args[0]+' = '+fmt(regs[args[0]])
  elif mn=='ori' and len(args)==3:
   v,w=val(args[1]),val(args[2]);regs[args[0]]=v|w if isinstance(v,int) and isinstance(w,int) else args[0];note=args[0]+' = '+fmt(regs[args[0]])
  elif mn in ('ld.w','ld.h','ld.b','st.w','st.h','st.b'):
   m2=re.match(r'(r\d+), \((r\d+), (0x[0-9a-f]+|\d+)\)',op)
   if m2:
    reg,br,delta=m2.groups();v=regs.get(br);addr=v+int(delta,0) if isinstance(v,int) else br+'+'+delta;bits={'w':32,'h':16,'b':8}[mn[-1]];ptr='*(u'+str(bits)+' *)'+fmt(addr)
    if mn.startswith('st'):note=ptr+' = '+fmt(regs.get(reg,reg))
    else:note=reg+' = '+ptr;regs.pop(reg,None)
  elif mn in ('bsr','jsri','jsr','jmpi','jmp'):
   target=val(args[0]);note=('tail-call ' if mn in ('jmp','jmpi') else 'call ')+fmt(target)
   if mn not in ('jmp','jmpi'):regs={k:v for k,v in regs.items() if k not in ('r0','r1','r2','r3','r12')}
   else:regs={}
  elif mn=='rts' or mn=='pop' and 'r15'in op:note='return to caller';regs={}
  elif mn in ('br','bt','bf','bez','bnez'):
   note='branch '+op;regs={}
  elif mn.startswith('cmp'):note='set condition: '+op
  elif mn in ('addi','subi','addu','subu') and len(args) in (2,3):
   left=val(args[0] if len(args)==2 else args[1]);right=val(args[-1])
   if isinstance(left,int) and isinstance(right,int):regs[args[0]]=(left+right if mn.startswith('add') else left-right)&0xffffffff;note=args[0]+' = '+fmt(regs[args[0]])
   else:regs.pop(args[0],None)
  elif args and re.fullmatch(r'r\d+',args[0]) and mn not in ('push','tst','btst','mtcr','mtlo','mthi') and not mn.startswith('st.'):
   regs.pop(args[0],None)
  output.append({'address':va,'message_offset':loc,'blocks':[loc//10,(loc+n-1)//10],'bytes':data[off:off+n].hex(),'assembly':mn+(' '+op if op else ''),'pseudocode':note})
 return output

def annotate(path,meta):
 regions_,data,summary=regions(path,meta);names=symbols(meta.get('firmware','DM32.01.01.032'))
 for k,v in next((v for k,v in meta.items() if k.endswith('_payload') and isinstance(v,dict)),{}).items():
  if isinstance(v,int) and v>=0x10000:names.setdefault(v,'payload.'+k)
 reports=[]
 for r in regions_:
  reports.append({k:v for k,v in r.items() if k!='bytes'}|{'length':len(r['bytes']),'sha256':__import__('hashlib').sha256(r['bytes']).hexdigest(),'instructions':disassemble(r,names)})
 return {'regions':reports,'data_regions':[{'message_offset':a,'length':n,'meaning':s} for a,n,s in data],'behavior':summary,'note':'Assembly is decoded from the packet bytes. Pseudocode comments describe individual instructions and known ABI calls; they are not recovered original source.'}

def block_notes(meta,start,n,code=None):
 notes=[];end=start+n;stage=meta.get('staged_address');base=meta.get('prefix_write_start',0x3c02e)
 if start<9:notes.append('application discriminator / APRS-text prefix')
 if stage is not None:
  a=stage-base;b=a+len(bytes.fromhex(meta.get('staged_hex','')))
  if start<b and end>a:notes.append('staged payload +0x%x..+0x%x'%(max(start,a)-a,min(end,b)-a))
 for a,b,label in [(760,764,'CRC32 fixup'),(810,814,'chosen copy offset'),(814,820,'adjacent reassembly bytes'),(820,824,'callback pointer'),(824,830,'specified neighboring bytes / message CRC32')]:
  if meta.get('mode')=='complete_exact' and start<b and end>a:notes.append(label)
 if code:
  for r in code['regions']:
   a=r['message_offset'];b=a+r['length']
   if start<b and end>a:notes.append(r['name'])
  for r in code['data_regions']:
   if start<r['message_offset']+r['length'] and end>r['message_offset']:notes.append(r['meaning'])
 return '; '.join(notes)

def render_code(code):
 out=['Machine-code interpretation:',code['note'],*code['behavior']]
 for r in code['regions']:
  out+=['',f"{r['name']}: message+0x{r['message_offset']:x}, executes at 0x{r['run_address']:08x}, {r['length']} bytes"]
  for q in r['instructions']:out.append(f"  msg+{q['message_offset']:04x} DBSN {q['blocks'][0]:03d}-{q['blocks'][1]:03d}  {q['address']:08x}  {q['bytes']:<8}  {q['assembly']}"+('  ; '+q['pseudocode'] if q['pseudocode'] else ''))
 for r in code['data_regions']:out.append(f"Data: message+0x{r['message_offset']:x}..+0x{r['message_offset']+r['length']:x}: {r['meaning']}")
 return '\n'.join(out)+'\n'

def render_linked_agent():
 """Decode the complete linked image once, avoiding split-instruction chunk errors."""
 folder=ROOT/'payloads/persistent-installer';m=json.loads((folder/'manifest.json').read_text());raw=(folder/'persistent-agent.bin').read_bytes();base=m['base'];end=m['symbols']['stock.0']-base
 assert __import__('hashlib').sha256(raw).hexdigest()==m['image_sha256']
 names=symbols('DM32.01.01.032')|{v:'agent.'+k for k,v in m['symbols'].items()}
 rows=disassemble({'bytes':raw[:end],'run_address':base,'message_offset':0},names)
 out=[f"Linked image SHA256 {m['image_sha256']}; {len(raw)} bytes at 0x{base:08x}.", 'Installer jobs 00/01 carry image[0:640], 02/03 carry image[640:1280], and so on.', 'A listed instruction may cross a message boundary; it executes only after the sector is assembled and committed.', 'IMAGE+ JOBS   RUN VA    BYTES     ASSEMBLY / PSEUDOCODE']
 for q in rows:
  off=q['message_offset'];last=off+len(bytes.fromhex(q['bytes']))-1;jobs=','.join(f'{j:02d}/{j+1:02d}' for j in range((off//640)*2,(last//640)*2+1,2))
  out.append(f"{off:04x}   {jobs:<7} {q['address']:08x}  {q['bytes']:<8}  {q['assembly']}"+('  ; '+q['pseudocode'] if q['pseudocode'] else ''))
 out+=['',f"Image+0x{end:x}..0x{len(raw):x}: read-only data, CPS identity bytes, test-mode word, executable activation/commit templates, DMR headers and CRC basis table.", 'The activation and commit templates execute from reassembly RAM; their actual patched packet bytes are decoded in installer messages 14–17.']
 return '\n'.join(out)+'\n'
