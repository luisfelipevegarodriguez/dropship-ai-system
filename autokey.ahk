; AutoHotkey Script - Nexus Trust Miniapp Integration
; This script provides hotkey automation for the secrets management system

#NoEnv
SetBatchLines -1
SendMode Input

; Global Configuration
APP_TITLE := "Nexus Trust - AutoHotkey"
SECRETS_API := "http://127.0.0.1:5000"
API_TOKEN := "change-this-token"

; API Helper - Retrieve Secret
GetSecret(secretName) {
    headers := {"Authorization": "Bearer " . API_TOKEN}
    try {
        req := ComObjCreate("MSXML2.XMLHTTP")
        req.Open("GET", SECRETS_API . "/secret/" . secretName, false)
        
        For header, value in headers
            req.SetRequestHeader(header, value)
        
        req.Send()
        
        if (req.Status == 200) {
            response := JSON.Parse(req.ResponseText)
            return response.secret
        }
        return ""
    }
    catch error {
        MsgBox, 48, Error, Error retrieving secret: %error%
        return ""
    }
}

; API Helper - Store Secret
StoreSecret(secretName, secretValue) {
    headers := {"Authorization": "Bearer " . API_TOKEN}
    try {
        payload := """{"value": """ . secretValue . """}"
        
        req := ComObjCreate("MSXML2.XMLHTTP")
        req.Open("POST", SECRETS_API . "/secret/" . secretName, false)
        
        For header, value in headers
            req.SetRequestHeader(header, value)
        
        req.SetRequestHeader("Content-Type", "application/json")
        req.Send(payload)
        
        if (req.Status == 201) {
            MsgBox, 64, Success, Secret stored successfully
            return true
        }
        return false
    }
    catch error {
        MsgBox, 48, Error, Error storing secret: %error%
        return false
    }
}

; JSON Parser Class (Simple)
class JSON {
    static Parse(jsonStr) {
        obj := {}
        ; Basic parsing for simple JSON responses
        if (InStr(jsonStr, """error""")) {
            RegExMatch(jsonStr, """error""\s*:\s*""([^""]*)""", match)
            obj.error := match1
        }
        if (InStr(jsonStr, """secret""")) {
            RegExMatch(jsonStr, """secret""\s*:\s*""([^""]*)""", match)
            obj.secret := match1
        }
        return obj
    }
}

; Hotkeys
; Example: Ctrl+Shift+S = Paste stored API key
^+s::
{
    apiKey := GetSecret("api_key")
    if (apiKey != "") {
        Send, %apiKey%
    }
    return
}

; Example: Ctrl+Shift+P = Store clipboard as new secret
^+p::
{
    A_Clipboard := A_Clipboard
    secretName := InputBox("Enter secret name:", "Store Secret")
    
    if (secretName != "") {
        StoreSecret(secretName, A_Clipboard)
    }
    return
}

; Health Check - Ctrl+Shift+H
^+h::
{
    try {
        req := ComObjCreate("MSXML2.XMLHTTP")
        req.Open("GET", SECRETS_API . "/health", false)
        req.Send()
        
        if (req.Status == 200) {
            MsgBox, 64, Status, ✓ Secrets service is healthy
        } else {
            MsgBox, 48, Status, ✗ Secrets service error
        }
    }
    catch error {
        MsgBox, 48, Error, Cannot connect to secrets service: %error%
    }
    return
}

; ESC to exit (optional)
Esc::
{
    MsgBox, 36, Exit, Exit AutoHotkey script?
    IfMsgBox Yes
        ExitApp
    return
}
