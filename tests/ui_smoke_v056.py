"""Optional real Kivy graphical smoke test (desktop with display required)."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from kivy.app import App
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from main import pinyin_text
from pinyin_ui import RubyText

errors=[]
class RubySmoke(App):
    def build(self):
        self.root_box=BoxLayout(orientation='vertical',padding=dp(8))
        self.ruby=pinyin_text('他很爱自己的工作。',25)
        self.root_box.add_widget(self.ruby)
        Clock.schedule_once(self.check,0.5)
        return self.root_box

    def check(self,dt):
        try:
            r=self.ruby
            assert isinstance(r,RubyText)
            assert len(r.cells)==8
            assert all(not c.hint.text for c in r.cells)
            assert [c.reading for c in r.cells]==['tā','hěn','ài','zì','jǐ','de','gōng','zuò']
            c=r.cells[2]
            c.dispatch('on_press');c.dispatch('on_release')
            assert c.hint.text=='ài'
            assert all(not x.hint.text for x in r.cells if x is not c)
            assert abs(c.hint.center_x-c.han.center_x)<1
            assert c.hint.y>=c.han.top
            # Shrink the widget and force wrapping: reveal state and vertical
            # pairing survive, and no syllable separates from its Hanzi.
            r.size_hint_x=None
            r.width=dp(110)
            r._layout()
            assert len({round(x.y) for x in r.cells})>1
            assert c.hint.text=='ài'
            assert all(abs(x.hint.center_x-x.han.center_x)<1 for x in r.cells)
            c.dispatch('on_press');c.dispatch('on_release')
            assert not c.hint.text
        except Exception as e:
            errors.append(e)
        finally:
            self.stop()
RubySmoke().run()
if errors:raise errors[0]
print('V0.56 independent per-glyph Pinyin and wrapping passed')
