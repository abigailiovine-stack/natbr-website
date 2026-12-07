import re,base64,io
from PIL import Image
s=open('/workspace/hd.html').read()
css=s[s.index('<style>')+7:s.index('</style>')]
css=re.sub(r'#hd \.i1\{.*?\}#hd \.i2\{.*?\}#hd \.c1\{.*?\}#hd \.c2\{.*?\}#hd \.c3\{.*?\}\n','',css,flags=re.S)
assert 'base64' not in css
css=css.replace('@media(max-width:700px){#hd .wrap{padding:0 20px}','@media(max-width:700px){#hd .wrap{padding:0 20px!important}',1)
css+="""
#hd .hero p{margin:0 0 8px}#hd .hero p:last-of-type{margin-bottom:28px}
#hd .nav{border-bottom:1px solid var(--line);background:#fff}#hd .nav .wrap{display:flex;flex-wrap:wrap;gap:6px 26px;padding-top:14px;padding-bottom:14px;align-items:center}
#hd .nav a{font-weight:700;font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:var(--navy)}#hd .nav a.on{color:var(--blue);border-bottom:2px solid var(--blue)}
#hd .nav .donate{margin-left:auto;padding:8px 18px;font-size:13px;color:#fff!important}
#hd .isec{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}#hd .isec.rev .im{order:2}
#hd .isec .im{height:340px;background-size:cover;background-position:center}
#hd .isec h2{font-size:30px;line-height:1.25;color:var(--navy);margin:6px 0 16px}#hd .isec p{font-size:18px;line-height:1.6;color:#333;margin-bottom:12px}
#hd .isec .lead{font-family:'Libre Baskerville',Georgia,serif;font-size:20px;color:var(--navy)}
#hd .soon{position:absolute;left:0;right:0;bottom:0;background:rgba(11,42,74,.9);color:#fff;font-weight:700;letter-spacing:.14em;text-transform:uppercase;font-size:13px;padding:10px 16px;text-align:center}
#hd .pill{display:inline-block;border:1px solid var(--navy);color:var(--navy);font-weight:700;font-size:12px;letter-spacing:.14em;text-transform:uppercase;padding:6px 12px;margin-top:6px}
#hd .pr{display:grid;grid-template-columns:repeat(3,1fr);gap:32px}#hd .pr div{border-top:3px solid var(--navy);padding-top:14px}#hd .pr h3{font-size:19px;color:var(--navy);margin-bottom:8px}#hd .pr p{color:#444;line-height:1.55}
#hd .plain{font-size:20px;line-height:1.6;color:#333;max-width:760px}
#hd .foot{background:#f6f7f9;border-top:4px solid var(--navy);padding:40px 0}#hd .foot p{color:#444;font-size:16px}
@media(max-width:700px){#hd .nav .wrap{padding:12px 20px!important;gap:8px 18px}#hd .nav .donate{margin-left:0}#hd .isec,#hd .pr{grid-template-columns:1fr;gap:24px}#hd .isec.rev .im{order:0}#hd .isec .im{height:220px}#hd .isec h2{font-size:24px}#hd .isec p{font-size:17px}#hd .plain{font-size:18px}#hd section{padding:44px 0}#hd .vid{padding:20px}}
"""
css+="""
#hd{overflow-x:hidden;max-width:100%}#hd img,#hd video,#hd iframe{max-width:100%;height:auto}#hd h1,#hd h2,#hd h3,#hd p,#hd span{overflow-wrap:break-word}
@media(max-width:700px){#hd .wrap,#hd .hero{padding-left:20px!important;padding-right:20px!important;max-width:100%}#hd .stats .wrap,#hd .stats.two .wrap,#hd .cards,#hd .issues,#hd .upd,#hd .vid,#hd .isec,#hd .pr,#hd .hero{grid-template-columns:1fr!important}#hd .donate{max-width:100%;text-align:center}#hd .mission blockquote{font-size:19px}#hd .ctr .hero{padding-left:20px!important;padding-right:20px!important}#hd .bfbtns .donate,#hd .bfbtns .btn{display:block;width:100%;margin:0 0 12px}}
"""
css+="""
#hd .stat .tag,#hd .stat b,#hd .stat span,#hd .stat em{display:block;position:static!important;float:none}#hd .stat .tag{line-height:1.3;margin:0 0 12px}#hd .stat b{line-height:1.15;margin:0 0 10px}#hd .stat span{line-height:1.4;margin:0 0 8px}#hd .stat em{line-height:1.4}
@media(max-width:700px){#hd .nav{display:none!important}#hd h2{margin-top:32px!important}#hd .sh h2,#hd .isec h2,#hd .dband h2,#hd .call h2{margin-top:32px!important}#hd .stat b{font-size:38px}
#hd .hero .donate,#hd .hero .btn,#hd .bfbtns a{margin-bottom:16px}#hd .hero>div:first-child{padding-bottom:24px}#hd .hero .donate+p{margin-top:24px!important}
#hd .call p.ph{margin-top:16px}#hd .hero p[style]{margin-bottom:32px!important}
#hd .isec{gap:16px!important}#hd .isec .im{height:220px!important;min-height:0;margin:0!important}#hd section[style*="56px 0"]{padding:24px 0!important}#hd .heroimg{margin:0!important}}
"""
def img(f,w=640,q=50):
    im=Image.open('/workspace/'+f).convert('RGB'); im.thumbnail((w,w*2))
    b=io.BytesIO(); im.save(b,'JPEG',quality=q,optimize=True)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
