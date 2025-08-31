from app_components import clear_background
from app_components import tokens
import app
import power
import micropython as mp


class PowerStateBG(app.App):

    def __init__(self):
        self.charging = False
        self.current = 0
        self.battery = 0

    def update(self, delta):
        self.current = power.Icharge()
        self.battery = power.BatteryLevel()
        self.power  = self.current > 0.1

    def draw(self, ctx):
        ctx.save()
        clear_background(ctx)
        arc_colour = tokens.colors['mid_green']
        if 0.1 < self.current < 0.5:
            arc_colour = tokens.colors['white']
        elif 0.5 < self.current:
            arc_colour = tokens.colors['blue'] 
        elif self.battery < 15 and self.current < 0.1:
            arc_colour = tokens.colors['pink']
        ctx.line_width = 10
        ctx.rgba(*arc_colour, 0.25).rotate(mp.const(-3.1415/2)).arc(0, 0, 115, 0, mp.const(2*3.1415/100)*self.battery, 0).stroke()
        ctx.restore()

__Background__ = PowerStateBG