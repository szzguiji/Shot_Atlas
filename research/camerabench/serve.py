"""Serve the research UI and indexed assets only, on IPv4 loopback."""
import http.server, webbrowser, sys
from urllib.parse import unquote,urlsplit
from bench import ROOT,OUT,REPORT,DATA,read

def resources():
    files=[p for p in REPORT.iterdir() if p.suffix in ('.html','.css','.js','.md','.json','.csv')]
    files.extend([OUT/name for name in ('library.js','cards.js','split.json','catalog.json','representatives.json')])
    files.append(ROOT/'research/camerabench/README.md')
    for r in read(OUT/'split.json'):
        i=r['id']
        files.extend([OUT/'detail'/(i+'.js'),OUT/'stills'/(i+'.jpg'),DATA/'videos_gif'/(i+'.gif')])
    return {'/'+p.relative_to(ROOT).as_posix():p for p in files if p.is_file() and not p.is_symlink()}

class Handler(http.server.SimpleHTTPRequestHandler):
    def send_head(self):
        # Match exact URL paths before handing off to the file reader.
        permitted=self.server.files.get(unquote(urlsplit(self.path).path))
        if not permitted or self.headers.get('Host')!=f'127.0.0.1:{self.server.server_port}':
            self.send_error(404)
            return
        self.target=permitted
        return super().send_head()

    def translate_path(self,path):
        return str(self.target)

    def end_headers(self):
        self.send_header('Cross-Origin-Resource-Policy','same-origin')
        self.send_header('X-Content-Type-Options','nosniff')
        super().end_headers()

    extensions_map={**http.server.SimpleHTTPRequestHandler.extensions_map,'.js':'text/javascript','.md':'text/plain; charset=utf-8'}

if __name__=='__main__':
    with http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler) as server:
        server.files=resources()
        link=f'http://127.0.0.1:{server.server_port}/reports/TASK_001/index.html'
        print(link,flush=True)
        if '--no-open' not in sys.argv:
            webbrowser.open(link)
        try:server.serve_forever()
        except KeyboardInterrupt:pass
