"""
===============================================================================
Project       : Intelligent Search Engine
Module        : test.py
Description   : This is the main script to run the intelligent search program.
                It takes a user query, processes it through various modules to
                extract entities and codes, queries the GHO API, and returns
                the final result to the user.
===============================================================================
Author        : Apoorv Pal
Created On    : 2024-03-10
Last Modified : 2025-02-20
Modified By   : Apoorv Pal
Version       : 1.2.0
Dependencies  : requests, recognize_entities, extract_indicator,
                sample_simple_query, sample_simple_query_countries,
                query_multi_results
Status        : Production
===============================================================================
Change Log:
-------------------------------------------------------------------------------
Date        Author        Description
----------  ------------- -----------------------------------------------
2024-03-10  Apoorv Pal    Initial version of the main execution script.
2024-09-15  Apoorv Pal    Integrated all modules for a complete workflow.
2025-02-20  Apoorv Pal    Refactored API query string generation.
===============================================================================
"""
from recognize_entities import recognize_entities_from_input
from extract_indicator import extract_indicator
from sample_simple_query import simple_text_query
from sample_simple_query_countries import simple_text_query_countries
from query_multi_results import query_multi_results
import requests

# Get original string from user
query = input()

# text analytics to extract spatialdim and tempdim
entities = recognize_entities_from_input(query)
time_dim = entities[0]
space_dim = entities[1]
# print(time_dim,space_dim)

# CLU request to extract indicator and dimensions
indicator = extract_indicator(query)
# print(indicator)
# print(type(indicator))

# cog search request to get the country code
country_code = simple_text_query_countries(space_dim)
c_code=country_code[1]
# print(c_code)
# print(country_code)

# cog search request to get the indicator code
# ind = str(indicator)
# indicator = 'cholera'
# indicator_code = simple_text_query(indicator)
indicator_code = query_multi_results(indicator)
ind_name = indicator_code[0]
ind_code = indicator_code[1]
# print(ind_code)

# option A: regex expression to define query

# query_string = "https://ghoapi.azureedge.net/api/MALARIA_IPTP3_COVERAGE?$count=true&$filter=SpatialDim eq 'GHA' and TimeDim eq 2020"
query_string_2 = "https://ghoapi.azureedge.net/api/{}?$count=true&$filter=SpatialDim eq '{}' and TimeDim eq {}".format(ind_code,c_code,time_dim)

# print(query_string)
# print(query_string_2)

query_result = requests.get(query_string_2)
r_json = query_result.json()
for value in r_json['value']:
    r_value = value['Value']
    r_num_value = value['NumericValue']
    #print(value['Value'])
print(query_result.json())
print("The value of",ind_name,"in",space_dim,"in",time_dim, "was", r_value)


# option B: AOAI to define query