P='hd-photos/'
NAV=[('Home','/home-draft','home'),('Issues','/issues-draft','issues'),('Research','/research-draft','research'),('Legal Watch','/legal-watch-draft','legal'),('Events','/events-draft','events'),('About','/about-draft','about'),('Maternal Health','/maternal-health-draft','mh'),('Change','/change-draft','change'),('Bright Future','/bright-future-draft','bf')]
def page(slug,cur,imgs,body):
    cls=''.join('#hd .%s{background-image:url(%s)}'%(k,img(v)) for k,v in imgs.items())
    items=NAV
    nav='<div class="nav"><div class="wrap">'+''.join('<a href="%s"%s>%s</a>'%(u,' class="on"' if k==cur else '',n) for n,u,k in items)+'<a class="donate" href="/donate-draft">Donate</a></div></div>'
    foot='<section class="foot"><div class="wrap"><p>Every system claims to protect safety. The test is whether it also protects liberty.</p><p style="margin-top:10px"><a href="/change-draft" style="color:var(--blue);font-weight:700">The case for change</a> &#183; Contact info@natbr.org</p></div></section>'
    html='<div id="hd"><style>'+css+cls+'</style>\n'+body+'\n'+foot+'\n</div>'
    open('/workspace/natbr-pages/%s.html'%slug,'w').write(html); print(slug,len(html))
def isec(k,h,lead,ps,im,rev=False):
    return '<section style="padding:%s"><div class="wrap isec%s"><div class="im %s"></div><div><div class="tag">%s</div><h2>%s</h2><p class="lead">%s</p>%s</div></div></section>'%('64px 0 0' if False else '56px 0',' rev' if rev else '',im,k,h,lead,''.join('<p>%s</p>'%p for p in ps))
