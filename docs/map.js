/* One projection, one viewport. The divider only clips the modern map. */
(async function compareItaly() {
  'use strict';
  const el = id => document.getElementById('mc-' + id);
  const stage=el('stage'), canvas=el('map'), divider=el('divider'), art=document.getElementById('whole');
  el('status').hidden=false;
  const dialog=document.getElementById('references');
  document.getElementById('credits').onclick=()=>dialog.showModal();
  const response=await fetch('./map.json?v=1.2.0');
  if(!response.ok)throw new Error('Map data unavailable');
  const data=await response.json(), plates=data.plates;
  const num=id=>String(id).padStart(2,'0');
  const photos=document.getElementById('photos');
  function creditLink(url,caption){
    const a=document.createElement('a');
    a.href=url;a.textContent=caption;a.target='_blank';a.rel='noopener noreferrer';
    return a;
  }
  for(const [id,p] of Object.entries(plates)){
    const li=document.createElement('li');
    li.append(creditLink(p.source,num(id)+' · '+p.subject),document.createElement('br'),p.credit,' · ',creditLink(p.rights,p.license));
    if(p.original)li.append(document.createElement('br'),creditLink(p.original,p.creator+' (original photograph)'),' · ',creditLink(p.originalRights,p.originalLicense));
    if(id==='14')li.append(document.createElement('br'),'Commons marks this reproduction as public domain in the US. The file metadata credits David Macchi as copyright holder. Terms may differ elsewhere.');
    if(id==='22')li.append(document.createElement('br'),'“Vatican Gallery of Maps” · Flickr');
    photos.append(li);
  }
  const W=3300, H=3516, SW=W/2, SH=H/2, maxZoom=9;
  const clamp=(v,lo,hi)=>Math.min(hi, Math.max(lo,v));
  const unpack=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
  const paths=Object.fromEntries(Object.entries(data.paths).map(([key,path])=>[key,new Path2D(path)]));
  const bytes=unpack(data.ids);
  const ids=new Uint8Array(W*H);
  let filled=0;
  for(let i=0;i<bytes.length;i+=4){
    const n=bytes[i]+256*bytes[i+1]+65536*bytes[i+2], id=bytes[i+3];
    if(id&&!plates[id]) throw new Error('Unrecognized painting index');
    ids.fill(id,filled,filled+n);
    filled+=n;
  }
  if(filled!==ids.length) throw new Error('Incomplete mosaic index');
  data.ids=data.paths=null;

  // Compute a relief tint from a co-registered elevation grid. The Natural Earth
  // outlines determine where the coast falls, including the low-lying Po delta.
  const relief=document.createElement('canvas');
  relief.width=SW; relief.height=SH;
  const rc=relief.getContext('2d',{willReadFrequently:true});
  function prepareTerrain(codes){
    rc.setTransform(.5,0,0,.5,0,0);
    rc.fillStyle='#800000';
    rc.fill(paths.near,'evenodd');
    rc.fillStyle='#ff0000';
    rc.fill(paths.italy,'evenodd');
    const raster=rc.getImageData(0,0,SW,SH), pixels=raster.data;
    const heights=new Float32Array(SW*SH);
    if(codes){
      for(let i=0;i<codes.length;i++){
        const s=(codes[i]-128)/1.75;
        heights[i]=s*Math.abs(s);
      }
    }
    const ramp=[
      [-4500,9,36,51],[-2500,12,49,64],[-880,21,68,81],[-100,36,91,100],[0,42,99,108],
      [1,168,192,157],[160,185,198,154],[500,214,207,158],
      [1200,209,180,140],[1900,195,158,127],[2800,230,215,194],[4000,249,244,232]
    ];
    const rgb=new Float32Array(256*3);
    for(let i=0;i<256;i++){
      const v=(i-128)/1.75, z=v*Math.abs(v);
      let j=1;
      while(j<ramp.length-1&&z>ramp[j][0])j++;
      const a=ramp[j-1],b=ramp[j],f=clamp((z-a[0])/(b[0]-a[0]),0,1);
      for(let c=0;c<3;c++)rgb[i*3+c]=a[1+c]*(1-f)+b[1+c]*f;
    }
    for(let i=0;i<heights.length;i++){
      const k=i*4,land=pixels[k+3]>127,adjacent=pixels[k]<190&&land;
      const j=3*(land?Math.max(130,codes?codes[i]:138):Math.min(128,codes?codes[i]:80));
      const dx=(heights[i+1]-heights[i-1])||0,dy=(heights[i+SW]-heights[i-SW])||0;
      const shade=(dx+dy)*.41/Math.sqrt(160000+dx*dx+dy*dy);
      const light=1+(land?1:.43)*shade;
      for(let c=0;c<3;c++){
        const channel=rgb[j+c]*light;
        pixels[k+c]=adjacent?channel*.54+[24,40,46][c]:channel;
      }
      pixels[k+3]=255;
    }
    rc.putImageData(raster,0,0);
  }
  async function elevation(){
    if(!window.DecompressionStream)return null;
    const reader=new Blob([unpack(data.relief)]).stream().pipeThrough(new DecompressionStream('gzip'));
    const result=new Uint8Array(await new Response(reader).arrayBuffer());
    if(result.length!==SW*SH)throw new Error('Relief size mismatch');
    return result;
  }
  const [codes]=await Promise.all([elevation().catch(()=>null),art.decode()]);
  if(art.naturalWidth!==W||art.naturalHeight!==H)throw new Error('Mosaic dimensions disagree with source index');
  prepareTerrain(codes);
  data.relief=null;
  const g=canvas.getContext('2d'), labelCanvas=el('labels'), ink=labelCanvas.getContext('2d');
  const initial=46;
  let zoom=1, vx=0, vy=0, pct=initial, selected=null, pending=0;
  const hit=(x,y)=>ids[Math.floor(y)*W+Math.floor(x)];
  const position=(x,y)=>[(x-vx)*zoom/W,(y-vy)*zoom/H];
  function fromScreen(x,y){
    const b=stage.getBoundingClientRect();
    return [clamp(vx+((x-b.left)/b.width)*W/zoom,0,W-1e-6),
            clamp(vy+((y-b.top)/b.height)*H/zoom,0,H-1e-6)];
  }
  let labelRequest=0;
  function labels(){
    labelRequest=0;
    const g=ink, {width:w,height:h}=stage.getBoundingClientRect(), cut=w*pct/100;
    if(!w||!h)return;
    g.setTransform(labelCanvas.width/w,0,0,labelCanvas.height/h,0,0);
    g.clearRect(0,0,w,h);
    if(pct===100)return;
    const fits=([l,t,r,b])=>l>=cut+1 && !(t<h*.65+24 && b>h*.65-24 && l<cut+24)
      && !(l<141 && b>h-54);
    const size=clamp(w/43,10.5,14),seen=[];
    const density=w*zoom;
    const rank=density>2050?3:density>850?2:density>465?1:0;
    const collision=(a,b,c,d)=>seen.some(([x,y,u,v])=>x<c&&a<u&&y<d&&b<v);
    g.lineJoin='round';
    g.textBaseline='middle';
    const seas=[['Adriatic Sea',2410,1370,.80],['Tyrrhenian Sea',1460,2490,0],['Ionian Sea',2890,3150,0],['Ligurian Sea',680,1130,0]];
    for(const [label,x,y,angle] of seas){
      const [a,b]=position(x,y);
      g.save();
      g.translate(a*w,b*h);g.rotate(angle);
      g.font='italic '+(size*1.06)+'px Georgia,serif';
      g.fillStyle='#b6dae0';g.textAlign='center';
      const half=g.measureText(label).width*.5;
      const box=[a*w-half*Math.cos(angle)-4,b*h-half*Math.sin(angle)-9,a*w+half*Math.cos(angle)+4,b*h+half*Math.sin(angle)+9];
      if((density>520||label!=='Ligurian Sea')&&fits(box)&&box[2]<w&&box[1]>0&&box[3]<h){g.fillText(label,0,0);seen.push(box)}
      g.restore();
    }
    // The same label placement applies at any divider position.
    for(const [name,x,y,level] of data.towns){
      if(level>rank)break;
      const [a,b]=position(x,y),px=a*w,py=b*h;
      if(px<2||py<2||px>w-2||py>h-2)continue;
      const major=level===0, cap=name==='Rome', r=cap?4:major?2.8:2;
      const em=(cap?1.15:major?1:.9)*size;
      g.font=(major?'650 ':'550 ')+em+'px system-ui,sans-serif';
      const tw=g.measureText(name).width;
      let right=!['Milan','Genoa','Florence','Bari','Palermo','Turin','Pisa','Ajaccio','Reggio Calabria','Cagliari','Brindisi'].includes(name);
      const options=[[right,0],[!right,0],[right,-em],[!right,-em],[right,em],[!right,em]];
      for(const [east,dy] of options){
        const l=px+(east?r+3:-tw-r-3),t=py+dy-em*.56;
        if(l<3||l+tw>w-3||t<3||t+1.1*em>h-3)continue;
        const box=[Math.min(l,px-r)-3,Math.min(py-r,t)-2,Math.max(l+tw,px+r)+3,Math.max(t+em*1.12,py+r)+2];
        if(collision(...box))continue;
        seen.push(box);
        if(!fits(box))break;
        g.beginPath();g.arc(px,py,r,0,2*Math.PI);
        g.fillStyle=cap?'#9a3014':'#152e36';g.fill();g.strokeStyle='#fff7dd';g.lineWidth=1.2;g.stroke();
        g.textAlign='left';g.strokeStyle='#fff8e6ed';g.lineWidth=2.8;g.strokeText(name,l,py+dy);
        g.fillStyle='#102832';g.fillText(name,l,py+dy);
        break;
      }
    }
  }
  function drawReference(){
    const rect=stage.getBoundingClientRect(),w=rect.width,h=rect.height;
    const ratio=Math.min(devicePixelRatio||1,3);
    if(!w||!h)return;
    const width=Math.round(w*ratio),height=Math.round(h*ratio);
    if(canvas.width!==width||canvas.height!==height){canvas.width=width;canvas.height=height;labelCanvas.width=width;labelCanvas.height=height}
    const ax=width*zoom/W,ay=height*zoom/H,scale=w*zoom/W;
    g.setTransform(ax,0,0,ay,-vx*ax,-vy*ay);
    g.imageSmoothingEnabled=true;
    g.imageSmoothingQuality='high';
    g.drawImage(relief,0,0,W,H);
    const stroke=(k,c,width)=>{g.strokeStyle=c;g.lineWidth=width/scale;g.stroke(paths[k])};
    stroke('grid','#caeeed29',.65);
    stroke('near','#d3e6cf88',.7);
    stroke('streams','#397794bb',zoom>1.5?.8:.45);
    stroke('rivers','#22647b',zoom>1.5?1.25:.8);
    g.fillStyle='#205d71';g.fill(paths.lakes,'evenodd');
    stroke('lakes','#ddf3e3a1',.5);
    stroke('italy','#fff4c5df',1.1);
    g.setTransform(width/w,0,0,height/h,0,0);
    if(labelRequest)cancelAnimationFrame(labelRequest);
    labels();
  }
  function dividerAt(p){
    pct=clamp(p,0,100);
    if(!labelRequest)labelRequest=requestAnimationFrame(labels);
    canvas.style.clipPath='inset(0 0 0 '+pct+'%)';
    divider.style.left=pct+'%';
    const x=pct*stage.clientWidth/100;
    divider.style.setProperty('--mc-offset',(clamp(x,26,stage.clientWidth-26)-x)+'px');
    divider.setAttribute('aria-valuenow',String(Math.round(pct*10)/10));
    divider.setAttribute('aria-valuetext',Math.round(pct)+'% painted, '+Math.round(100-pct)+'% modern');
    el('painted').setAttribute('aria-pressed',pct===100);
    el('modern').setAttribute('aria-pressed',pct===0);
  }
  function pin(){
    const p=el('pin');
    if(!selected){p.hidden=true;return}
    const [x,y]=position(...selected);
    p.hidden=x<0||y<0||x>=1||y>=1;
    p.style.left=x*100+'%';p.style.top=y*100+'%';
  }
  function renderView(){
    pending=0;
    art.style.transform='translate('+(-vx*zoom/W*100)+'%,'+(-vy*zoom/H*100)+'%) scale('+zoom+')';
    el('outline').setAttribute('viewBox',[vx,vy,W/zoom,H/zoom].join(' '));
    stage.classList.toggle('is-close',zoom>1);
    el('minus').disabled=zoom<=1;
    el('plus').disabled=zoom>=maxZoom;
    dividerAt(pct);pin();drawReference();
  }
  function setView(x,y,z){
    zoom=clamp(z,1,maxZoom);
    vx=clamp(x,0,W-W/zoom);vy=clamp(y,0,H-H/zoom);
    if(!pending)pending=requestAnimationFrame(renderView);
  }
  function magnify(f,focus){
    const z=clamp(zoom*f,1,maxZoom);
    const [a,b]=focus||(!el('pin').hidden&&selected)||[vx+W/zoom/2,vy+H/zoom/2];
    setView(a-W/z/2,b-H/z/2,z);
  }
  function inspect(x,y){
    x=clamp(x,0,W-.001);y=clamp(y,0,H-.001);
    const id=hit(x,y), key=String(id), info=plates[key];
    selected=[x,y];
    el('intro').hidden=true;el('found').hidden=false;
    el('source').textContent=info?num(id)+' · '+info.subject:'No painting at this point';
    if(info){
      const sub=info.title===info.subject?(info.wall==='east'?'East wall':'West wall'):info.title;
      el('title').textContent=sub+' · '+info.count+' control points';
    }else el('title').textContent='This part of the mosaic is uncovered.';
    el('open').hidden=!info;
    if(info){
      el('open').href=info.source;
      el('open').setAttribute('aria-label','Open original photograph of '+info.subject+' in a new tab');
    }else el('open').removeAttribute('href');
    el('edge').setAttribute('d',data.edges[key]||'');
    pin();
  }
  function reset(){
    selected=null;el('intro').hidden=false;el('found').hidden=true;el('open').hidden=true;
    el('edge').removeAttribute('d');dividerAt(initial);setView(0,0,1);
  }
  el('painted').onclick=()=>dividerAt(pct===100?initial:100);
  el('modern').onclick=()=>dividerAt(pct===0?initial:0);
  el('plus').onclick=()=>magnify(1.7);
  el('minus').onclick=()=>magnify(1/1.7,[vx+W/zoom/2,vy+H/zoom/2]);
  el('fit').onclick=reset;
  let grab=null, press=null;
  divider.onpointerdown=e=>{
    if(e.button!==0||grab)return;
    grab={id:e.pointerId,left:e.clientX,top:e.clientY,start:pct,onKnob:e.target!==divider,moved:false};
    divider.setPointerCapture(e.pointerId);
    e.preventDefault();
    divider.focus({preventScroll:true});
  };
  divider.onpointermove=e=>{
    if(!grab||grab.id!==e.pointerId)return;
    if(Math.abs(e.clientX-grab.left)>3)grab.moved=true;
    if(grab.moved)dividerAt(grab.start+100*(e.clientX-grab.left)/stage.getBoundingClientRect().width);
  };
  divider.onpointerup=e=>{
    if(!grab||grab.id!==e.pointerId)return;
    if(!grab.moved&&!grab.onKnob&&Math.hypot(e.clientX-grab.left,e.clientY-grab.top)<5)
      inspect(...fromScreen(e.clientX,e.clientY));
    grab=null;
  };
  divider.onlostpointercapture=()=>{grab=null};
  divider.onkeydown=e=>{
    const step=e.shiftKey?1:5;
    const val={ArrowRight:pct+step,ArrowUp:pct+step,ArrowLeft:pct-step,ArrowDown:pct-step,
      Home:0,End:100,PageUp:pct+20,PageDown:pct-20}[e.key];
    if(val!==undefined){e.preventDefault();dividerAt(val)}
  };
  stage.addEventListener('pointerdown',e=>{
    if(e.target!==stage||!e.isPrimary||e.button!==0||grab)return;
    press={x:e.clientX,y:e.clientY,id:e.pointerId,vx,vy,moved:false};
    stage.setPointerCapture(e.pointerId);
  });
  stage.addEventListener('pointermove',e=>{
    if(!press||press.id!==e.pointerId)return;
    const dx=e.clientX-press.x,dy=e.clientY-press.y;
    if(Math.hypot(dx,dy)>5)press.moved=true;
    if(!press.moved||zoom===1)return;
    stage.classList.add('is-moving');
    const b=stage.getBoundingClientRect();
    setView(press.vx-dx*W/b.width/zoom,press.vy-dy*H/b.height/zoom,zoom);
  });
  stage.addEventListener('pointerup',e=>{
    if(!press||e.pointerId!==press.id)return;
    if(!press.moved&&Math.hypot(e.clientX-press.x,e.clientY-press.y)<=5)inspect(...fromScreen(e.clientX,e.clientY));
    press=null;
  });
  stage.addEventListener('lostpointercapture',e=>{
    if(e.target===stage){stage.classList.remove('is-moving');press=null}
  });
  stage.addEventListener('keydown',e=>{
    if(e.target!==stage)return;
    const key=e.key;
    const delta={ArrowRight:[1,0],ArrowLeft:[-1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[key];
    if(delta){
      const step=e.shiftKey?1:Math.max(1,Math.round(W/zoom/50));
      let [x,y]=selected||[vx+W/zoom/2,vy+H/zoom/2];
      x=clamp(x+step*delta[0],0,W-1);y=clamp(y+step*delta[1],0,H-1);
      const [u,v]=position(x,y);
      if(u<.05||v<.05||u>.95||v>.95)setView(x-W/zoom/2,y-H/zoom/2,zoom);
      inspect(x,y);
    }else if(key==='+'||key==='=')magnify(1.7);
    else if(key==='-')magnify(1/1.7);
    else if(key==='Escape'||key==='0')reset();
    else if(key==='Enter'&&selected&&!el('open').hidden)el('open').click();
    else return;
    e.preventDefault();
  });

  const places=document.getElementById('places');
  const presets=new Map();
  for(const trigger of document.querySelectorAll('#places [data-town], #guide a[href^="#place="]')){
    const place=trigger.dataset.town || new URLSearchParams(trigger.hash.slice(1)).get('place');
    const town=data.towns.find(t=>t[0]===place);
    if(!town){trigger.hidden=true;continue}
    const [name,x,y]=town, z=Number(trigger.dataset.zoom || 6);
    const go=()=>{
      dividerAt(Number(trigger.dataset.split || 56));
      setView(x-W/z/2,y-H/z/2,z);
      inspect(x,y);
    };
    presets.set(name,go);
    trigger.onclick=event=>{
      if(event.ctrlKey||event.metaKey||event.shiftKey||event.altKey)return;
      go();
      const figure=stage.closest('figure');
      const box=figure.getBoundingClientRect();
      if(box.top<0||box.bottom>innerHeight)figure.scrollIntoView({block:'center'});
    };
  }

  // Links use mosaic coordinates so they survive resizing and different screen densities.
  function viewLink(){
    const url=new URL(location.href);
    url.search='';
    const view=[zoom,vx,vy,pct].map(value=>Number(value.toFixed(6)));
    if(selected)view.push(...selected.map(Math.floor));
    url.hash='view='+view.join(',');
    return url.href;
  }
  function restore(){
    const params=new URLSearchParams(location.hash.slice(1));
    const preset=presets.get(params.get('place'));
    if(preset){preset();return}
    const raw=params.get('view');
    if(!raw||raw.length>140||!/^[0-9.,]+$/.test(raw)){reset();return}
    const parts=raw.split(','), values=parts.map(Number);
    const [z,x,y,percent,px,py]=values;
    if(![4,6].includes(values.length)||parts.includes('')||!values.every(Number.isFinite)||
       z<1||z>maxZoom||x>W||y>H||percent>100||px>=W||py>=H){reset();return}
    reset();
    dividerAt(percent);
    setView(x,y,z);
    if(values.length===6)inspect(px+.5,py+.5);
  }
  const copied=document.getElementById('copied'), link=document.getElementById('share-url');
  let clearMessage;
  document.getElementById('share').onclick=async()=>{
    const url=viewLink();
    clearTimeout(clearMessage);
    try{
      await navigator.clipboard.writeText(url);
      link.hidden=true;
      copied.textContent='Link copied';
      clearMessage=setTimeout(()=>{copied.textContent=''},3000);
    }catch{
      copied.textContent='Select and copy';
      link.value=url;link.hidden=false;link.focus();link.select();
    }
  };
  for(const item of [canvas,labelCanvas,divider,el('inspector'),stage.querySelector('.mc-tools'),
      document.querySelector('#comparison .mc-head'),places])item.hidden=false;
  el('status').hidden=true;
  restore();
  window.addEventListener('hashchange',restore);
  if(window.ResizeObserver)new ResizeObserver(renderView).observe(stage);
  else window.addEventListener('resize',renderView);
})().catch(error=>{
  console.error(error);
  const status=document.getElementById('mc-status');
  status.hidden=false;
  status.textContent='The comparison could not load. ';
  const retry=document.createElement('button');
  retry.textContent='Try again';retry.onclick=()=>location.reload();
  status.append(retry);
});
