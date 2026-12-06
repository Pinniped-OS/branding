import glob, os, re, sys
# Turn canvas boards (project/*.dc.html) into standalone pages: render.py [SRC_DIR] [OUT_DIR]
SRC = sys.argv[1] if len(sys.argv) > 1 else "project"
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "design")
os.makedirs(OUT, exist_ok=True)
SHIM = r'''<script>
(function(){
const xdc=document.querySelector('x-dc'), sc=document.querySelector('script[data-dc-script]');
xdc.style.display='block';
const h=xdc.querySelector('helmet'); if(h){ while(h.firstChild) document.head.appendChild(h.firstChild); h.remove(); }
const P=JSON.parse(sc.dataset.props||'{}'), props={}; for(const k in P) if(k[0]!=='$') props[k]=P[k].default;
const q=new URLSearchParams(location.search); q.forEach((v,k)=>{props[k]=v});
let render=()=>{};
class DCLogic{constructor(){this.props=props;this.state={};} setState(p){Object.assign(this.state,p);render();}}
const Component=new Function('DCLogic',sc.textContent+'\n;return Component;')(DCLogic);
const inst=new Component(), src=xdc.cloneNode(true);
const ev=(e,s)=>new Function('s','with(s){return ('+e+')}')(s);
const sub=(str,s)=>{const m=str.match(/^\s*\{\{([\s\S]*?)\}\}\s*$/); if(m) return ev(m[1],s); return str.replace(/\{\{([\s\S]*?)\}\}/g,(_,e)=>{const v=ev(e,s);return v==null?'':v;});};
const dyn=(n)=>n.nodeType===1&&(n.outerHTML.includes('{{')||n.querySelector('sc-for,sc-if')||/^sc-/i.test(n.localName));
function build(n,s,out){
 if(n.nodeType===3){const v=sub(n.nodeValue,s);out.appendChild(document.createTextNode(v==null?'':String(v)));return;}
 if(n.nodeType!==1)return;
 if(!dyn(n)){out.appendChild(n.cloneNode(true));return;}
 const t=n.localName;
 if(t==='sc-for'){const l=sub(n.getAttribute('list'),s)||[],as=n.getAttribute('as');l.forEach(it=>{const c=Object.create(s);c[as]=it;n.childNodes.forEach(k=>build(k,c,out));});return;}
 if(t==='sc-if'){if(sub(n.getAttribute('value'),s))n.childNodes.forEach(k=>build(k,s,out));return;}
 const el=document.createElementNS(n.namespaceURI,n.localName);
 for(const a of n.attributes){
  if(a.name.startsWith('hint-'))continue;
  if(/^on/.test(a.name)&&a.value.includes('{{')){const f=sub(a.value,s);let e=a.name.slice(2);if(e==='change'&&n.localName==='input')e='input';if(typeof f==='function')el.addEventListener(e,f);continue;}
  const v=sub(a.value,s);el.setAttribute(a.name,v==null?'':String(v));
 }
 n.childNodes.forEach(k=>build(k,s,el));out.appendChild(el);
}
render=()=>{const s=Object.assign({},inst.props,inst.renderVals?inst.renderVals():{});const f=document.createDocumentFragment();src.childNodes.forEach(c=>build(c,s,f));
 const a=document.activeElement,id=a&&a.id,pos=a&&a.selectionStart;xdc.replaceChildren(f);if(id){const e=document.getElementById(id);if(e){e.focus();try{e.setSelectionRange(pos,pos);}catch(_){}}}};
render();
})();
</script>'''
for f in sorted(glob.glob(os.path.join(SRC, "*.dc.html"))):
    s = open(f).read()
    s = s.replace('<script src="./support.js"></script>', '')
    s = re.sub(r'href="([A-Za-z]+)\.dc\.html"', r'href="\1.html"', s)
    s = s.replace("</body>", SHIM + "\n</body>")
    open(os.path.join(OUT, os.path.basename(f).replace(".dc.html", ".html")), "w").write(s)
print(len(os.listdir(OUT)))
