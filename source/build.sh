set -e; cd "$(dirname "$0")"; node_modules/.bin/esbuild app.js --bundle --format=esm --minify --outfile=app.min.js --log-level=error
python3 - <<'P'
b='https://j-mosco.github.io/controller-hardware-dev/'; T='Open source robot controller in 3D'; D='3D boards, PCB layers, parts, files.'
og=''.join(f'<meta property="og:{k}" content="{v}">' for k,v in [('type','website'),('title',T),('description',D),('url',b),('image',b+'preview.png'),('image:width','1280'),('image:height','640')])+'<meta name="twitter:card" content="summary_large_image">\n'
h=open('page.html').read().replace('OGTAGS',og)+'<script type="module">'+open('app.min.js').read().replace('</script','<\\/script')+'</script></html>'
open('../index.html','w').write(h); print(len(h)/1e6,'MB')
P
