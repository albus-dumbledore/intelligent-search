"""
===============================================================================
Project       : Intelligent Search Engine
Module        : recognize_entities.py
Description   : This script uses Azure Text Analytics to recognize and extract
                named entities like location and date/time from the user's query.
===============================================================================
Author        : Apoorv Pal
Created On    : 2024-02-25
Last Modified : 2025-01-15
Modified By   : Apoorv Pal
Version       : 1.1.0
Dependencies  : os, dotenv, azure-ai-textanalytics
Status        : Production
===============================================================================
Change Log:
-------------------------------------------------------------------------------
Date        Author        Description
----------  ------------- -----------------------------------------------
2024-02-25  Apoorv Pal    Initial version for entity recognition.
2024-07-30  Apoorv Pal    Added error handling for API responses.
2025-01-15  Apoorv Pal    Updated to use the latest SDK version.
===============================================================================
"""
from __future__ import annotations
import os
from dotenv import load_dotenv

def recognize_entities_from_input(query):

    load_dotenv()

    from azure.core.credentials import AzureKeyCredential
    from azure.ai.textanalytics import TextAnalyticsClient

    endpoint = os.environ["AZURE_CONVERSATIONS_ENDPOINT"]
    key = os.environ["AZURE_CONVERSATIONS_KEY"]

    text_analytics_client = TextAnalyticsClient(endpoint=endpoint, credential=AzureKeyCredential(key))
    query_input = [query]

    response = text_analytics_client.recognize_entities(query_input)
    result = [doc for doc in response if not doc.is_error]

    time_dim = ()
    space_dim = ()

    for doc in result:
        for entity in doc.entities:
            # print(entity)
            if entity.category == 'DateTime':
                time_dim = entity.text
            elif entity.category == 'Location':
                space_dim = entity.text

    # print('time_dim is',time_dim)
    # print("space_dim is",space_dim)

    return time_dim,space_dim

if __name__ == '__main__':
    recognize_entities_from_input()