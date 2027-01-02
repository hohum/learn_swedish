; Per-user Windows installer for the bundle staged by scripts/build_windows.sh.
; ISCC /DAppVersion=<version> /DBundleDir=<bundle> /DLicenseFile=<txt> /DOutputDir=<dist> /DOutputBaseFilename=<name> learn-swedish.iss

#ifndef AppVersion
  #error Define AppVersion
#endif
#ifndef BundleDir
  #error Define BundleDir
#endif
#ifndef LicenseFile
  #error Define LicenseFile
#endif

[Setup]
; Keep AppId unchanged so new versions upgrade the existing installation.
AppId={{64C91594-09F9-4533-88EF-C318E198F0A4}
AppName=Learn Swedish
AppVersion={#AppVersion}
AppVerName=Learn Swedish {#AppVersion}
AppPublisher=hohum
AppPublisherURL=https://github.com/hohum/learn_swedish
AppSupportURL=https://github.com/hohum/learn_swedish/issues
AppUpdatesURL=https://github.com/hohum/learn_swedish/releases
VersionInfoVersion={#AppVersion}
; Installs for the current user only (%LOCALAPPDATA%\Programs), without administrator access.
PrivilegesRequired=lowest
DefaultDirName={autopf}\Learn Swedish
DisableProgramGroupPage=yes
DisableReadyPage=yes
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
WizardStyle=modern
Compression=lzma2/ultra64
SolidCompression=yes
LZMAUseSeparateProcess=yes
SourceDir={#BundleDir}
OutputDir={#OutputDir}
OutputBaseFilename={#OutputBaseFilename}
LicenseFile={#LicenseFile}
UninstallDisplayName=Learn Swedish
UninstallDisplayIcon={app}\bin\learn-swedish.exe

[Tasks]
Name: desktopicon; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[InstallDelete]
; Drop files left by an earlier version; stories, keys and caches live in %LOCALAPPDATA%\learn-swedish.
Type: filesandordirs; Name: "{app}\bin"
Type: filesandordirs; Name: "{app}\lib"
Type: filesandordirs; Name: "{app}\libexec"
Type: filesandordirs; Name: "{app}\share"
Type: filesandordirs; Name: "{app}\licenses"
Type: filesandordirs; Name: "{app}\speech"
Type: filesandordirs; Name: "{app}\docs"
Type: filesandordirs; Name: "{app}\python"

[Files]
Source: "*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\Learn Swedish"; Filename: "{app}\bin\learn-swedish.exe"; WorkingDir: "{app}\bin"
Name: "{autodesktop}\Learn Swedish"; Filename: "{app}\bin\learn-swedish.exe"; WorkingDir: "{app}\bin"; Tasks: desktopicon

[Run]
Filename: "{app}\bin\learn-swedish.exe"; WorkingDir: "{app}\bin"; Description: "{cm:LaunchProgram,Learn Swedish}"; Flags: nowait postinstall skipifsilent
