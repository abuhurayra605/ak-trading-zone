import json
ev = None
try:
  u_ = ("https://nfs.faireconomy.media/"
    "ff_calendar_thisweek.json")
  ev = [e for e in json.loads(get(u_))
    if e.get("impact") == "High"]
  print("FF events:", len(ev))
except Exception as e:
  print("Failed: Forex Factory", e)
data = json.dumps(ev).replace("<", "\\u003c")
page = """
<div id="pf" hidden></div>
<script>
(()=>{
const ev=__DATA__;
const pf=$("#pf");
$("#pt").before(pf);
const add=(t,x)=>{
 const e=document.createElement(t);
 e.textContent=x;pf.append(e);return e};
add("h2","High Impact News (your time)");
const a=add("a","Open Forex Factory");
a.href="https://www.forexfactory.com/calendar";
if(!ev)add("p","Data not available now.");
else if(!ev.length)
 add("p","No high impact event this week.");
const rows=(ev||[]).map(e=>{
 const p=add("p","");
 p.style.textAlign="left";
 return [e,p]});
function tick(){
 rows.forEach(([e,p])=>{
  const t=new Date(e.date);
  const m=Math.round((t-Date.now())/60000);
  const left=m<0?"Passed"
   :"in "+Math.floor(m/60)+"h "+m%60+"m";
  p.textContent="🔴 "+e.country+" | "
   +e.title+" | "+t.toLocaleString()
   +" | "+left
   +" | Forecast: "+(e.forecast||"-")
   +" | Previous: "+(e.previous||"-");
  p.style.opacity=m<0?.45:1;
 });
}
tick();setInterval(tick,60000);
const prev=tab;
tab=function(id){
 prev(id);pf.hidden=id!="f"};
btn("⚡ High News",()=>tab("f"),"f");
$("nav").insertBefore($("#f"),$("#n"));
})();
</script>
""".replace("__DATA__", data)
with open("site/index.html", "a",
    encoding="utf-8") as f:
  f.write(page)
