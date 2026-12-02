import tempfile,subprocess,json
from pathlib import Path
with tempfile.TemporaryDirectory(prefix="oneploom-case-ignore-") as d:
 root=Path(d);subprocess.run(["git","init","--quiet",str(root)],check=True)
 (root/".HARNESS/state").mkdir(parents=True);(root/".HARNESS/state/secret").write_text("fixture")
 subprocess.run(["git","-C",str(root),"add","-f",".HARNESS/state/secret"],check=True)
 result={}
 for pattern in [".harness",":(icase).harness"]:
  p=subprocess.run(["git","-C",str(root),"ls-files","--cached","-z","--",pattern],capture_output=True)
  result[pattern]={"exit":p.returncode,"files":p.stdout.decode("utf8").split("\0")}
 print(json.dumps(result))
