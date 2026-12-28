#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
#  test_sentences.py
#  
#  Copyright 2020 zerrouki <zerrouki@majd4>
#  
#  This program is free software; you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published by
#  the Free Software Foundation; either version 2 of the License, or
#  (at your option) any later version.
#  
#  This program is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU General Public License for more details.
#  
#  You should have received a copy of the GNU General Public License
#  along with this program; if not, write to the Free Software
#  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston,
#  MA 02110-1301, USA.
#  
#  

import re
TOKEN_PATTERN = re.compile(r"([^\w\u064b-\u0652']+)", re.UNICODE)
# ~ """ pattern to tokenize a text"""
TOKEN_REPLACE = re.compile(r'\t|\r|\f|\v| ')

DEFAULT_SENTENCE_BOUNDARIES = [r'(?<=[0-9]|[^0-9.])(\.)(?=[^0-9.]|[^0-9.]|[\s]|$)',r'\.{2,}',r'\!+',r'\:+',r'\?+']
r"""
Breaking it down:
(?<=[0-9]|[^0-9.])(\.)(?=[^0-9.]|[^0-9.]|[\s]|$) -> looks for ant period that is not preceded or succeded by a digit or other period. 
This avoids the algorithm to split sentences at decimal numbers or reticences.
\.{2,} -> captures reticences.
\!+ -> captures series of exclamation points.
\:+ -> captures series of colons.
\?+ -> captures series of question marks.
"""

DEFAULT_PUNCTUATIONS = [r"(?<=[0-9]|[^0-9.])(\.)(?=[^0-9.]|[^0-9.]|[\s]|$)",
                        r"\.{2,}",
                        r"\!+",r"\:+",r"\?+",r"\,+", r"\(|\)|\[|\]|\{|\}|\<|\>",
                        r"\:+",r"\؟+",r"\،+",
                        ]
r"""
The only difference here are in:
\,+ -> captures series of commas
\(|\)|\[|\]|\{|\}|\<|\> -> captures any parenthesis (the pipe | sign means 'or')
"""

import re

#[...]
class Sentence:
    def __init__(self, start_position, end_position, raw_document_reference):
        self.start_pos = int(start_position)
        self.end_pos = int(end_position)
        self._document_string = raw_document_reference
        self.next_sentence = None
        self.previous_sentence = None
        #self.tokens = tokenize(self._document_string[self.start_pos:self.end_pos])
        self._index = 0

def sentencize(raw_input_document, sentence_boundaries = DEFAULT_SENTENCE_BOUNDARIES, delimiter_token='<SPLIT>'):
    working_document = raw_input_document
    punctuation_patterns = sentence_boundaries
    for punct in punctuation_patterns:
        working_document = re.sub(punct, r'\g<0>'+delimiter_token, working_document, flags=re.UNICODE)
    list_of_string_sentences = [x.strip() for x in working_document.split(delimiter_token) if x.strip() != ""]
    return list_of_string_sentences
    list_of_sentences = []
    previous = None
    for sent in list_of_string_sentences:
        start_pos = raw_input_document.find(sent)
        end_pos = start_pos+len(sent)
        new_sentence = Sentence(start_pos, end_pos, raw_input_document)
        list_of_sentences.append(new_sentence)
        if previous == None:
            previous = new_sentence
        else:
            previous.next_sentence = new_sentence
            new_sentence.previous_sentence = previous
            previous = new_sentence
    return list_of_sentences

def sentence_tokenize(text="", conditions=[], morphs=[]):
    u"""
    Tokenize text into sentences.

    Example:
        >>> text = u"العربية لغة جميلة."
        >>> tokens = araby.sentence_tokenize(text)
        >>> print u"\\n".join(tokens)
        ‎العربية
        ‎لغة
        ‎جميلة
        .
        
    Example 2 (To remove tashkeel and filter out non-Arabic words:):
        >>> text = u"ِاسمٌ الكلبِ في اللغةِ الإنجليزية Dog واسمُ الحمارِ Donky"
        >>> tokenize(text, conditions=is_arabicrange, morphs=strip_tashkeel)
        ['اسم', 'الكلب', 'في', 'اللغة', 'الإنجليزية', 'واسم', 'الحمار']
        
    Example 3 (This structure will enable us to create functions on the fly and pass them:):
        >>> text = u"طلع البدر علينا من ثنيات الوداع"
        >>>tokenize(text, conditions=lambda x: x.startswith(u'ال'))
        ['البدر', 'الوداع']
    
    @param text: the input text.
    @type text: unicode.
    @param conditions: a list of conditions to be applied on tokens, like avoiding non arabic letters.
    @type conditions: one or list of conditions .
    @param morphs: a list of morphological change functions to be applied on tokens, like stripping tashkeel or normalizing tokens.
    @type morphs: one or list of morphological functions .
    @return: list of sentences.
    @rtype: list.
    """
    if text:
        # to be tolerant and allow for a single condition and/or morph to be passed
        # without having to enclose it in a list
        if type(conditions) is not list: conditions = [conditions]
        if type(morphs) is not list: morphs = [morphs]

        tokens = TOKEN_PATTERN.split(text)
        tokens = [TOKEN_REPLACE.sub('', tok) for tok in tokens if TOKEN_REPLACE.sub('', tok)]

        if conditions:
            tokens = [tok for tok in tokens if all([cond(tok) for cond in conditions])]
        if morphs:
            def morph(tok):
                for m in morphs:
                    tok = m(tok)
                return tok

            tokens = [morph(tok) for tok in tokens]
        return tokens
    else:
        return []
def tokenize_regex_punct_keep(text):
    """ extraire les mots"""
    #~ tokens = re.sub(u"([.,:;،؟?\n])+([\n\t\r ])+","\1<SPLIT>", text)
    text = re.sub(u"([.,:;،؟?\n])+([\n\t\r ])+",r"\1<SPLIT>", text, re.UNICODE)
    tokens = re.split("<SPLIT>", text)
    return tokens 
def main(args):
    doc = u"""لماذا لم تتزوج لحد الآن، فحسب علمي انك متعلم، و مستقر ماديا، تملك سكنا خاصا، كما أنك لست ممن ابتلي بالخمر. رياضي إلى حد ما، هذه كل الصفات التي ترجوها اي انثى في شريك أحلامها.

- ببساطة لم أجد من تناسبني.

هل يمكنك أن تصف لي شريكة احلامك التي تتمناها، لعل و عسى استطيع مساعدتك في إيجادها،

- تبا لك، خجلي يمنعني من أن اصفها لأمي، أتراني أصفها لك يا غبي، من انتم (بصوت القذافي)

ب.م
    """
    print("Sentence tokenize")
    print(sentence_tokenize(doc))
    print("Sentencize")
    print(sentencize(doc))
    print("simple")
    print(tokenize_regex_punct_keep(doc))
    doc = u"العربية لغة جميلة. والبلاد بعيدة، والشوق زائد"
    print(tokenize_regex_punct_keep(doc))
    return 0

if __name__ == '__main__':
    import sys
    sys.exit(main(sys.argv))
