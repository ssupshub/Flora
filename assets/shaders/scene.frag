#version 330
uniform vec2 resolution, center;
uniform float time, bloom, energy, scale, mode, previous, transition, rotation;
uniform vec3 tint;
out vec4 frag;
float hash(float x){return fract(sin(x*127.1)*43758.5453);}
vec3 scene(vec2 p,float m){
 float r=length(p), a=atan(p.y,p.x)+rotation; vec3 c=vec3(0.008,0.012,0.023)+tint*.065*exp(-r*r*3.);
 if(m<.5 || (m>1.5 && m<2.5)){
 for(int j=0;j<5;j++){
 float k=float(j), n=8.+k*3.; float ang=a+k*.34+sin(time*.4+k)*.08;
 float pet=pow(abs(cos(ang*n*.5)),.55); float radius=(.17+k*.085)*scale*(.35+.65*bloom);
 float edge=radius*(.42+.58*pet); float mask=1.-smoothstep(edge-.014,edge+.006,r);
 float vein=exp(-abs(sin(ang*n*.5))*18.); float rim=exp(-abs(r-edge)*95.);
 c+=tint*(mask*(.045+.12*pet)+rim*.13+vein*mask*.09)*(1.+energy*.35);
 }
 c+=mix(tint,vec3(1.),.7)*exp(-r*r*140.)*.8;
 if(m>1.5){for(int j=0;j<7;j++){float k=float(j);vec2 q=p-vec2(cos(k*2.4),sin(k*2.4))*.68;float rr=length(q);float aa=atan(q.y,q.x);float edge=.095*(.65+.35*cos(aa*7.+time*.4));c+=tint*.24*exp(-abs(rr-edge)*80.);}}
 }else if(m<1.5){for(int j=0;j<90;j++){float k=float(j);float a0=k*2.399+time*(.1+hash(k)*.2);float rad=(.08+hash(k+7.)*.68)*scale;vec2 q=p-vec2(cos(a0),sin(a0))*rad*(1.-energy*.45);c+=tint*.0015/(dot(q,q)+.0012);}}
 else if(m<3.5){float wave=sin(r*39.-time*1.8+sin(a*5.)*.3);c+=tint*pow(max(wave,0.),12.)*.28*exp(-r*2.8);}
 else {float f=abs(sin(a*8.+sin(r*19.-time*.6)*2.));c+=tint*pow(1.-f,12.)*.35*exp(-r*2.)*(.5+.5*cos(r*35.));}
 for(int j=0;j<35;j++){float k=float(j);float aa=k*2.399+time*.04;vec2 q=p-vec2(cos(aa),sin(aa))*(.2+hash(k)*.9);c+=tint*.00012/(dot(q,q)+.00018);}
 return c;
}
void main(){vec2 uv=gl_FragCoord.xy/resolution;vec2 p=(uv-center)*vec2(resolution.x/resolution.y,1.)*2.;vec3 c=mix(scene(p,previous),scene(p,mode),smoothstep(0.,1.,transition));c=1.-exp(-c*1.7);frag=vec4(c,1.);}
