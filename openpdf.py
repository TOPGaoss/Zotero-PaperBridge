import sys,secrets,time,webbrowser,json,base64
from pathlib import Path
from http.server import BaseHTTPRequestHandler,HTTPServer
def page(path):
 local=Path(__file__).with_name('pdf_ai_v2.0.html')
 html=(local if local.is_file() else Path.home()/'Desktop/论文翻译器/pdf_ai_v2.0.html').read_text(encoding='utf-8-sig')
 name=json.dumps(path.name).replace('<',r'\u003c')
 data=base64.b64encode(path.read_bytes()).decode()
 js="""<script>
window.addEventListener('DOMContentLoaded',async()=>{

try{
const b=atob('"""+data+"""');
const bytes=new Uint8Array(b.length);
for(let i=0;i<b.length;i++)bytes[i]=b.charCodeAt(i);
if(!window.pdfjsLib) throw Error('PDF.js 未加载，请检查网络后从 Zotero 重新打开');
await handleLocalPDFFile(new File([bytes],"""+name+""",{type:'application/pdf'}));
}catch(e){alert('自动载入失败：'+e.message)}
},{once:true});
</script>"""
 head,closing,tail=html.rpartition('</body>')
 if not closing:raise ValueError('Missing closing body tag')
 return (head+js+closing+tail).encode('utf8')
def main(path):
 if path.suffix.lower()!='.pdf' or not path.is_file():raise ValueError('PDF')
 token='/'+secrets.token_urlsafe(32)
 class H(BaseHTTPRequestHandler):
  def log_message(self,*args):pass
  def do_GET(self):
   if self.path!=token or self.headers.get('Host')!='127.0.0.1:'+str(self.server.server_port):return self.send_error(404)
   body=page(path)
   self.send_response(200)
   for key,val in [('Content-Type','text/html; charset=utf-8'),('Cache-Control','no-store'),('Referrer-Policy','no-referrer'),('X-Frame-Options','DENY'),('Content-Length',str(len(body)))]:self.send_header(key,val)
   self.end_headers();self.wfile.write(body);self.server.done=True
 with HTTPServer(('127.0.0.1',0),H) as srv:
  srv.timeout=1;srv.done=False
  webbrowser.open('http://127.0.0.1:'+str(srv.server_port)+token)
  end=time.monotonic()+80
  while time.monotonic()<end and not srv.done:srv.handle_request()
if __name__=='__main__':main(Path(sys.argv[1]))