# Issues
b='''<div class="wrap hero"><div><div class="kicker">The Issues</div><h1>Four issues. One system that has to change.</h1><p>Families deserve a safe birth.</p><p>They deserve a real choice.</p><p>Here is where we stand.</p><a class="btn solid" href="/change-draft">Read the case for change</a><a class="btn" href="/legal-watch-draft">Legal &amp; legal watch</a></div><div class="heroimg i1"></div></div>'''.replace('Legal &amp; legal watch','Legislative &amp; Legal Watch')
b+=isec('Issue 1','Access','When the nearest labor and delivery unit is 45 minutes away, every minute counts.',['331 rural hospitals stopped delivering babies between 2011 and 2024 (Chartis, 2026).','At least 96 labor and delivery units closed in 35 states from 2024 to early 2026 (March of Dimes, 2026).','Hospital mergers, insurance economics and staffing shortages did this.','1 in 3 U.S. counties is a maternity care desert.','In a maternity care desert, families often rely on traditional Midwives.','Access is not a luxury. It is the whole point.'],'a1')
b+=isec('Issue 2','Informed Consent &amp; Choice',"A family's lawful choice is not evidence of harm.",['Informed consent has a second half: informed refusal.','A mother who has the facts and says no is using her right.','She is not a problem to be managed.','1 in 5 U.S. mothers reported mistreatment during maternity care (CDC, 2023).','Restore informed refusal in every clinical guideline.'],'a2',True)
b+=isec('Issue 3','Safe Transfers','A good transfer means the phone is answered and the hospital is ready.',['Records arrive with the mother. Providers are ready, including with blood.','A bad transfer means delay, blame, and a family afraid to call next time.','We support Safe Passages: safe, respectful transfers, with continuity between Midwives and hospitals.','Hospitals should publish what they have on site, like blood and anesthesia.'],'a3')
b+=isec('Issue 4','Midwifery Protections','Credentials and licensure can narrow the practice. They do not define it.',['Traditional midwifery is knowledge passed from Midwife to Midwife.','In 2023 UNESCO recognized midwifery as part of the heritage of humanity.','Protect traditional midwifery and the families who choose it.','Gross negligence and abuse stay fully actionable. Protection is not a shield for harm.'],'a4',True)
b+='''<section style="padding-top:8px"><div class="wrap"><div class="sh"><h2>Featured Video</h2></div><div class="vid"><div class="im i2"><div class="soon">Video coming soon</div></div><div><div class="tag">Heritage Film</div><h3>Midwifery Is a Heritage. Not a Crime.</h3><p style="color:#444;line-height:1.55">A short film on the Midwives who have served American families for more than two centuries.</p><span class="pill">Video coming soon</span></div></div></div></section>
<section class="mission"><div class="wrap"><blockquote>&#8220;Families possess a fundamental right to make informed decisions regarding pregnancy, birth, and newborn care.&#8221;</blockquote><a class="btn" href="/about-draft" style="border-color:#fff;color:#fff">Our mission</a></div></section>
<section class="dband"><div class="wrap"><div><h2>Change starts here.</h2><p>Your gift goes directly to grassroots efforts.</p></div><a class="donate" href="/donate-draft" style="font-size:16px;padding:16px 36px">Donate</a></div></section>'''
page('issues-draft','issues',{'i1':P+'c_1677682693104-bc4758db3b45.jpg','i2':'video2/stills/h01_cabin.jpg','a1':P+'c_1581952976057-3a95405e28b0.jpg','a2':P+'c_1543342384-1f1350e27861.jpg','a3':P+'c_1759802147023-b74ae7d982c2.jpg','a4':P+'c_1560707854-fb9a10eeaace.jpg'},b)
# Legal
b='''<div class="wrap hero"><div><div class="kicker">Legislative &amp; Legal Watch</div><h1>What is happening, stated plainly.</h1><p>Facts only.</p><p>Updates are posted here as they are confirmed.</p><a class="btn solid" href="/issues-draft">Read the issues</a><a class="btn" href="/events-draft">Join the monthly call</a></div><div class="heroimg i1"></div></div>
<section style="padding-top:0"><div class="wrap legal"><div class="sh"><h2>Current Items</h2></div><ul>
<li><b>States</b><span>We track birth freedom bills and cases across the country.</span></li>
<li><b>State example &#183; Pennsylvania</b><span>Injunction hearing held Aug 5, 2026. Awaiting ruling.</span></li>
<li><b>Federal</b><span>NATBR met with HHS leadership, January 2026.</span></li></ul></div></section>
<section class="call"><div class="wrap"><h2>Stay with us.</h2><p>Join the Monthly Community Call.</p><a class="btn solid" href="/events-draft">See events</a></div></section>
<section class="dband"><div class="wrap"><div><h2>Change starts here.</h2><p>Your gift goes directly to grassroots efforts.</p></div><a class="donate" href="/donate-draft" style="font-size:16px;padding:16px 36px">Donate</a></div></section>'''
page('legal-watch-draft','legal',{'i1':P+'c_1755190897799-bd281798d122.jpg'},b)
# Events
b='''<div class="wrap hero"><div><div class="kicker">Events</div><h1>Monthly Community Call</h1><p>Join NATBR each month on Zoom.</p><p>Guest speakers. Straight talk.</p><span class="donate" role="button">Register</span><p style="font-size:16px;color:var(--mute);margin:20px 0 0">Next call and speaker: coming soon.</p></div><div class="heroimg i1"></div></div>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What to expect</h2></div><div class="pr"><div><h3>Where</h3><p>On Zoom. Join from anywhere.</p></div><div><h3>Who</h3><p>Guest speakers each month.</p></div><div><h3>When</h3><p>Next call and speaker: coming soon.</p></div></div></div></section>
<section class="call"><div class="wrap"><h2>Read the issues first.</h2><p>Know where we stand.</p><a class="btn solid" href="/issues-draft">The issues</a></div></section>
<section class="dband"><div class="wrap"><div><h2>Change starts here.</h2><p>Your gift goes directly to grassroots efforts.</p></div><a class="donate" href="/donate-draft" style="font-size:16px;padding:16px 36px">Donate</a></div></section>'''
page('events-draft','events',{'i1':P+'c_1773243086564-a444f7d8a61b.jpg'},b)
# About
b='''<div class="wrap hero"><div><div class="kicker">About NATBR</div><h1>National Alliance for Traditional Birth Rights</h1><p>For more than two centuries, traditional Midwives have served American families.</p><p>We work so families keep the right to choose them.</p><a class="btn solid" href="/issues-draft">Read the issues</a><a class="btn" href="/change-draft">The case for change</a></div><div class="heroimg i1"></div></div>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Mission</h2></div><p class="plain">NATBR works to protect families&#8217; right to make informed decisions about pregnancy, birth, and newborn care. That includes the right to choose traditional midwifery and community-based birth. And it means protecting the Midwives who serve them.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>Principles</h2></div><div class="pr">
<div><h3>Heritage is practice</h3><p>Licensure and credentials narrow the category. They do not define it.</p></div>
<div><h3>Informed refusal</h3><p>Informed consent includes informed refusal.</p></div>
<div><h3>Safe transfers</h3><p>Respectful, free of blame.</p></div>
<div><h3>Data with Midwives</h3><p>Collected with Midwives, not around them.</p></div>
<div><h3>Birth freedom</h3><p>Traditional practice that meets disclosure and transfer conditions needs no license.</p></div>
<div><h3>Never a shield for harm</h3><p>Gross negligence and abuse are always actionable.</p></div></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What NATBR does</h2></div><div class="pr">
<div><h3>Outreach</h3><p>National and state outreach.</p></div>
<div><h3>Education</h3><p>Public education and policy research.</p></div>
<div><h3>Documentation</h3><p>Documenting enforcement and consent violations.</p></div></div>
<p class="plain" style="margin-top:28px">We also work on Birth Freedom legislation. See <a href="/legal-watch-draft" style="color:var(--blue);font-weight:700">Legislative &amp; Legal Watch</a> and <a href="/events-draft" style="color:var(--blue);font-weight:700">Events</a>.</p></div></section>
<section class="dband"><div class="wrap"><div><h2>Change starts here.</h2><p>Your gift goes directly to grassroots efforts.</p></div><a class="donate" href="/donate-draft" style="font-size:16px;padding:16px 36px">Donate</a></div></section>'''
page('about-draft','about',{'i1':P+'c_1560707854-fb9a10eeaace.jpg'},b)

