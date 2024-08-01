import pandas as pd
import numpy as np
import re
from aux import split_text_in_phrases

def create_pattern_list():
    pattern_list_ra     = []
    pattern_list_dec    = []
    pattern_list_ra_dec = []
    pattern_list_table  = []
    ra_text  = "r(\\.|)a(\\.|\\:|)"
    dec_text = "dec(l|)(\\.|)"
    
    # pattern_list += [f"\({ra_text}\\b"]
    # pattern_list += [f"\({dec_}\\b"]
    # pattern_list += [f"\\b{ra_text}\\b"]
    # pattern_list += [f"\\b{dec_}\\b"]
    units_minutes = "(\\'|m|\\:|\\' |m |\\: |)"
    units_minutes_mix_all = "(\\'|m|\\:| )"
    units_seconds = '(\\"|s|\\:|\\" |s |\\: |)'
    units_seconds_mix_all = '(\\"|s|\\:| |)'
    
    degree_ = "((deg)|d|)"
    assignment_char = "(( |)(=|\\:)( |))"
    
    units_dec_min = "\\'m"
    units_dec_sec = '\\"s'
    units_dec_deg = "dego"
    ra_value  = f"([0-9\\.\\:\\s{units_dec_min}{units_dec_sec}hdeg]{{2,}})"
    dec_value = f"(\\+|-|)([0-9\\.\\:\\s{units_dec_min}{units_dec_sec}{units_dec_deg}]{{2,}})"    
    ra_value_deg    = "(\\d{1,3}(\\.|)\\d{0,})"
    dec_value_deg   = "(\\+|-|)(\\d{1,2}(\\.|)\\d{0,})"

    ra_dec = f"({ra_text},( |){dec_text})"

    ### GOOD
    pattern_list_ra  += [f"\\b({ra_text}{assignment_char}{ra_value})\\b"]
    pattern_list_dec += [f"\\b({dec_text}{assignment_char}{dec_value})\\b"]
        
    pattern_J2000 = "( |)(-|)((\((((j|)2000(.0|))|(deg))\))|(2000))"
    pattern_list_ra  += [f"({ra_text}{pattern_J2000}{assignment_char}{ra_value})"]
    pattern_list_dec += [f"({dec_text}{pattern_J2000}{assignment_char}{dec_value})"]

    

    ### TESTS
#     position_dotdot = "([0-9]{1,2}(\\:)[0-9]{1,2}(\\:|)[0-9]{0,2}(\\.|)[0-9]{0,})"
#     position_space  = "([0-9]{1,2}( )[0-9]{1,2}( )[0-9]{1,2}(\\.|)[0-9]{0,})"
    
#     ra_hms          = f"([0-9]{{1,2}}(h|h )[0-9]{{1,2}}{units_minutes}[0-9]{{1,2}}({units_seconds}|)(\\.|)[0-9]{{0,}}{units_seconds})"
#     dec_dms         = f"([0-9]{{1,2}}(d|(deg)|o|d |(deg) |o )[0-9]{{1,2}}{units_minutes}[0-9]{{1,2}}({units_seconds}|)(\\.|)[0-9]{{0,}}{units_seconds})"

#     ra_hms_mix_all  = f"([0-9]{{1,2}}(h|\\:| )[0-9]{{1,2}}{units_minutes_mix_all}[0-9]{{1,2}}(\\.|)[0-9]{{0,}}{units_seconds_mix_all})"
#     dec_dms_mix_all = f"([0-9]{{1,2}}(d|(deg)|o|\\:| )[0-9]{{1,2}}{units_minutes_mix_all}[0-9]{{1,2}}(\\.|)[0-9]{{0,}}{units_seconds_mix_all})"
    
