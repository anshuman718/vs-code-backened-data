#To open cmd :

#• Standard Mode (for searching and reading files): Press Win + R, type cmd, and press Enter.
# • Administrator Mode (required for system & drive health checks): Click Start, type cmd, right-click Command Prompt, and select Run as administrator.



# Command	 |  How to Execute & What It Does
"""cd /d "%APPDATA%\Code\User\workspaceStorage"	 | Navigate to VS Code Storage: Jumps directly into VS Code's hidden project storage directory. (%APPDATA% automatically resolves to C:\Users\DELL\AppData\Roaming).


for /d %f in (*) do @if exist "%f\chatEditingSessions" (echo === %f === & type "%f\workspace.json" & echo.)	| Identify Project Folders: Run inside workspaceStorage. Loops through every random 32-character project ID and prints the real project folder path stored inside workspace.json.


for /d %f in (*) do @dir /s /b "%f\chatEditingSessions" "%f\chatSessions" 2>nul	| List All Chat Files: Run inside workspaceStorage. Lists the exact file paths (state.json, .jsonl, etc.) of all saved Copilot chat and file-editing sessions across your projects.

dir /s /b "%APPDATA%\Code\User\globalStorage\emptyWindowChatSessions" 2>nul	| Check Global Window Chats: Lists any Copilot chats you had in an empty VS Code window (when no project folder was open).

notepad "PASTE_FULL_FILE_PATH_HERE"	| Open a Raw Chat File: Opens a specific .json or .jsonl chat history file directly in Notepad. Keep double quotes around the path.

code "PASTE_FULL_FILE_PATH_HERE"	| Open Chat File in VS Code: Opens the raw chat file in VS Code. Once open, press Shift + Alt + F to format it cleanly and Ctrl + F to search your prompts"""



# ================================================================================



''' WINDOWS CMD & SYSTEM MAINTENANCE REFERENCE GUIDE
================================================================================

HOW TO OPEN COMMAND PROMPT:
- Standard Mode (searching/reading files): Press Win + R, type cmd, press Enter.
- Administrator Mode (system/drive health): Click Start, type cmd, right-click Command Prompt, select "Run as administrator".


--------------------------------------------------------------------------------
1. FILE SEARCHING & CLEANUP COMMANDS (Run in Standard CMD)
--------------------------------------------------------------------------------

[Search Entire Drive by File Name]
Command:
dir /s /b "C:\*part_of_filename*" 2>nul
What it does:
Searches every folder and subfolder on C:\ for any file or folder matching the word inside *...*. (Replace C:\ with D:\ to search another drive.)

[List All User Folders Including Hidden Ones]
Command:
dir /a:d "%USERPROFILE%"
What it does:
Lists every folder inside C:\Users\DELL so you can verify none of your personal folders (Documents, Desktop, Downloads) are hidden.

[Unhide a Specific Folder]
Command:
attrib -h -s "%USERPROFILE%\Documents"
What it does:
Removes hidden (-h) and system (-s) attributes from a folder if it accidentally became invisible.

[Preview Leftover OpenOffice/LibreOffice Lock Files]
Command:
dir /s /b /a:h "%USERPROFILE%\.~lock.*"
What it does:
Lists all hidden temporary .~lock.* files inside your user folders without deleting anything.

[Delete Leftover OpenOffice/LibreOffice Lock Files]
Command:
del /s /q /f /a:h "%USERPROFILE%\.~lock.*"
What it does:
Permanently removes only hidden .~lock.* marker files across your user folders while leaving your actual documents untouched. (Make sure OpenOffice/LibreOffice is closed first.)


--------------------------------------------------------------------------------
2. DUPLICATE FILE SCANNER (Run in Standard CMD)
--------------------------------------------------------------------------------

[Find Exact Duplicate Files Safely]
Command:
powershell -NoProfile -Command "Get-ChildItem -Path $env:USERPROFILE\Downloads,$env:USERPROFILE\Documents,$env:USERPROFILE\Desktop -Recurse -File -ErrorAction SilentlyContinue | Where-Object { $_.Length -gt 0 } | Group-Object Length | Where-Object { $_.Count -gt 1 } | ForEach-Object { $_.Group | Get-FileHash -Algorithm SHA256 } | Group-Object Hash | Where-Object { $_.Count -gt 1 } | ForEach-Object { '=== DUPLICATE GROUP ==='; $_.Group.Path } | Out-File $env:USERPROFILE\Desktop\duplicates_list.txt; notepad $env:USERPROFILE\Desktop\duplicates_list.txt"
What it does:
Scans Downloads, Documents, and Desktop, verifies 100% identical files using SHA-256 content hashes, saves the duplicate paths to duplicates_list.txt on your Desktop, and opens Notepad so you can review and delete copies manually.
WARNING: Never run duplicate scanners on C:\Windows, Program Files, or AppData.


--------------------------------------------------------------------------------
3. LAPTOP SYSTEM & STORAGE HEALTH CHECK (Run in Administrator CMD)
--------------------------------------------------------------------------------

[Repair Windows System Image]
Command:
DISM /Online /Cleanup-Image /RestoreHealth
What it does:
Checks Windows' core system image against Microsoft's healthy baseline and repairs any hidden corruption. (Takes 5-10 minutes.)

[System File Checker]
Command:
sfc /scannow
What it does:
Scans all protected Windows system files and automatically replaces any corrupted or missing files.

[Check SSD / Hard Drive Hardware Health]
Command:
wmic diskdrive get model,status
What it does:
Queries your storage drive's built-in SMART hardware diagnostics. Healthy drives report "OK".

[Check File System Integrity]
Command:
chkdsk C: /scan
What it does:
Scans your C:\ drive's NTFS file system for bad sectors or index errors while Windows is running. (Run "chkdsk D: /scan" to check a D:\ drive.)

[Check System Restore Status]
Command:
vssadmin list shadowstorage
What it does:
Verifies whether Windows System Protection (Restore Points / Previous Versions) is active and allocated storage space.

[Enable System Restore]
Command:
powershell -NoProfile -Command "Enable-ComputerRestore -Drive 'C:\'"
What it does:
Turns on System Protection on C:\ if the previous command reported "No items found".


--------------------------------------------------------------------------------
4. QUICK FILE EXPLORER ADDRESS BAR SHORTCUTS
--------------------------------------------------------------------------------
How to use: Press Win + E, press Alt + D to highlight the address bar, paste the shortcut, and press Enter (works even when Hidden Items is turned off).

%appdata%
-> Opens C:\Users\DELL\AppData\Roaming

%appdata%\Code\User\workspaceStorage
-> Opens VS Code's Copilot chat and project storage folders

%appdata%\OpenOffice\4\user\backup
-> Opens OpenOffice's automatic .bak backup folder

%userprofile%
-> Opens C:\Users\DELL'''
