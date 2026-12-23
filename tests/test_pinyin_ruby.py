import unittest
from pinyin_ruby import aligned_readings, display_tokens, split_reading, wrap_rows
from pinyin_lookup import _lexicon

class RubyAlignmentTests(unittest.TestCase):
    def test_one_syllable_per_glyph(self):
        self.assertEqual(aligned_readings('他很爱自己的工作。'),('tā','hěn','ài','zì','jǐ','de','gōng','zuò',None))

    def test_polyphonic_simplified_and_traditional(self):
        expected=('yín','háng','háng','zhǎng')
        self.assertEqual(aligned_readings('银行行长'),expected)
        self.assertEqual(aligned_readings('銀行行長'),expected)
        self.assertEqual(aligned_readings('重启'),('chóng','qǐ'))

    def test_compact_reading_space_and_apostrophes(self):
        self.assertEqual(split_reading('暂时进口','zànshí jìnkǒu'),('zàn','shí','jìn','kǒu'))
        self.assertEqual(split_reading('西安',"xī'ān"),('xī','ān'))
        self.assertEqual(aligned_readings('认识'),('rèn','shi'))
        self.assertEqual(aligned_readings('一点儿'),('yì','diǎn','r'))

    def test_known_reading_is_authoritative_when_aligned(self):
        self.assertEqual(aligned_readings('行','háng'),('háng',))
        self.assertEqual(aligned_readings('他今天很忙。','tā jīntiān hěn máng'),('tā','jīn','tiān','hěn','máng',None))
        self.assertEqual(aligned_readings('行','not pinyin'),('xíng',))
        self.assertEqual(aligned_readings('银行','xíng'),('yín','háng'))

    def test_prefix_and_mixed_text_no_shift(self):
        s='Đáp án: 银行。'
        r=aligned_readings(s,'yínháng',source='银行。')
        self.assertEqual(len(r),len(s))
        self.assertEqual(r[-3:],('yín','háng',None))
        self.assertTrue(all(x is None for x in r[:-3]))
        self.assertEqual(aligned_readings('FW版本'),(None,None,'bǎn','běn'))

    def test_blank_no_leak_and_unknown(self):
        r=aligned_readings('今天____去上班。','jīntiān wǒ qù shàngbān')
        self.assertEqual(r[2:6],(None,)*4)
        self.assertEqual(r[-4:],('qù','shàng','bān',None))
        self.assertEqual(aligned_readings('\U000323af'),('?',))

    def test_display_token_roundtrip(self):
        s='Đáp án: 他很忙。\nFW版本___'
        toks=list(display_tokens(s,aligned_readings(s)))
        self.assertEqual(''.join(t for t,_ in toks),s)
        self.assertEqual([t for t,r in toks if r is not None],list('他很忙版本'))
        self.assertIn(('\n',None),toks)

    def test_wrap_preserves_order_and_line_breaks(self):
        self.assertEqual(wrap_rows([25,25,40,None,40,30],60),[[0,1],[2],[4],[5]])
        self.assertEqual(wrap_rows([20,None,None,20],50),[[0],[],[3]])
        self.assertEqual(wrap_rows([20,30],50),[[0,1]])

    def test_all_bundled_phrases_align(self):
        _,phrases,_=_lexicon()
        for phrase,reading in phrases.items():
            self.assertEqual(len(split_reading(phrase,reading) or ()),len(phrase),phrase)

if __name__=='__main__':
    unittest.main()
