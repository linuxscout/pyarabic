from pyarabic.araby import TOKEN_PATTERN, tokenize
import re
TOKEN_PATTERN_SPLIT = re.compile(u"([\w\u064b-\u0652']+)", re.UNICODE)

def tokenize_with_position(text: str) -> list:
    u"""
    Tokenize text into words with their positions.

    Example:
        >>> text = "حدثنا ابن أبي عامر، قال: رايت مناما"
        >>> tokens = araby.tokenize_with_position(text)
        >>> print u"\\n".join(tokens)
         [{'token': 'حدثنا', 'start': 0,  'end': 5},
          {'token': 'ابن',   'start': 6,  'end': 9}, 
          {'token': 'أبي',   'start': 10, 'end': 13}, 
          {'token': 'عامر',  'start': 14, 'end': 18}, 
          {'token': 'قال',   'start': 20, 'end': 23}, 
          {'token': 'رايت',  'start': 25, 'end': 29},
           {'token': 'مناما','start': 30, 'end': 35}
           ]
        
   
    @param text: the input text.
    @type text: unicode.
    @return: list of dict of (tokens, starts, ends).
    @rtype: list of dict.
    """    
    tokens_pos_list = []

    for match in TOKEN_PATTERN_SPLIT.finditer(text):
        tokens_pos_list.append({
            "token": match.group(),
            "sep": match.group(),
            "start": match.start(),
            "end"  : match.end()
        })

    return tokens_pos_list

# --------------------
# test
# --------------------
def restore_string(tokens_pos):
    """
    restore a string from tokens with positions
    """
    textout = ""
    for tok_pos in tokens_pos:
        start = tok_pos.get("start",0)
        end = tok_pos.get("end",0)
        tok = tok_pos.get("token","")
        # add spaces to fill gaps between tokens
        if len(textout)< start:
            textout += " "*(start - len(textout))
        textout += tok_pos.get("token","")
    return textout;
        

if __name__ == "__main__":
    # get list of tokens with their positions
    text = "I'am taha zerrouki.  I will go, there"
    text = "حدثنا ابن أبي عامر، قال: رايت مناما"

    tokens_position_lists = localize_with_location(text)
    print(tokens_position_lists)
    for token_pos in tokens_position_lists:
        start_word = token_pos['start']
        end_word = token_pos['end']
        print(token_pos['token'],"==",text[start_word:end_word])
    textout = restore_string(tokens_position_lists)
    print("tokens    :", tokenize(text))    
    print("text    :", text)
    print("Text out:", textout)
    print("diff", text==textout)
