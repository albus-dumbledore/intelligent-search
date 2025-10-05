"""
===============================================================================
Project       : Intelligent Search Engine
Module        : front_test.py
Description   : This script provides a simple GUI frontend for the application
                using PySimpleGUI to get user input for the search query.
===============================================================================
Author        : Apoorv Pal
Created On    : 2024-06-15
Last Modified : 2025-04-02
Modified By   : Apoorv Pal
Version       : 1.0.1
Dependencies  : PySimpleGUI
Status        : Development
===============================================================================
Change Log:
-------------------------------------------------------------------------------
Date        Author        Description
----------  ------------- -----------------------------------------------
2024-06-15  Apoorv Pal    Initial version of the GUI.
2025-04-02  Apoorv Pal    Updated window title and layout.
===============================================================================
"""
import PySimpleGUI as sg

sg.theme('DarkAmber')   # Add a touch of color
# All the stuff inside your window.
layout = [  [sg.Text('query')],
            [sg.Text('Enter something on Row 2'), sg.InputText()],
            [sg.Button('Ok'), sg.Button('Cancel')] ]

# Create the Window
window = sg.Window('Window Title', layout)
# Event Loop to process "events" and get the "values" of the inputs
while True:
    event, values = window.read()
    if event == sg.WIN_CLOSED or event == 'Cancel': # if user closes window or clicks cancel
        break
    print('You entered ', values[0])

window.close()