import sys,json,subprocess
t=json.load(open('targets.json'))
for path,tg in t:
    cmd=['curl','-s','-o','/dev/null','-w','%{http_code}\n',tg['url']]
    for p in tg['parameters']:
        cmd+=['--form-string',f"{p['name']}={p['value']}"]
    cmd+=['-F',f'file=@{path}']
    print(path, subprocess.run(cmd,capture_output=True,text=True).stdout.strip())
