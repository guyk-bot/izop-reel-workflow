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
  // Rasterize at 6x and reduce with repeated halving for smooth diagonal edges.
  const large=document.createElement('canvas'); large.width=6480;large.height=11520;
  const ctx=large.getContext('2d');ctx.scale(6,6);
  ctx.fillStyle='#fff';ctx.fillRect(0,280,1080,120);ctx.fillRect(510,613,60,60);
  const cx=540,cy=335,angle=4.6,tan=Math.tan(angle*Math.PI/180);
  const outer=[[-124,-35],[160,-35],[124,35],[-160,35]].map(([x,y])=>[cx+x,cy+y-x*tan]);
  const inset=(poly,d)=>{const edges=poly.map((p,i)=>{const q=poly[(i+1)%poly.length],dx=q[0]-p[0],dy=q[1]-p[1],n=Math.hypot(dx,dy);return [[p[0]-dy/n*d,p[1]+dx/n*d],[dx,dy]]});return edges.map((e,i)=>{const [p,r]=edges[(i+edges.length-1)%edges.length],[q,t]=e,u=((q[0]-p[0])*t[1]-(q[1]-p[1])*t[0])/(r[0]*t[1]-r[1]*t[0]);return [p[0]+r[0]*u,p[1]+r[1]*u]})};
  const path=poly=>{ctx.beginPath();ctx.moveTo(...poly[0]);for(const p of poly.slice(1))ctx.lineTo(...p);ctx.closePath()};
  const [tl,tr,br,bl]=outer;
  const shadow=[[tl[0]+40,tl[1]+6],[tr[0]+1,tr[1]-6],[tr[0]-2,tr[1]+14],[br[0]-40,br[1]+2],[bl[0]+20,bl[1]+9],[bl[0]+4,bl[1]-8]];
  ctx.save();ctx.filter='blur(27px)';path(shadow);ctx.fillStyle='rgba(0,0,0,.21)';ctx.fill();ctx.restore();
  ctx.save();ctx.filter='blur(9px)';path(shadow);ctx.fillStyle='rgba(0,0,0,.28)';ctx.fill();ctx.restore();
  path(outer);ctx.fillStyle='#fff';ctx.fill();
  const body=inset(outer,5);ctx.save();path(body);ctx.clip();
  const gradient=ctx.createLinearGradient(390,300,690,380);gradient.addColorStop(0,'#240914');gradient.addColorStop(.55,'#810a21');gradient.addColorStop(1,'#cf092e');ctx.fillStyle=gradient;ctx.fillRect(350,270,380,150);
  const glow=ctx.createRadialGradient(665,300,0,665,300,190);glow.addColorStop(0,'rgba(255,77,93,.22)');glow.addColorStop(1,'rgba(255,77,93,0)');ctx.fillStyle=glow;ctx.fillRect(350,270,380,150);ctx.restore();
  // The reference has a restrained dark inset edge inside its white rim.
  path(inset(body,2));ctx.strokeStyle='rgba(19,3,9,.88)';ctx.lineWidth=1.6;ctx.lineJoin='round';ctx.stroke();
  ctx.save();ctx.translate(cx,cy);ctx.rotate(-angle*Math.PI/180);ctx.font='600 42px "Segoe UI",Arial,sans-serif';ctx.fillStyle='#fff';ctx.textBaseline='alphabetic';
  const text='iZop AI',metrics=ctx.measureText(text),mh=36,mw=mark.width*mh/mark.height,total=mw+13+metrics.width,x=-total/2;
  ctx.drawImage(mark,x,-mh/2,mw,mh);ctx.fillText(text,x+mw+13,(metrics.actualBoundingBoxAscent-metrics.actualBoundingBoxDescent)/2);ctx.restore();
  ctx.fillStyle='#930b26';ctx.fillRect(525,641,30,4);ctx.fillRect(538,628,4,30);
  const half=document.createElement('canvas');half.width=3240;half.height=5760;
  const hc=half.getContext('2d');hc.imageSmoothingQuality='high';hc.drawImage(large,0,0,half.width,half.height);
  const quarter=document.createElement('canvas');quarter.width=1620;quarter.height=2880;
  const qc=quarter.getContext('2d');qc.imageSmoothingQuality='high';qc.drawImage(half,0,0,quarter.width,quarter.height);
  const canvas=document.createElement('canvas');canvas.width=1080;canvas.height=1920;
  const final=canvas.getContext('2d');final.imageSmoothingQuality='high';final.drawImage(quarter,0,0,1080,1920);
  const blob=await new Promise(resolve=>canvas.toBlob(resolve,'image/png'));
  if(!blob)throw new Error('Brand overlay export failed');
  const input=document.querySelector('input[type=file][aria-label="Upload media to Library"]');
  if(!input)throw new Error('Library upload input unavailable');
  const transfer=new DataTransfer();transfer.items.add(new File([blob],'landmarks-crimson-smooth-sticker-overlay.png',{type:'image/png'}));input.files=transfer.files;input.dispatchEvent(new Event('change',{bubbles:true}));
  return {submitted:true,name:transfer.files[0].name,bytes:blob.size,labelCenter:[cx,cy],palette:['#240914','#810a21','#cf092e'],plus:'#930b26'};
})();
