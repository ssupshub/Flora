from pathlib import Path
import pygame as pg
import moderngl as gl

VERT='''#version 330
out vec2 uv;
void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);uv=p;gl_Position=vec4(p*2.-1.,0.,1.);}'''
OVER='''#version 330
uniform sampler2D image;
in vec2 uv;out vec4 frag;
void main(){frag=texture(image,vec2(uv.x,1.-uv.y));}'''
class Renderer:
    def __init__(self):
        self.ctx=gl.create_context(); self.ctx.enable(gl.BLEND)
        self.ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
        source=(Path(__file__).resolve().parents[1]/'assets/shaders/scene.frag').read_text()
        self.program=self.ctx.program(vertex_shader=VERT,fragment_shader=source)
        self.vao=self.ctx.vertex_array(self.program,[])
        self.overlay=self.ctx.program(vertex_shader=VERT,fragment_shader=OVER)
        self.quad=self.ctx.vertex_array(self.overlay,[]); self.tex=None
    def draw(self,size,values,hud):
        self.ctx.viewport=(0,0,*size); self.ctx.clear()
        for k,v in values.items(): self.program[k].value=v
        self.program['resolution'].value=size
        self.vao.render(mode=gl.TRIANGLES,vertices=3)
        if hud is not None:
            if self.tex is None or self.tex.size!=size:
                if self.tex: self.tex.release()
                self.tex=self.ctx.texture(size,4)
            self.tex.write(pg.image.tobytes(hud,'RGBA')); self.tex.use(0)
            self.overlay['image'].value=0; self.quad.render(mode=gl.TRIANGLES,vertices=3)
