import pandas as pd
import numpy as np
import json
import re
import sys
from aux import split_text_in_phrases

def create_pattern_list_sources():
    pattern_list_low  = []
    pattern_list_low += ["\\b(ngc) *?([0-9]{1,4})\\b", "\\b(m) *?([0-9]{1,3})\\b"]
    pattern_list_low += ["\\b(ugc) *?([0-9]{1,5})\\b"]

    pattern_list_low += ["\\b(icecube|grb|frb|pks|mrk|hawc|maxi|gw)([ -]?)([0-9\\.\\-\\+]{2,}[a-z]?)\\b"]
    pattern_list_low += ["\\b(ic)([ -]?)([0-9]{1,4})\\b"]
    pattern_list_low += ["\\b(ztf) *?([0-9]{2}[a-z]{7})\\b"]

    pattern_list_low += ["\\b(at|sn) *?([1-2]{1}[0-9]{3}[a-z]{1,4})\\b"]
    pattern_list_low += ["\\b(asas)([ -]?)(sn)([ -]?)([0-9]{2}[a-z]{2,3})\\b"]

    pattern_list_low += ["\\b(ps|gaia) *?([1-2]{1}[0-9]{1}[a-z]{1,4})\\b"]

    pattern_list_low += ["\\b(m31n) *?([0-9]{4})-([0-9]{2}[a-z]{1})\\b"]
    pattern_list_low += ["\\b(ptf|atlas) *?([0-9]{2}[a-z]{1,4})\\b"]

    
    pattern_list_low += ["\\b(4c) *?((\\+|-)[0-9]{2}\\.[0-9]{2}\\.[0-9]{1})\\b"]
    pattern_list_low += ["\\b(4c) *?((\\+|-)[0-9]{2}\\.[0-9]{2})\\b"]
    
    ### new from lm-astronomy
    pattern_list_low += ["\\b(lsq12) *?([a-z]{3})\\b"]
    pattern_list_low += ["\\b(des14) *?([a-z]{1}[0-9]{1})\\b"]
    
    pattern_list = []
    
    HH =  "(2[0-4]|[0-1][0-9])"
    MM =  "(90|[0-8][0-9])"
    MMm = "(90|[0-8][0-9])([0-9])"
    SS =  "(90|[0-8][0-9])"
    DD =  "(90|[0-8][0-9])"
    pDDd = "(\\+|-)(90|[0-8][0-9])([0-9])"

    LLL  = "([0-9][0-9][0-9])"
    BB   = "([0-9][0-9])"
    VVV  = "([0-9][0-9][0-9])"
    
    NAAA = "(([0-9][A-Z]{1,4})|([A-Z]{2,4}))"
    
    pattern_list += [f"\\b{NAAA} *?([0-9]{{6}})(?!-)\\b"]
    
    pattern_list += [f"\\b{NAAA} *?(J[0-9]{{6}}(\\+|-)[0-9]{{5}})(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?(J[0-9]{{6}}(\\.?)[0-9]{{1}}(\\+|-)[0-9]{{6}})(?!-)\\b"]

    pattern_list += [f"\\b{NAAA} *?(J[0-9]{{4}}(\\.?)[0-9]{{1}}(\\+|-)[0-9]{{4}})[a-z]{{0,1}}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?{HH}{MM}(\\+|-){DD}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?(J?){HH}{MM}{pDDd}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?B{HH}{MM}(\\+|-){DD}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?B{HH}{MM}{pDDd}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?J{HH}{MM}(\\+|-){DD}{MM}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?J{HH}{MM}([0-9])(\\+|-){DD}{MM}(?!-)\\b"]
    
    pattern_list += [f"\\b{NAAA} *?{HH}{MMm}(\\+|-){DD}{MM}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?{HH}{MM}(\\.?)([0-9])(\\+|-){DD}{MM}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?{HH}{MM}{SS}(\\+|-){DD}{MM}{SS}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?{HH}{MM}{SS}(\\.?)([0-9])(\\+|-){DD}{MM}{SS}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?B{HH}{MM}{SS}(\\.?)([0-9])(\\+|-){DD}{MM}{SS}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?J{HH}{MM}{SS}(\\.?)([0-9][0-9])(\\+|-){DD}{MM}{SS}(\\.?)([0-9])(?!-)\\b"]
    
    pattern_list += [f"\\b{NAAA} *?{LLL}(\\.?)([0-9])(\\+|-){BB}(\\.?)([0-9])(\\+|-){VVV}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?G{LLL}(\\.?)([0-9])(\\+|-){BB}(\\.?)([0-9])(\\+|-){VVV}(?!-)\\b"]
    
    FFF =   "([0-9][0-9][0-9])"
    FFFF =  "([0-9][0-9][0-9][0-9])"
    NNNN = FFFF
    NNNNN = "([0-9][0-9][0-9][0-9][0-9])"
    
    pattern_list += [f"\\b{NAAA} *?{FFF}-{NNNN}(?!-)\\b"]
    pattern_list += [f"\\b{NAAA} *?{FFFF}-{NNNNN}(?!-)\\b"]
    
    YY = "[0-9][0-9]"
    MM = "[0-1][0-9]"
    DD = "[0-3][0-9]"
    pattern_list += [f"\\b{NAAA} *?{YY}{MM}{DD}A{{0,1}}(?!-)\\b"]
    
    return pattern_list, pattern_list_low

def rule_based_source_detector(df_texts, pattern_list, pattern_list_low):
    dict_data = {}

    start_list = []
    end_list = []
    span_list = []

    sources_ = []
    phrase_list = []
    text_id_list = []
    
    for text_id, body_text_0 in zip(df_texts.TEXT_ID, df_texts.body):
        body_text = " ".join(body_text_0.split()).replace("Â°", "o").replace("Âº", "o").replace("−","-").replace('°', "o")
        phrases = split_text_in_phrases(text_id, body_text)
        for phrase_ in phrases:
    
            for pattern_ in pattern_list_low:    
                for m in re.finditer(pattern_, phrase_.lower()):
                    source_ = m.group(0)
                    
                    if re.match("at2([0-9]{3})xyz", source_.replace(" ","").lower()):
                        continue
                    if re.match("(asas)([ -]?)(sn)([ -]?)([0-9]{2}[x]{2,3})", source_.replace(" ","").lower()):
                        continue
                    
                    sources_.append(source_)
                    text_id_list.append(text_id)
                    start, end = m.span()
                    span = phrase_[start: end]
                    start_list.append(start)
                    end_list.append(end)
                    span_list.append(span)
                    phrase_list.append(phrase_)

            for pattern_ in pattern_list:    
                for m in re.finditer(pattern_, phrase_):
                    source_ = m.group(0)
                    
                    if re.match("at2([0-9]{3})xyz", source_.replace(" ","").lower()):
                        continue
                    if re.match("(asas)([ -]?)(sn)([ -]?)([0-9]{2}[x]{2,3})", source_.replace(" ","").lower()):
                        continue
                    
                    sources_.append(source_)
                    text_id_list.append(text_id)
                    start, end = m.span()
                    span = phrase_[start: end]
                    start_list.append(start)
                    end_list.append(end)
                    span_list.append(span)
                    phrase_list.append(phrase_)

    dict_data = {"TEXT_ID": text_id_list, "Sources": sources_, "Start": start_list, "End": end_list, "Value": span_list, "Phrase": phrase_list}
    df_data = pd.DataFrame(dict_data)
    
    return df_data
