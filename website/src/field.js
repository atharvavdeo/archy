// The hero: a wheat field at dusk with a diagram made of light standing in it.
// Every diagram is resampled to the same number of strokes, so one can blow apart
// and settle as the next.
import * as THREE from 'three';

const W = [1, 1, 1], Y = [1, 0.8, 0.22], R = [1, 0.5, 0.45], G = [0.55, 1, 0.68];
const DIAG_Z = -6, N = 1000;

const rnd = (s) => () => ((s = (s * 16807) % 2147483647) - 1) / 2147483646;

function pen() {
  const segs = [], r = rnd(7), j = (a) => (r() - 0.5) * a;
  const line = (pts, c = W, wob = 0.022, passes = 2) => {
    for (let p = 0; p < passes; p++) {
      const q = pts.map(([x, y]) => [x + j(wob), y + j(wob)]);
      for (let i = 1; i < q.length; i++) segs.push([q[i - 1], q[i], c]);
    }
  };
  const rect = (x, y, w, h, c) => {
    const e = 0.02;
    line([[x - e, y], [x + w + e, y]], c); line([[x + w, y - e], [x + w, y + h + e]], c);
    line([[x + w + e, y + h], [x - e, y + h]], c); line([[x, y + h + e], [x, y - e]], c);
  };
  const poly = (x, y, rad, n, c, rot = 0) => line(Array.from({ length: n + 1 }, (_, i) => {
    const a = rot + (i / n) * Math.PI * 2; return [x + Math.cos(a) * rad, y + Math.sin(a) * rad];
  }), c, 0.012);
  const arrow = (pts, c) => {
    line(pts, c, 0.012);
    const [a, b] = pts.slice(-2), t = Math.atan2(b[1] - a[1], b[0] - a[0]);
    for (const d of [2.6, -2.6]) line([b, [b[0] + Math.cos(t + d) * 0.12, b[1] + Math.sin(t + d) * 0.12]], c, 0.008);
  };
  const hatch = (x, y, w, h, c = Y, step = 0.13) => {
    for (let k = step; k < w + h; k += step) {
      const x0 = Math.max(0, k - h), x1 = Math.min(k, w);
      line([[x + x0, y + k - x0], [x + x1, y + k - x1]], c, 0.02, 1);
    }
  };
  return { segs, line, rect, poly, arrow, hatch };
}

