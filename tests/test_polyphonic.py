import unittest
from pathlib import Path
from polyphonic_data import _data, readings_for, popup_readings, HoldGesture
from pinyin_ruby import aligned_readings, split_reading, _base

class PolyphonicTests(unittest.TestCase):
    def test_curated_size_and_simplified_traditional(self):
        chars,phrases=_data()
        self.assertGreaterEqual(sum(len(r)>1 for r in chars.values()),140)
        self.assertGreaterEqual(len(phrases),800)
        for c in ('行','长','長','调','調','还','還'):
            self.assertGreaterEqual(len(readings_for(c)),2)
        self.assertEqual({r['pinyin'] for r in readings_for('发')},{'fā','fà'})
        self.assertEqual({r['pinyin'] for r in readings_for('髮')},{'fà'})
        self.assertEqual({r['pinyin'] for r in readings_for('發')},{'fā'})

    def test_popup_keeps_current_reading_first(self):
        self.assertEqual(popup_readings('行','háng')[0]['pinyin'],'háng')
        self.assertEqual({r['pinyin'] for r in popup_readings('得','děi')},{'de','dé','děi'})
        self.assertEqual({r['pinyin'] for r in popup_readings('着','zhe')},{'zhe','zháo','zhuó','zhāo'})
        self.assertFalse(readings_for('海'))
        self.assertFalse(readings_for('𲎯'))

    def test_every_example_has_the_selected_glyph_and_syllable(self):
        chars,_=_data()
        for char,rows in chars.items():
            seen=set()
            for row in rows:
                self.assertNotIn(row['pinyin'],seen)
                seen.add(row['pinyin'])
                self.assertTrue(row['meaning'])
                self.assertTrue(row['examples'])
                for ex in row['examples']:
                    han=ex['hanzi']
                    syllables=split_reading(han,ex['pinyin'])
                    self.assertIsNotNone(syllables,(char,ex))
                    self.assertTrue(any(c==char and _base(py)==_base(row['pinyin']) for c,py in zip(han,syllables)),(char,row,ex))
                    self.assertTrue(ex['meaning'])

    def test_context_phrases(self):
        samples={
            '我得走了':('wǒ','děi','zǒu','le'),
            '我得到了通知':('wǒ','dé','dào','le','tōng','zhī'),
            '做得很好':('zuò','de','hěn','hǎo'),
            '他还钱了':('tā','huán','qián','le'),
            '他還錢了':('tā','huán','qián','le'),
            '他还在公司':('tā','hái','zài','gōng','sī'),
            '睡着了':('shuì','zháo','le'),
            '着陆了':('zhuó','lù','le'),
            '看着我':('kàn','zhe','wǒ'),
            '看守工厂':('kān','shǒu','gōng','chǎng'),
            '长城':('cháng','chéng'),
            '银行行长':('yín','háng','háng','zhǎng'),
            '调试设备':('tiáo','shì','shè','bèi'),
            '校准设备':('jiào','zhǔn','shè','bèi'),
            '夹紧':('jiā','jǐn'),
            '拧紧':('nǐng','jǐn'),
        }
        for text,expected in samples.items():
            self.assertEqual(aligned_readings(text),expected,text)

    def test_authored_reading_still_wins(self):
        self.assertEqual(aligned_readings('行',known='háng'),('háng',))
        self.assertEqual(aligned_readings('得',known='děi'),('děi',))
        self.assertEqual(aligned_readings('倒车',known='dào chē'),('dào','chē'))
        self.assertEqual(aligned_readings('答：调',known='tiáo',source='调')[-1],'tiáo')

    def test_reading_context_does_not_reveal_blanks(self):
        r=aligned_readings('我____走了。',known='wǒ děi zǒu le')
        self.assertEqual(r[1:5],(None,)*4)
        self.assertEqual(r[-1],None)

    def test_tap_is_independent_from_hold_drag(self):
        g=HoldGesture()
        self.assertTrue(g.release())
        self.assertFalse(g.release())
        g.reset()
        self.assertTrue(g.hold())
        self.assertFalse(g.hold())
        self.assertFalse(g.release())
        g.reset()
        g.cancel()
        self.assertFalse(g.hold())
        self.assertFalse(g.release())
        g.reset()
        self.assertTrue(g.release())

    def test_new_button_label(self):
        root=Path(__file__).resolve().parents[1]
        for filename in ('grammar_ui.py','vocab_study_ui.py'):
            s=(root/filename).read_text(encoding='utf-8')
            self.assertIn("button('Luyện Tập'",s)
            self.assertNotIn("Luyện 6 câu",s)

if __name__=='__main__':unittest.main()
