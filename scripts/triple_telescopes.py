import pandas as pd
import numpy as np
import json
import re
import sys

from aux import split_text_in_phrases

from rdflib import Graph, Literal, URIRef, Namespace
from rdflib.namespace import SKOS, DCTERMS, RDF, RDFS
ODA = Namespace("https://odahub.io/ontology#")
g_label_site = len("http://www.w3.org/2000/01/rdf-schema#label")


def rule_based_telescope_detector(df_texts, g):
    dict_data = {}
    
    start_list = []
    end_list = []
    span_list = []
    
    telescopes = []
    class_telescope = []
    label_type = []
    phrase_list = []
    text_id_list = []
    
    for text_id, body_text_0 in zip(df_texts.TEXT_ID, df_texts.body):
        body_text = " ".join(body_text_0.split()).replace("Â°", "o").replace("Âº", "o").replace("−","-").replace('°', "o")
        phrases = split_text_in_phrases(text_id, body_text)
        for phrase_ in phrases:
    
            for class_ in [ODA.observatory, ODA.survey, ODA.telescope, ODA.misctelescope, ODA.telescopetype, ODA.spacetelescope, ODA.instrument, ODA.institution, ODA.radiotelescope, ODA.refractingtelescope]:
                for i, [u_telescope, p, o] in enumerate(g.triples((None, RDF.type, class_))):
                    exists_label_telescope = 0
                    exists_altlabel_telescope = 0

                    for s, p, label_telescope in g.triples((u_telescope, RDFS.label, None)):
                        # for result in re.finditer("\\b(" + label_telescope.lower() + ")\\b", phrase_.lower()):
                        result = re.search("\\b(" + label_telescope.lower() + ")\\b", phrase_.lower())
                        if result:
                            exists_label_telescope = 1
                            telescope_ = result.group(0)

                            telescopes.append(telescope_)
                            text_id_list.append(text_id)
                            start, end = result.span()
                            span = phrase_[start: end]
                            start_list.append(start)
                            end_list.append(end)
                            span_list.append(span)
                            label_type.append("label")
                            class_telescope.append(class_)
                            phrase_list.append(phrase_)

                    if exists_label_telescope == 0:

                        for s, p, altlabel_telescope in g.triples((u_telescope, SKOS.altLabel, None)):
                            result = re.search("\\b(" + altlabel_telescope + ")\\b", phrase_)
                            if result:
                                exists_altlabel_telescope = 1
                                telescope_ = result.group(0)

                                telescopes.append(telescope_)
                                text_id_list.append(text_id)
                                start, end = result.span()
                                span = phrase_[start: end]
                                start_list.append(start)
                                end_list.append(end)
                                span_list.append(span)
                                label_type.append("altLabel")
                                class_telescope.append(class_)
                                phrase_list.append(phrase_)

                        if exists_altlabel_telescope == 0:

                            for s, p, hiddenlabel_telescope in g.triples((u_telescope, SKOS.hiddenLabel, None)):
                                result = re.search("\\b" + hiddenlabel_telescope.lower() + "\\b", phrase_.lower())
                                if result:
                                    telescope_ = result.group(0)

                                    telescopes.append(telescope_)
                                    text_id_list.append(text_id)
                                    start, end = result.span()
                                    span = phrase_[start: end]
                                    start_list.append(start)
                                    end_list.append(end)
                                    span_list.append(span)
                                    label_type.append("hiddenLabel")
                                    class_telescope.append(class_)
                                    phrase_list.append(phrase_)
                
    dict_data = {"TEXT_ID": text_id_list, "Telescopes": telescopes, "Start": start_list, "End": end_list, "Value": span_list, "Phrase": phrase_list, "LabelType": label_type, "ClassTelescope": class_telescope}
    df_data = pd.DataFrame(dict_data)
    
    return df_data
                

        
#     result = re.search("\\bradio telescope\\b",   atel_text)
#     if result:
#         dict_radiotelescope["label"].append("radio telescope")
#     else:
#         result = re.search("\\bradio observatory\\b", atel_text)
#         if result:
#             dict_radiotelescope["label"].append("radio observatory")
        