# ---- New pages (Oct 20) ----
css+="""
#hd .ctr{text-align:center}#hd .ctr .hero{display:block;max-width:820px;margin:0 auto;text-align:center}#hd .ctr p{margin-left:auto;margin-right:auto}
#hd .narrow{max-width:820px;margin:0 auto}#hd .narrow p{font-size:19px;line-height:1.6;color:#333;margin:0 0 10px}
#hd .stats.two .wrap{grid-template-columns:repeat(2,1fr)}
#hd .srcline{font-size:12px;color:var(--mute);padding:10px 32px 16px!important;border-top:1px solid var(--line)}
#hd .srcs{font-size:14px;color:var(--mute);line-height:1.6}#hd .srcs a{color:var(--blue)}
@media(max-width:700px){#hd .stats.two .wrap{grid-template-columns:1fr}#hd .srcline{padding:10px 20px 16px!important}#hd .narrow p{font-size:17px}}
"""

_hd=open('/workspace/hd.html').read()
I2=re.search(r'#hd \.i2\{background-image:url\((data:image/jpeg;base64,[^)]+)\)\}',_hd).group(1)
def page2(slug,cur,imgs,body,raw={}):
    cls=''.join('#hd .%s{background-image:url(%s)}'%(k,img(v)) for k,v in imgs.items())+''.join('#hd .%s{background-image:url(%s)}'%(k,v) for k,v in raw.items())
    nav='<div class="nav"><div class="wrap">'+''.join('<a href="%s"%s>%s</a>'%(u,' class="on"' if k==cur else '',n) for n,u,k in NAV)+'<a class="donate" href="/donate-draft">Donate</a></div></div>'
    foot='<section class="foot"><div class="wrap"><p>Every system claims to protect safety. The test is whether it also protects liberty.</p><p style="margin-top:10px"><a href="/change-draft" style="color:var(--blue);font-weight:700">The case for change</a> &#183; Contact info@natbr.org</p></div></section>'
    html='<div id="hd"><style>'+css+cls+'</style>\n'+body+'\n'+foot+'\n</div>'
    open('/workspace/natbr-pages/%s.html'%slug,'w').write(html); print(slug,len(html))