// x runs -2.7..2.7, y runs 0..2.8
const SHAPES = [
  { name: 'Numbered flow', build(p) {
    p.hatch(-1.42, 0.1, 0.34, 2.6);
    [2.1, 1.2, 0.3].forEach((y, i) => { p.rect(-0.85, y, 2.1, 0.62, W); p.poly(-1.25, y + 0.31, 0.17, 18, i === 2 ? G : W); p.line([[-1.08, y + 0.31], [-0.85, y + 0.31]], W); });
    p.rect(-2.85, 2.14, 1.08, 0.54, W); p.arrow([[-1.77, 2.41], [-1.44, 2.41]], W);
    p.rect(1.75, 1.18, 0.95, 0.66, R); p.arrow([[1.25, 1.51], [1.73, 1.51]], R);
  }, labels: [['Your laptop', -2.31, 2.41], ['Notice', 0.2, 2.41], ['Send', 0.2, 1.51], ['Sync', 0.2, 0.61], ['If it drops', 2.225, 1.51]],
  route: [[-1.8, 2.41], [-1.25, 2.41], [-1.25, 0.61], [-0.85, 0.61]] },

  { name: 'Sequence lanes', build(p) {
    [2.35, 1.4, 0.45].forEach((y, i) => { p.rect(-2.85, y - 0.24, 1.2, 0.48, W); if (i === 1) p.hatch(-1.65, y - 0.08, 4.35, 0.16); else p.line([[-1.65, y], [2.7, y]], W, 0.01, 1); });
    p.arrow([[-1.2, 2.35], [-1.2, 1.5]], W); p.arrow([[-0.35, 1.32], [-0.35, 0.5]], W); p.arrow([[0.5, 0.45], [0.5, 1.3]], G);
    p.arrow([[1.35, 1.5], [1.35, 2.3]], G); p.arrow([[2.2, 1.32], [2.2, 0.5]], G);
    [[-1.2, 2.35], [-0.35, 1.4], [0.5, 0.45], [1.35, 1.4], [2.2, 1.4]].forEach(([x, y]) => p.poly(x, y, 0.09, 12, W));
  }, labels: [['Shop', -2.25, 2.35], ['Gateway', -2.25, 1.4], ['Bank', -2.25, 0.45], ['Pay', -1.1, 1.92, 1], ['Ask', -0.25, 0.92, 1], ['Approved', 0.6, 0.92, 1], ['Receipt', 1.45, 1.86, 1]],
  route: [[-1.2, 2.35], [-1.2, 1.4], [-0.35, 1.4], [-0.35, 0.45], [0.5, 0.45], [0.5, 1.4], [1.35, 1.4], [1.35, 2.35]] },

  { name: 'Scene map', build(p) {
    for (const x of [-1.9, -0.7, 0.75, 2]) p.line([[x, 0.05], [x + 0.12, 2.75]], [0.72, 0.82, 1], 0.01, 1);
    for (const y of [0.5, 1.35, 2.2]) p.line([[-2.7, y], [2.7, y + 0.1]], [0.72, 0.82, 1], 0.01, 1);
    p.hatch(-1.75, 0.62, 0.92, 0.62, G); p.poly(-1.86, 1.36, 0.42, 26, W);
    p.line([[-1.86, 1.36], [-0.62, 1.38], [-0.62, 2.24], [0.86, 2.27], [0.8, 1.42], [2.06, 1.44]], Y, 0.02, 4);
    p.poly(-1.86, 1.36, 0.1, 14, Y); p.rect(1.96, 1.34, 0.2, 0.2, Y);
    p.rect(0.85, 0.12, 1.85, 0.58, R); p.rect(-0.7, 0.62, 1.5, 0.5, W);
  }, labels: [['You', -1.86, 1.6], ['Destination', 1.42, 1.68], ['Driver matched', 0.05, 0.87], ['Signal lost? Resend', 1.76, 0.41]],
  route: [[-1.86, 1.36], [-0.62, 1.38], [-0.62, 2.24], [0.86, 2.27], [0.8, 1.42], [2.06, 1.44]] },

  { name: 'Architecture', build(p) {
    p.rect(-2.7, 0.15, 1.05, 2.5, W); p.rect(-1.05, 0.15, 2.1, 2.5, W); p.rect(1.65, 0.15, 1.05, 2.5, W);
    p.hatch(-0.92, 1.42, 1.84, 0.16);
    p.rect(-0.85, 1.72, 1.7, 0.56, W); p.rect(-2.52, 1.72, 0.7, 0.5, W); p.rect(-2.52, 0.62, 0.7, 0.5, W); p.rect(1.83, 1.1, 0.7, 0.6, W);
    [-0.5, 0.5].forEach((x) => { p.poly(x, 1.08, 0.24, 14, G); p.line([[x - 0.24, 1.08], [x - 0.24, 0.62]], G); p.line([[x + 0.24, 1.08], [x + 0.24, 0.62]], G); p.line([[x - 0.24, 0.62], [x, 0.54], [x + 0.24, 0.62]], G); });
    p.arrow([[-1.82, 1.98], [-0.87, 1.98]], W); p.arrow([[-1.82, 0.88], [-1.35, 0.88], [-1.35, 1.84], [-0.87, 1.84]], W); p.arrow([[0.85, 1.98], [1.35, 1.98], [1.35, 1.4], [1.81, 1.4]], Y);
  }, labels: [['Web', -2.17, 1.97], ['App', -2.17, 0.87], ['Services', 0, 2], ['Users', -0.5, 0.35], ['Files', 0.5, 0.35], ['Admin', 2.18, 1.4]],
  route: [[-1.82, 1.98], [0.85, 1.98], [1.35, 1.98], [1.35, 1.4], [1.81, 1.4]] },

  { name: 'Honeycomb', build(p) {
    const h = 0.36, dx = h * Math.sqrt(3), cell = (x, y, c) => p.poly(x, y, h * 0.94, 6, c, Math.PI / 6);
    [[-1.95, 1.75], [-1.95 + dx, 1.75], [-1.95 + dx / 2, 1.75 - h * 1.5]].forEach(([x, y]) => cell(x, y, W));
    [[-0.1, 1.95], [-0.1 + dx, 1.95], [-0.1 + dx / 2, 1.95 - h * 1.5], [-0.1 - dx / 2, 1.95 - h * 1.5]].forEach(([x, y]) => cell(x, y, Y));
    [[1.7, 1.2], [1.7 + dx, 1.2], [1.7 + dx / 2, 1.2 - h * 1.5]].forEach(([x, y]) => cell(x, y, G));
    const arc = (a, b, k) => Array.from({ length: 13 }, (_, i) => { const t = i / 12; return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t + Math.sin(t * Math.PI) * k]; });
    p.arrow(arc([-1.55, 2.2], [-0.25, 2.4], 0.3), W); p.arrow(arc([0.75, 2.3], [1.95, 1.65], 0.25), W); p.arrow(arc([1.5, 0.6], [-1.3, 0.75], -0.4), R);
  }, labels: [['Front door', -1.65, 0.62], ['Core', 0.1, 0.82], ['Data', 2.32, 1.76]],
  route: [[-1.55, 2.2], [-0.9, 2.6], [-0.1, 1.95], [0.75, 2.3], [1.5, 2.2], [1.95, 1.6]] },
];

