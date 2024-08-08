import json
import pandas as pd
import numpy as np


model_ = "astroBERT"
test_train = "TRAIN"

with open(f"../data/huggingface_atel_dataset_text_ids_ra_dec_source_names_phrase_{test_train}_10000_{model_}.json", "r") as fp:
    dict_atel = json.load(fp)

with open(f"../data/huggingface_gcn_dataset_text_ids_ra_dec_source_names_phrase_{test_train}_19753_{model_}.json", "r") as fp:
    dict_gcn = json.load(fp)

    
dataset = []

for u_ in dict_atel:
    u_["id"] = u_["id"] + "_a"
    dataset.append(u_)
    
    
for u_ in dict_gcn:
    u_["id"] = u_["id"] + "_g"
    dataset.append(u_)
    
with open(f"../data/huggingface_atel+gcn_dataset_text_ids_ra_dec_source_names_phrase_{test_train}_{model_}.json", "w") as fp:
    json.dump(dataset , fp, indent=4)
    