DB='''<section class="dband"><div class="wrap"><div><h2>Change starts here.</h2><p>Your gift goes directly to grassroots efforts.</p></div><a class="donate" href="/donate-draft" style="font-size:16px;padding:16px 36px">Donate</a></div></section>'''
# Research
b='''<div class="wrap hero"><div><div class="kicker">Research</div><h1>The numbers behind the crisis.</h1><p>Every figure has a source.</p><p>Read it. Share it. Hold leaders to it.</p><a class="btn solid" href="#brief">Read the brief</a><a class="btn" href="/maternal-health-draft">Maternal health data</a></div><div class="heroimg i1"></div></div>
<div class="stats"><div class="wrap">
<div class="stat"><b>96</b><span>Labor and delivery units closed in 35 states, 2024 to early 2026.</span><em>March of Dimes (2026)</em></div>
<div class="stat"><b>1 in 3</b><span>U.S. counties is a maternity care desert.</span><em>March of Dimes (2026)</em></div>
<div class="stat"><b>331</b><span>Rural hospitals stopped offering obstetric care, 2011 to 2024.</span><em>Chartis Center for Rural Health (2026)</em></div></div>
<div class="wrap srcline">Sources listed in the brief below.</div></div>
<section><div class="wrap"><div class="sh"><h2>Featured Research &amp; Initiatives</h2></div><div class="cards">
<a class="card" href="#brief"><div class="im c1"></div><div class="tag">Brief &#183; October 2026</div><h3>Nowhere close: America&#8217;s maternity care deserts</h3><p>Birth units are closing nationwide. Here is what the national data shows.</p></a>
<a class="card" href="/maternal-health-draft"><div class="im c2"></div><div class="tag">Initiative &#183; In progress</div><h3>Heritage Birth Data Project</h3><p>A proposal for NIH and HHS to count births attended by traditional Midwives, with Midwives, under strong confidentiality.</p></a>
<a class="card" href="/change-draft"><div class="im c3"></div><div class="tag">Policy</div><h3>What change looks like</h3><p>Informed refusal restored. Safe transfers. Emergency birth medications as easy to reach as an AED.</p></a></div></div></section>
<section id="brief" style="padding-top:0"><div class="wrap"><div class="sh"><h2>Brief: Maternity Care Deserts</h2></div><div class="narrow">
<p>Birth units are closing across the country.</p>
<p>At least 96 hospital labor and delivery units closed in 35 states from 2024 to early 2026.</p>
<p>In nearly 60% of affected counties, it was the only place to give birth.</p>
<p>Those closures added about 25 minutes to the drive.</p>
<p>1 in 3 U.S. counties is now a maternity care desert.</p>
<p>More than half of U.S. counties have no hospital with labor and delivery.</p>
<p>5.8 million women and 358,000 infants live in counties without full access to maternity care.</p>
<p>Rural America has been hit hardest.</p>
<p>331 rural hospitals stopped offering obstetric care between 2011 and 2024. That is about 27% of rural OB units.</p>
<p>Since the end of 2020, 146 rural hospitals have stopped delivering babies or announced they will. That is more than two a month.</p>
<p>Only 40% of rural hospitals still deliver babies.</p>
<p>Only four states have lost no rural OB units.</p>
<p>Families still give birth. They just travel farther to do it, or they don&#8217;t make it in time.</p>
<p class="srcs" style="margin-top:24px"><b>Sources:</b> March of Dimes, <a href="https://www.marchofdimes.org/maternity-care-deserts-report">Nowhere to Go: Maternity Care Deserts Across the U.S.</a> (2026). Chartis Center for Rural Health, <a href="https://www.chartis.com/insights/2026-rural-health-state-state">2026 Rural Health State of the State</a>. Center for Healthcare Quality &amp; Payment Reform, <a href="https://ruralhospitals.chqpr.org/Maternity_Care.html">Stopping the Loss of Rural Maternity Care</a> (2026).</p>
</div></div></section>
'''+DB
page2('research-draft','research',{'i1':P+'c_1651083137688-492e79ac9a92.jpg','c1':P+'c_1581952976057-3a95405e28b0.jpg','c2':P+'c_1620737007484-2d3bd3079a35.jpg','c3':P+'c_1759802147023-b74ae7d982c2.jpg'},b)
# Maternal Health
b='''<div class="wrap hero"><div><div class="kicker">Maternal Health</div><h1>A preventable maternal health crisis.</h1><p>The births that are not counted cannot shape policy.</p><p>We want every birth counted.</p><a class="btn solid" href="/research-draft">See the research</a><a class="btn" href="/change-draft">The case for change</a></div><div class="heroimg i1"></div></div>
<div class="stats"><div class="wrap">
<div class="stat"><b>1 in 3</b><span>U.S. babies is born by cesarean.</span><em>32.4% in 2024 &#183; CDC / NCHS</em></div>
<div class="stat"><b>1 in 100</b><span>U.S. hospital deliveries involved severe maternal morbidity in 2021.</span><em>AHRQ HCUP Statistical Brief #312</em></div>
<div class="stat"><b>1 in 5</b><span>U.S. mothers reported mistreatment during maternity care.</span><em>CDC Vital Signs, MMWR 2023</em></div></div>
<div class="wrap srcline">Sources: CDC / NCHS, Births: Final Data for 2024; AHRQ HCUP Statistical Brief #312; CDC Vital Signs, MMWR 2023.</div></div>
'''
b+=isec('The Drivers','Money','Hospital consolidation, insurance dominance, regulatory expansion and maternity deserts turned maternity care into a monopoly.',['Birth units are closing across the country.','1 in 3 U.S. counties is now a maternity care desert (March of Dimes, 2026).'],'a1')
b+=isec('The Drivers','Choice','Coercion. Liability pressure. Less choice.',['The Midwife is criminalized.','Informed refusal is treated as the problem.','It is not the problem. It is a right.'],'a2',True)
b+=isec('The Missing Data','Not counted, not seen.','Births attended by traditional Midwives are barely counted.',['Some never touch a hospital chart.','Rules are written with little evidence about the births they affect.','The Heritage Birth Data Project would have NIH and HHS count those births directly, with Midwives.','Strong confidentiality. A data trust governed by Midwives. Every result published.'],'a3')
b+='''<section class="mission"><div class="wrap"><blockquote>&#8220;Here&#8217;s the truth: the data you need doesn&#8217;t exist yet. Not because the births aren&#8217;t happening. Because the traditional Midwives who attend them have been pushed out of sight.&#8221;<br><span style="font-size:16px">Abby Iovine, Midwife</span></blockquote><a class="btn" href="/research-draft" style="border-color:#fff;color:#fff">Read the research</a></div></section>
'''+DB
page2('maternal-health-draft','mh',{'i1':P+'c_1542385151-efd9000785a0.jpg','a1':P+'c_1680987218595-2d514938a72c.jpg','a2':P+'c_1710897872810-363b7a8d3f95.jpg','a3':P+'c_1766299884198-6240586b3450.jpg'},b)
# Change
b='''<div class="ctr"><div class="wrap hero"><div class="kicker">It&#8217;s Time for Change</div><h1>Every mother hopes for a safe birth.</h1><p>Too many walk out with a birth that went wrong because of the care itself.</p><p>Pressure. Protocols. Rushed decisions.</p><p>Interventions that cascade into emergencies.</p><p>Some babies need lifelong care.</p><p>Many mothers carry the trauma home.</p></div></div>
<div class="stats two"><div class="wrap">
<div class="stat"><div class="tag">Access</div><b>96</b><span>Labor and delivery units closed in 35 states, 2024 to early 2026.</span><em>March of Dimes (2026)</em></div>
<div class="stat"><div class="tag">Medication</div><b>Like an AED</b><span>Emergency birth medications like misoprostol, and oxygen, should be that easy to reach.</span><em>What change looks like</em></div></div>
<div class="wrap srcline">Source: March of Dimes, Nowhere to Go: Maternity Care Deserts Across the U.S. (2026).</div></div>
<section><div class="wrap"><div class="vid"><div class="im i2"><div class="soon">Video coming soon</div></div><div><div class="tag">Video</div><h3>The Hidden Harms of Hospital Birth</h3><p style="color:#444;line-height:1.55">What families are saying about induction and hospital-based care.</p><span class="pill">Video coming soon</span></div></div></div></section>
<section style="padding-top:0" class="ctr"><div class="wrap narrow"><div class="sh" style="justify-content:center"><h2>Not the nurses. Not the doctors. The system.</h2></div>
<p>The doctors and nurses in our hospitals are tired and stretched thin.</p><p>Most of them care deeply.</p><p>They are bound by policy, insurance rules, liability fears and time limits.</p><p>The people at the bedside are not the enemy.</p><p>The system above them is.</p></div></section>
<section style="padding-top:0" class="ctr"><div class="wrap narrow"><div class="sh" style="justify-content:center"><h2>The Numbers</h2></div>
<p>About 1 in 3 U.S. babies is born by cesarean (32.4% in 2024).</p><p class="srcs">CDC National Vital Statistics</p>
<p style="margin-top:14px">About 1 in 100 U.S. hospital deliveries involved severe maternal morbidity in 2021.</p><p class="srcs">AHRQ HCUP Statistical Brief #312</p></div></section>
<section style="padding-top:0" class="ctr"><div class="wrap narrow"><div class="sh" style="justify-content:center"><h2>What Change Looks Like</h2></div>
<p>Restore informed refusal in every guideline.</p><p>Protect traditional midwifery and the families who choose it.</p><p>Safe, respectful transfers from home to hospital.</p><p>Hospitals publish what they have on site, like blood and anesthesia.</p><p>Emergency birth medications as easy to reach as an AED.</p>
<p style="margin-top:20px"><b>Share this page. Talk to your legislators. Stand with mothers and the people who care for them.</b></p>
<p style="margin-top:28px"><a class="donate" href="/bright-future-draft" style="font-size:16px;padding:16px 40px">The Solution</a></p></div></section>
'''+DB
page2('change-draft','change',{},b,raw={'i2':I2})
# Donate
b='''<div class="wrap hero"><div><div class="kicker">Donate</div><h1>Change starts here.</h1><p>Your gift funds grassroots efforts.</p><p>Families. Midwives. Communities.</p><p>Every dollar goes to the work on the ground.</p><a class="donate" href="/donate" style="font-size:16px;padding:16px 40px">Donate</a></div><div class="heroimg i1"></div></div>
<section style="padding-top:0"><div class="wrap"><div class="sh"><h2>What your gift supports</h2></div><div class="pr">
<div><h3>Outreach</h3><p>Reaching families and Midwives where they live.</p></div>
<div><h3>Education</h3><p>Clear, sourced facts on maternity care and birth freedom.</p></div>
<div><h3>Community</h3><p>Monthly calls that bring people together.</p></div></div></div></section>
<section class="call"><div class="wrap"><h2>Birth units are closing nationwide.</h2><p>1 in 3 U.S. counties is a maternity care desert. Families deserve better.</p><a class="donate" href="/donate">Give today</a><p class="ph">March of Dimes, Nowhere to Go (2026)</p></div></section>'''
page2('donate-draft','donate',{'i1':P+'c_1574706472790-f24ebe0510ba.jpg'},b)

