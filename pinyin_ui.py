"""Unboxed Hanzi text, with one independently tappable ruby label per glyph."""
from functools import lru_cache
from kivy.clock import Clock
from kivy.core.text import Label as CoreLabel
from kivy.metrics import dp, sp
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.utils import get_color_from_hex as color
from pinyin_ruby import aligned_readings, display_tokens, wrap_rows
from polyphonic_data import HoldGesture, popup_readings

FONT = 'StudyFont'
INK = color('#271D21')
BLUE = color('#245C9A')


@lru_cache(maxsize=4096)
def _extent(text, size):
    lbl = CoreLabel(text=text, font_name=FONT, font_size=size)
    return lbl.get_extents(text)


def _label(text, font_size, ink=INK):
    return Label(text=text, font_name=FONT, font_size=font_size,
                 color=ink, size_hint=(None,None), halign='center', valign='middle')


class HanziCell(ButtonBehavior, Widget):
    """The Hanzi itself is the touch target. No background or whole-word button."""
    def __init__(self, char, reading, han_size, py_size, base_height, py_height, **kwargs):
        super().__init__(size_hint=(None,None), **kwargs)
        self.text = char
        self.reading = reading
        self.revealed = False
        self._gesture = HoldGesture()
        self._hold_event = None
        self._press_pos = None
        self._reading_popup = None
        self.base_height, self.py_height = base_height, py_height
        self.han = _label(char, han_size)
        self.hint = _label('', py_size, BLUE)
        self.add_widget(self.han)
        self.add_widget(self.hint)
        self.width = max(dp(24), _extent(char,han_size)[0]+dp(2),
                         _extent(reading,py_size)[0]+dp(5))
        self.height = base_height + py_height
        self.bind(pos=self._position_labels, size=self._position_labels)
        self._position_labels()

    def _position_labels(self, *_):
        self.han.pos = self.pos
        self.han.size = (self.width,self.base_height)
        self.hint.pos = (self.x,self.y+self.base_height)
        self.hint.size = (self.width,self.py_height)

    def _cancel_hold(self):
        if self._hold_event is not None:
            self._hold_event.cancel()
            self._hold_event = None

    def on_press(self):
        # ScrollView may delay dispatch until the user is stationary.
        self._cancel_hold()
        self._gesture.reset()
        touch = getattr(self, 'last_touch', None)
        self._press_pos = tuple(touch.pos) if touch is not None else None
        self._hold_event = Clock.schedule_once(self._fire_hold, 0.55)

    def on_touch_move(self, touch):
        if touch is getattr(self, 'last_touch', None) and self._press_pos is not None:
            dx,dy=touch.x-self._press_pos[0],touch.y-self._press_pos[1]
            if dx*dx+dy*dy>dp(12)**2 or not self.collide_point(*touch.pos):
                self._gesture.cancel()
                self._cancel_hold()
        return super().on_touch_move(touch)

    def on_touch_up(self, touch):
        if touch is getattr(self, 'last_touch', None):
            self._cancel_hold()
            if not self.collide_point(*touch.pos):
                self._gesture.cancel()
        return super().on_touch_up(touch)

    def _fire_hold(self, *_):
        self._cancel_hold()
        if self.parent is not None and self._gesture.hold():
            self.show_readings()

    def on_release(self):
        self._cancel_hold()
        if not self._gesture.release():
            return
        self.revealed = not self.revealed
        self.hint.text = self.reading if self.revealed else ''
        self.han.color = BLUE if self.revealed else INK

    def show_readings(self):
        """Open a scrollable local reference without changing the quiz answer."""
        if self._reading_popup is not None:
            return self._reading_popup
        from kivy.app import App
        from kivy.uix.boxlayout import BoxLayout
        from kivy.uix.popup import Popup
        from kivy.uix.scrollview import ScrollView
        from main import button, label, vertical, card

        app=App.get_running_app()
        existing=getattr(app,'pinyin_popup',None) if app is not None else None
        if existing is not None:
            return existing
        root=BoxLayout(orientation='vertical',padding=dp(10),spacing=dp(8))
        scroll=ScrollView(do_scroll_x=False,bar_width=dp(4))
        body=vertical()
        scroll.add_widget(body)
        root.add_widget(scroll)
        current=self.reading if self.reading!='?' else 'Chưa xác định'
        focus=card('#E7F1FE')
        focus.add_widget(label(f'{self.text}  ·  {current}',26))
        focus.add_widget(label('Cách đọc trong câu đang học',14))
        body.add_widget(focus)
        entries=popup_readings(self.text,self.reading)
        if entries:
            body.add_widget(label('Các cách đọc và ví dụ',17))
            for item in entries:
                is_current=item['pinyin']==self.reading
                section=card('#E7F5EB' if is_current else '#FFFFFF',10)
                heading=item['pinyin']+('  ·  Đang dùng' if is_current else '')
                section.add_widget(label(heading,21))
                section.add_widget(label(item['meaning'],16))
                # Show actual examples in the selected script. Pinyin already
                # visible in this reference, independent of the lesson hint.
                for example in item['examples'][:3]:
                    section.add_widget(label(example['hanzi']+'  ·  '+example['pinyin'],17))
                    section.add_widget(label(example['meaning'],14))
                body.add_widget(section)
        else:
            body.add_widget(label('Chưa có cách đọc khác trong bộ tra cứu. Điều này không có nghĩa chữ chỉ có một cách đọc.',15))
        body.add_widget(label('Cách đọc phụ thuộc vào từ ghép và ngữ cảnh. Bộ tra cứu là dữ liệu học offline, không bao quát mọi biến thể.',13))
        popup=Popup(title='Cách đọc chữ '+self.text,title_font=FONT,title_size=sp(21),
                    title_color=INK,separator_color=BLUE,background='',
                    background_color=color('#FFFFFF'),content=root,
                    size_hint=(.94,.78),auto_dismiss=True)
        self._reading_popup=popup
        if app is not None:app.pinyin_popup=popup
        def closed(*_):
            self._reading_popup=None
            if app is not None and getattr(app,'pinyin_popup',None) is popup:
                app.pinyin_popup=None
        popup.bind(on_dismiss=closed)
        root.add_widget(button('Đóng',lambda *_:popup.dismiss(),True))
        popup.open()
        return popup


