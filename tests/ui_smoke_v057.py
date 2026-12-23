"""Optional Kivy/display test of the long-press reference without advancing a quiz."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from kivy.app import App
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from main import pinyin_text

errors=[]
class PolyphonicSmoke(App):
    def build(self):
        body=BoxLayout(orientation='vertical')
        self.ruby=pinyin_text('银行行长',27)
        body.add_widget(self.ruby)
        Clock.schedule_once(self.test,0.5)
        return body

    def test(self,dt):
        try:
            cells=self.ruby.cells
            assert [c.reading for c in cells]==['yín','háng','háng','zhǎng']
            c=cells[1]
            c.dispatch('on_press')
            c.dispatch('on_release')
            assert c.hint.text=='háng'
            c.dispatch('on_press')
            c._fire_hold()
            popup=c._reading_popup
            assert popup is not None
            assert self.pinyin_popup is popup
            assert any('háng' in getattr(w,'text','') for w in popup.walk())
            assert any('xíng' in getattr(w,'text','') for w in popup.walk())
            c.dispatch('on_release')
            assert c.hint.text=='háng'
            popup.dismiss(animation=False)
            assert self.pinyin_popup is None
            assert c._reading_popup is None
            c.dispatch('on_press');c.dispatch('on_release')
            assert not c.hint.text
            assert all(not o.hint.text for o in cells if o is not c)
        except Exception as e:
            errors.append(e)
        finally:self.stop()
PolyphonicSmoke().run()
if errors:raise errors[0]
print('V0.57 long press, contextual reading and independent taps passed')