function resample(shape) {
  const p = pen(); shape.build(p);
  const segs = p.segs.slice(0, N), len = segs.map(([a, b]) => Math.hypot(a[0] - b[0], a[1] - b[1]));
  const n = segs.map(() => 1);
  for (let left = N - segs.length; left > 0; left--) {
    let k = 0, best = -1; for (let i = 0; i < segs.length; i++) { const v = len[i] / n[i]; if (v > best) { best = v; k = i; } } n[k]++;
  }
  const A = new Float32Array(N * 2), B = new Float32Array(N * 2), C = new Float32Array(N * 3); let o = 0;
  segs.forEach(([a, b, c], i) => { for (let k = 0; k < n[i]; k++, o++) {
    const t0 = k / n[i], t1 = (k + 1) / n[i];
    A[o * 2] = a[0] + (b[0] - a[0]) * t0; A[o * 2 + 1] = a[1] + (b[1] - a[1]) * t0;
    B[o * 2] = a[0] + (b[0] - a[0]) * t1; B[o * 2 + 1] = a[1] + (b[1] - a[1]) * t1; C.set(c, o * 3);
  } });
  return { A, B, C };
}

const NOISE = `float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}`;

const STROKE_VS = `
attribute vec2 a0,b0,a1,b1; attribute vec3 c0,c1; attribute float rn;
uniform float uM,uT,uPx,uOp,uDraw,uB; uniform vec2 uRes; varying vec3 vC; varying float vD,vA;
void main(){
  float t=smoothstep(rn*.55,rn*.55+.45,uM), loose=sin(t*3.14159);
  vec2 A=mix(a0,a1,t),B=mix(b0,b1,t),m=(A+B)*.5;
  vec3 push=vec3(1.3+sin(rn*61.)*1.1,.35+cos(rn*43.)*.8,sin(rn*91.)*1.6)*loose+vec3((fract(rn*37.)-.5)*13.,(fract(rn*71.)-.35)*8.,fract(rn*53.)*9.)*uB*uB;
  float a=(loose+uB)*(rn*9.-4.5), s=sin(a), c=cos(a);
  A=m+mat2(c,s,-s,c)*(A-m); B=m+mat2(c,s,-s,c)*(B-m);
  vec4 ca=projectionMatrix*modelViewMatrix*vec4(vec3(A,0.)+push,1.), cb=projectionMatrix*modelViewMatrix*vec4(vec3(B,0.)+push,1.);
  vec2 sa=ca.xy/ca.w*uRes, sb=cb.xy/cb.w*uRes, d=sb-sa; float L=max(length(d),.001); d/=L;
  float w=uPx*9.; vec4 cl=mix(ca,cb,position.x);
  vec2 off=vec2(-d.y,d.x)*position.y*w;
  cl.xy+=off/uRes*cl.w; if(min(ca.w,cb.w)<.3) cl=vec4(2.,2.,2.,1.);
  gl_Position=cl; vC=mix(c0,c1,t); vD=position.y; vA=uOp*smoothstep(rn*.7,rn*.7+.3,uDraw);
}`;
const STROKE_FS = `varying vec3 vC; varying float vD,vA; uniform float uGlow;
void main(){float d=abs(vD)*9.; float core=1.-smoothstep(.75,1.5,d); float g=exp(-d*d*.075)*uGlow;
gl_FragColor=vec4(vC*(core+g)*vA,core*vA);}`;

