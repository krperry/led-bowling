; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{2E2CB47E-8EF8-5505-AF8C-FECE06C635D9}
AppName=LED Bowling
AppVersion={#AppVersion}
AppVerName=LED Bowling {#AppVersion}
DefaultDirName={autopf}\LED Bowling
DefaultGroupName=LED Bowling
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDBowlingSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDBowling.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDBowling\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Bowling"; Filename: "{app}\LEDBowling.exe"
Name: "{autodesktop}\LED Bowling"; Filename: "{app}\LEDBowling.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDBowling.exe"; Description: "&Play LED Bowling now"; Flags: nowait postinstall skipifsilent
