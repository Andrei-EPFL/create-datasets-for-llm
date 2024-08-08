import pandas as pd
import numpy as np
import re

def split_text_in_phrases(atel_, text_):
    list_proto_phrases= re.split(r"(\. [A-Z])", text_)
    for i in range(1, len(list_proto_phrases) - 1, 2):
        back_  = list_proto_phrases[i][0]
        front_ = list_proto_phrases[i][-1]
        list_proto_phrases[i+1] = front_ + list_proto_phrases[i+1]
        list_proto_phrases[i-1] = list_proto_phrases[i-1] + back_

    list_phrases = []
    for i in range(0, len(list_proto_phrases), 2):
        list_phrases.append(list_proto_phrases[i])
    
    text_check = " ".join(list_phrases)    
    if text_check != text_:
        print(atel_)

    return list_phrases


def clean_catalogue_phrase(file_entities, clean_output):
    df = pd.read_csv(file_entities)
    text_ids = np.unique(df["TEXT_ID"].values)
    
    dict_data = {"TEXT_ID": [], "Start": [], "End": [], "Value": [], "Phrase":[]}

    for a_n, text_id in enumerate(text_ids):
        df_tmp1 = df[df["TEXT_ID"] == text_id]
        phrases_ = np.unique(df_tmp1["Phrase"].values)
        
        for p_n, phrase_ in enumerate(phrases_):
            df_tmp0 = df_tmp1[df_tmp1["Phrase"] == phrase_]

            df_tmp = df_tmp0.sort_values("Start")
            start_ = df_tmp["Start"].values
            end_   = df_tmp["End"].values
            for i in range(1, len(start_)):
                if start_[i] <= end_[i-1]:
                    start_[i] = start_[i-1]
                    max_ = max(end_[i-1], end_[i])
                    end_[i-1], end_[i] = max_, max_
                    end_[i-1] = -1
                    start_[i-1] = -1

            for s_i, e_i in zip(start_, end_):
                if s_i != -1:
                    dict_data["TEXT_ID"]   += [text_id]
                    dict_data["Start"]    += [s_i]
                    dict_data["End"]      += [e_i]
                    dict_data["Value"]    += [phrase_[s_i: e_i]]
                    dict_data["Phrase"]    += [phrase_]

    df_data = pd.DataFrame(dict_data)
    df_data.drop_duplicates(inplace=True)        
    df_data = df_data[df_data.Start != -1]
    df_data.to_csv(clean_output, index=False)
    
