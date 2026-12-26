"""A small file server that supports byte ranges, so that films can be moved in tests: python3 serve.py PORT FOLDER"""
import sys,os,re
from http.server import SimpleHTTPRequestHandler as H,ThreadingHTTPServer as T
class S(H):
    protocol_version="HTTP/1.1"
    def log_message(s,*a): pass
    def send_head(s):
        r=s.headers.get("Range"); p=s.translate_path(s.path)
        if r and os.path.isfile(p):
            n=os.path.getsize(p); m=re.match(r"bytes=(\d*)-(\d*)",r); a=int(m[1] or 0); b=min(n-1,int(m[2] or n-1)); f=open(p,"rb"); f.seek(a); s.send_response(206); s.send_header("Content-Type",s.guess_type(p)); s.send_header("Content-Range",f"bytes {a}-{b}/{n}"); s.send_header("Content-Length",str(b-a+1)); s.send_header("Accept-Ranges","bytes"); s.end_headers(); import io; return io.BytesIO(f.read(b-a+1))
        return super().send_head()
os.chdir(sys.argv[2]); T(("",int(sys.argv[1])),S).serve_forever()
