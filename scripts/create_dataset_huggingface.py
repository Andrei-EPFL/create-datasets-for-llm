import pandas as pd
import numpy as np
import random
import json


def split_text_radec_pos(text_, All_labels, start_, end_, entity_):
    O_label, B_ra_dec_label, I_ra_dec_label, B_source_name_label, I_source_name_label = All_labels
    i_i = 0
    i_f = len(text_)
    
    
    total_ = []
    labels_ = []
    for i, (s_, e_, ent_) in enumerate(zip(start_, end_, entity_)):
        if ent_ == 1:
            I_label = I_ra_dec_label
            B_label = B_ra_dec_label
        else:
            I_label = I_source_name_label
            B_label = B_source_name_label

        text_1 = text_[i_i: s_]
        value = text_[s_: e_]
        text_2 = text_[e_: i_f]

        i_i = e_

        total_.append(text_1)
        total_.append(value)
        labels_.append(O_label)
        labels_.append(I_label)

        if i == len(start_) - 1:
            total_.append(text_2)
            labels_.append(O_label)

    return total_, labels_

def split_my_texts_and_label(t_, All_labels, label=0):
    O_label, B_ra_dec_label, I_ra_dec_label, B_source_name_label, I_source_name_label = All_labels
    
    list_words = t_.split(" ")
    list_labels = [label] * len(list_words)

    
    if label != O_label:
        if label == I_ra_dec_label:
            I_label = I_ra_dec_label
            B_label = B_ra_dec_label
        elif label == I_source_name_label:
            I_label = I_source_name_label
            B_label = B_source_name_label
        else:
            print("wrong labels")
            exit()

        list_labels[0] = B_label

    return list_words, list_labels


def main():
    
    df_a_RA_DEC  = pd.read_csv("../data/ATels_RA_DEC_CLEAN.csv")
    df_a_RA_DEC.insert(0, "ENTITY", np.ones(len(df_a_RA_DEC)))
    df_a_SOURCES = pd.read_csv("../data/ATels_SOURCE_NAMES_CLEAN.csv")
    df_a_SOURCES.insert(0, "ENTITY", 2 * np.ones(len(df_a_SOURCES)))
    
    df_g_RA_DEC  = pd.read_csv("../data/GCN_RA_DEC_CLEAN.csv")
    df_g_RA_DEC.insert(0, "ENTITY", np.ones(len(df_g_RA_DEC)))
    df_g_SOURCES = pd.read_csv("../data/GCN_SOURCE_NAMES_CLEAN.csv")
    df_g_SOURCES.insert(0, "ENTITY", 2 * np.ones(len(df_g_SOURCES)))
    
    print(len(np.unique(df_a_RA_DEC.Phrase)))
    print(len(np.unique(df_a_SOURCES.Phrase)))
    
    print(len(np.unique(df_g_RA_DEC.Phrase)))
    print(len(np.unique(df_g_SOURCES.Phrase)))
    
    # df = pd.concat([df_g_RA_DEC, df_g_SOURCES], ignore_index=True)
    df = pd.concat([df_a_RA_DEC, df_a_SOURCES], ignore_index=True)
    u_phrase, c_phrase = np.unique(df.Phrase, return_counts=True)
    print(len(u_phrase))
    
    text_ids = set(np.unique(df["TEXT_ID"].values))
    print(len(text_ids))
    text_ids_train = set(random.sample(text_ids, 10000))
    text_ids_val   = text_ids - text_ids_train
    
    print(len(text_ids_train))
    print(len(text_ids_val))
    
    print(df[df["TEXT_ID"]=="ATEL #873"])
    for all_labels, model_ in zip([[62, 3, 34, 1, 32], [0, 1, 2, 3, 4]], ["astroBERT", "BERT"]):        
        counter = 0
        for test_train, text_ids_list in zip(["TRAIN", "VALIDATION"], [text_ids_train, text_ids_val]):
            dataset = []
            id_data = 0
            for i, text_id in enumerate(text_ids_list):
                
                df_tmp2  = df[df["TEXT_ID"] == text_id]
                phrases_, counts_ = np.unique(df_tmp2["Phrase"].values, return_counts=True)
                for p_n, phrase_ in enumerate(phrases_):
                    repeated = ""
                    if c_phrase[np.where(u_phrase==phrase_)][0] != counts_[p_n]:
                        # print(text_id, counts_[p_n], c_phrase[np.where(u_phrase==phrase_)][0])
                        # print(phrase_)
                        # print(df[df["Phrase"] == phrase_])
                        counter += 1
                        repeated = "RR"
                     #519 fraze repetate in diferite ATEL
                    
                    df_tmp0 = df_tmp2[df_tmp2["Phrase"] == phrase_]
        
                    start_ = df_tmp0["Start"].values
                    end_ = df_tmp0["End"].values
                    entity_ = df_tmp0["ENTITY"].values
                    indx_ = np.argsort(start_)
                    start_ = start_[indx_]
                    end_ = end_[indx_]
                    entity_ = entity_[indx_]
                    mini_texts, labels_mini_texts = split_text_radec_pos(phrase_, all_labels, start_, end_, entity_)
                    combined_mini_texts = "".join(mini_texts)
                    if not combined_mini_texts == phrase_:
                        print("The split was wrong:", text_id)
                        continue

                    list_words       = []
                    list_word_labels = []
                    for text_aux, label_aux in zip(mini_texts, labels_mini_texts):
                        words_, labels_ = split_my_texts_and_label(text_aux, all_labels, label_aux)

                        list_words       += words_
                        list_word_labels += labels_

                    dataset.append({"id":str(id_data) + repeated, "TEXT_ID": str(text_id) , "tokens": list_words, "ner_tags": list_word_labels})
                    id_data += 1



            with open(f"../data/huggingface_atel_dataset_text_ids_ra_dec_source_names_phrase_{test_train}_{len(text_ids_list)}_{model_}.json", "w") as fp:
                print(id_data)
                json.dump(dataset , fp, indent=4)
    
    print("Repeated phrases:", counter)
    
    
if __name__ == "__main__":
    main()
    