#     # |({ra_value_deg}( |){degree_})
#     # |({dec_value_deg}( |){degree_})
#     pattern_list_ra  += [f"\\b{ra_text}{assignment_char}(({position_dotdot})|({ra_hms})|({position_space})|({ra_hms_mix_all}))( |)\\b"]
#     pattern_list_dec += [f"\\b{dec_text}{assignment_char}(\\+|-|)(({position_dotdot})|({dec_dms})|({position_space})|({dec_dms_mix_all}))( |)\\b"]

    # pattern_list_ra += [f"\\b({ra_text}{assignment_char}([0-9]{{1,2}}(h)[0-9]{{1,2}}{units_minutes}[0-9]{{1,2}}(\\.|)[0-9]{{0,}}{units_seconds}))\\b"]
    # pattern_list_ra += [f"\\b({ra_text}{assignment_char}([0-9]{{1,2}}(\\:)[0-9]{{1,2}}(\\:)[0-9]{{1,2}}(\\.|)[0-9]{{0,}}))\\b"]
    # pattern_list_ra += [f"\\b({ra_text}{assignment_char}([0-9]{{1,2}}( )[0-9]{{1,2}}( )[0-9]{{1,2}}(\\.|)[0-9]{{0,}}))\\b"]
    
    # pattern_list_dec += [f"\\b({dec_text}{assignment_char}(\\+|-|)([0-9]{{1,2}}(d|(deg))[0-9]{{1,2}}{units_minutes}[0-9]{{1,2}}(\\.|)[0-9]{{0,}}{units_seconds}))\\b"]
    # pattern_list_dec += [f"\\b({dec_text}{assignment_char}(\\+|-|)([0-9]{{1,2}}(\\:)[0-9]{{1,2}}(\\:)[0-9]{{1,2}}(\\.|)[0-9]{{0,}}))\\b"]
    # pattern_list_dec += [f"\\b({dec_text}{assignment_char}(\\+|-|)([0-9]{{1,2}}( )[0-9]{{1,2}}( )[0-9]{{1,2}}(\\.|)[0-9]{{0,}}))\\b"]
    
    

    ### TABLES
    pattern_list_table += [f"([0-9]{{1,2}}(\\:)[0-9]{{1,2}}(\\:)[0-9]{{1,2}}(\\.|)[0-9]{{0,}})((( |)(,|\\|)( |))|( ))(\\+|-|)([0-9]{{1,2}}(\\:)[0-9]{{1,2}}(\\:)[0-9]{{1,2}}(\\.|)[0-9]{{0,}})"]
    pattern_list_table += [f"([0-9]{{1,2}}( )[0-9]{{1,2}}( )[0-9]{{1,2}}(\\.|)[0-9]{{0,}})((( |)(,|\\|)( |))|( ))(\\+|-|)([0-9]{{1,2}}( )[0-9]{{1,2}}( )[0-9]{{1,2}}(\\.|)[0-9]{{0,}})"]
    pattern_list_table += [f"([0-9]{{1,2}}(h)[0-9]{{1,2}}{units_minutes}[0-9]{{1,2}}(\\.|)[0-9]{{0,}}{units_seconds})((( |)(,|\\|)( |))|( ))(\\+|-|)([0-9]{{1,2}}(d|(deg))[0-9]{{1,2}}{units_minutes}[0-9]{{1,2}}(\\.|)[0-9]{{0,}}{units_seconds})"]

    ### PAIRS
    pattern_list_ra_dec += [f"\(j2000 {ra_dec}\){assignment_char}\({ra_value_deg}( |)(,|)( |){dec_value_deg}\)( |){degree_}"]
    pattern_list_ra_dec += [f"\({ra_dec}( |)(j|)2000(.0|)\){assignment_char}(\(|){ra_value}( |)(,|)( |){dec_value}(\)|)"]
    pattern_list_ra_dec += [f"\({ra_dec} {ra_value}( |)(,)( |){dec_value}\)"]
    pattern_list_ra_dec += [f"({ra_text}( |)\((j|)2000(.0|)\) {ra_value}), ({dec_text}( |)\((j|)2000(.0|)\) {dec_value})"]

    pattern_list_ra_dec += [f"\\b({ra_text} {ra_value}(, | |; |,|;){dec_text} {dec_value})\\b"]
    pattern_list_ra_dec  += [f"\\b({ra_text}{assignment_char}{ra_value})( )({dec_text}{assignment_char}{dec_value})\\b"]
    
    pattern_list_ra_dec += [f"\\b{ra_dec}{assignment_char}{ra_value}( |)(,|)( |){dec_value}\\b"]
    pattern_list_ra_dec += [f"\({ra_dec}\){assignment_char}(\(|){ra_value}( |)(,|)( |){dec_value}(\)|)"]

    pattern_list_ra_dec += [f"({ra_text}(\\/|,|, ){dec_text}( |)(\((j|)2000(.0|)\)|){assignment_char}{ra_value}( |,|, ){dec_value})"]
    
    pattern_list_ra_dec += [f"({ra_text}( and ){dec_text} {ra_value}( and ){dec_value})"]
    
    
    ##MISC
    ###too general
    # pattern_list += ["\\b((\\d{1,3}(\\.)\\d{2,})( )(\\+|-)(\\d{1,2}(\\.)\\d{2,}))\\b"]    
    
    # l, b
    # pattern_list += ["\\b(l,[ ]{0,}b[ ]{0,}=[ ]{0,}(\\d{1,3}\\.\\d{1,})[ ]{0,}(deg)(,|)[ ]{0,}(\\+|-|)(\\d{1,2}\\.\\d{1,})[ ]{0,}(deg))\\b"]
    # pattern_list += ["\((l,[ ]{0,}b\)[ ]{0,}=[ ]{0,}\((\\d{1,3}\\.\\d{1,})[ ]{0,}(deg)(,|)[ ]{0,}(\\+|-|)(\\d{1,2}\\.\\d{1,})[ ]{0,}(deg))\)"]
    
    
    ### Older:
    # pattern_list_ra  += [f"\\b({ra_text}{assignment_char}{ra_value} *?{degree_})\\b"]
    # pattern_list_dec += [f"\\b({dec_text}{assignment_char}{dec_value} *?{degree_})\\b"]
    # pattern_list_ra  += [f"\\b({ra_text}-2000{assignment_char}{ra_value})\\b"]
    # pattern_list_dec += [f"\\b({dec_text}-2000{assignment_char}{dec_value})\\b"]
    ### Dec-2000: +20deg 00' 24.7''
    
    #RA, Dec = 267.410 deg, -28.358 deg, J2000
    #RA,Dec = 03:33:18.8 +37:18:11 (J2000) 
    # R.A., Dec. = 274.605, -24.542 deg (J2000
    #ra, dec = 01 36 18 +66 10 36 (J2000)
    
    #RA,Dec(2000): 114.52 (+2.82d -2.50d); +15.56(+1.81 -1.39)  ATel #15098
    return pattern_list_ra_dec + pattern_list_ra + pattern_list_dec + pattern_list_table


