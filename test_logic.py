from playwright.sync_api import sync_playwright
from pathlib import Path
src=Path(__file__).with_name('index.html').read_text()
mock='''<script>const mockGL=new Proxy({}, {get(t,p){if(p==='getShaderParameter'||p==='getProgramParameter')return ()=>true;if(p==='getUniformLocation'||p==='createBuffer'||p==='createShader'||p==='createProgram')return ()=>({});return ()=>{};}});const ctx=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...a){return t==='webgl2'?mockGL:ctx.call(this,t,...a)};window.requestAnimationFrame=()=>0;</script>'''
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']);page=b.new_page(viewport={'width':1280,'height':720});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(src.replace('<script>\n\'use strict\';',mock+"<script>\n'use strict';"));print('init',page.evaluate('KyutechGame.state()'),page.evaluate('KyutechGame.geometry'));page.locator('input[value=female]').check(force=True);assert page.evaluate('avatar')=='female';page.click('#start')
 checks=page.evaluate('''()=>{function clear(r){return r.length>1&&r.every((p,i)=>!i?canMove(...p):Array.from({length:Math.ceil(Math.hypot(p[0]-r[i-1][0],p[1]-r[i-1][1])*16)+1},(_,k)=>k/(Math.ceil(Math.hypot(p[0]-r[i-1][0],p[1]-r[i-1][1])*16)||1)).every(t=>canMove(lerp(r[i-1][0],p[0],t),lerp(r[i-1][1],p[1],t))));}return siteEdges.map(([a,b])=>{let r=edgeRoute(a,b);return {a,b,clear:clear(r),route:r}})}''');print('routes',checks);assert all(c['clear'] for c in checks)
 assert page.evaluate('cars.length===11 && layout.doors.length===3 && plants.filter(p=>p[0]===8).length===4 && canMove(-10,-24) && !canMove(7,-20) && !canMove(13,-19)')
 assert page.evaluate('Object.values(exploration).every(t=>canMove(t.x,t.z))')
 assert page.evaluate('findRoute(17.8,-12.9,38,-17).length>1 && findRoute(38,-17,47,2.2).length>1')
 assert page.evaluate('Object.values(guideDest).every(d=>siteGuide(-5,39,d).length>1)')
 # Door 1 now opens its own ground-floor scene; Door 2 is intentionally unchanged.
 page.evaluate('player.x=layout.doors[0].ax;player.z=layout.doors[0].az;interact()')
 assert page.evaluate("zone==='door1' && stage===0 && avatar==='female' && canMove(player.x,player.z)")
 assert page.evaluate('door1Geometry.length>0 && door1Geometry.every(Number.isFinite)')
 indoor_routes=page.evaluate('''()=>Object.entries(d1Spots).map(([k,v])=>{let r=findRoute(player.x,player.z,v.x,v.z);return {name:k,safe:r.length>1&&r.every((p,i)=>i===0?canMove(...p):Array.from({length:Math.ceil(Math.hypot(p[0]-r[i-1][0],p[1]-r[i-1][1])*16)+1},(_,j)=>j/(Math.ceil(Math.hypot(p[0]-r[i-1][0],p[1]-r[i-1][1])*16)||1)).every(t=>canMove(lerp(r[i-1][0],p[0],t),lerp(r[i-1][1],p[1],t))))}})''')
 print('Door 1 routes',indoor_routes);assert all(q['safe'] for q in indoor_routes)
 # Check orientation from the actual entry heading, not from a fixed map label.
 assert page.evaluate("""()=>{const left=[-Math.cos(player.a),-Math.sin(player.a)],right=left.map(v=>-v);let side=(p,v)=>(p.x-403)*v[0]+p.z*v[1];return side(d1Spots.lift,left)>4 && side(d1Spots.stairs,left)>4 && side(d1Spots.hall,right)>15 && d1Spots.lift.z===d1Spots.stairs.z && d1Spots.lift.x>403 && d1Spots.stairs.x<400}""")
 assert page.evaluate('canMove(399.8,0) && canMove(397.5,0) && !canMove(399.8,1.8) && !canMove(396.3,0) && canMove(400,5) && canMove(399.4,5) && !canMove(398,5) && !canMove(406.1,5) && !canMove(408,5)')
 assert page.evaluate("d1Spots.toilet.x<400 && d1Spots.toilet.z===0")
 page.select_option('#navSelect','d1-toilet')
 assert page.evaluate("d1Destination==='toilet'")
 page.evaluate("player.x=d1Spots.toilet.x;player.z=d1Spots.toilet.z;interact();ui()")
 assert 'restroom interior not mapped' in page.locator('#toast').inner_text()
 assert 'TOILET ACCESS' in page.locator('#location').inner_text()
 assert page.evaluate("""()=>{save();zone='out';return load()&&zone==='door1'&&player.x===d1Spots.toilet.x&&stage===0}""")
 # v9.3: geometry, stair alcove opening and old-save compatibility.
 assert page.evaluate("d1Rooms.some(r=>r.label==='Stair alcove' && r.x===398.3 && r.z===5)")
 assert page.evaluate("""()=>{let k='kyutech3d-sketch-v6';save();let d=JSON.parse(localStorage.getItem(k));d.d1LayoutVersion=2;localStorage.setItem(k,JSON.stringify(d));return load()&&player.x===d1Spots.toilet.x}""")
 assert page.evaluate("""()=>{let k='kyutech3d-sketch-v6';let d=JSON.parse(localStorage.getItem(k));d.player.x=407.5;d.player.z=5;localStorage.setItem(k,JSON.stringify(d));return load()&&player.x===408.05&&player.z===0&&stage===d.stage}""")
 page.evaluate("player.x=d1Spots.stairs.x;player.z=d1Spots.stairs.z;interact();ui()")
 assert 'ground-floor reconstruction only' in page.locator('#toast').inner_text()
 assert 'STAIRCASE' in page.locator('#location').inner_text()
 page.evaluate('player.x=408.05;player.z=0')
 assert page.evaluate("""()=>{function clear(r){return r.length>1&&r.every((p,i)=>!i?canMove(...p):Array.from({length:Math.ceil(Math.hypot(p[0]-r[i-1][0],p[1]-r[i-1][1])*16)+1},(_,k)=>k/(Math.ceil(Math.hypot(p[0]-r[i-1][0],p[1]-r[i-1][1])*16)||1)).every(t=>canMove(lerp(r[i-1][0],p[0],t),lerp(r[i-1][1],p[1],t))));}return clear(findRoute(d1Spots.lift.x,d1Spots.lift.z,d1Spots.stairs.x,d1Spots.stairs.z)) && clear(findRoute(d1Spots.stairs.x,d1Spots.stairs.z,d1Spots.hall.x,d1Spots.hall.z))}""")
 # Older v9.0 interior saves migrate to the vestibule without changing mission progress.
 assert page.evaluate("""()=>{save();let key='kyutech3d-sketch-v6',d=JSON.parse(localStorage.getItem(key));delete d.d1LayoutVersion;d.player.x=390;d.player.z=1.6;localStorage.setItem(key,JSON.stringify(d));return load()&&zone==='door1'&&player.x===408.05&&player.z===0&&stage===d.stage&&money===d.money}""")
 page.select_option('#navSelect','d1-hall')
 assert page.evaluate("d1Destination==='hall'")
 page.evaluate('frameLoop(1000);frameLoop(1040)')
 page.click('#planButton');assert page.locator('#planOverlay').is_visible();page.click('#closePlan')
 page.evaluate('player.x=d1Spots.lift.x;player.z=d1Spots.lift.z;interact()')
 assert 'upper floors not reconstructed' in page.locator('#toast').inner_text()
 page.evaluate('player.x=d1Spots.exit.x;player.z=d1Spots.exit.z;interact()')
 assert page.evaluate("zone==='out' && player.x===layout.doors[0].ax && player.z===layout.doors[0].az && stage===0 && money===24800")
 page.evaluate('player.x=layout.doors[1].ax;player.z=layout.doors[1].az;interact()')
 assert 'interior not mapped' in page.locator('#toast').inner_text()
 page.evaluate('player.x=-5;player.z=39')
 page.evaluate('keys.w=true; time=1000; frameLoop(1040); keys.w=false;');assert page.evaluate('player.z<39')
 # Steering and auto-follow, both directions, crossing the ±pi boundary, with no mouse.
 for key,sign in [('d',1),('a',-1)]:
  a=page.evaluate('player.a');page.evaluate("""k=>{keys[k]=true;for(let i=0;i<12;i++)frameLoop(time+40);keys[k]=false;for(let i=0;i<15;i++)frameLoop(time+40)}""",key)
  assert page.evaluate('([a,s])=>wrapAngle(player.a-a)*s>0.9 && Math.abs(wrapAngle(yaw-player.a))<.015',[a,sign])
 page.evaluate('player.a=3.1;yaw=3.1;keys.d=true;for(let i=0;i<5;i++)frameLoop(time+40);keys.d=false;for(let i=0;i<15;i++)frameLoop(time+40)');assert page.evaluate('player.a<0 && Math.abs(wrapAngle(yaw-player.a))<.015')
 page.evaluate('player.a=0;yaw=0;orbit=1.5;for(let i=0;i<30;i++)frameLoop(time+40)');assert page.evaluate('Math.abs(orbit)<.001 && Math.abs(yaw)<.005')
 page.evaluate('keys.w=true;keys.d=true;let sx=player.x;for(let i=0;i<10;i++)frameLoop(time+40);keys={};');assert page.evaluate('player.x>sx && player.a>0 && gait>0')
 page.evaluate('switchView()');assert page.evaluate('first && yaw===player.a');page.evaluate('switchView()');assert page.evaluate('!first && yaw===player.a')
 # Actual procedural mesh generation for both profiles and walk/run/idle.
 models=page.evaluate("""()=>Object.keys(avatarProfiles).map(g=>[g,...[0,1].flatMap(t=>[false,true].map(run=>{verts=[];student(0,0,.9,1.2,t,run,g);return {vertices:verts.length/10,finite:verts.every(Number.isFinite)};}))])""");print('student meshes',models);assert all(v['finite'] and v['vertices']>1000 for m in models for v in m[1:])
 page.click('#pause');page.locator('input[value=male]').check(force=True);assert page.evaluate('avatar')=='male';page.click('#start');assert page.evaluate('avatar')=='male'
 assert page.evaluate("npcs.filter(n=>n.gender==='male').length===2 && npcs.filter(n=>n.gender==='female').length===2")
 print('camera and avatar checks passed; 4 NPCs use student models')
 page.click('#planButton');page.locator('#sitePlan').screenshot(path=str(Path(__file__).with_name('site-plan.png')));page.select_option('#photoChoice','sketch');assert page.locator('#photoRef').is_visible();page.click('#closePlan')
 for i in range(5):
  if i==3:page.evaluate('player.x=300;player.z=9.8;interact()');assert page.evaluate('zone')=='out'
  assert page.evaluate('canMove(target().x,target().z)'),page.evaluate('target()')
  page.evaluate('player.x=target().x;player.z=target().z;interact()');assert page.evaluate('talk')
  if i==2:page.locator('#dialogOptions button').nth(1).click();assert page.evaluate('stage')==2
  page.locator('#dialogOptions button').first.click()
 assert page.evaluate('finished && money===24250 && stage===5');print('missions passed',errors);assert not errors
 b.close()
