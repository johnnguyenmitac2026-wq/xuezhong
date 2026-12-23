import unittest
from pinyin_lookup import has_hanzi, to_pinyin, _lexicon

class PinyinLookupTests(unittest.TestCase):
    def test_bundled_offline_data(self):
        chars, phrases, longest = _lexicon()
        self.assertGreater(len(chars), 25000)
        self.assertGreater(len(phrases), 7000)
        self.assertGreater(longest, 1)

    def test_common_words_and_sentences(self):
        self.assertEqual(to_pinyin('你好'), 'nǐ hǎo')
        self.assertEqual(to_pinyin('他很爱自己的工作。'), 'tā hěn ài zìjǐ de gōngzuò。')
        self.assertEqual(to_pinyin('音乐'), 'yīnyuè')

    def test_traditional_and_polyphonic(self):
        self.assertEqual(to_pinyin('银行行长'), 'yínháng hángzhǎng')
        self.assertEqual(to_pinyin('銀行行長'), 'yínháng hángzhǎng')
        self.assertIn('chóngxīn', to_pinyin('重新确认'))

    def test_authored_reading_preferred(self):
        self.assertEqual(to_pinyin('行', known='háng'), 'háng')
        self.assertEqual(to_pinyin('行', known=' xíng '), 'xíng')

    def test_blanks_and_mixed_text(self):
        py = to_pinyin('今天____去上班。\nHôm nay đi làm.')
        self.assertIn('____', py)
        self.assertNotIn('Hôm nay', py)
        self.assertEqual(to_pinyin('FW版本'), 'FW bǎnběn')

    def test_non_chinese_and_unmapped(self):
        self.assertFalse(has_hanzi('Tiếng Việt'))
        self.assertTrue(has_hanzi('漢字'))
        self.assertEqual(to_pinyin('Tiếng Việt'), '')
        self.assertEqual(to_pinyin(None), '')
        self.assertEqual(to_pinyin('\U000323af'), '[\U000323af]')

if __name__ == '__main__':
    unittest.main()