function strokes(count) {
  const g = new THREE.InstancedBufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(new Float32Array([0, -1, 0, 1, -1, 0, 1, 1, 0, 0, 1, 0]), 3)); g.setIndex([0, 1, 2, 0, 2, 3]);
  for (const [k, s] of [['a0', 2], ['b0', 2], ['a1', 2], ['b1', 2], ['c0', 3], ['c1', 3], ['rn', 1]]) g.setAttribute(k, new THREE.InstancedBufferAttribute(new Float32Array(count * s), s));
  const r = rnd(99); for (let i = 0; i < count; i++) g.attributes.rn.array[i] = r();
  g.instanceCount = count;
  const m = new THREE.ShaderMaterial({ vertexShader: STROKE_VS, fragmentShader: STROKE_FS, transparent: true, depthWrite: false, depthTest: false,
    blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, side: THREE.DoubleSide,
    uniforms: { uM: { value: 1 }, uT: { value: 0 }, uPx: { value: 1 }, uOp: { value: 1 }, uDraw: { value: 0 }, uB: { value: 0 }, uGlow: { value: 0.26 }, uRes: { value: new THREE.Vector2() } } });
  const mesh = new THREE.Mesh(g, m); mesh.frustumCulled = false; return mesh;
}

export const SHAPE_NAMES = SHAPES.map((s) => s.name);

