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


def clean_catalogue_phrase(file_atels, file_atel_sources, clean_output):
    df = pd.read_csv(file_atel_sources)
    df_atels = pd.read_csv(file_atels)
    atels, c = np.unique(df["ATELNO"].values, return_counts=True)
    df.drop_duplicates(inplace=True)

    for a_n, atel_ in enumerate(atels):
        
        df_tmp2 = df[df["ATELNO"] == atel_]
        df_tmp1 = df_tmp2.drop(["Sources"], axis=1)
        phrases_, c = np.unique(df_tmp1["Text"].values, return_counts=True)
        for p_n, phrase_ in enumerate(phrases_):
            df_tmp0 = df_tmp1[df_tmp1["Text"] == phrase_]
            if len(df_tmp0) > 1:
                dict_data = {"Value": [], "ATELNO": [], "Start": [], "End": [], "Text":[]}
                df_tmp = df_tmp0.sort_values("Start")
                start_ = df_tmp["Start"].values
                end_   = df_tmp["End"].values
                for i in range(1, len(start_)):
                    if start_[i] <= end_[i-1]:
#                     # print(atel_)
                        start_[i] = start_[i-1]
                        max_ = max(end_[i-1], end_[i])
                        end_[i-1], end_[i] = max_, max_
                        end_[i-1] = -1
                        start_[i-1] = -1

                for s_i, e_i in zip(start_, end_):
                    if s_i != -1:
                        dict_data["ATELNO"]   += [atel_]
                        dict_data["Start"]    += [s_i]
                        dict_data["End"]      += [e_i]
                        dict_data["Value"]    += [phrase_[s_i: e_i]]
                        dict_data["Text"]    += [phrase_]
                        # print(dict_data)
                df_data = pd.DataFrame(dict_data)
                df_data.drop_duplicates(inplace=True)
                # df_data.dropna(inplace=True)        
                # print(df_data)
        
            else:
                df_data = df_tmp0
            
            # print(df_tmp0)

            if a_n == 0 and p_n == 0:
                df_save = df_data
            else:
                df_save = pd.concat([df_save, df_data], ignore_index=True)

    df_save = df_save[df_save.Start != -1]
    df_save.to_csv(clean_output, index=False)
    
