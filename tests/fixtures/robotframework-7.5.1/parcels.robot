*** Settings ***
Documentation     Synthetic parcel checks: a failure, a pass and a skip.

*** Test Cases ***
Label Shows The Postcode
    Log    captured label note
    ${label}=    Catenate    SEPARATOR=\n    Ada Example    AB1 2CE
    ${expected}=    Catenate    SEPARATOR=\n    Ada Example    AB1 2CD
    Should Be Equal    ${label}    ${expected}    The label is wrong

Label Shows The Sender
    Should Be Equal    Ada Example    Ada Example

Label Is Printed In Color
    Skip    needs a color printer
