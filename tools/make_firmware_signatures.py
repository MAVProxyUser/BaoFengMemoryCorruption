#!/usr/bin/env python3
import argparse,json,sys,collections
from pathlib import Path
from firmware_scan_core import image,disassemble,Matcher,windows,at
ROOT=Path(__file__).resolve().parents[1];REL=ROOT;CACHE=ROOT/'runs/firmware-disassembly-cache'
CODE={'dmr.header':0x30249d4,'dmr.block':0x3024fd8,'dmr.unchecked_copy':0x3025064,'aprs.store':0x3061fdc,'aprs.store_copy':0x30620bc,'aprs.popup':0x3062970,'aprs.popup_copy':0x30629aa,'aprs.nth_comma':0x30113b4,'aprs.decode_position':0x305ca5c,'aprs.menu_notify':0x3047c9c,'aprs.menu_continue':0x3047d02,'aprs.count_reader':0x306190c,'aprs.record_reader':0x3061960,'aprs.delete_all':0x3062140,'os.memcpy':0x2b338,'os.irq_save':0x1018c,'os.irq_restore':0x1019c,'os.sched_lock':0x1023c,'os.sched_unlock':0x10260,'os.idle_caller':0x106cc,'cps.transmit':0x302b2e8,'ui.draw_string':0x3018578,'ui.post_event':0x3054c4c,'ptt.flag_post':0x300c494,'flash.erase_callsite':0x301c646,'flash.program_callsite':0x301c668,'flash.erase':0x2bde8,'flash.program':0x2beb8,'dmr.tx_alloc':0x3028fb0,'dmr.tx_enqueue':0x3029014,'dmr.select_channel':0x30576ec,'dmr.data_call_setup':0x301db6c,'dmr.start_data_call':0x30235b8,'dmr.post_tx_event':0x300d0a4}
DATA={'dmr.base':0x3bfd4,'dmr.config_base':0x33a40,'dmr.rx_state':0x3c370,'dmr.rx_accumulator':0x3b834,'dmr.tx_queue_state':0x3c44c,'radio.frequency_pair':0x3df50,'os.idle_hook':0x423fc,'os.tick':0x42408,'os.current_tcb':0x42238,'os.tick_hook':0x423ec,'os.stat_hook':0x42400,'os.switch_hook':0x42754,'ui.deferred_callback':0x3e16c,'ptt.flag_group':0x3a270,'ptt.timeout_counter':0x3ea34,'aprs.position_buffer':0x3e694,'aprs.record_length':0x3ed78,'aprs.display_input':0x3f83c,'flash.context':0x18000a5c,'aprs.logical_map':0x2fe48}
EXTRA={'ui.fill_rect':0x3017c50,'ui.set_window':0x3017c38}
def make(target):
 ref=image(REL/'firmware/dm32-01.01.032-stock.bin');ins=disassemble(ref,REL,CACHE);match=Matcher(ins);by={x['a']:i for i,x in enumerate(ins)};symbols={}
 def add(key,kind,addr,ii=ins,mm=match,bb=by,reference='DM32.01.01.032'):
  indices=[bb[addr]] if kind=='code' and addr in bb else [i for i,x in enumerate(ii) if x['m']=='lrw' and x['v']==addr] if kind=='literal' else []
  pats=[]
  for i in indices:
   for w in windows(ii,i):
    if mm.matches(w['tokens'],w['anchor'])==[i]:pats.append(w)
  seen=set();unique=[]
  for w in pats:
   q=tuple(w['tokens']),w['anchor']
   if q not in seen:seen.add(q);unique.append(w)
  symbols[key]={'kind':kind,'reference':reference,'reference_address':addr,'patterns':unique}
 for k,a in CODE.items():add(k,'code',a)
 for k,a in DATA.items():add(k,'literal',a)
 other=image(ROOT/'firmware/stock-images/DM32.00.01.048-c7c46f9f131f.bin');oi=disassemble(other,REL,CACHE);om=Matcher(oi);ob={x['a']:i for i,x in enumerate(oi)}
 for k,a in EXTRA.items():add(k,'code',a,oi,om,ob,'DM32.00.01.048')
 newer=image(REL/'firmware/dm32-01.01.049-update.bin');ni=disassemble(newer,REL,CACHE);nm=Matcher(ni);nb={x['a']:i for i,x in enumerate(ni)}
 for k,addr in {'ui.draw_string':0x30188b0}.items():
  idx=nb[addr]
  for w in windows(ni,idx):
   if nm.matches(w['tokens'],w['anchor'])==[idx]:w.update(reference='DM32.01.01.049',reference_address=addr);symbols[k]['patterns'].append(w)
 target.parent.mkdir(parents=True,exist_ok=True);target.write_text(json.dumps({'schema':'dm32-firmware-signatures/1','reference_sha256':ref['sha256'],'symbols':symbols},indent=2)+'\n');print('Symbols',len(symbols),'patterns',sum(len(x['patterns']) for x in symbols.values()));print('No patterns:',[k for k,v in symbols.items() if not v['patterns']])
if __name__=='__main__':
 p=argparse.ArgumentParser(description='Rebuild normalized instruction signatures from bundled stock reference images');p.add_argument('--out',type=Path,required=True);a=p.parse_args();make(a.out)