export function createField(canvas, labelBox, { still = false, region }) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
  renderer.outputColorSpace = THREE.LinearSRGBColorSpace; // shaders below already write display colours
  const small = Math.min(innerWidth, innerHeight) < 600;
  const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(35, 1, 0.1, 200);
  const shared = { uT: { value: 0 }, uAsp: { value: 1.6 }, uLight: { value: 1 }, uGust: { value: 0 }, uGold: { value: 0 } };

  const sky = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, uniforms: { ...shared, uHor: { value: 0.38 } },
    vertexShader: 'varying vec2 v; void main(){v=position.xy*.5+.5;gl_Position=vec4(position.xy,1.,1.);}',
    fragmentShader: `varying vec2 v; uniform float uT,uHor,uAsp; ${NOISE}
    void main(){ float h=(v.y-uHor)/(1.-uHor); vec2 q=vec2(v.x*uAsp,v.y);
      vec3 c=mix(vec3(.17,.36,.86),vec3(.075,.16,.60),smoothstep(.05,1.,h));
      c=mix(vec3(.28,.45,.92),c,smoothstep(-.02,.3,h)); c=mix(vec3(1.,.78,.46),c,smoothstep(-.06,.055,h));
      c+=vec3(.17,.12,.04)*exp(-pow(length((q-vec2(.5*uAsp,uHor+.02))*vec2(1.,2.3)),2.)*7.);
      float cl=smoothstep(.48,.86,vn(vec2(q.x*1.7+uT*.018,q.y*4.2))*.65+vn(vec2(q.x*4.-uT*.02,q.y*9.))*.35);
      float s=(q.x+q.y+vn(q*6.)*.018)*62.; float hatch=smoothstep(.62,.9,abs(fract(s)-.5)*2.)*step(.25,h21(vec2(floor(s),floor(q.y*7.+floor(s)*.37))));
      c+=vec3(.55,.66,.9)*hatch*cl*.26*smoothstep(.02,.2,h); gl_FragColor=vec4(c,1.);} ` }));
  sky.renderOrder = -2; sky.frustumCulled = false; scene.add(sky);

  const ground = new THREE.Mesh(new THREE.PlaneGeometry(400, 160).rotateX(-Math.PI / 2).translate(0, 0, -70), new THREE.ShaderMaterial({ depthWrite: true, uniforms: shared,
    vertexShader: 'varying float d; void main(){vec4 p=modelViewMatrix*vec4(position,1.);d=-p.z;gl_Position=projectionMatrix*p;}',
    fragmentShader: 'varying float d; uniform float uGold; void main(){gl_FragColor=vec4(mix(mix(mix(vec3(.10,.055,.02),vec3(.80,.54,.10),min(1.,uGold*4.)),vec3(.86,.60,.22),smoothstep(3.,60.,d)),vec3(.957,.769,.188),uGold),1.);}' }));
  scene.add(ground);

  const COUNT = small ? 22000 : 64000, r = rnd(1234);
  const blade = new THREE.InstancedBufferGeometry(), seg = 4, bp = [], bi = [];
  for (let i = 0; i <= seg; i++) { const h = i / seg; bp.push(-0.5 * (1 - h * h * 0.9), h, 0, 0.5 * (1 - h * h * 0.9), h, 0); if (i < seg) { const k = i * 2; bi.push(k, k + 1, k + 2, k + 1, k + 3, k + 2); } }
  blade.setAttribute('position', new THREE.Float32BufferAttribute(bp, 3)); blade.setIndex(bi);
  const seeds = new Float32Array(COUNT * 4); for (let i = 0; i < COUNT * 4; i++) seeds[i] = r();
  blade.setAttribute('s', new THREE.InstancedBufferAttribute(seeds, 4)); blade.instanceCount = COUNT;
  const wheat = new THREE.Mesh(blade, new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: shared,
    vertexShader: `attribute vec4 s; uniform float uT,uAsp,uGust; varying float vH,vN,vDist,vLit,vW; ${NOISE}
    void main(){ float path_=step(s.x,.36); float d=mix(2.1*pow(27.,(s.x-.36)/.64),3.+s.x/.36*27.,path_); float half_=mix(d*.3153*max(uAsp,.7)*1.35+.6,min(9.,d*.3153*max(uAsp,.7)*1.35+.6),path_);
      vec3 b=vec3((s.y*2.-1.)*half_,0.,8.5-d); float patch_=vn(b.xz*.45);
      float H=(.5+.5*s.z)*(.62+.5*patch_); float w=.013+d*.0013;
      float wave=vn(b.xz*vec2(.32,.5)+vec2(-uT*.75,uT*.18)); float bend=(.12+wave*.72+uGust*.5)*H; float fl=sin(uT*2.6+s.w*40.+b.x)*.045;
      float h=position.y; vec3 p=b; float an=s.w*6.283; p.x+=position.x*w*(1.+step(.62,h)*step(h,.9)*.9)*(.6+.4*abs(cos(an)));
      p.y+=h*H*(1.-.22*bend*h); p.x+=h*h*(bend+fl+(s.z-.5)*.22); p.z+=h*h*(s.w-.5)*.3;
      vH=h; vN=patch_*.6+s.w*.4; vDist=-(viewMatrix*vec4(b,1.)).z; vW=wave; vec2 q=(p.xz-vec2(0.,${DIAG_Z.toFixed(1)}))*vec2(.62,1.); vLit=exp(-dot(q,q)*.055);
      gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`,
    fragmentShader: `varying float vH,vN,vDist,vLit,vW; uniform float uLight,uGold;
    void main(){ float vh=clamp(vH,0.,1.); float up=min(1.,uGold*4.); vec3 c=mix(mix(vec3(.15,.075,.02),vec3(.80,.54,.10),up),mix(vec3(.72,.42,.07),vec3(.96,.72,.17),vN),pow(vh,1.25));
      c*=mix(mix(.34,1.,up),1.,smoothstep(2.2,9.5,vDist)); c+=vec3(.95,.74,.32)*pow(vh,2.)*smoothstep(.45,.95,vW)*.26*smoothstep(3.,9.,vDist);
      c+=vec3(1.,.86,.52)*vLit*pow(vh,1.5)*.12*uLight; c=mix(c,vec3(1.,.80,.46),smoothstep(16.,58.,vDist)*.8); c=mix(c,vec3(.957,.769,.188)*(.93+.07*vh),uGold); gl_FragColor=vec4(c,1.);} ` }));
  wheat.frustumCulled = false; scene.add(wheat);

  const group = new THREE.Group(); group.position.z = DIAG_Z; scene.add(group);
  const dia = strokes(N); dia.renderOrder = 3;
  group.add(dia);
  const data = SHAPES.map(resample), ga = dia.geometry.attributes;
  const put = (slot, d) => { for (const [k, v] of [['a', d.A], ['b', d.B], ['c', d.C]]) { ga[k + slot].array.set(v); ga[k + slot].needsUpdate = true; } };
  put(0, data[0]); put(1, data[0]);

  const packet = new THREE.Points(new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(new Float32Array(18), 3)),
    new THREE.ShaderMaterial({ transparent: true, depthTest: false, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uPx: { value: 1 }, uOp: { value: 1 } },
      vertexShader: 'uniform float uPx; varying float k; void main(){k=1.-float(gl_VertexID)/6.;gl_PointSize=uPx*24.*k;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
      fragmentShader: 'varying float k; uniform float uOp; void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(vec3(1.,.86,.4)*(smoothstep(.32,.2,d)*1.5+exp(-d*d*7.)*.7)*k*uOp,1.);}' }));
  packet.frustumCulled = false; packet.renderOrder = 4; group.add(packet);

  const labels = SHAPES.map((s) => s.labels.map(([t, x, y, left]) => { const e = document.createElement('span'); e.textContent = t; labelBox.append(e); return { e, x, y, left }; }));

  const st = { shape: 0, m: 1, draw: still ? 1 : 0, scroll: 0, px: 0, py: 0, tx: 0, ty: 0, w: 1, h: 1, op: 1 };
  let labelsOn = true; const ray = new THREE.Vector3();
  function aim(s, x, y) {
    const go = s * (0.75 + 0.25 * s), k = THREE.MathUtils.smoothstep(s, 0.76, 1), cy = 1 + y * 0.1 + Math.sin(Math.min(1, s / 0.8) * Math.PI) * 0.35 + k * 0.5;
    cam.position.set(x * 0.35, cy, 8.5 - go * 20); cam.lookAt(x * 0.1, cy + 0.7205 - k * 16, cam.position.z - 14.5); cam.updateMatrixWorld();
  }
  const plane = (x, y) => { ray.set((x / st.w) * 2 - 1, 1 - (y / st.h) * 2, 0.5).unproject(cam).sub(cam.position); return ray.clone().multiplyScalar((DIAG_Z - cam.position.z) / ray.z).add(cam.position); };
  function resize() {
    const w = canvas.clientWidth, h = canvas.clientHeight; if (!w || !h) return; st.w = w; st.h = h;
    const dpr = Math.min(devicePixelRatio, small ? 1.75 : 1.6); renderer.setPixelRatio(dpr); renderer.setSize(w, h, false);
    cam.aspect = w / h; cam.updateProjectionMatrix(); shared.uAsp.value = w / h;
    dia.material.uniforms.uRes.value.set(w * dpr, h * dpr); dia.material.uniforms.uPx.value = dpr * (small ? 0.85 : 1);
    packet.material.uniforms.uPx.value = dpr * (small ? 0.7 : 1);
    // Fit the diagram into the free space the page reports, so it can never touch the text around it.
    aim(0, 0, 0); const box = region(), a = plane(box.l, box.b), b = plane(box.r, box.t), rw = b.x - a.x, rh = b.y - a.y;
    const s = Math.max(0.01, Math.min(rw / 5.7, rh / 2.9, 1.12)), px = (box.b - box.t) / rh;
    group.visible = labelsOn = box.b - box.t > 90; group.scale.setScalar(s);
    group.position.x = (a.x + b.x) / 2 + 0.075 * s; group.position.y = a.y + (rh - 2.85 * s) / 2;
    labelBox.style.fontSize = `${s * px * 0.15}px`;
    if (still) render(0);
  }

  const v = new THREE.Vector3(), dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
  const along = (rt, t) => { const L = rt.slice(1).map((p, i) => dist(p, rt[i])); let d = t * L.reduce((a, b) => a + b, 0); for (let i = 0; i < L.length; i++) { if (d <= L[i]) { const k = d / L[i]; return [rt[i][0] + (rt[i + 1][0] - rt[i][0]) * k, rt[i][1] + (rt[i + 1][1] - rt[i][1]) * k]; } d -= L[i]; } return rt.at(-1); };

  function render(time) {
    shared.uT.value = time; st.px += (st.tx - st.px) * 0.05; st.py += (st.ty - st.py) * 0.05;
    const s = st.scroll; aim(s, st.px, st.py); shared.uGold.value = THREE.MathUtils.smoothstep(s, 0.77, 0.96);
    v.set(0, cam.position.y, cam.position.z - 1000).project(cam); sky.material.uniforms.uHor.value = Math.min(0.98, (v.y + 1) / 2);
    shared.uGust.value = Math.sin(Math.min(1, st.m) * Math.PI) * (st.m < 1 ? 1 : 0); const fade = 1 - THREE.MathUtils.smoothstep(s, 0.1, 0.3); dia.material.uniforms.uB.value = THREE.MathUtils.smoothstep(s, 0, 0.3); st.op = fade;
    dia.material.uniforms.uM.value = st.m; dia.material.uniforms.uDraw.value = st.draw; dia.material.uniforms.uOp.value = fade;
    shared.uLight.value = st.draw * fade; const on = labelsOn && st.m >= 1 && st.draw > 0.9 && s < 0.01;
    const pa = packet.geometry.attributes.position; for (let i = 0; i < 6; i++) { const [x, y] = along(SHAPES[st.shape].route, Math.max(0, ((time * 0.21) % 1.15) / 1.15 - i * 0.012)); pa.setXYZ(i, x, y, 0.02); } pa.needsUpdate = true; packet.material.uniforms.uOp.value = on ? fade : 0;
    labels.forEach((l, i) => l.forEach(({ e: el, x, y, left }) => { const show = i === st.shape && on && fade > 0.4; el.classList.toggle('on', show); if (show) { v.set(x, y, 0).applyMatrix4(group.matrixWorld).project(cam); el.style.transform = `translate(${((v.x + 1) / 2) * st.w}px,${((1 - v.y) / 2) * st.h}px) translate(${left ? 0 : -50}%,-50%)`; } }));
    renderer.render(scene, cam);
  }
  new ResizeObserver(resize).observe(canvas); resize();
  return { st, render, resize, count: SHAPES.length,
    begin(i) { put(0, data[st.shape]); put(1, data[i]); st.shape = i; st.m = 0; } };
}
