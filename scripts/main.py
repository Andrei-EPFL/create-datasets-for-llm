import pandas as pd
from rdflib import Graph

from rule_based_ra_dec import rule_based_ra_dec_detector_phrase, create_pattern_list
from rule_based_source_classes import rule_based_class_detector
from triple_telescopes import rule_based_telescope_detector
from rule_based_source_names import rule_based_source_detector, create_pattern_list_sources
from aux import clean_catalogue_phrase

atels = pd.read_csv("../data/Processed_Atels.csv")
gcn   = pd.read_csv("../data/gcn.csv")
df_a = atels.rename(columns={'atelno': 'TEXT_ID'})
df_g = gcn.rename(columns={'number': 'TEXT_ID'})

g = Graph()
g.parse("../data/telescope_observatory_survey.ttl", format="n3")

pattern_ra_dec_list = create_pattern_list()
pattern_source_list, pattern_source_list_low = create_pattern_list_sources()
simbad_node_file = "../data/simbad_otypes_nodes.csv"
df = pd.read_csv(simbad_node_file)
pattern_class_list = list(df["Description"].values)

# print("Detect RA DEC in ATels")
# df_out = rule_based_ra_dec_detector_phrase(df_a, pattern_ra_dec_list)
# df_out.to_csv("../data/ATels_RA_DEC.csv", index=False)
# clean_catalogue_phrase("../data/ATels_RA_DEC.csv", "../data/ATels_RA_DEC_CLEAN.csv")

# print("Detect RA DEC in GCN")
# df_out = rule_based_ra_dec_detector_phrase(df_g, pattern_ra_dec_list)
# df_out.to_csv("../data/GCN_RA_DEC.csv", index=False)
# clean_catalogue_phrase("../data/GCN_RA_DEC.csv", "../data/GCN_RA_DEC_CLEAN.csv")

print("Detect Source Names in ATels")
df_out = rule_based_source_detector(df_a, pattern_source_list, pattern_source_list_low)
df_out.to_csv("../data/ATels_SOURCE_NAMES.csv", index=False)
clean_catalogue_phrase("../data/ATels_SOURCE_NAMES.csv", "../data/ATels_SOURCE_NAMES_CLEAN.csv")

print("Detect Source Names in GCN")
df_out = rule_based_source_detector(df_g, pattern_source_list, pattern_source_list_low)
df_out.to_csv("../data/GCN_SOURCE_NAMES.csv", index=False)
clean_catalogue_phrase("../data/GCN_SOURCE_NAMES.csv", "../data/GCN_SOURCE_NAMES_CLEAN.csv")
