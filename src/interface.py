import pygame as pg
MODES=['Bloom','Universe','Ecosystem','Zen','Fractal']
THEMES=[('Orchid',(.72,.32,1.)),('Aurora',(.18,.9,.75)),('Solstice',(1.,.52,.16)),('Glacier',(.3,.65,1.)),('Rose',(1.,.32,.58))]
class Interface:
    def __init__(self):
        self.fonts={}; self.hits=[]; self.surface=None; self.key=None
    def text(self,s,text,pos,size=16,color=(222,225,238)):
        if size not in self.fonts: self.fonts[size]=pg.font.SysFont('Segoe UI',size)
        s.blit(self.fonts[size].render(text,True,color),pos)
    def draw(self,size,mode,theme,status,gesture,fps,mouse,quality):
        key=(size,mode,theme,status,gesture,int(fps//5)*5,mouse,quality)
        if key==self.key: return self.surface
        self.key=key; w,h=size; s=pg.Surface(size,pg.SRCALPHA); self.surface=s; self.hits=[]
        def panel(rect):
            pg.draw.rect(s,(15,20,34,220),rect,border_radius=14); pg.draw.rect(s,(68,76,99,180),rect,1,border_radius=14)
        def button(rect,label,action,active=False):
            pg.draw.rect(s,(65,51,100,230) if active else (27,34,49,220),rect,border_radius=9)
            self.text(s,label,(rect.x+12,rect.y+8),15); self.hits.append((rect,action))
        self.text(s,'F L O R A', (24,16),30); self.text(s,'R E B I R T H  /  2.0',(26,54),12,(146,157,185))
        self.text(s,('MOUSE' if mouse else status)[:40],(max(240,w-280),24),15,(132,225,195))
        panel(pg.Rect(20,100,174,250)); self.text(s,'EXPERIENCES',(34,114),13,(155,165,190))
        for i,name in enumerate(MODES): button(pg.Rect(30,140+i*39,154,34),f'0{i+1}   {name}',('mode',i),i==mode)
        panel(pg.Rect(w-194,100,174,250)); self.text(s,'ATMOSPHERE',(w-180,114),13,(155,165,190))
        for i,(name,c) in enumerate(THEMES):
            rect=pg.Rect(w-184,140+i*39,154,34); button(rect,'     '+name,('theme',i),i==theme); pg.draw.circle(s,tuple(int(v*255) for v in c),(rect.x+17,rect.y+17),5)
        panel(pg.Rect(20,h-86,w-40,66)); self.text(s,gesture,(34,h-76),17); self.text(s,f'{int(fps)} FPS  /  {quality}',(34,h-48),12,(150,165,190))
        for i,(label,action) in enumerate([('Input','mouse'),('Quality','quality'),('Hide UI','hud')]): button(pg.Rect(w-322+i*98,h-68,92,34),label,(action,0))
        return s
    def click(self,pos):
        return next((a for r,a in self.hits if r.collidepoint(pos)),None)
