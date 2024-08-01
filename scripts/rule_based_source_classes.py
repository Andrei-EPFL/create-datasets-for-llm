import pandas as pd
import numpy as np
import re
from aux import split_text_in_phrases

def rule_based_class_detector(df_texts, pattern_list):
    dict_data = {}

    start_list = []
    end_list = []
    span_list = []
    
    source_classes = []

    phrase_list = []
    text_id_list = []
    
    for text_id, body_text_0 in zip(df_texts.TEXT_ID, df_texts.body):
        body_text = " ".join(body_text_0.split()).replace("Â°", "o").replace("Âº", "o").replace("−","-").replace('°', "o")
        phrases = split_text_in_phrases(text_id, body_text)
        for phrase_ in phrases:
            for pattern in pattern_list:    
                for m in re.finditer( f"\\b{pattern.lower()}\\b", phrase_.lower()):
                    source_ = m.group(0)

                    source_classes.append(source_)
                    text_id_list.append(text_id)
                    start, end = m.span()
                    span = phrase_[start: end]
                    start_list.append(start)
                    end_list.append(end)
                    span_list.append(span)
                    phrase_list.append(phrase_)

    dict_data = {"TEXT_ID": text_id_list, "Classes": source_classes, "Start": start_list, "End": end_list, "Value": span_list, "Phrase": phrase_list}
    df_data = pd.DataFrame(dict_data)
                    
    return df_data