# Bright Future
b='''<div class="wrap hero"><div><div class="kicker">The Solution</div><h1>A bright future.</h1><p>Safe birth and real choice can live together.</p><p>Here is what it takes.</p><p>None of it is complicated.</p><a class="btn solid" href="#plan">See the plan</a><a class="btn" href="/change-draft">Why change</a></div><div class="heroimg i1"></div></div>'''
b+='<div id="plan"></div>'
b+=isec('1 &#183; Protections','Protect Midwives and the families who choose them.','Choosing a traditional Midwife is not, by itself, evidence of neglect.',['Families are never penalized for transferring to a hospital.','Traditional midwifery is heritage. Protect it.','Gross negligence and abuse stay fully actionable. Birth freedom does not shield harm.'],'a1')
b+=isec('2 &#183; Emergency Medications','As easy to reach as an AED.','Misoprostol and oxygen as accessible as an AED or Narcan.',['When minutes matter, the tools should be close.','Families in maternity care deserts cannot wait 45 minutes.'],'a2',True)
b+=isec('3 &#183; Safe Transfers','Safe Passages.','A good transfer means the phone is answered and the hospital is ready.',['Records arrive with the mother.','Providers are ready, including with blood.','Continuity between Midwives and hospitals.','No blame. No punishment. A family should never be afraid to call.'],'a3')
b+=isec('4 &#183; Informed Consent','Informed refusal is part of consent.','Restore informed refusal in every clinical guideline.',['A family&#8217;s lawful choice is not evidence of harm.','Child-protective referrals should rest on evidence, not on a family&#8217;s choice of care.'],'a4',True)
b+=isec('5 &#183; Data Transparency','Publish it. Count it.','Hospitals publish what they have on site, like blood and anesthesia.',['Count births attended by traditional Midwives, with Midwives.','Strong confidentiality. Every result published, good or bad.'],'a5')
b+='''<section class="mission"><div class="wrap"><blockquote>Federal recognition of traditional midwifery as heritage.<br>A state-to-state Birth Freedom Act.<br>That is the bright future.</blockquote></div></section>
<section class="call"><div class="wrap"><h2>Stand with us.</h2><p>Give to the work. Join the conversation.</p><div class="bfbtns"><a class="donate" href="/donate-draft" style="margin:0 8px 12px">Donate</a><a class="donate" href="/events-draft" style="margin:0 8px 12px">Join the call</a></div><p class="ph">Monthly Community Call on Zoom. Next date coming soon.</p></div></section>'''
page2('bright-future-draft','bf',{'i1':P+'c_1773243086577-5a98bc868a2f.jpg','a1':P+'c_1560707854-fb9a10eeaace.jpg','a2':P+'c_1759802147023-b74ae7d982c2.jpg','a3':P+'c_1543342384-1f1350e27861.jpg','a4':P+'c_1677682693104-bc4758db3b45.jpg','a5':P+'c_1581952976057-3a95405e28b0.jpg'},b)
