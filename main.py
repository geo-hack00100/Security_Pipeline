import argparse,json
from orchestrator.pipeline_engine import PipelineEngine
def main():
 p=argparse.ArgumentParser();p.add_argument("report");p.add_argument("--case-id",default="case-local");p.add_argument("--out");a=p.parse_args()
 with open(a.report,encoding="utf8") as f:r=json.load(f)
 result=PipelineEngine().run(a.case_id,r)
 data=json.dumps(result,indent=2,ensure_ascii=False)
 if a.out:
  with open(a.out,"w",encoding="utf8") as f:f.write(data)
 else:print(data)
if __name__=="__main__":main()
