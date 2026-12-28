import base64,subprocess
s=open('src.html',encoding='utf-8').read()
open('c.txt','w',encoding='utf-8').write(''.join(sorted(set(s)|set(map(chr,range(32,127))))))
subprocess.run(['pyftsubset','/home/claude/node_modules/pretendard/dist/web/variable/woff2/PretendardVariable.woff2','--text-file=c.txt','--flavor=woff2','--output-file=s.woff2','--layout-features=*'],check=True)
b=base64.b64encode(open('s.woff2','rb').read()).decode()
s=s.replace('/*FONT*/','@font-face{font-family:"PretendardSub";font-weight:45 920;font-display:swap;src:url(data:font/woff2;base64,'+b+') format("woff2")}')
open('../../docs/onboarding/index.html','w',encoding='utf-8').write(s);print(len(s))