def rule_based_ra_dec_detector_phrase(df_texts, pattern_list):
    dict_data = {}

    start_list = []
    end_list = []
    span_list = []

    ra_dec = []
    phrase_list = []
    text_id_list = []
    
    for text_id, body_text_0 in zip(df_texts.TEXT_ID, df_texts.body):
        body_text = " ".join(body_text_0.split()).replace("Â°", "o").replace("Âº", "o").replace("−","-").replace('°', "o")
        phrases = split_text_in_phrases(text_id, body_text)
        for phrase_ in phrases:
            for pattern_ in pattern_list: # 
                for m in re.finditer(pattern_, phrase_.lower()):
                    pos_ = m.group(0)#.replace(" ",":").replace(":=:", "=").replace(":=", "=").replace("=:", "=")

                    ra_dec.append(pos_)
                    text_id_list.append(text_id)
                    start, end = m.span()
                    span = phrase_[start: end]
                    start_list.append(start)
                    end_list.append(end)
                    span_list.append(span)
                    phrase_list.append(phrase_)

    dict_data = {"TEXT_ID": text_id_list, "RA-DEC": ra_dec, "Start": start_list, "End": end_list, "Value": span_list, "Phrase": phrase_list}
    df_data = pd.DataFrame(dict_data)

    return df_data
