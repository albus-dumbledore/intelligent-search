"""
===============================================================================
Project       : Intelligent Search Engine
Module        : query_multi_results.py
Description   : This script queries the Azure Cognitive Search index, displays
                multiple potential indicator matches to the user, and allows
                them to select the correct one to retrieve the final code.
===============================================================================
Author        : Apoorv Pal
Created On    : 2024-05-20
Last Modified : 2025-02-18
Modified By   : Apoorv Pal
Version       : 1.1.1
Dependencies  : os, dotenv, azure-search-documents
Status        : Production
===============================================================================
Change Log:
-------------------------------------------------------------------------------
Date        Author        Description
----------  ------------- -----------------------------------------------
2024-05-20  Apoorv Pal    Initial version for handling multiple results.
2024-11-05  Apoorv Pal    Limited the number of results shown to the user.
2025-02-18  Apoorv Pal    Clarified user prompt for code selection.
===============================================================================
"""
import os
from dotenv import load_dotenv

load_dotenv()
service_endpoint = os.getenv("AZURE_SEARCH_SERVICE_ENDPOINT")
index_name = os.getenv("AZURE_SEARCH_INDEX_NAME")
key = os.getenv("AZURE_SEARCH_API_KEY")

def query_multi_results(str):
    # [START simple_query]
    from azure.core.credentials import AzureKeyCredential
    from azure.search.documents import SearchClient

    search_client = SearchClient(service_endpoint, index_name, AzureKeyCredential(key))

    # print(str)

    results = search_client.search(search_text=str, top=1000)

    index = int(0)

    for result in results:
        print(result['IndicatorName'])
        print(result['IndicatorCode'])
        index += 1
        if index == 5:
            break
        #indname = result['IndicatorName']
        #indcode = result['IndicatorCode']

    print('Please type the code for the specific category within the result list')

    picked_code = input()

    filtered_results = search_client.search(search_text=picked_code, top=1000)

    for result in filtered_results:
        print(result['IndicatorName'])
        print(result['IndicatorCode'])
        indname = result['IndicatorName']
        indcode = result['IndicatorCode']

    # print(indname)
    # print(indcode)

    return indname, indcode

if __name__ == '__main__':
    query_multi_results('diabetes cases')