class RubyText(Widget):
    """Paragraph that wraps at glyph/word boundaries; Pinyin never shifts rows."""
    def __init__(self, text, size=20, known=None, source=None, **kwargs):
        super().__init__(size_hint_y=None, **kwargs)
        self.text = str(text or '')
        self.han_size = sp(size)
        self.py_size = sp(max(11,min(19,size*.56)))
        self.base_height = max(_extent('汉Ag',self.han_size)[1]+dp(3),self.han_size*1.25)
        self.py_height = max(_extent('mǎ',self.py_size)[1]+dp(2),self.py_size*1.3)
        self._tokens = list(display_tokens(self.text,aligned_readings(self.text,known,source)))
        self.cells = []
        self._items = []
        self._built_width = None
        self.height = self.base_height+self.py_height
        self._trigger = Clock.create_trigger(self._layout,-1)
        self.bind(width=self._trigger, pos=self._trigger)
        self._layout()

    def _plain(self, s):
        widget = _label(s,self.han_size)
        widget.width = max(1,_extent(s,self.han_size)[0])
        widget.height = self.base_height
        self.add_widget(widget)
        self._items.append(widget)

    def _build_items(self, width):
        # Reuse the Hanzi cells on reflow so already-revealed syllables persist.
        old_cells = iter(self.cells)
        first_build = not self.cells
        self.clear_widgets()
        self._items = []
        cells = []
        for text, reading in self._tokens:
            if text == '\n':
                self._items.append(None)
            elif reading is not None:
                cell = (HanziCell(text,reading,self.han_size,self.py_size,self.base_height,self.py_height)
                        if first_build else next(old_cells))
                cells.append(cell)
                self.add_widget(cell)
                self._items.append(cell)
            elif _extent(text,self.han_size)[0] <= width:
                self._plain(text)
            else:
                # A long blank or Latin identifier may exceed screen width.
                current = ''
                for c in text:
                    if current and _extent(current+c,self.han_size)[0] > width:
                        self._plain(current)
                        current = ''
                    current += c
                if current:
                    self._plain(current)
        self.cells = cells
        self._built_width = width

    def _layout(self, *_):
        width = max(1,self.width)
        if self._built_width != width:
            self._build_items(width)
        rows = wrap_rows([None if w is None else w.width for w in self._items],width)
        row_heights = [self.base_height + (self.py_height if any(isinstance(self._items[i],HanziCell) for i in row) else 0) + dp(3) for row in rows]
        self.height = sum(row_heights)
        y = self.top
        for row,height in zip(rows,row_heights):
            y -= height
            x = self.x
            for i in row:
                w = self._items[i]
                w.pos = (x,y+dp(1))
                x += w.width
