// Rebuild in the signed-in iZop Library page. Uses the public official logo, not a local file transfer.
(async () => {
  const response = await fetch('/logo-mark-dark.png');
  if (!response.ok) throw new Error('Official iZop logo unavailable');
  const bitmap = await createImageBitmap(await response.blob());
  const mark = document.createElement('canvas'); mark.width=bitmap.width; mark.height=bitmap.height;
  const mc=mark.getContext('2d'); mc.drawImage(bitmap,0,0);
  const pixels=mc.getImageData(0,0,mark.width,mark.height);
  for(let i=0;i<pixels.data.length;i+=4){const alpha=Math.round(Math.max(pixels.data[i],pixels.data[i+1],pixels.data[i+2])*pixels.data[i+3]/255);pixels.data[i]=pixels.data[i+1]=pixels.data[i+2]=255;pixels.data[i+3]=alpha;}
  mc.putImageData(pixels,0,0);
  const large=document.createElement('canvas'); large.width=3240;large.height=5760;
  const ctx=large.getContext('2d');ctx.scale(3,3);
  ctx.fillStyle='#fff';ctx.fillRect(0,280,1080,120);ctx.fillRect(510,613,60,60);
  const cx=540,cy=335,angle=4.6,tan=Math.tan(angle*Math.PI/180);
  const outer=[[-124,-35],[160,-35],[124,35],[-160,35]].map(([x,y])=>[cx+x,cy+y-x*tan]);
  const inset=(poly,d)=>{const edges=poly.map((p,i)=>{const q=poly[(i+1)%poly.length],dx=q[0]-p[0],dy=q[1]-p[1],n=Math.hypot(dx,dy);return [[p[0]-dy/n*d,p[1]+dx/n*d],[dx,dy]]});return edges.map((e,i)=>{const [p,r]=edges[(i+edges.length-1)%edges.length],[q,t]=e,u=((q[0]-p[0])*t[1]-(q[1]-p[1])*t[0])/(r[0]*t[1]-r[1]*t[0]);return [p[0]+r[0]*u,p[1]+r[1]*u]})};
  const path=poly=>{ctx.beginPath();ctx.moveTo(...poly[0]);for(const p of poly.slice(1))ctx.lineTo(...p);ctx.closePath()};
  const [tl,tr,br,bl]=outer;
  const shadow=[[tl[0]+40,tl[1]+6],[tr[0]+1,tr[1]-6],[tr[0]-2,tr[1]+14],[br[0]-40,br[1]+2],[bl[0]+20,bl[1]+9],[bl[0]+4,bl[1]-8]];
  ctx.save();ctx.filter='blur(13.5px)';path(shadow);ctx.fillStyle='rgba(0,0,0,.34)';ctx.fill();ctx.restore();
  path(outer);ctx.fillStyle='#fff';ctx.fill();
  const body=inset(outer,5);ctx.save();path(body);ctx.clip();
  const gradient=ctx.createLinearGradient(390,300,690,380);gradient.addColorStop(0,'#1d0d12');gradient.addColorStop(.54,'#4c1a20');gradient.addColorStop(1,'#7c3413');ctx.fillStyle=gradient;ctx.fillRect(350,270,380,150);
  const glow=ctx.createRadialGradient(650,303,0,650,303,190);glow.addColorStop(0,'rgba(255,158,64,.45)');glow.addColorStop(1,'rgba(255,158,64,0)');ctx.fillStyle=glow;ctx.fillRect(350,270,380,150);ctx.restore();
  // Owner correction: a lifted soft shadow, no drawn inner border or dark outline.
  ctx.save();ctx.translate(cx,cy);ctx.rotate(-angle*Math.PI/180);ctx.font='600 42px "Segoe UI",Arial,sans-serif';ctx.fillStyle='#fff';ctx.textBaseline='alphabetic';
  const text='iZop AI',metrics=ctx.measureText(text),mh=36,mw=mark.width*mh/mark.height,total=mw+13+metrics.width,x=-total/2;
  ctx.drawImage(mark,x,-mh/2,mw,mh);ctx.fillText(text,x+mw+13,(metrics.actualBoundingBoxAscent-metrics.actualBoundingBoxDescent)/2);ctx.restore();
  ctx.fillStyle='#a84318';ctx.fillRect(525,641,30,4);ctx.fillRect(538,628,4,30);
  const canvas=document.createElement('canvas');canvas.width=1080;canvas.height=1920;
  canvas.getContext('2d').drawImage(large,0,0,1080,1920);
  const blob=await new Promise(resolve=>canvas.toBlob(resolve,'image/png'));
  if(!blob)throw new Error('Brand overlay export failed');
  const input=document.querySelector('input[type=file][aria-label="Upload media to Library"]');
  if(!input)throw new Error('Library upload input unavailable');
  const transfer=new DataTransfer();transfer.items.add(new File([blob],'landmarks-dusk-ember-soft-shadow-overlay.png',{type:'image/png'}));input.files=transfer.files;input.dispatchEvent(new Event('change',{bubbles:true}));
  return {submitted:true,name:transfer.files[0].name,bytes:blob.size,labelCenter:[cx,cy],palette:['#1d0d12','#4c1a20','#7c3413'],plus:'#a84318'};
})();
