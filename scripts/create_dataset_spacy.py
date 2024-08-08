import pandas as pd
import numpy as np
import random
import json

import spacy
from spacy.util import filter_spans
from spacy.tokens import DocBin


def main():
    
    df_a_RA_DEC  = pd.read_csv("../data/ATels_RA_DEC_CLEAN.csv")
    df_a_RA_DEC.insert(0, "ENTITY", np.ones(len(df_a_RA_DEC)))
    df_a_SOURCES = pd.read_csv("../data/ATels_SOURCE_NAMES_CLEAN.csv")
    df_a_SOURCES.insert(0, "ENTITY", 2 * np.ones(len(df_a_SOURCES)))
    
    df_g_RA_DEC  = pd.read_csv("../data/GCN_RA_DEC_CLEAN.csv")
    df_g_RA_DEC.insert(0, "ENTITY", np.ones(len(df_g_RA_DEC)))
    df_g_SOURCES = pd.read_csv("../data/GCN_SOURCE_NAMES_CLEAN.csv")
    df_g_SOURCES.insert(0, "ENTITY", 2 * np.ones(len(df_g_SOURCES)))
    labels = ["Nothing", "POSITION", "SOURCE"]
    print(len(np.unique(df_a_RA_DEC.Phrase)))
    print(len(np.unique(df_a_SOURCES.Phrase)))
    
    print(len(np.unique(df_g_RA_DEC.Phrase)))
    print(len(np.unique(df_g_SOURCES.Phrase)))
    
    # df = pd.concat([df_g_RA_DEC, df_g_SOURCES], ignore_index=True)
    df = pd.concat([df_a_RA_DEC, df_a_SOURCES, df_g_RA_DEC, df_g_SOURCES], ignore_index=True)
    u_phrase, c_phrase = np.unique(df.Phrase, return_counts=True)
    print(len(u_phrase))
    
    print(df.head())

    nlp = spacy.blank('en')
    db = DocBin()
    
    text_ids = set(df["TEXT_ID"].values)
    print(len(text_ids))
    text_ids_train = set(random.sample(text_ids, 30000))
    text_ids_val   = text_ids - text_ids_train
    
    print(len(text_ids_train))
    print(len(text_ids_val))
    
    print(df[df["TEXT_ID"]=="ATEL #873"])
    counter = 0
    for test_train, text_ids_list in zip(["TRAIN", "VALIDATION"], [text_ids_train, text_ids_val]):
        output_file = f"../data/spacy_ra_dec_source_names_phrase_{test_train}_{len(text_ids_list)}.spacy"
        dataset = []
        id_data = 0
        for i, text_id in enumerate(text_ids_list):

            df_tmp2  = df[df["TEXT_ID"] == text_id]
            phrases_, counts_ = np.unique(df_tmp2["Phrase"].values, return_counts=True)
            for p_n, phrase_ in enumerate(phrases_):
                # repeated = ""
                if c_phrase[np.where(u_phrase==phrase_)][0] != counts_[p_n]:
                    # print(text_id, counts_[p_n], c_phrase[np.where(u_phrase==phrase_)][0])
                    # print(phrase_)
                    # print(df[df["Phrase"] == phrase_])
                    counter += 1
                    # repeated = "RR"
                 #519 fraze repetate in diferite ATEL

                df_tmp0 = df_tmp2[df_tmp2["Phrase"] == phrase_]

                start_ = df_tmp0["Start"].values
                end_ = df_tmp0["End"].values
                entity_ = df_tmp0["ENTITY"].values
                indx_ = np.argsort(start_)
                start_ = start_[indx_]
                end_ = end_[indx_]
                entity_ = entity_[indx_]
                
                
                doc = nlp(phrase_)
                ents = []
                for start, end, ent_ in zip(start_, end_, entity_):
                    label = labels[int(ent_)]
                    if label == "Nothing":
                        print("wrong label")
                        exit()
                    span = doc.char_span(start, end, label=label, alignment_mode="contract")
                    if span == None:
                        span = doc.char_span(start, end, label=label, alignment_mode="expand")
                        if span == None:
                            print(atel_, start, end)
                    if span != None:
                        ents.append(span)

                doc.ents = filter_spans(ents)
                db.add(doc)

        db.to_disk(output_file)
        
    
    print("Repeated phrases:", counter)
    
    
if __name__ == "__main__":
    main()
    