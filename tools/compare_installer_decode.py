#!/usr/bin/env python3
"""Compare a saved DSD-FME log with exact packets from a linked agent image."""
import argparse,hashlib,json,re
from pathlib import Path
from reproduce_installer_messages import packet_for_job
def compare(log,bundle,first_job=0,job_count=None,source_sha=None):
 m=json.loads((bundle/'manifest.json').read_text());body=(bundle/'persistent-agent.bin').read_bytes()
 if hashlib.sha256(body).hexdigest()!=m['image_sha256']:raise ValueError('image hash mismatch')
 count=m['agent_messages_per_job']-first_job if job_count is None else job_count
 if first_job<0 or count<1 or first_job+count>m['agent_messages_per_job']:raise ValueError('requested range exceeds the linked job')
 observed=[bytes.fromhex(''.join(re.findall(r'\[([0-9A-F]{2})\]',line))) for line in log.read_text().splitlines() if 'DMR PDU Payload' in line]
 jobs=[];cursor=0
 for job in range(first_job,first_job+count):
  payload,frames=packet_for_job(bundle,body,job);header=frames[:12];want=[payload[i:i+10] for i in range(0,len(payload),10)]
  match=next((i for i in range(cursor,len(observed)) if observed[i]==header and observed[i+1:i+84]==want),None)
  jobs.append({'job':job,'header_hex':header.hex(),'payload_sha256':hashlib.sha256(payload).hexdigest(),'pdu_index':match,'matched':match is not None})
  if match is not None:cursor=match+84
 return {'scope':'captured DMR header and all 83 ten-byte data fields for each selected message','source_capture_sha256':source_sha,'dsd_log_sha256':hashlib.sha256(log.read_bytes()).hexdigest(),'image_sha256':m['image_sha256'],'expected_jobs':len(jobs),'matched_jobs':sum(x['matched'] for x in jobs),'jobs':jobs,'passed':all(x['matched'] for x in jobs)}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--log',type=Path,required=True);p.add_argument('--bundle',type=Path,required=True);p.add_argument('--first-job',type=int,default=0);p.add_argument('--job-count',type=int);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 try:r=compare(a.log,a.bundle,a.first_job,a.job_count)
 except ValueError as e:p.error(str(e))
 a.out.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({k:v for k,v in r.items() if k!='jobs'},indent=2))
 if not r['passed']:raise SystemExit(1)
if __name__=='__main__':main()
